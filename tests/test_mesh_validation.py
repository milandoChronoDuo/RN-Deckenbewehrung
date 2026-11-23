import pytest
from shapely.geometry import box, Polygon
from rn_deckenbewehrung.mesh_validation import validate_mesh_polygons
from rn_deckenbewehrung.model import ValidationError


def test_overlapping_sheets_cover_shifted_domain():
    domain=box(1000,2000,9000,5000)
    validate_mesh_polygons([box(1000,2000,6000,5000),box(5500,2000,9000,5000)],domain)


def test_whole_polygon_check_detects_enclosed_opening():
    domain=box(0,0,6000,6000).difference(box(2000,2000,3000,3000))
    with pytest.raises(ValidationError,match='Öffnung'):
        validate_mesh_polygons([box(0,0,6000,6000)],domain)


def test_layout_around_opening_and_reentrant_corner():
    domain=Polygon([(0,0),(6000,0),(6000,4000),(4000,4000),(4000,6000),(0,6000)],
                   [[(1000,1000),(2000,1000),(2000,2000),(1000,2000)]])
    sheets=[box(0,0,1000,6000),box(1000,0,2000,1000),box(1000,2000,2000,6000),
            box(2000,0,4000,6000),box(4000,0,6000,4000)]
    validate_mesh_polygons(sheets,domain)


@pytest.mark.parametrize('polygons',[[],[box(0,0,1000,1000)],
                                    [box(-10,0,2000,2000)],
                                    [Polygon([(0,0),(2000,2000),(2000,0),(0,2000)])]])
def test_empty_incomplete_outside_and_invalid_layouts_rejected(polygons):
    with pytest.raises(ValidationError):validate_mesh_polygons(polygons,box(0,0,2000,2000))
