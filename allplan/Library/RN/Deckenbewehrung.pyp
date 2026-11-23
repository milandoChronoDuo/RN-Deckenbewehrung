<?xml version='1.0' encoding='utf-8'?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>RN\Deckenbewehrung.py</Name>
    <Title>RN Deckenbewehrung</Title>
    <Version>0.4.1</Version>
    <ReadLastInput>False</ReadLastInput>
  </Script>
  <Page>
    <Name>Main</Name>
    <Text>Deckenbewehrung</Text>
    <Parameters>
      <Parameter>
        <Name>PluginVersion</Name>
        <Text>Version</Text>
        <Value>0.4.1 · Grundbewehrung ohne ASF</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>Status</Name>
        <Text>Status</Text>
        <Value>Decke im Modell auswählen.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>Thickness</Name>
        <Text>Erkannte Deckenstärke</Text>
        <Value>Noch nicht ermittelt</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>BottomZ</Name>
        <Text>Unterkante [Weltkoordinaten]</Text>
        <Value>Noch nicht ermittelt</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>TopZ</Name>
        <Text>Oberkante [Weltkoordinaten]</Text>
        <Value>Noch nicht ermittelt</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>Scope</Name>
        <Text>Funktionsumfang</Text>
        <Value>Grundstäbe und Matten; automatische FEM-Zulagen noch gesperrt.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>NormInfo</Name>
        <Text>Projektvorgabe</Text>
        <Value>Eurocode 2 / deutscher NA. Norm und Ausgabe in Allplan prüfen; keine automatische Bemessung.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>Mode</Name>
        <Text>Grundbewehrung</Text>
        <Value>Rundstahl</Value>
        <ValueType>StringComboBox</ValueType>
        <ValueList>Rundstahl|Matten</ValueList>
      </Parameter>
      <Parameter>
        <Name>BottomMesh</Name>
        <Text>Unten · Matten</Text>
        <Value />
        <ValueType>Expander</ValueType>
        <Visible>Mode == 'Matten'</Visible>
        <Parameters>
          <Parameter>
            <Name>BottomMeshEnabled</Name>
            <Text>Matte verwenden</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>BottomMeshGroup</Name>
            <Text>Allplan-Mattenkatalog</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshGroup</ValueType>
          </Parameter>
          <Parameter>
            <Name>BottomMeshType</Name>
            <Text>Mattentyp aus Allplan-Katalog</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshType</ValueType>
            <Constraint>BottomMeshGroup</Constraint>
          </Parameter>
          <Parameter>
            <Name>BottomMeshLapLong</Name>
            <Text>Geprüfte Übergreifung längs [mm]</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>BottomMeshLapCross</Name>
            <Text>Geprüfte Übergreifung quer [mm]</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>BottomMeshAngle</Name>
            <Text>Längsdraht · Winkel zur X-Achse [°]</Text>
            <Value>0</Value>
            <ValueType>Double</ValueType>
            <MinValue>-360</MinValue>
            <MaxValue>360</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>BottomDirection</Name>
        <Text>Unten · 1. Richtung</Text>
        <Value>X</Value>
        <ValueType>StringComboBox</ValueType>
        <ValueList>X|Y</ValueList>
        <Visible>Mode == 'Rundstahl'</Visible>
      </Parameter>
      <Parameter>
        <Name>BottomLayer</Name>
        <Text>Unten · Allplan-Layer</Text>
        <Value>-1</Value>
        <ValueType>Layer</ValueType>
      </Parameter>
      <Parameter>
        <Name>BottomBars</Name>
        <Text>Unten · Rundstahl</Text>
        <Value />
        <ValueType>Expander</ValueType>
        <Visible>Mode == 'Rundstahl'</Visible>
        <Parameters>
          <Parameter>
            <Name>Bottom1Enabled</Name>
            <Text>1. Lage aktiv</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>Bottom1Diameter</Name>
            <Text>1. Lage · Katalogdurchmesser [mm]</Text>
            <Value>10</Value>
            <ValueType>ReinfBarDiameter</ValueType>
          </Parameter>
          <Parameter>
            <Name>Bottom1Spacing</Name>
            <Text>1. Lage · Abstand [mm]</Text>
            <Value>150</Value>
            <ValueType>Length</ValueType>
            <MinValue>25</MinValue>
            <MaxValue>500</MaxValue>
          </Parameter>
          <Parameter>
            <Name>Bottom2Enabled</Name>
            <Text>2. Lage aktiv</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>Bottom2Diameter</Name>
            <Text>2. Lage · Katalogdurchmesser [mm]</Text>
            <Value>10</Value>
            <ValueType>ReinfBarDiameter</ValueType>
          </Parameter>
          <Parameter>
            <Name>Bottom2Spacing</Name>
            <Text>2. Lage · Abstand [mm]</Text>
            <Value>150</Value>
            <ValueType>Length</ValueType>
            <MinValue>25</MinValue>
            <MaxValue>500</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>TopMesh</Name>
        <Text>Oben · Matten</Text>
        <Value />
        <ValueType>Expander</ValueType>
        <Visible>Mode == 'Matten'</Visible>
        <Parameters>
          <Parameter>
            <Name>TopMeshEnabled</Name>
            <Text>Matte verwenden</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>TopMeshGroup</Name>
            <Text>Allplan-Mattenkatalog</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshGroup</ValueType>
          </Parameter>
          <Parameter>
            <Name>TopMeshType</Name>
            <Text>Mattentyp aus Allplan-Katalog</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshType</ValueType>
            <Constraint>TopMeshGroup</Constraint>
          </Parameter>
          <Parameter>
            <Name>TopMeshLapLong</Name>
            <Text>Geprüfte Übergreifung längs [mm]</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>TopMeshLapCross</Name>
            <Text>Geprüfte Übergreifung quer [mm]</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>TopMeshAngle</Name>
            <Text>Längsdraht · Winkel zur X-Achse [°]</Text>
            <Value>0</Value>
            <ValueType>Double</ValueType>
            <MinValue>-360</MinValue>
            <MaxValue>360</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>TopDirection</Name>
        <Text>Oben · 1. Richtung</Text>
        <Value>X</Value>
        <ValueType>StringComboBox</ValueType>
        <ValueList>X|Y</ValueList>
        <Visible>Mode == 'Rundstahl'</Visible>
      </Parameter>
      <Parameter>
        <Name>TopLayer</Name>
        <Text>Oben · Allplan-Layer</Text>
        <Value>-1</Value>
        <ValueType>Layer</ValueType>
      </Parameter>
      <Parameter>
        <Name>TopBars</Name>
        <Text>Oben · Rundstahl</Text>
        <Value />
        <ValueType>Expander</ValueType>
        <Visible>Mode == 'Rundstahl'</Visible>
        <Parameters>
          <Parameter>
            <Name>Top1Enabled</Name>
            <Text>1. Lage aktiv</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>Top1Diameter</Name>
            <Text>1. Lage · Katalogdurchmesser [mm]</Text>
            <Value>10</Value>
            <ValueType>ReinfBarDiameter</ValueType>
          </Parameter>
          <Parameter>
            <Name>Top1Spacing</Name>
            <Text>1. Lage · Abstand [mm]</Text>
            <Value>150</Value>
            <ValueType>Length</ValueType>
            <MinValue>25</MinValue>
            <MaxValue>500</MaxValue>
          </Parameter>
          <Parameter>
            <Name>Top2Enabled</Name>
            <Text>2. Lage aktiv</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>Top2Diameter</Name>
            <Text>2. Lage · Katalogdurchmesser [mm]</Text>
            <Value>10</Value>
            <ValueType>ReinfBarDiameter</ValueType>
          </Parameter>
          <Parameter>
            <Name>Top2Spacing</Name>
            <Text>2. Lage · Abstand [mm]</Text>
            <Value>150</Value>
            <ValueType>Length</ValueType>
            <MinValue>25</MinValue>
            <MaxValue>500</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>BottomCover</Name>
        <Text>Betondeckung unten [mm]</Text>
        <Value>30</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>TopCover</Name>
        <Text>Betondeckung oben [mm]</Text>
        <Value>30</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>SideCover</Name>
        <Text>Betondeckung seitlich [mm]</Text>
        <Value>30</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>ClearGap</Name>
        <Text>Lichter Abstand zwischen Lagen [mm]</Text>
        <Value>0</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>MaxLength</Name>
        <Text>Maximale Stablänge ohne Stoß [mm]</Text>
        <Value>12000</Value>
        <ValueType>Length</ValueType>
        <MinValue>100</MinValue>
        <Visible>Mode == 'Rundstahl'</Visible>
      </Parameter>
      <Parameter>
        <Name>SteelGrade</Name>
        <Text>Stahlgüte (Allplan-Katalog)</Text>
        <Value>-1</Value>
        <ValueType>ReinfSteelGrade</ValueType>
        <Visible>Mode == 'Rundstahl'</Visible>
      </Parameter>
      <Parameter>
        <Name>ConcreteGrade</Name>
        <Text>Betonklasse (Allplan-Katalog)</Text>
        <Value>-1</Value>
        <ValueType>ReinfConcreteGrade</ValueType>
      </Parameter>
      <Parameter>
        <Name>BendingRoller</Name>
        <Text>Biegerollenfaktor</Text>
        <Value>4</Value>
        <ValueType>Double</ValueType>
        <MinValue>1</MinValue>
        <Visible>Mode == 'Rundstahl'</Visible>
      </Parameter>
      <Parameter>
        <Name>DiagnosticButtonRow</Name>
        <Text />
        <Value />
        <ValueType>Row</ValueType>
        <Parameters>
          <Parameter>
            <Name>DiagnosticButton</Name>
            <Text>Funktionstest / Status</Text>
            <ValueType>Button</ValueType>
            <EventId>1000</EventId>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>PreviewButtonRow</Name>
        <Text />
        <Value />
        <ValueType>Row</ValueType>
        <Parameters>
          <Parameter>
            <Name>PreviewButton</Name>
            <Text>1. Grundbewehrung vorschauen</Text>
            <ValueType>Button</ValueType>
            <EventId>1001</EventId>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>DuplicateInfo</Name>
        <Text>Vor Erzeugung</Text>
        <Value>Vorhandene Bewehrung wird nicht erkannt. Doppelverlegung im Modell ausschließen.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>Confirm</Name>
        <Text>Vorschau, Stöße und Verankerungen geprüft; keine Doppelverlegung</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>CreateButtonRow</Name>
        <Text />
        <Value />
        <ValueType>Row</ValueType>
        <Parameters>
          <Parameter>
            <Name>CreateButton</Name>
            <Text>2. Grundbewehrung erzeugen</Text>
            <ValueType>Button</ValueType>
            <EventId>1002</EventId>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>OptionalFEM</Name>
    <Text>ASF / Zulagen (optional)</Text>
    <Parameters>
      <Parameter>
        <Name>OptionalInfo</Name>
        <Text>Hinweis</Text>
        <Value>Für Grundbewehrung ist keine ASF-Datei nötig. Automatische Zulagen sind noch nicht verfügbar.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>AsfPath</Name>
        <Text>FRILO-ASF-Datei</Text>
        <Value />
        <ValueType>String</ValueType>
        <ValueDialog>OpenFileDialog</ValueDialog>
        <FileFilter>ASF-Dateien (*.asf)|*.asf|</FileFilter>
        <FileExtension>asf</FileExtension>
      </Parameter>
      <Parameter>
        <Name>ImportStatus</Name>
        <Text>ASF-Prüfung</Text>
        <Value>Keine Datei gewählt.</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>ResultMaxima</Name>
        <Text>Maximaler Gesamtbedarf</Text>
        <Value>Noch nicht ermittelt</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
      <Parameter>
        <Name>SimplifiedFEM</Name>
        <Text>FEM bewusst vereinfacht; Allplan-Geometrie maßgebend</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>FEMCoordinatesChecked</Name>
        <Text>FEM in Metern, gleiche Welt-X/Y-Achsen und gleicher Ursprung geprüft</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>ImportCoverage</Name>
        <Text>Ergebnisabdeckung</Text>
        <Value>Noch nicht ermittelt</Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>
    </Parameters>
  </Page>
</Element>