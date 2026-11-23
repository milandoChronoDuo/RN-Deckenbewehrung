"""Allplan 2026 MeshAreaPlacementService bridge; runtime acceptance pending.

Calculate prepares elements; the caller owns the explicit write transaction.
The official AreaMeshPlacement example defines the local XY service contract.
The upper face is calculated in a reflected local plane and transformed back.
"""
from math import radians, cos, sin
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely.affinity import scale
import NemAll_Python_Geometry as Geo
import NemAll_Python_Reinforcement as Reinf
from rn_deckenbewehrung.model import Face, ValidationError, number
from rn_deckenbewehrung.mesh_validation import validate_mesh_polygons


def catalog_mesh(name):
    if not name or str(name) == '-1':
        raise ValidationError('Mattentyp aus dem aktiven Allplan-Katalog wählen')
    data = Reinf.ReinforcementShapeBuilder.GetMeshData(name)
    for value in (data.Length, data.Width, data.DiameterLongitudinal, data.DiameterCross):
        number(value, 'Mattenkatalogabmessung', strict=True)
    return data


def polygon3d(ring):
    result = Geo.Polygon3D()
    for x, y in ring.coords:
        result += Geo.Point3D(x, y, 0)
    return result


def mesh_layout(document, slab, face, data, cover, side_cover, lap_long, lap_cross,
                angle, common_properties, first_position=1):
    if not isinstance(face, Face):
        raise ValidationError('Ungültige Mattenlage')
    for value, label in ((cover, 'Betondeckung'), (side_cover, 'Randdeckung')):
        number(value, label)
    for value, label in ((lap_long, 'Geprüfte Längsübergreifung'), (lap_cross, 'Geprüfte Querübergreifung')):
        number(value, label, strict=True)
    if lap_long >= data.Length or lap_cross >= data.Width:
        raise ValidationError('Mattenübergreifung muss kleiner als die Katalogabmessung sein')
    number(angle, 'Mattenwinkel', minimum=-360)
    if angle > 360:
        raise ValidationError('Mattenwinkel außerhalb -360° bis 360°')
    depth = data.DiameterLongitudinal + data.DiameterCross
    # Reserve two superimposed sheets at laps; lap crossings still need review.
    if cover + 2 * depth > slab.thickness:
        raise ValidationError('Matten und Übergreifung passen nicht in die Decke')
    upper = face == Face.TOP
    local = scale(slab.footprint, yfact=-1, origin=(0, 0)) if upper else slab.footprint
    local = orient(local, sign=1)
    service = Reinf.MeshAreaPlacementService()
    service.SetOuterPolygon(polygon3d(local.exterior), side_cover)
    for opening in local.interiors:
        service.AddOpeningPolygon(polygon3d(opening), side_cover)
    props = Reinf.MeshAreaPlacementProperties()
    props.StartLength = 0
    props.StartWidth = 0
    props.OverlapLongitudinal = lap_long
    props.OverlapCross = lap_cross
    props.MeshSizeRound = False
    props.PlacementEndJustified = True
    props.PlacementStartChange = False
    props.LapJointOffset = True
    props.PlacementDirection = Reinf.MeshAreaPlacementProperties.MeshPlacementDirection.Longitudinal
    a = radians(-angle if upper else angle)
    axis = Geo.AxisPlacement3D(Geo.Point3D(), Geo.Vector3D(cos(a), sin(a), 0), Geo.Vector3D(0, 0, 1))
    elements = list(service.Calculate(document, data, props, axis.GetTransformationMatrix(), first_position, cover))
    if not elements or len(elements) > 20000:
        raise ValidationError('Keine oder zu viele Matten vom Allplan-Verlegeservice')
    z = slab.bottom_z + slab.thickness if upper else slab.bottom_z
    world = Geo.AxisPlacement3D(Geo.Point3D(0, 0, z), Geo.Vector3D(1, 0, 0),
                                Geo.Vector3D(0, 0, -1 if upper else 1)).GetTransformationMatrix()
    polygons = []
    for element in elements:
        if not isinstance(element, Reinf.PlaneMeshPlacement) or not element.IsValid():
            raise ValidationError('Allplan liefert keine gültige ebene Mattenverlegung')
        element.Transform(world)
        element.CommonProperties = common_properties
        p = element.GetMeshPolygon()
        points = [p.GetPoint(i) for i in range(p.Count())]
        if len(points) < 4:
            raise ValidationError('Mattenkontur unvollständig')
        heights = [point.Z for point in points]
        if max(heights) - min(heights) > .01:
            raise ValidationError('Allplan liefert eine nicht horizontale Matte')
        low = z - cover - 2 * depth if upper else z + cover
        high = z - cover if upper else z + cover + 2 * depth
        if min(heights) < low - .01 or max(heights) > high + .01:
            raise ValidationError('Mattenhöhe liegt nicht an der gewählten Deckenfläche/Deckung')
        if min(heights) < slab.bottom_z or max(heights) > slab.bottom_z + slab.thickness:
            raise ValidationError('Mattenhöhe außerhalb der Decke')
        polygons.append(Polygon([(point.X, point.Y) for point in points]))
    validate_mesh_polygons(polygons, slab.footprint.buffer(-side_cover))
    return elements
