"""SDK doubles verify transform/validation wiring, not Allplan implementation."""
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace as NS
from math import cos, sin, radians
import pytest
from shapely.geometry import box
from rn_deckenbewehrung.geometry import Slab
from rn_deckenbewehrung.model import Face, ValidationError


@pytest.fixture
def adapter(monkeypatch):
    def point(x=0,y=0,z=0):return NS(X=x,Y=y,Z=z)
    class Polygon:
        def __init__(self):self.points=[]
        def __iadd__(self,p):self.points.append(p);return self
        def Count(self):return len(self.points)
        def GetPoint(self,i):return self.points[i]
    class Axis:
        def __init__(self,origin,x,z):self.origin=origin;self.x=x;self.z=z
        def GetTransformationMatrix(self):return self
    class Placement:
        def __init__(self,p,cover):
            self.p=Polygon();self.p.points=[point(v.X,v.Y,cover) for v in p.points]
        def IsValid(self):return True
        def Transform(self,mat):
            # y = z cross x; all tested world transforms have x=(1,0,0).
            self.p.points=[point(p.X+mat.origin.X,p.Y*mat.z.Z+mat.origin.Y,p.Z*mat.z.Z+mat.origin.Z) for p in self.p.points]
        def GetMeshPolygon(self):return self.p
        def GetPositionNumber(self):return 1
    class Properties:
        MeshPlacementDirection=NS(Longitudinal='long')
    calls=[]
    class Service:
        def __init__(self):self.holes=[]
        def SetOuterPolygon(self,p,offset):self.outer=p
        def AddOpeningPolygon(self,p,offset):self.holes.append(p)
        def Calculate(self,doc,data,props,matrix,pos,cover):
            calls.append((self,props,matrix,cover))
            # Deliberately returns uncut outer sheet; hole test must reject it.
            return [Placement(self.outer,cover)]
    data=NS(Length=6000,Width=2300,DiameterLongitudinal=8,DiameterCross=8)
    geo=NS(Point3D=point,Vector3D=point,Polygon3D=Polygon,AxisPlacement3D=Axis)
    reinf=NS(PlaneMeshPlacement=Placement,MeshAreaPlacementService=Service,
             MeshAreaPlacementProperties=Properties,ReinforcementShapeBuilder=NS(GetMeshData=lambda n:data))
    monkeypatch.setitem(sys.modules,'NemAll_Python_Geometry',geo)
    monkeypatch.setitem(sys.modules,'NemAll_Python_Reinforcement',reinf)
    path=Path(__file__).resolve().parents[1]/'allplan/PythonPartsScripts/RN/MeshPlacement.py'
    spec=importlib.util.spec_from_file_location('rn_mesh_test',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module,data,calls


@pytest.mark.parametrize('face,z,angle_sign',[(Face.BOTTOM,9680,1),(Face.TOP,9820,-1)])
def test_shifted_world_plane_both_faces(adapter,face,z,angle_sign):
    mod,data,calls=adapter
    slab=Slab('world',box(10000,20000,14000,22000),9650,200)
    elements=mod.mesh_layout('doc',slab,face,data,30,0,400,300,30,'selected layer')
    points=elements[0].GetMeshPolygon().points
    assert {p.Z for p in points}=={z}
    assert {(p.X,p.Y) for p in points}==set(slab.footprint.exterior.coords)
    assert elements[0].CommonProperties=='selected layer'
    _,props,axis,_=calls[0]
    assert axis.x.X==pytest.approx(cos(radians(30)))
    assert axis.x.Y==pytest.approx(angle_sign*sin(radians(30)))
    assert props.OverlapLongitudinal==400 and props.OverlapCross==300


def test_sdk_returned_sheet_spanning_opening_is_blocked(adapter):
    mod,data,calls=adapter
    slab=Slab('hole',box(0,0,4000,2000).difference(box(500,500,1000,1000)),0,200)
    with pytest.raises(ValidationError,match='Öffnung'):
        mod.mesh_layout('doc',slab,Face.BOTTOM,data,30,0,400,300,0,'layer')
    assert len(calls[0][0].holes)==1


def test_no_implicit_catalog_or_overlap_default(adapter):
    mod,data,calls=adapter
    with pytest.raises(ValidationError):mod.catalog_mesh('-1')
    slab=Slab('s',box(0,0,4000,2000),0,200)
    with pytest.raises(ValidationError):mod.mesh_layout('doc',slab,Face.BOTTOM,data,30,0,0,300,0,'layer')
    assert not calls
