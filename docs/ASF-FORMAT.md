# ASF-Leser 0.2: beobachteter ALLPLOT-5.0-Dialekt

Die bereitgestellte FRILO-Datei wurde lokal gelesen. Sie enthält 8.757 Knoten,
8.506 Flächenelemente (davon 311 Dreiecke), acht Randkonturen und 8.506 QM1-
Ergebniszeilen mit jeweils 15 Werten. Die Konturen bilden eine Außenkontur und
sieben Öffnungen. Alle Elementpolygone sind gültig; ihre Vereinigung stimmt
mit der Kontur bis auf Rundungsreste der sechs Nachkommastellen überein.
Materialbezeichnungen C_25/30 und B500A sind explizit enthalten. Ein numerischer
Dickenwert 0.2000 ist vorhanden; seine Einheit wird nicht aus dem Wert geraten.

Die Originaldatei und ihre Projektgeometrie sind **nicht** im öffentlichen
Repository enthalten. Tests verwenden ein kleines frei erstelltes Modell mit
klarer Kennzeichnung als synthetisch. Die Originaldatei bleibt ein lokaler
Integrationstest; JSON-Prüfbericht und Geometriebild liegen außerhalb des Repos.

## Gelesene Struktur

- Kopf exakt `5.0 Nemetschek ALLPLOT`, Titel in Folgezeile.
- UTF-8 oder Windows-1252 (deutsche Texte in der Beispieldatei).
- `GL POLY n`: n Koordinatenzeilen mit drei endlichen Zahlen.
- `GP KNOT n`: Knoten-ID und drei Koordinaten.
- `GF ELEM n`: Element-ID, vier Knotenslots, zwei zunächst rohe Kennungen.
  Bei Dreiecken ist der vierte Knotenslot 0. Nur dort ist 0 zulässig.
- `QR3`: 12 numerische Felder, unverändert gespeichert.
- `QM1`: zwei im Beispieldialekt nullwertige Flags, Element-ID, 15 Werte.
- `MATERIAL n`: 12 Felder einschließlich ID, Material- und Stahlbezeichnung.
- `ELEMENT_PROPERTIES n`: ID und drei zunächst rohe Eigenschaftsfelder.
- Andere Datensatztypen werden inventarisiert, **nicht semantisch gelesen**.
  Das betrifft Lasten, Auflager, Verformungen, Schnittgrößen und Balkendaten.

Gezählte Tabellen werden auf Länge, IDs, endliche Werte und vorhandene
Knotenreferenzen geprüft. Die QM1-IDs müssen genau zu den Element-IDs passen.
Unbekannte QM1/QR3-Varianten werden abgewiesen. Der Leser ist kein universeller
ASF-Validator; insbesondere die übersprungenen Erweiterungen sind ungeprüft.

## Dateigebundenes FRILO-Referenzprofil (0.4)

Der Nutzer nennt FRILO **4.2027.0.372**. Die nachgereichten FRILO-Pläne
ermöglichen für die bereitgestellte ASF einen Abgleich der vier Gesamtbedarfe.
Seiten 3 und 5 zeigen den Gesamtbedarf; Seiten 4 und 6 zeigen Differenzbedarf
nach Abzug von 3,35 cm²/m Grundbewehrung. Differenzwerte dürfen nicht als
Gesamtwerte gelesen und anschließend nochmals um Grundbewehrung reduziert werden.

`frilo_profile.reference_mapping` prüft den exakten SHA256-Dateiinhalt und die
QR3-Zeile. Erst dann liefert es die QM1-Indizes `(3, 4, 0, 1)` für unten X/Y,
oben X/Y (nullbasiert nach Flags und Element-ID), Faktor 1 nach cm²/m.
Die Planachsen 1/2 entsprechen X/Y; Maxima und ihre räumlichen Positionen
wurden mit den Gesamtbedarfsplänen verglichen. Diese Kalibrierung gilt
**ausschließlich für die identische Referenzdatei**. Version oder ähnliche
Dateinamen reichen nicht zur Wiederverwendung. Andere Dateien benötigen
weiterhin ein geprüftes, explizites `ResultMapping`.

Das Profil bestätigt keine allgemeine QR3- oder Norm-ID-Semantik. Außerdem
weichen die gelieferte IFC-Kontur und die ASF-Kontur einschließlich einzelner
Öffnungsformen voneinander ab. Der Nutzer hat diese bewusste FEM-Vereinfachung
am 23.11.2026 bestätigt. `transfer_simplified_model` darf daher nach explizitem
Koordinatenbezug nur die Schnittflächen mit der aktuellen Decke übernehmen;
fehlende Ergebnisse werden nicht ergänzt. Die Beispielpläne wurden nicht
als Bemessungsgrundlage dieser Decke verwendet.

`asf_cells` prüft vor der Übernahme Maßstab/Rotation/Versatz, horizontales Netz,
Decken- und Öffnungskonturen, Ergebnisachsen und Zellüberlappungen. Es rotiert
keine skalaren As-Werte in andere Richtungen. Elemente außerhalb der echten
Deckenkontur werden abgelehnt, nicht automatisch abgeschnitten. Rundungsreste
an Modellrändern können ab 0.3 über `import_cells` mit einer expliziten Abstands- und
Gesamtflächenbegrenzung korrigiert werden. Alle Korrekturen werden protokolliert;
`asf_cells` bleibt ohne Toleranzvorgabe streng. Siehe PRUEFLAUF.md.

Für eine allgemeine Zuordnung weiterer ASF-Dateien wird weiterhin eine
Formatspezifikation oder jeweils ein überprüfbarer Referenzexport benötigt.
