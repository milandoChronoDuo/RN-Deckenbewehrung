# Installation für Allplan 2026

Zielversion: **2026-1-8**, aktueller Nutzer (`USR`). Das Paket ist ein
Integrationsteststand; zunächst ein separates Allplan-Testprojekt verwenden.

## Plugin-Manager

1. `RN-Deckenbewehrung-0.4.1.allep` lokal speichern. Im Quellrepository wird
   die Datei mit `python tools/package.py` im Ordner `dist` erstellt.
2. Allplans Plugin-Manager öffnen und die lokale `.allep`-Datei installieren.
   Das Manifest legt `target-location: USR` fest. Keine STD-Installation nötig.
3. Die enthaltene `requirements.in` fordert `shapely>=2.0,<3` an. Allplan
   installiert diese Abhängigkeit in seinen PythonParts-site-packages-Bereich.
   Dafür muss der Download der passenden Python-/Windows-Pakete möglich sein.
4. Nach erfolgreicher Installation Allplan gegebenenfalls neu starten und
   unter **Bibliothek → Benutzer → RN → Deckenbewehrung** öffnen.
5. Decke auswählen und die lokalen Prüfungen in BEDIENUNG-UND-TESTS.md ausführen.

Das Manifestformat wurde gegen die offizielle Dokumentation geprüft:
https://pythonparts.allplan.com/2026/manual/for_developer/allep/
Der Plugin-Manager selbst konnte hier nicht ausgeführt werden.
Es gibt noch keinen eigenen Actionbar-Befehl.

## Manuelle Installation

Eine `.allep` ist ein ZIP-Archiv. Dessen `PythonPartsScripts`-Inhalt in den
entsprechenden **USR/PythonPartsScripts**-Ordner kopieren und `Library/RN` in
die Benutzerbibliothek übernehmen. Die Geschwisterordner `RN` und
`rn_deckenbewehrung` gemeinsam erhalten; `RN\Deckenbewehrung.py` ist der
PYP-Scriptpfad. Benutzerpfade über Allmenu ermitteln, nicht einen fremden
Python-Installationsordner verwenden. Shapely muss in der Python-Umgebung
von Allplan verfügbar sein; bevorzugt den Plugin-Manager verwenden.

## Rechenkern ohne Allplan

Python 3.11 oder neuer:

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest -q
rn-demo examples/fem-test.json --output demo-report.json
```

Allplan 2027 wird vom Versionsfilter nicht freigegeben.
