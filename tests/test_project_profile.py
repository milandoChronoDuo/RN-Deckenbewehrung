from types import SimpleNamespace as NS
import pytest
from shapely.geometry import box
from rn_deckenbewehrung.frilo_profile import reference_mapping,REFERENCE_SHA256,REFERENCE_QR3
from rn_deckenbewehrung.model_compare import compare_footprints
from rn_deckenbewehrung.model import ValidationError
from rn_deckenbewehrung.geometry import Slab
from rn_deckenbewehrung.alignment import Alignment


def test_reference_profile_requires_exact_file_and_qr3():
    model=NS(digest=REFERENCE_SHA256,qr3=[REFERENCE_QR3])
    mapping=reference_mapping(model)
    assert mapping.columns==(3,4,0,1)
    model.digest='0'*64
    with pytest.raises(ValidationError):reference_mapping(model)
    model.digest=REFERENCE_SHA256;model.qr3=[(0.,)*12]
    with pytest.raises(ValidationError):reference_mapping(model)


def test_model_comparison_exposes_both_sides_without_auto_approval():
    model=NS(contours=[[(0,0,0),(4,0,0),(4,3,0),(0,3,0)]])
    slab=Slab('shifted',box(100,0,4100,3000),0,200)
    result=compare_footprints(model,slab,Alignment(1000,0,0,0))
    assert result['model_without_fem_mm2']==300000
    assert result['fem_outside_model_mm2']==300000
    assert result['symmetric_difference_mm2']==600000
    assert result['automatic_generation_allowed'] is False
