# RN Deckenbewehrung

Version **0.4.0** – Allplan-2026-PythonPart mit nativer Grundbewehrung und
FRILO-ASF-Prüfung. Zielumgebung: **Allplan 2026-1-8**, Standardkataloge,
Eurocode 2 mit deutschem Nationalen Anhang, Installation für den eigenen Nutzer.

Die Palette bietet Deckenauswahl, vier getrennte Rundstahllagen oder obere/
untere Katalogmatten, Layerauswahl, Vorschau und explizite Erzeugung. Matten
werden vom dokumentierten Allplan-Flächenverlegeservice mit Öffnungen,
Übergreifungen und Drehwinkel vorbereitet; die resultierenden Konturen werden
zusätzlich geometrisch geprüft. Änderungen verwerfen die Vorschau.

**Dies ist ein Integrationsteststand, noch kein fertiges Gesamtprodukt.**
Die Allplan-Laufzeit konnte hier nicht ausgeführt werden. Automatische FEM-
Zulagen, Normbemessung, Rundstahlstöße und bearbeitbare Zulagebereiche fehlen.
Der mitgelieferte FRILO-Referenzabgleich ersetzt keine allgemeine
ASF-Formatspezifikation und keine Freigabe abweichender Modellkonturen.

## Installation und Verwendung

`python tools/package.py` erstellt `dist/RN-Deckenbewehrung-0.4.0.allep`.
Das Paket ist für den Allplan Plugin-Manager und das Ziel `USR` konfiguriert.
Es installiert Shapely über Allplans dokumentierte `requirements.in`-Funktion.
Der tatsächliche Installationslauf ist Teil der lokalen Abnahme.

- [Installation](docs/INSTALLATION.md)
- [Bedienung, lokale Tests und Fehlerdiagnose](docs/BEDIENUNG-UND-TESTS.md)
- [Implementierungsstatus und offene Arbeiten](docs/STATUS.md)
- [Prüflauf, Bereichsbildung und Importfreigabe](docs/PRUEFLAUF.md)
- [ASF-Format und dateigebundenes Referenzprofil](docs/ASF-FORMAT.md)
- [Architektur](docs/ARCHITEKTUR.md), [API-Nachweise](docs/API-NACHWEIS.md)
- [Prüfergebnisse](docs/TESTERGEBNIS.md), [Originalanforderungen](docs/ANFORDERUNGEN.md)

## Rechenkern ohne Allplan

```sh
python -m pip install -e ".[test]"
python -m pytest -q
rn-demo examples/fem-test.json --output demo-report.json
rn-asf-inspect "meine-decke.asf" --output asf-pruefbericht.json
rn-review examples/review-project.json --output review-report.json
python tools/package.py
```

Allplan-Abhängigkeiten sind vom Shapely-Rechenkern getrennt. Private IFC-, ASF-,
PDF- und NDW-Projektdateien sind nicht im Repository oder Installationspaket.
Allplan 2027 ist nicht freigegeben.
