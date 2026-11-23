"""Independent checks on native mesh-service output, in world millimetres.

These checks establish geometric containment, not lap/anchorage resistance.
"""
from shapely.ops import unary_union
from .model import ValidationError, number


def validate_mesh_polygons(polygons, domain, *, tolerance=0.01):
    """Reject empty, invalid, out-of-slab and incomplete native layouts.

    A 0.01 mm geometric tolerance accommodates floating-point SDK output.
    Holes are tested by containment of the entire polygon, never vertices only.
    """
    number(tolerance, 'Geometrietoleranz')
    polygons = tuple(polygons)
    if not polygons:
        raise ValidationError('Allplan hat keine Matten berechnet')
    for polygon in polygons:
        if polygon.is_empty or not polygon.is_valid or polygon.area <= 0:
            raise ValidationError('Allplan liefert ungültigen Mattenzuschnitt')
        if not domain.buffer(tolerance).covers(polygon):
            raise ValidationError('Mattenzuschnitt überschreitet Rand/Öffnung oder Betondeckung')
    missing = domain.difference(unary_union(polygons).buffer(tolerance))
    if missing.area > tolerance * tolerance:
        raise ValidationError(f'Mattenverlegung unvollständig: {missing.area / 1e6:.6f} m² nicht abgedeckt')
