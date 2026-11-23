"""Quantify FEM-vs-physical-model differences; never auto-align or fill gaps."""
from .alignment import contour_domain


def compare_footprints(model,slab,transform):
    fem=contour_domain(model.contours,transform)
    extra=slab.footprint.difference(fem)
    outside=fem.difference(slab.footprint)
    return {'units':'mm and mm2','model_area_mm2':slab.footprint.area,
            'fem_area_mm2':fem.area,'model_without_fem_mm2':extra.area,
            'fem_outside_model_mm2':outside.area,
            'symmetric_difference_mm2':extra.area+outside.area,
            'boundary_distance_mm':slab.footprint.boundary.hausdorff_distance(fem.boundary),
            'model_openings':len(slab.footprint.interiors),'fem_openings':len(fem.interiors),
            'automatic_generation_allowed':False}
