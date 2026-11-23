# Ausgeführte Prüfungen

19.11.2026, Linux, Python 3.12.14, Shapely 2 / GEOS:

- `pytest -q`: **45 bestanden**.
- `python -m compileall -q src allplan tools`: erfolgreich. Dies prüft nur Syntax,
  keine Imports oder Allplan-Signaturen zur Laufzeit.
- PYP gegen offizielle 2026-Schemata mit lxml.XMLSchema: gültig.
- Paketinstallation `pip install -e '.[test]'`: erfolgreich.
- `rn-demo examples/fem-test.json --output /tmp/rn-demo-report.json`: erfolgreich.
- `python tools/package.py`: Diagnose-ZIP erstellt.
- `git diff --check`: keine Whitespace-Fehler.

GitHub Actions ist für Python 3.11, 3.12 und 3.13 konfiguriert. Ein lokaler Lauf
auf 3.12 ist kein Nachweis für die anderen Versionen; deren Ergebnisse stehen
in GitHub Actions. Allplan wurde hier nicht ausgeführt.

Eine Quelltextprüfung der Palette ersetzt keine visuelle oder interaktive
Prüfung in Allplan. SVGs werden syntaktisch geprüft, nicht als eingebundene
Allplan-Assets getestet.

## Version 0.2.0 – 19.11.2026

- 67 automatisierte Tests bestanden (Python 3.12.14), einschließlich echter
  Parserlogik an synthetischen ALLPLOT-Dateien, CP1252, Dreiecken, defekten IDs,
  Ergebniszuordnung, Koordinatenabgleich, Mattenaufteilung und prismatischen
  Körpern mit Öffnung. Allplan-Adapter mit Testdouble auf globalen Zugriff
  geprüft; dies ist kein SDK-Laufzeittest.
- Die bereitgestellte Original-ASF (20.222 MB dezimal) lokal vollständig
  strukturell eingelesen: 8.757 Knoten, 8.506 Elemente, 8.506 QM1-Datensätze.
- Alle 8.506 Elementpolygone gültig; 311 Dreiecke; sieben Öffnungen.
  Netz-/Konturflächenabweichung < 0.000001 in Quadrat-Dateieinheiten.
  Keine As-Spalteninterpretation oder Einheitenfreigabe daraus abgeleitet.
- `rn-asf-inspect` mit Originaldatei, bisherige `rn-demo`, Paketinstallation,
  Syntaxprüfung, Diagnose-ZIP und offizielle PYP-XSD-Validierung erfolgreich.
- Originaldatei, Prüfbericht mit Projektwerten und gerenderte Geometrie bleiben
  außerhalb des öffentlichen Repositorys.

## Version 0.3.0 – 20.11.2026

- 84 lokale Tests bestanden (Python 3.12), darunter konservative Abdeckung
  dreieckiger FEM-Zellen, lokale Spitzen, getrennte Kanäle, Öffnungsbereiche,
  unbekannte Ergebnisflächen, Teilfehler, protokollierte Randkorrektur und
  Datei-Hash-Bindung des Ergebnisprofils.
- Lastfall zur Skalierung: 8.100 synthetische FEM-Zellen werden räumlich
  indiziert zu einem gleichwertigen Rechteck zusammengefasst; kein Timing-SLA.
- `rn-review examples/review-project.json`: drei Vorschläge, ein offener
  Prüfpunkt (fehlende FEM-Flächen), keine Ausführungsfreigabe.
- Bestehender Stand 0.2 bestand GitHub Actions unter Python 3.11/3.12/3.13.
  Die neuen CI-Ergebnisse stehen im aktualisierten Pull Request.
- Allplan-Laufzeit und echte FRILO-Ergebnisspalten weiterhin nicht verifiziert.


## Version 0.4.0 – 23.11.2026

- **115 lokale Tests bestanden**, Python 3.12. Darunter sichere Vorschau-/
  Transaktionszustände, Mattenabdeckung und Öffnungen, Koordinatenübergabe
  für obere/untere Matten, Paketlayout und Referenzprofil-Sperren.
- SDK-Testdoubles prüfen den eigenen Adaptervertrag; sie führen weder Allplan
  noch dessen Flächenverlegeservice/Transaktion aus.
- Erneuter lokaler Import der Original-ASF sowie IFC4-Geometrieauswertung:
  eine 200-mm-Platte, UK 9,65 m, OK 9,85 m, sieben Konturöffnungen.
  Konturen stimmen nicht überein; private Vergleichsgrafik und JSON außerhalb
  des Repositorys abgelegt. Kein NDW-Laufzeittest.
- Allep-Manifest, USR-Ziel und Paketpfade werden automatisiert geprüft.
  Der tatsächliche Plugin-Manager-Installationslauf bleibt offen.
- Laufzeitabnahme, Normkonformität und vollständige Ausführungsplanung sind
  durch diese Tests ausdrücklich nicht nachgewiesen.

- Nach Bestätigung der bewussten FEM-Vereinfachung: Originaldaten erfolgreich
  auf tatsächliche IFC-Decke übertragen (8.486 Teilflächen, 213 protokollierte
  beschnittene Ursprungszellen, rund 23,55 m² ohne FEM-Werte). Anschließender
  Rasterlauf erfolgreich; offene Rand-/Ergebnisbereiche bleiben im Bericht.
- Reale IFC-Schrägkanten zeigten zwölf GEOS-Randartefakte ohne messbare Fläche.
  Die Validierung verlangt für deren Annahme gleichzeitig 1e-7 mm Abstand und
  1e-6 mm² Flächenobergrenze. Regression prüft beide Grenzen separat.
- PYP validiert gegen offizielle 2026-XSD, Syntaxprüfung, synthetische Demo,
  externer Prüflauf und Paketbau erfolgreich. Keine privaten Projektdateien im Paket.

## Version 0.4.1

117 lokale Tests bestanden. Neues Regressionstest-Szenario: fehlerhafte ASF
nach bestätigter Grundbewehrungsvorschau verhindert die Grundbewehrungserzeugung
nicht. Funktionstest erzeugt keine Modellelemente. Keine Behauptung eines
behobenen Allplan-Laufzeitfehlers ohne erneuten lokalen Test.
