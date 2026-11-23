# Allplan-API-Nachweise

Recherche: 19.11.2026. Offizielles Repository
https://github.com/NemetschekAllplan/PythonPartsExamples, Branch `2026`,
Commit `e816b120038ca121b51d80b78f22da561b5c6fda`.
Die verwendeten Beispielsignaturen wurden vor der Implementierung gelesen.
Es wurden keine Allplan-SDK-Dateien in dieses Repository kopiert.

| Eigene Verwendung | Offizielles Beispiel unter PythonPartsExampleScripts |
|---|---|
| BaseScriptObject, create_script_object, start_input/start_next_input, SingleElementSelectResult, SingleElementSelectInteractor(result, [Slab_TypeUUID], prompt) | ArchitectureExamples/ModifyObjects/ModifySlab.py |
| GetElement(adapter), slab.Properties, TierCount, GetSlabTierProperties(i).Thickness | ArchitectureExamples/ModifyObjects/ModifySlab.py |
| CreateElementResult(elements), OnCancelFunctionResult.CANCEL_INPUT | ArchitectureExamples/ModifyObjects/ModifySlab.py |
| ReinforcementShapeProperties.rebar(diameter, bending_roller, steel_grade, concrete_grade, BendingShapeType.LongitudinalBar) | ReinforcementExamples/BarPlacement/LongitudinalBarPlacement.py |
| create_longitudinal_shape_with_hooks(length, RotationAngles, shape_props, ConcreteCoverProperties.all(0), start_hook=-1, end_hook=-1), shape.Move(Vector3D) | ReinforcementExamples/BarPlacement/LongitudinalBarPlacement.py |
| BarPlacement(position, count, Vector3D, Point3D, Point3D, shape) | ReinforcementExamples/BarPlacement/LongitudinalBarPlacement.py |
| GetMeshData(name), data.Length/Width, PlaneMeshPlacement(position, data, length, width, polygon), CommonProperties | ReinforcementExamples/MeshPlacement/PlaneMeshPlacement.py |

Die API-Referenz zu BarPlacement wurde zusätzlich abgerufen:
https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Reinforcement/BarPlacement/

Palette: XML-Struktur, Sichtbarkeitsausdrücke und ReinfMeshType aus den
entsprechenden offiziellen Library/Examples/PythonParts-Beispielen.
Die generierte PYP wurde gegen diese offiziellen Schemata validiert:
https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd
https://pythonparts.allplan.com/2026/schemas/PythonPartParameter.xsd

Der Nachweis einer existierenden Signatur ersetzt keinen Laufzeittest.
Insbesondere lokale Formachsen/Rotation, erzeugte Stablängen, Mattenlage,
Versionsargument und Auswahlabbruch müssen lokal geprüft werden.

Zum Stand 0.1 waren weitere APIs noch nicht verifiziert; die Ergänzungen
unten dokumentieren die später geprüften Schnittstellen. Persistente
Elementzuordnung, automatische Löschung und eine garantierte Rollback-Semantik
bleiben ungeprüft. Allgemeine Dokumentation: https://pythonparts.allplan.com/2026/

## Ergänzung 0.2 (19.11.2026)

Vor Verwendung wurden folgende offizielle 2026-Referenzen abgerufen:

- https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Geometry/Polyhedron3D/
  `GetVerticesCount`, `GetVertex(index) -> (error, Point3D)` ausdrücklich in
  **globalen** Koordinaten; `GetVertices()` wäre lokal und wird nicht verwendet.
  `GetFacesCount`, `GetFace`, `GetEdge(orientedEdge) -> (error, GeometryEdge)`.
- https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Geometry/PolyhedronFace/
  `GetEdges() -> OrientedEdgeList`.
- https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Geometry/GeometryEdge/
  `GetStartIndex`, `GetEndIndex`.
- BarPlacement-Referenz: `CommonProperties` ist schreibbar.
- Offizielles Beispiel `InteractorExamples/WallGeometryInteractor.py` für
  Adapter.GetModelGeometry; die Eignung des ausgewählten Deckenadapters muss
  trotzdem lokal geprüft werden. Bei anderer Geometrie wird abgebrochen.
- `PaletteExamples/AllControls.pyp`: `ValueDialog=OpenFileDialog`, FileFilter,
  FileExtension. PYP erneut gegen das offizielle 2026-Schema validiert.

Kein Zugriff auf unbestätigte Deckenkatalog-/Transaktions-APIs hinzugefügt.


## Ergänzung 0.4 (20.–23.11.2026)

- `PythonPartTransaction(document).execute(Matrix3D, viewProjection,
  elements, ModificationElementList(), append_reinf_pos_nr=True,
  use_system_angle=False)`:
  https://pythonparts.allplan.com/2026/api_reference/GeneralScripts/PythonPartTransaction/PythonPartTransaction/
  Offizielles Beispiel `InteractorExamples/General/HandleUsageInInteractor.py`.
  Die Dokumentation nennt einen gemeinsamen Undo-Schritt. Daraus wird keine
  automatische Rücknahme bei einer Exception abgeleitet.
- `CreateElementResult([], preview_elements=..., placement_point=...)`:
  offizielle Script-Object-Beispiele, u.a. SlopedSlabOpening.
  `BaseScriptObject` dokumentiert `on_control_event`, `coord_input` und Dokument.
- `Button/EventId`, `Layer`, `ReinfSteelGrade`, `ReinfConcreteGrade`,
  `ReinfMeshGroup`, `ReinfMeshType/Constraint`: offizielle AllControls- und
  AreaMeshPlacement-Paletten. Kein erfundener Standardkatalog.
- `.allep`, `install-config.yml`, `requirements.in`, Installationsziel `USR`:
  https://pythonparts.allplan.com/2026/manual/for_developer/allep/
- `MeshAreaPlacementService.SetOuterPolygon(Polygon3D, offset)`,
  `AddOpeningPolygon(Polygon3D, offset)`,
  `Calculate(document, MeshData, MeshAreaPlacementProperties, Matrix3D,
  startPositionNumber, concreteCoverZDir)`:
  https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Reinforcement/MeshAreaPlacementService/
  und offizielles Beispiel `ReinforcementExamples/AreaMeshPlacement.py`.
- `MeshAreaPlacementProperties`: StartLength/Width, OverlapLongitudinal/Cross,
  MeshSizeRound, PlacementEndJustified, PlacementStartChange, LapJointOffset,
  MeshPlacementDirection.Longitudinal. Vollständige Referenz unter gleichem
  API-Basispfad mit Klassennamen `MeshAreaPlacementProperties`.
- `MeshData`: Length, Width, DiameterLongitudinal/Cross aus der API-Referenz.
- `PlaneMeshPlacement`: IsValid, Transform, CommonProperties,
  GetPositionNumber, GetMeshPolygon aus der API-Referenz.
- `Polygon3D.Count()` und `GetPoint(index)` liefern Punkte in Weltkoordinaten:
  https://pythonparts.allplan.com/2026/api_reference/InterfaceStubs/NemAll_Python_Geometry/Polygon3D/

Der obere Mattenbereich wird in einer gespiegelten lokalen XY-Ebene berechnet
und mit AxisPlacement3D in die reale obere Deckenebene zurücktransformiert.
Diesen Koordinatenweg prüfen SDK-Doubles, zusätzlich werden reale SDK-Rückgaben
zur Laufzeit auf XY-Abdeckung und Höhenlage geprüft. Die genaue Draht-/Deckungs-
und Kreuzstoßausbildung muss trotzdem in Allplan gemessen werden.
