# Implementierungsstatus 0.4.0

Stand: 23.11.2026. **Integrationsteststand, kein fertiges Gesamtprodukt.**

## Vollständig implementiert und automatisch getestet – begrenzter Rechenumfang

- Vier As-Kanäle, aktive Lagen kompakt anordnen, Stabachsen und reale Welthöhen,
  Polygongeometrie mit Öffnungen, Stabzuschnitt und Lieferlängenprüfung.
- Konservative Grundanrechnung, Zulagebedarf, begrenzte Bereichszusammenfassung
  und Kandidatenoptimierung; externer Prüflauf mit expliziten offenen Bereichen.
- Struktureller ALLPLOT-5.0-Leser, explizite Ergebnisprofile und Koordinatenprüfung.
- Ein einziges per Datei-Hash/QR3 gebundenes FRILO-Referenzprofil, abgeglichen
  mit den gelieferten Gesamtbedarfsplänen. Keine universelle FRILO-Zuordnung.
- Quantitativer IFC-/ASF-Konturvergleich ohne automatische Freigabe.
- Übertragung aus bewusst vereinfachtem FEM auf tatsächliche Modellkonturen:
  Schnittflächen mit unveränderten As-Werten, Zellteilung an neuen Öffnungen,
  Audit jeder entfernten Fläche, explizite unbekannte Ergebnisbereiche.
- Prüfung geschlossener prismatischer Deckenkörper; Öffnungen, UK, OK und Dicke.
- Unabhängige Prüfung der vom SDK gelieferten Mattenpolygone auf Gültigkeit,
  vollständige Flächenabdeckung und Rand-/Öffnungsüberschneidungen.
- Vorschau-/Schreibzustände mit SDK-Testdoubles: Bestätigung erforderlich,
  geänderte Parameter oder Decke sperren Erzeugung, Esc erzeugt nichts,
  nach einem Schreibversuch keine Wiederholung in derselben Sitzung.
- Paketlayout `.allep` für `USR`, vollständiger Rechenkern und Abhängigkeit.

## Implementiert, Allplan-Integrationstest ausstehend

- Auswahl einer einschichtigen prismatischen Decke und Auswertung ihres
  Polyhedron3D in Weltkoordinaten.
- Native Grundstäbe in bis zu vier unabhängigen Lagen; obere/untere Layer,
  Durchmesser, Abstände, Betondeckung, kompakte Lagenanordnung.
- Native Matten aus dem aktuellen Allplan-Katalog mit zwei unabhängigen
  Flächenlagen, Drehwinkeln und manuell geprüften Übergreifungen.
  Allplans MeshAreaPlacementService bekommt Außenkontur und alle Öffnungen.
  Ungültige oder unvollständige Rückgaben brechen die gesamte Vorschau ab.
- Allplan-Transaktion für explizite Erzeugung mit angehängten Positionsnummern
  und einem gemeinsamen Rückgängig-Schritt. Eine Ausnahme wird als unklarer
  Modellzustand gemeldet, nicht als garantierter Rollback.
- Palette, lokale Z-Richtung der Matten, Betondeckungsbezug des SDK,
  Katalogauflösung, Positionsnummern und Plugin-Manager-Installation.

## Weitere Daten oder Entscheidungen erforderlich

- Der Nutzer hat die bewusste FEM-Vereinfachung und nicht nachgeführte
  Modelländerungen bestätigt. Identische Konturen werden bei ausdrücklich
  gewählter Übertragung vereinfachter Modelle nicht verlangt. Fehlende
  Ergebnisbereiche benötigen weiterhin eine fachliche Behandlung; aus der
  Geometriefreigabe wird kein As-Wert abgeleitet.
- Exakte EC2-/NA-Ausgabe und belastbare projektbezogene Regeln/Nachweise für
  Verankerungen, Übergreifungen und Verbund. Eine Normvorgabe in der Palette
  führt keine Bemessung aus und stellt Allplans Projekteinstellungen nicht um.
- Laufzeitabnahme in Allplan 2026-1-8 unter Windows nach BEDIENUNG-UND-TESTS.md.
  Die hochgeladenen NDW-Dateien wurden hier nicht in Allplan geöffnet.

## Noch nicht umgesetzt

- Integrierter ASF→optimierte native Zulagen-Workflow; einschließlich
  tatsächlicher Grundanrechnung, Kollisionen und normgerechter Endausbildung.
- Automatische Normberechnung, Rundstahlstöße, Öffnungsrand-/Eckbewehrung.
  Überlange Grundstäbe werden vollständig abgewiesen, nicht still gekürzt.
- Interaktive FEM-Heatmap, bearbeitbare Zulagebereiche und manuelle
  Bereichskorrekturen innerhalb Allplan.
- Persistente Zuordnung eigener Elemente zur Decke und selektive Löschung.
  Ein Neustart kann Doppelbewehrung erzeugen; dies ist vor Erzeugung zu prüfen.
- Betonattributauswertung, Mehrfachdeckenauswahl, BRep-/gekrümmte Geometrie.
- Geprüfte räumliche Mattenstapelung an Kreuzstößen und vollständiger
  Kollisionsnachweis. Die Dickenprüfung ist lediglich eine Vorprüfung.
- Actionbar-Integration/Icons in Allplan und Allplan-2027-Abnahme.
