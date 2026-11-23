# Bedienung, Diagnose und lokale Abnahme

## Grundbewehrung

1. PythonPart öffnen und eine einschichtige horizontale Decke anklicken.
   Erkannte Dicke, UK und OK müssen zum Modell passen.
2. Rundstahl oder Matten wählen. Obere/untere **Allplan-Layer ausdrücklich
   auswählen**; bei zwei aktiven Flächen verschiedene Layer verwenden.
3. Rundstahl: benötigte Lagen aktivieren, Durchmesser/Abstand und erste
   Richtung je Fläche wählen. Die zweite Richtung steht senkrecht dazu.
   Ist die erste Lage aus, rückt die zweite an die Betondeckung.
   Stäbe länger als die Lieferlänge führen zum Abbruch: keine Stoßautomatik.
4. Matten: unten/oben einzeln aktivieren, Katalog und Typ wählen, positive
   **geprüfte** Übergreifungen längs/quer eingeben. Null ist bewusst kein
   normativer Standard. Winkel bezieht sich auf den Längsdraht zur Welt-X-Achse.
   Der offizielle Flächenverlegeservice berücksichtigt Rand und Öffnungen;
   unvollständige oder außerhalb liegende Zuschnitte werden abgewiesen.
5. Deckungen, Betonklasse und bei Rundstahl Stahlgüte prüfen. In Allplan die
   richtige Eurocode-/NA-Projektnorm wählen. Das Plugin berechnet keine Normwerte.
6. **Grundbewehrung vorschauen**. Höhen, Deckung, Öffnungen, Stöße, Verankerungen
   und vorhandene Bewehrung prüfen. Parameteränderungen verwerfen die Vorschau.
7. Prüfung bestätigen und **Grundbewehrung erzeugen**. Dieser Knopf ist der
   einzige Schreibweg. Esc schreibt nichts. Ein weiterer Schreibversuch in
   derselben Sitzung ist gesperrt.

Eine Neuanlage erkennt frühere Durchläufe nicht. Vor einem erneuten Start
vorhandene Bewehrung kontrollieren. Das Plugin löscht keine Elemente.
Bei Transaktionsfehlern Modell und Rückgängig prüfen; ein Rollback ist nicht
zugesichert. Bei erfolgreicher Erzeugung steht ein gemeinsamer Undo-Schritt bereit.

## ASF und Zulagen

Datei wählen: die Palette liest Knoten/Elemente und erkennt ausschließlich
für die gelieferte Referenzdatei das geprüfte Gesamtbedarfsprofil. Ist eine
Decke gewählt, zeigt sie die symmetrische Konturflächendifferenz an.
Bei bewusst vereinfachtem FEM die entsprechende Option und den geprüften
Koordinatenbezug (Meter, gleicher Weltursprung und gleiche X/Y-Achsen) aktivieren.
Das Plugin begrenzt dann die Ergebnisse auf die wirkliche Decke, berücksichtigt
ihre Öffnungen und zeigt nicht von FEM abgedeckte Flächen gesondert an.
Es verschiebt das Netz nicht automatisch und extrapoliert keine Ergebnisse.
**Auch bei erfolgreichem Import werden noch keine FEM-Zulagen erzeugt.**
Der separate `rn-review`-Prüflauf ist in PRUEFLAUF.md beschrieben; er ist keine
in Allplan integrierte Ausführungsplanung.

## Lokale Allplan-Integrationstests (hier noch nicht ausgeführt)

Allplan-Build, Windows-Version und Ergebnis je Test protokollieren.
Mit einfacher Testdecke beginnen und anschließend eine Kopie des echten
Projekts prüfen. Screenshots und Python-Fehlerausgaben helfen bei Abweichungen.

1. `.allep` im Plugin-Manager installieren, Benutzerbibliothek öffnen;
   keine Modulfehler. Sichtbare Felder bei Matten/Rundstahl wechseln korrekt.
2. Wand/Stütze ist nicht wählbar; geeignete Decke wird hervorgehoben. Esc,
   Vorschau und Parameteränderungen verändern die Anzahl der Modellelemente nicht.
3. Verschobene Decke (z.B. UK 9650 mm, 200 mm dick) mit mehreren Öffnungen:
   Dicke/UK/OK und Konturen prüfen. Schräge/mehrschichtige Decke muss abbrechen.
4. Einfache 4×3-m-Decke, Ø10/150 unten X, 30 mm Deckung: Achse UK+35 mm.
   Erste Lage deaktivieren, zweite aktivieren: Achshöhe unverändert, Richtung Y.
   Beide Flächen aktivieren: unterschiedliche Layer, obere Achse OK−35 mm.
5. Bestätigen und erzeugen: native Bewehrung, richtige Längen und Stahlliste,
   keine Haken an geraden Stäben. Vorhandene Positionsnummern dürfen nicht mit
   unterschiedlichen neuen Formen kollidieren. Ein Undo entfernt den Durchlauf.
6. Native Matten: unten/oben einzeln, dann beide; 0°/90° und freie Rotation;
   verschobene Decke, konkaver Rand, mehrere Öffnungen. Katalogtyp, Drahtachsen,
   Z-Lage, Übergreifungen, Zuschnitte, Layer und Positionen messen. Am Kreuzstoß
   gesamte Drahtstapelung und verbleibende Deckung prüfen. Fehlende Katalogtypen
   und ungeprüfte Nullübergreifungen müssen vor jeder Erzeugung abbrechen.
7. Decke/Parameter nach Vorschau ändern: alte Vorschau darf nicht erzeugt
   werden. Fehler während Erzeugung: keine automatische Wiederholung.
8. Gelieferte ASF: Referenzprofil erkannt; abweichende IFC-/ASF-Konturen
   gemeldet. Andere ASF: kein ungeprüft übernommenes Referenzprofil.

## Fehlerdiagnose

- Script nicht gefunden: Benutzerbibliothek, PYP-Pfad und beide Scriptordner prüfen.
- `ImportError shapely`: Plugin-Manager-Abhängigkeitsinstallation prüfen.
  Installation in einer fremden Windows-Python-Umgebung hilft Allplan nicht.
- `ImportError NemAll_*`: SDK-Code außerhalb Allplans gestartet.
- Mattenverlegung unvollständig: Vorschau verworfen; Kontur, Katalog,
  Randdeckung und Übergreifungen prüfen. Keine Teilverlegung als Erfolg übernehmen.
- Grundstab überschreitet Lieferlänge: aktuelle Fassung plant keine Stöße.
- Koordinaten passen nicht: Modellstand, Exportmaßstab, Ursprung und Öffnungen
  abgleichen. Fehlende FEM-Werte sind kein Bedarf von null.

Automatische Tests und SDK-Doubles ersetzen weder Allplan-Laufzeitabnahme noch
statische/konstruktive Prüfung.

## Rückmeldung 0.4.1

Installation wurde vom Nutzer erfolgreich bestätigt; Erzeugung zeigte im
0.4.0-Test keine sichtbare Reaktion. Die Ursache ist noch nicht lokalisiert.
0.4.1 zeigt seine Versionsnummer in der Palette und bietet einen Funktionstest,
der ein Meldungsfenster öffnet. Auswahl- und Erzeugungsfehler öffnen ebenfalls
eine Meldung. Schaltflächen verwenden die Row-Struktur des offiziellen
AllControls-Beispiels; ein create_preview-Einstieg für die Bibliothek ist ergänzt.

Grundbewehrung benötigt keine ASF. ASF steht auf einer eigenen optionalen Seite;
Änderungen oder Importfehler dort verwerfen keine Grundbewehrungsvorschau mehr.
Zum Ersttest eine kleine Decke verwenden, mindestens eine Stablage aktivieren
und ihren Layer wählen. Überlange Stäbe benötigen weiterhin eine Stoßplanung.
Wenn selbst der Funktionstest nicht reagiert: Screenshot der gesamten Palette
einschließlich Versionsnummer und Allplan-Python-Fehlerausgabe bereitstellen.
