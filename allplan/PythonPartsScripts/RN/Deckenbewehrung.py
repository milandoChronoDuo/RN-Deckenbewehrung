"""Allplan 2026 native base-bar workflow; all writes require reviewed preview.

ASF inspection and project-bound mapping are separate from base creation.
No automatic deletion or unverified FEM supplements are performed.
"""
from pathlib import Path
import sys
runtime=str(Path(__file__).resolve().parents[1])
if runtime not in sys.path:sys.path.insert(0,runtime)
import NemAll_Python_Utility as Util
import NemAll_Python_BaseElements as Base
import NemAll_Python_Geometry as Geo
import NemAll_Python_IFW_ElementAdapter as Adapter
from BaseScriptObject import BaseScriptObject
from CreateElementResult import CreateElementResult
from PythonPartTransaction import PythonPartTransaction
from TypeCollections.ModificationElementList import ModificationElementList
from ScriptObjectInteractors.SingleElementSelectInteractor import SingleElementSelectInteractor,SingleElementSelectResult
from ScriptObjectInteractors.OnCancelFunctionResult import OnCancelFunctionResult
from RN.SlabGeometry import extract_slab
from RN.NativeElements import bars_from_plan
from RN.MeshPlacement import catalog_mesh, mesh_layout
from rn_deckenbewehrung.asf import read_allplot
from rn_deckenbewehrung.model import ValidationError,BarSpec,BarLayer,Channel,Face,Direction,number
from rn_deckenbewehrung.alignment import contour_domain,Alignment
from rn_deckenbewehrung.geometry import Slab
from rn_deckenbewehrung.planning import plan_base_bars
from rn_deckenbewehrung.frilo_profile import reference_mapping
from rn_deckenbewehrung.model_compare import compare_footprints
from rn_deckenbewehrung.import_quality import transfer_simplified_model


def check_allplan_version(build_ele,version):return str(version).startswith('2026')
def create_preview(build_ele,document):
    return CreateElementResult([])


def create_script_object(build_ele,script_object_data):return Deckenbewehrung(build_ele,script_object_data)


class Deckenbewehrung(BaseScriptObject):
    def __init__(self,build_ele,script_object_data):
        super().__init__(script_object_data)
        self.build_ele=build_ele;self.selection=SingleElementSelectResult()
        self.slab=None;self.preview=[];self.write_attempted=False;self.preview_signature=None

    def start_input(self):
        self.script_object_interactor=SingleElementSelectInteractor(self.selection,[Adapter.Slab_TypeUUID],'Stahlbetondecke auswählen')

    def start_next_input(self):
        self.script_object_interactor=None;self.slab=None;self.invalidate()
        for name in ('Thickness','BottomZ','TopZ'):getattr(self.build_ele,name).value='Noch nicht ermittelt'
        try:
            element=Base.GetElement(self.selection.sel_element)
            if element.Properties.TierCount!=1:raise ValidationError('Mehrschichtige Decke nicht unterstützt')
            snapshot=extract_slab(self.selection.sel_element)
            contours=[[(x,y,0) for x,y in ring] for ring in snapshot.contours]
            footprint=contour_domain(contours,Alignment(1,0,0,0))
            self.slab=Slab('selected-slab',footprint,snapshot.bottom_z,snapshot.thickness)
            self.build_ele.Thickness.value=f'{snapshot.thickness:g} mm'
            self.build_ele.BottomZ.value=f'{snapshot.bottom_z:g} mm'
            self.build_ele.TopZ.value=f'{snapshot.bottom_z+snapshot.thickness:g} mm'
            self.build_ele.Status.value=f'Decke geprüft: {len(footprint.interiors)} Öffnungen. Lagen aktivieren, Layer wählen und Grundbewehrung vorschauen. Keine ASF nötig.'
        except (ValidationError,RuntimeError,TypeError,AttributeError) as exc:
            self.build_ele.Status.value=f'Deckenauswertung abgebrochen: {exc}'
            Util.ShowMessageBox(self.build_ele.Status.value,Util.MB_OK)

    def invalidate(self):
        self.preview=[];self.preview_signature=None;self.build_ele.Confirm.value=False

    def signature(self):
        names=['Mode','BottomCover','TopCover','SideCover','ClearGap','MaxLength','BottomLayer','TopLayer','SteelGrade','ConcreteGrade','BendingRoller']
        names += [f'{face}{i}{suffix}' for face in ('Bottom','Top') for i in (1,2) for suffix in ('Enabled','Diameter','Spacing')]
        names += ['BottomDirection','TopDirection']
        names += [f'{face}{suffix}' for face in ('Bottom','Top') for suffix in ('MeshEnabled','MeshGroup','MeshType','MeshLapLong','MeshLapCross','MeshAngle')]
        return tuple(getattr(self.build_ele,n).value for n in names)

    def modify_element_property(self,name,value):
        if name=='Confirm':return True
        if name in ('AsfPath','SimplifiedFEM','FEMCoordinatesChecked'):
            self.build_ele.ImportStatus.value='Keine Datei gewählt.'
            self.build_ele.ResultMaxima.value='Noch nicht ermittelt'
            self.build_ele.ImportCoverage.value='Noch nicht ermittelt'
            path=value if name=='AsfPath' else self.build_ele.AsfPath.value
            if path:
                try:
                    model=read_allplot(path)
                    self.build_ele.ImportStatus.value=f'{len(model.nodes)} Knoten, {len(model.elements)} Elemente; kein freigegebenes Ergebnisprofil.'
                    mapping=reference_mapping(model)
                    maxima=[max(r[col] for r in model.results.values()) for col in mapping.columns]
                    self.build_ele.ResultMaxima.value='unten X/Y: '+('/'.join(f'{v:g}' for v in maxima[:2]))+'; oben X/Y: '+('/'.join(f'{v:g}' for v in maxima[2:]))+' cm²/m'
                    text='Referenzprofil erkannt: Gesamtbedarf unten X/Y, oben X/Y.'
                    if self.slab:
                        comparison=compare_footprints(model,self.slab,Alignment(1000,0,0,0))
                        text+=f" Konturdifferenz: {comparison['symmetric_difference_mm2']/1e6:.3f} m²."
                        if self.build_ele.SimplifiedFEM.value and self.build_ele.FEMCoordinatesChecked.value:
                            imported=transfer_simplified_model(model,self.slab,Alignment(1000,0,0,0,True),mapping,
                                evidence='Benutzer bestätigt bewusst vereinfachtes FEM und maßgebende ausgewählte Allplan-Geometrie.')
                            self.build_ele.ImportCoverage.value=f'{len(imported.cells)} Teilflächen übernommen; {imported.missing.area/1e6:.3f} m² ohne FEM-Ergebnis. Keine Extrapolation.'
                        else:
                            self.build_ele.ImportCoverage.value='Für abweichende Konturen: Koordinatenbezug und bewusst vereinfachtes FEM bestätigen.'
                    text+=' Automatische Zulagen noch nicht verfügbar.'
                    self.build_ele.ImportStatus.value=text
                except (OSError,UnicodeError,ValidationError) as exc:self.build_ele.ImportStatus.value=f'ASF-Prüfung: {exc}'
        else:
            self.invalidate()
            self.build_ele.Status.value='Eingaben geändert. Vorschau neu berechnen.'
        return True

    def build_preview(self):
        if self.slab is None:raise ValidationError('Zuerst eine unterstützte Decke auswählen')
        if self.build_ele.Mode.value=='Matten':return self.build_mesh_preview()
        if self.build_ele.Mode.value!='Rundstahl':raise ValidationError('Unbekannte Grundbewehrungsart')
        layers=[];formats={}
        for name,face in [('Bottom',Face.BOTTOM),('Top',Face.TOP)]:
            first=Direction(getattr(self.build_ele,name+'Direction').value)
            for i in (1,2):
                if not getattr(self.build_ele,f'{name}{i}Enabled').value:continue
                direction=first if i==1 else (Direction.Y if first==Direction.X else Direction.X)
                spec=BarSpec(getattr(self.build_ele,f'{name}{i}Diameter').value,getattr(self.build_ele,f'{name}{i}Spacing').value)
                layers.append(BarLayer(Channel(face,direction),i,spec))
            layer_id=getattr(self.build_ele,name+'Layer').value
            if any(l.channel.face==face for l in layers):
                if layer_id<0:raise ValidationError(f'Allplan-Layer für {face.value} wählen')
                prop=Base.CommonProperties();prop.Layer=layer_id;formats[face]=prop
        if not layers:raise ValidationError('Mindestens eine Rundstahllage aktivieren')
        if len(formats)==2 and formats[Face.BOTTOM].Layer==formats[Face.TOP].Layer:
            raise ValidationError('Obere und untere Bewehrung benötigen getrennte Layer')
        b=self.build_ele
        bars=plan_base_bars(self.slab,layers,b.BottomCover.value,b.TopCover.value,b.SideCover.value,max_length=b.MaxLength.value,clear_gap=b.ClearGap.value)
        if not bars:raise ValidationError('Keine verlegbaren Stäbe')
        if len(bars)>20000:raise ValidationError('Zu viele Einzelstäbe für diesen Verlegevorgang')
        result=bars_from_plan(bars,formats,b.SteelGrade.value,b.ConcreteGrade.value,b.BendingRoller.value)
        return result

    def build_mesh_preview(self):
        b=self.build_ele
        number(b.ClearGap.value,'Lichter Abstand zwischen Lagen')
        settings=[]
        for name,face in [('Bottom',Face.BOTTOM),('Top',Face.TOP)]:
            if not getattr(b,name+'MeshEnabled').value:continue
            layer_id=getattr(b,name+'Layer').value
            if layer_id<0:raise ValidationError(f'Allplan-Layer für {face.value} wählen')
            prop=Base.CommonProperties();prop.Layer=layer_id
            data=catalog_mesh(getattr(b,name+'MeshType').value)
            settings.append((name,face,data,prop))
        if not settings:raise ValidationError('Mindestens eine Mattenlage aktivieren')
        if len(settings)==2 and settings[0][3].Layer==settings[1][3].Layer:
            raise ValidationError('Obere und untere Bewehrung benötigen getrennte Layer')
        occupied=sum(getattr(b,name+'Cover').value+2*(data.DiameterLongitudinal+data.DiameterCross)
                     for name,_,data,_ in settings)
        if occupied+b.ClearGap.value>self.slab.thickness:
            raise ValidationError('Obere/untere Matten einschließlich Übergreifungen passen nicht in die Decke')
        result=[];position=1
        for name,face,data,prop in settings:
            elements=mesh_layout(self.document,self.slab,face,data,getattr(b,name+'Cover').value,
                                 b.SideCover.value,getattr(b,name+'MeshLapLong').value,
                                 getattr(b,name+'MeshLapCross').value,getattr(b,name+'MeshAngle').value,prop,position)
            position=max(element.GetPositionNumber() for element in elements)+1
            result.extend(elements)
            if len(result)>20000:raise ValidationError('Zu viele Matten für diesen Verlegevorgang')
        return result

    def on_control_event(self,event_id):
        if event_id==1000:
            Util.ShowMessageBox('RN Deckenbewehrung 0.4.1\nPalette und Ereignisse aktiv.\nDecke: '+('erkannt' if self.slab else 'noch nicht erkannt')+'\nGrundbewehrung benötigt keine ASF-Datei.',Util.MB_OK)
            return True
        try:
            if self.write_attempted:raise ValidationError('Erzeugung bereits gestartet. Modell prüfen; keine Wiederholung in dieser Sitzung.')
            if event_id==1001:
                self.invalidate();self.preview=self.build_preview();self.preview_signature=self.signature()
                self.build_ele.Status.value=f'{len(self.preview)} native Elemente in Vorschau. Deckung, Stöße und Verankerungen prüfen; keine FEM-Zulagen.'
            elif event_id==1002:
                if not self.preview or self.preview_signature!=self.signature():raise ValidationError('Aktuelle Vorschau erforderlich')
                if not self.build_ele.Confirm.value:raise ValidationError('Vorschau und konstruktive Ausbildung zuerst bestätigen')
                # Verify the selected solid has not changed between preview and write.
                snapshot=extract_slab(self.selection.sel_element)
                fresh=contour_domain([[(x,y,0) for x,y in ring] for ring in snapshot.contours],Alignment(1,0,0,0))
                if not fresh.equals(self.slab.footprint) or snapshot.bottom_z!=self.slab.bottom_z or snapshot.thickness!=self.slab.thickness:
                    self.invalidate();raise ValidationError('Decke seit Vorschau verändert; PythonPart neu starten')
                self.write_attempted=True
                created=PythonPartTransaction(self.document).execute(
                    Geo.Matrix3D(),self.coord_input.GetViewWorldProjection(),self.preview,
                    ModificationElementList(),append_reinf_pos_nr=True,use_system_angle=False)
                self.invalidate()
                if not created:raise ValidationError('Allplan liefert keine erzeugten Elemente; Modell/Undo prüfen')
                self.build_ele.Status.value='Grundbewehrung erzeugt. Allplan-Rückgängig verwendet einen gemeinsamen Schritt. Keine FEM-Zulagen erzeugt.'
            return True
        except Exception as exc:
            self.preview=[];self.preview_signature=None;self.build_ele.Confirm.value=False
            self.build_ele.Status.value=f'Abbruch: {exc}'+(' Modell/Undo prüfen; nicht erneut erzeugen.' if self.write_attempted else '')
            Util.ShowMessageBox(self.build_ele.Status.value,Util.MB_OK)
            return True

    def execute(self):
        # Preview only; framework placement and Escape can never create duplicates.
        return CreateElementResult([],preview_elements=self.preview,placement_point=Geo.Point3D())

    def on_cancel_function(self):return OnCancelFunctionResult.CANCEL_INPUT
