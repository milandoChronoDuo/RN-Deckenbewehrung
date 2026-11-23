from dataclasses import replace
from pathlib import Path
import pytest
from shapely.geometry import box
from rn_deckenbewehrung.asf import read_allplot
from rn_deckenbewehrung.alignment import Alignment,ResultMapping
from rn_deckenbewehrung.geometry import Slab
from rn_deckenbewehrung.import_quality import transfer_simplified_model,import_cells
from rn_deckenbewehrung.model import CHANNELS,ValidationError
from rn_deckenbewehrung.assessment import validate_cells
from rn_deckenbewehrung.fem import Cell


@pytest.fixture
def source():
    m=read_allplot(Path(__file__).parent/'fixtures/synthetic-allplot.asf')
    return m,Alignment(1000,0,0,0,True),ResultMapping((0,1,2,3),1,m.qr3[0],'SYNTHETIC',0)


def transfer(source,footprint,**kw):
    m,t,mapping=source
    return transfer_simplified_model(m,Slab('physical',footprint,0,200),t,mapping,
                                     evidence=kw.get('evidence','FEM intentionally simplified; actual slab authoritative'))


def test_new_physical_opening_removes_demand_only_inside_opening(source):
    physical=box(0,0,4000,3000).difference(box(1000,1000,2000,2000))
    out=transfer(source,physical)
    assert out.cells[0].polygon.equals(physical)
    assert out.cells[0].required[CHANNELS[3]]==4
    assert out.missing.is_empty
    assert out.corrections[0].removed_area_mm2==1000000
    assert out.corrections[0].reason=='accepted_model_difference'
    m,t,mapping=source
    with pytest.raises(ValidationError):import_cells(m,Slab('physical',physical,0,200),t,mapping)


def test_opening_can_split_cell_into_unique_identified_parts(source):
    # Outer slab remains connected, while the single source cell is split.
    # Connected C-shaped physical footprint, but split FEM intersection.
    physical=box(-100,0,4000,3000).difference(box(0,1400,4100,1600))
    out=transfer(source,physical)
    assert [c.id for c in out.cells]==['1/1','1/2']
    assert all(c.required[CHANNELS[0]]==1 for c in out.cells)
    assert out.missing.area==300000


def test_extra_physical_slab_keeps_unknown_demand(source):
    out=transfer(source,box(0,0,5000,3000))
    assert out.missing.area==3000000
    assert out.missing.equals(box(4000,0,5000,3000))
    assert out.cells[0].polygon.area==12000000


def test_acceptance_does_not_imply_coordinate_confirmation(source):
    m,t,mapping=source
    with pytest.raises(ValidationError,match='Koordinaten'):
        transfer((m,replace(t,confirmed=False),mapping),box(0,0,4000,3000))
    with pytest.raises(ValidationError,match='Begründung'):
        transfer(source,box(0,0,4000,3000),evidence=' ')


def test_no_shared_results_and_wrong_axes_rejected(source):
    with pytest.raises(ValidationError):transfer(source,box(10000,10000,11000,11000))
    m,t,mapping=source
    with pytest.raises(ValidationError,match='Ergebnisachsen'):
        transfer((m,t,replace(mapping,axes_rotation_deg=45)),box(0,0,4000,3000))


def test_numeric_containment_requires_distance_and_area_bounds():
    slab=Slab('s',box(0,0,1,1),0,200)
    def cells(p):return [Cell('x',p,{ch:1 for ch in CHANNELS})]
    validate_cells(cells(box(0,0,1+1e-10,1)),slab)
    # Tiny total area does not excuse meaningful distance outside the slab.
    with pytest.raises(ValidationError):validate_cells(cells(box(1,0,1.001,1e-6)),slab)
    big=Slab('b',box(0,0,1,1000),0,200)
    # Tiny distance does not excuse accumulated area above the numerical bound.
    with pytest.raises(ValidationError):validate_cells(cells(box(0,0,1+1e-8,1000)),big)
