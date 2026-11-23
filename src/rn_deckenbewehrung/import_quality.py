"""Audited result transfer: rounding or explicitly accepted model differences.

Physical slab geometry always controls placement. Missing demand stays unknown.
"""
from dataclasses import dataclass
from shapely.geometry import Polygon
from shapely.ops import unary_union
from .model import ValidationError,number,CHANNELS
from .fem import Cell
from .alignment import check_alignment
from .assessment import validate_cells


@dataclass(frozen=True)
class BoundaryCorrection:
    cell_id: str
    removed_area_mm2: float
    tolerance_mm: float
    reason: str = 'coordinate_rounding'


@dataclass(frozen=True)
class ImportedCells:
    cells: tuple
    corrections: tuple
    missing: object
    model_difference_evidence: str = ''


def validate_result_frame(model,transform,mapping):
    if not transform.confirmed:
        raise ValidationError('Koordinatenbezug ausdrücklich bestätigen; Modellunterschiede sind keine automatische Ausrichtung')
    z=[p[2] for p in model.nodes.values()]
    if not z or (max(z)-min(z))*transform.scale_to_mm>1:
        raise ValidationError('ASF-Netz ist nicht horizontal')
    if len(model.qr3)!=1 or tuple(model.qr3[0])!=tuple(mapping.qr3):raise ValidationError('QR3 stimmt nicht mit geprüftem Profil überein')
    angle=(transform.rotation_deg+mapping.axes_rotation_deg)%180
    if min(angle,180-angle)>1e-8:raise ValidationError('Ergebnisachsen stimmen nicht mit global X/Y überein')


def transfer_simplified_model(model,slab,transform,mapping,*,evidence):
    """Use actual slab/openings after acknowledged FEM idealization/changes.

    Cells may split at new physical openings. Original values are preserved in
    their intersection only; no nearest-neighbour extrapolation, averaging or
    filling former FEM holes is performed. Every removed area is audited.
    """
    if not isinstance(evidence,str) or not evidence.strip():
        raise ValidationError('Begründung für bewusst abweichendes FEM-Modell erforderlich')
    validate_result_frame(model,transform,mapping)
    cells=[];corrections=[]
    def polygons(geometry):
        if geometry.geom_type=='Polygon':
            if geometry.area>0:yield geometry
        elif hasattr(geometry,'geoms'):
            for part in geometry.geoms:yield from polygons(part)
    for ident,element in model.elements.items():
        source=Polygon([transform.xy(model.nodes[n]) for n in element[:4] if n])
        if not source.is_valid or source.is_empty or source.area<=0:
            raise ValidationError(f'Element {ident}: ungültig')
        required={ch:number(model.results[ident][col]*mapping.area_factor_to_cm2_m,'As erforderlich')
                  for ch,col in zip(CHANNELS,mapping.columns)}
        clipped=source.intersection(slab.footprint)
        removed=source.difference(slab.footprint).area
        if removed>0:
            corrections.append(BoundaryCorrection(str(ident),removed,0,'accepted_model_difference'))
        parts=list(polygons(clipped))
        for i,part in enumerate(parts):
            ident_part=str(ident) if len(parts)==1 else f'{ident}/{i+1}'
            cells.append(Cell(ident_part,part,required.copy()))
    validate_cells(cells,slab)
    missing=slab.footprint.difference(unary_union([c.polygon for c in cells]))
    return ImportedCells(tuple(cells),tuple(corrections),missing,evidence.strip())


def import_cells(model,slab,transform,mapping,*,boundary_tolerance_mm=0,max_removed_area_mm2=0):
    """Both bounds must be explicitly supplied to permit rounding correction.

    Output keeps an audit record per corrected cell and explicit uncovered area.
    This does not verify the provenance/meaning of a user-supplied ResultMapping.
    """
    number(boundary_tolerance_mm,'Randtoleranz');number(max_removed_area_mm2,'Maximale Korrekturfläche')
    check_alignment(model,slab,transform)
    validate_result_frame(model,transform,mapping)
    cells=[];corrections=[];removed=0
    for ident,e in model.elements.items():
        p=Polygon([transform.xy(model.nodes[n]) for n in e[:4] if n])
        if not p.is_valid or p.is_empty or p.area<=0:raise ValidationError(f'Element {ident}: ungültig')
        if not slab.footprint.covers(p):
            if boundary_tolerance_mm==0 or not slab.footprint.buffer(boundary_tolerance_mm).covers(p):
                raise ValidationError(f'Element {ident}: außerhalb erlaubter Randtoleranz')
            clipped=p.intersection(slab.footprint)
            removed_area=p.difference(slab.footprint).area;removed+=removed_area
            if removed>max_removed_area_mm2 or clipped.geom_type!='Polygon' or clipped.is_empty:
                raise ValidationError('Korrekturfläche überschritten oder Zelle durch Öffnung geteilt')
            corrections.append(BoundaryCorrection(str(ident),removed_area,boundary_tolerance_mm));p=clipped
        required={ch:number(model.results[ident][col]*mapping.area_factor_to_cm2_m,'As erforderlich') for ch,col in zip(CHANNELS,mapping.columns)}
        cells.append(Cell(str(ident),p,required))
    validate_cells(cells,slab)
    return ImportedCells(tuple(cells),tuple(corrections),slab.footprint.difference(unary_union([c.polygon for c in cells])))
