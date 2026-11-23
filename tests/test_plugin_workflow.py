"""SDK contract doubles: state/transaction gating, NOT an Allplan runtime test."""
import importlib.util,sys,types
from pathlib import Path
from types import SimpleNamespace as NS
import pytest
from shapely.geometry import box
from rn_deckenbewehrung.geometry import Slab
ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture
def plugin(monkeypatch):
    class BaseObject:
        def __init__(self,data):self.document='doc';self.coord_input=NS(GetViewWorldProjection=lambda:'projection')
    calls=[]
    class Transaction:
        def __init__(self,doc):pass
        def execute(self,*args,**kwargs):calls.append((args,kwargs));return ['created']
    class Props:Layer=-1
    modules={
        'NemAll_Python_Utility':NS(ShowMessageBox=lambda *a:None,MB_OK=0),
        'NemAll_Python_BaseElements':NS(CommonProperties=Props),
        'NemAll_Python_Geometry':NS(Matrix3D=lambda:'identity',Point3D=lambda:'origin'),
        'NemAll_Python_IFW_ElementAdapter':NS(Slab_TypeUUID='slab'),
        'BaseScriptObject':NS(BaseScriptObject=BaseObject),
        'CreateElementResult':NS(CreateElementResult=lambda *args,**kw:(args,kw)),
        'PythonPartTransaction':NS(PythonPartTransaction=Transaction),
        'TypeCollections.ModificationElementList':NS(ModificationElementList=lambda:[]),
        'ScriptObjectInteractors.SingleElementSelectInteractor':NS(SingleElementSelectInteractor=lambda *a:a,SingleElementSelectResult=lambda:NS(sel_element='selected')),
        'ScriptObjectInteractors.OnCancelFunctionResult':NS(OnCancelFunctionResult=NS(CANCEL_INPUT='cancel')),
        'RN.SlabGeometry':NS(extract_slab=lambda a:NS(bottom_z=0,thickness=200,contours=(((0,0),(4000,0),(4000,3000),(0,3000),(0,0)),))),
        'RN.NativeElements':NS(bars_from_plan=lambda bars,*a: list(bars)),
        'RN.MeshPlacement':NS(catalog_mesh=lambda name:NS(DiameterLongitudinal=8,DiameterCross=8),
                             mesh_layout=lambda *a:[NS(GetPositionNumber=lambda:1)]),
    }
    for name,module in modules.items():monkeypatch.setitem(sys.modules,name,module)
    spec=importlib.util.spec_from_file_location('rn_plugin_test',ROOT/'allplan/PythonPartsScripts/RN/Deckenbewehrung.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    values={'Mode':'Rundstahl','Confirm':False,'Status':'','BottomCover':30,'TopCover':30,'SideCover':30,'ClearGap':0,'MaxLength':12000,'BottomLayer':1,'TopLayer':2,'SteelGrade':-1,'ConcreteGrade':-1,'BendingRoller':4,'BottomDirection':'X','TopDirection':'Y'}
    for face in ('Bottom','Top'):
        for suffix,value in [('MeshEnabled',False),('MeshGroup',-1),('MeshType',-1),('MeshLapLong',0),('MeshLapCross',0),('MeshAngle',0)]:values[face+suffix]=value
        for i in (1,2):
            for suffix,value in [('Enabled',face=='Bottom' and i==1),('Diameter',10),('Spacing',150)]:values[f'{face}{i}{suffix}']=value
    b=NS(**{k:NS(value=v) for k,v in values.items()});obj=mod.Deckenbewehrung(b,None);obj.slab=Slab('selected',box(0,0,4000,3000),0,200)
    return obj,calls,mod


def test_preview_and_escape_never_write(plugin):
    obj,calls,_=plugin;obj.on_control_event(1001)
    assert obj.preview and not calls
    args,kw=obj.execute();assert args[0]==[] and kw['preview_elements']
    assert obj.on_cancel_function()=='cancel' and not calls


def test_no_write_without_confirmation(plugin):
    obj,calls,_=plugin;obj.on_control_event(1001);obj.on_control_event(1002);assert not calls


def test_confirmed_write_exactly_once(plugin):
    obj,calls,_=plugin;obj.on_control_event(1001);obj.build_ele.Confirm.value=True;obj.on_control_event(1002)
    assert len(calls)==1 and calls[0][1]['append_reinf_pos_nr'] is True and calls[0][1]['use_system_angle'] is False
    obj.on_control_event(1002);assert len(calls)==1 and not obj.preview


def test_changed_parameters_invalidate(plugin):
    obj,calls,_=plugin;obj.on_control_event(1001);obj.build_ele.Confirm.value=True
    obj.build_ele.Bottom1Diameter.value=12;obj.on_control_event(1002);assert not calls


def test_changed_slab_blocks_write(plugin):
    obj,calls,_=plugin;obj.on_control_event(1001);obj.build_ele.Confirm.value=True
    obj.slab=Slab('changed',box(0,0,4100,3000),0,200);obj.on_control_event(1002);assert not calls


def test_exception_locks_retry(plugin):
    obj,calls,mod=plugin;obj.on_control_event(1001);obj.build_ele.Confirm.value=True
    class Broken:
        def __init__(self,*a):pass
        def execute(self,*a,**kw):raise RuntimeError('test transaction error')
    mod.PythonPartTransaction=Broken;obj.on_control_event(1002)
    assert obj.write_attempted and 'Modell/Undo' in obj.build_ele.Status.value
    obj.on_control_event(1001);assert not obj.preview


def test_disabled_first_layer_recompacts(plugin):
    obj,_,_=plugin;obj.build_ele.Bottom1Enabled.value=False;obj.build_ele.Bottom2Enabled.value=True
    bars=obj.build_preview();assert bars and all(b.start[2]==35 for b in bars)


def test_layer_must_be_selected(plugin):
    obj,_,_=plugin;obj.build_ele.BottomLayer.value=-1
    obj.on_control_event(1001);assert not obj.preview and 'Layer' in obj.build_ele.Status.value


def test_mesh_mode_uses_same_explicit_write_gate(plugin):
    obj,calls,_=plugin;obj.build_ele.Mode.value='Matten';obj.build_ele.TopMeshEnabled.value=True
    obj.on_control_event(1001);assert obj.preview and not calls
    obj.build_ele.Confirm.value=True;obj.on_control_event(1002)
    assert len(calls)==1 and 'Keine FEM-Zulagen' in obj.build_ele.Status.value


def test_changed_mesh_overlap_blocks_stale_preview(plugin):
    obj,calls,_=plugin;obj.build_ele.Mode.value='Matten';obj.build_ele.TopMeshEnabled.value=True
    obj.on_control_event(1001);obj.build_ele.Confirm.value=True
    obj.build_ele.TopMeshLapLong.value=600;obj.on_control_event(1002)
    assert not calls


def test_both_mesh_faces_need_room_for_laps(plugin):
    obj,_,_=plugin;obj.build_ele.Mode.value='Matten'
    obj.build_ele.TopMeshEnabled.value=True;obj.build_ele.BottomMeshEnabled.value=True
    obj.slab=Slab('thin',box(0,0,4000,3000),0,100)
    obj.on_control_event(1001)
    assert not obj.preview and 'passen nicht' in obj.build_ele.Status.value


def test_allep_layout(tmp_path):
    import subprocess,zipfile,yaml
    subprocess.run([sys.executable,str(ROOT/'tools/package.py')],check=True,cwd=ROOT)
    with zipfile.ZipFile(ROOT/'dist/RN-Deckenbewehrung-0.4.1.allep') as z:
        cfg=yaml.safe_load(z.read('install-config.yml'))
        assert cfg['installation']['target-location']=='USR'
        assert cfg['plugin']['min-allplan-version']==2026
        assert 'Library/RN/Deckenbewehrung.pyp' in z.namelist()
        assert 'PythonPartsScripts/RN/Deckenbewehrung.py' in z.namelist()
        assert 'PythonPartsScripts/rn_deckenbewehrung/planning.py' in z.namelist()
        assert 'requirements.in' in z.namelist()
        assert all(not p.startswith('allplan/') for p in z.namelist())


def test_asf_failure_does_not_destroy_base_preview(plugin):
    obj,calls,mod=plugin
    for name in ('ImportStatus','ResultMaxima','ImportCoverage'):
        setattr(obj.build_ele,name,NS(value=''))
    obj.on_control_event(1001);obj.build_ele.Confirm.value=True
    before=obj.preview
    def fail(*a):raise OSError('file missing')
    mod.read_allplot=fail
    obj.modify_element_property('AsfPath','does-not-exist.asf')
    assert obj.preview is before and obj.build_ele.Confirm.value
    obj.on_control_event(1002)
    assert len(calls)==1


def test_diagnostic_button_does_not_write(plugin):
    obj,calls,_=plugin
    obj.on_control_event(1000)
    assert not calls and not obj.write_attempted
