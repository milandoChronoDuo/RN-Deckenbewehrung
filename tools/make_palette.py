"""Generate the Allplan 2026 base-reinforcement palette."""
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, indent, ElementTree
ROOT = Path(__file__).resolve().parents[1]
e = Element('Element', {'xmlns:xsi':'http://www.w3.org/2001/XMLSchema-instance', 'xsi:noNamespaceSchemaLocation':'https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd'})
s = SubElement(e,'Script')
for k,v in {'Name':r'RN\Deckenbewehrung.py','Title':'RN Deckenbewehrung','Version':'0.4.1','ReadLastInput':'False'}.items():
    SubElement(s,k).text=v
page=SubElement(e,'Page')
SubElement(page,'Name').text='Main'
SubElement(page,'Text').text='Deckenbewehrung'
p=SubElement(page,'Parameters')
def param(parent,name,label,value,kind='String',**extra):
    n=SubElement(parent,'Parameter')
    for k,v in dict(Name=name,Text=label,Value=value,ValueType=kind,**extra).items():
        SubElement(n,k).text=str(v)
    return n
param(p,'PluginVersion','Version','0.4.1 · Grundbewehrung ohne ASF',Enable='False')
param(p,'Status','Status','Decke im Modell auswählen.',Enable='False')
param(p,'Thickness','Erkannte Deckenstärke','Noch nicht ermittelt','String',Enable='False')
param(p,'BottomZ','Unterkante [Weltkoordinaten]','Noch nicht ermittelt',Enable='False')
param(p,'TopZ','Oberkante [Weltkoordinaten]','Noch nicht ermittelt',Enable='False')
param(p,'Scope','Funktionsumfang','Grundstäbe und Matten; automatische FEM-Zulagen noch gesperrt.',Enable='False')
param(p,'NormInfo','Projektvorgabe','Eurocode 2 / deutscher NA. Norm und Ausgabe in Allplan prüfen; keine automatische Bemessung.',Enable='False')
param(p,'Mode','Grundbewehrung','Rundstahl','StringComboBox',ValueList='Rundstahl|Matten')
for face,label in [('Bottom','Unten'),('Top','Oben')]:
    group=param(p,face+'Mesh',label+' · Matten','','Expander',Visible="Mode == 'Matten'")
    gp=SubElement(group,'Parameters')
    param(gp,face+'MeshEnabled','Matte verwenden','False','CheckBox')
    param(gp,face+'MeshGroup','Allplan-Mattenkatalog',-1,'ReinfMeshGroup')
    param(gp,face+'MeshType','Mattentyp aus Allplan-Katalog',-1,'ReinfMeshType',Constraint=face+'MeshGroup')
    param(gp,face+'MeshLapLong','Geprüfte Übergreifung längs [mm]',0,'Length',MinValue='0')
    param(gp,face+'MeshLapCross','Geprüfte Übergreifung quer [mm]',0,'Length',MinValue='0')
    param(gp,face+'MeshAngle','Längsdraht · Winkel zur X-Achse [°]',0,'Double',MinValue='-360',MaxValue='360')
    param(p,face+'Direction',label+' · 1. Richtung','X','StringComboBox',ValueList='X|Y',Visible="Mode == 'Rundstahl'")
    param(p,face+'Layer',label+' · Allplan-Layer',-1,'Layer')
    group=param(p,face+'Bars',label+' · Rundstahl','','Expander',Visible="Mode == 'Rundstahl'")
    gp=SubElement(group,'Parameters')
    for i in (1,2):
        param(gp,face+str(i)+'Enabled',f'{i}. Lage aktiv','False','CheckBox')
        param(gp,face+str(i)+'Diameter',f'{i}. Lage · Katalogdurchmesser [mm]',10,'ReinfBarDiameter')
        param(gp,face+str(i)+'Spacing',f'{i}. Lage · Abstand [mm]',150,'Length',MinValue='25',MaxValue='500')
param(p,'BottomCover','Betondeckung unten [mm]',30,'Length',MinValue='0')
param(p,'TopCover','Betondeckung oben [mm]',30,'Length',MinValue='0')
param(p,'SideCover','Betondeckung seitlich [mm]',30,'Length',MinValue='0')
param(p,'ClearGap','Lichter Abstand zwischen Lagen [mm]',0,'Length',MinValue='0')
param(p,'MaxLength','Maximale Stablänge ohne Stoß [mm]',12000,'Length',MinValue='100',Visible="Mode == 'Rundstahl'")
param(p,'SteelGrade','Stahlgüte (Allplan-Katalog)',-1,'ReinfSteelGrade',Visible="Mode == 'Rundstahl'")
param(p,'ConcreteGrade','Betonklasse (Allplan-Katalog)',-1,'ReinfConcreteGrade')
param(p,'BendingRoller','Biegerollenfaktor',4,'Double',MinValue='1',Visible="Mode == 'Rundstahl'")
def button(name,label,event):
    row=param(p,name+'Row','','','Row')
    items=SubElement(row,'Parameters')
    item=param(items,name,label,'','Button',EventId=event)
    item.remove(item.find('Value'))
button('DiagnosticButton','Funktionstest / Status','1000')
button('PreviewButton','1. Grundbewehrung vorschauen','1001')
param(p,'DuplicateInfo','Vor Erzeugung','Vorhandene Bewehrung wird nicht erkannt. Doppelverlegung im Modell ausschließen.',Enable='False')
param(p,'Confirm','Vorschau, Stöße und Verankerungen geprüft; keine Doppelverlegung','False','CheckBox')
button('CreateButton','2. Grundbewehrung erzeugen','1002')
page=SubElement(e,'Page')
SubElement(page,'Name').text='OptionalFEM'
SubElement(page,'Text').text='ASF / Zulagen (optional)'
p=SubElement(page,'Parameters')
param(p,'OptionalInfo','Hinweis','Für Grundbewehrung ist keine ASF-Datei nötig. Automatische Zulagen sind noch nicht verfügbar.',Enable='False')
param(p,'AsfPath','FRILO-ASF-Datei','','String',ValueDialog='OpenFileDialog',FileFilter='ASF-Dateien (*.asf)|*.asf|',FileExtension='asf')
param(p,'ImportStatus','ASF-Prüfung','Keine Datei gewählt.',Enable='False')
param(p,'ResultMaxima','Maximaler Gesamtbedarf','Noch nicht ermittelt',Enable='False')
param(p,'SimplifiedFEM','FEM bewusst vereinfacht; Allplan-Geometrie maßgebend','False','CheckBox')
param(p,'FEMCoordinatesChecked','FEM in Metern, gleiche Welt-X/Y-Achsen und gleicher Ursprung geprüft','False','CheckBox')
param(p,'ImportCoverage','Ergebnisabdeckung','Noch nicht ermittelt',Enable='False')
indent(e)
ElementTree(e).write(ROOT/'allplan/Library/RN/Deckenbewehrung.pyp',encoding='utf-8',xml_declaration=True)
