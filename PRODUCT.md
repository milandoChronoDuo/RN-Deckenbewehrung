# Produkt

RN Deckenbewehrung unterstützt Tragwerksplaner im Ingenieurbüro bei der
Deckenbewehrung in Allplan 2026. Quelle der geplanten FEM-Anbindung: FRILO.
Verbindlicher Auftrag: docs/ANFORDERUNGEN.md. Ziel: Allplan 2026-1-8,
FRILO 4.2027.0.372, integrierte Standardkataloge, Eurocode mit deutschem NA,
USR-Installation als .allep. Die Normausgabe ist noch nicht spezifiziert.

Stand 0.4: Rechenkern, native Grundstab-/Mattenanbindung, explizite
Vorschau/Erzeugung und ASF-Prüfung implementiert; Allplan-Laufzeitabnahme und
vollständige automatische Zulagenplanung fehlen. Keine Normfreigabe.

Der Nutzer hat am 23.11.2026 bestätigt, dass FEM-Öffnungen bewusst vereinfacht
sind und spätere Modelländerungen nicht im FEM übernommen werden mussten.
Die tatsächliche Allplan-Geometrie bestimmt die Bewehrungsgrenzen. Der Import
darf bestätigte Modellunterschiede protokolliert beschneiden und Zellen teilen;
fehlende Ergebnisflächen bleiben unbekannt, ohne automatische Extrapolation.
Bewehrungsplanbeispiele stammen aus einem anderen Projekt und liefern keine
Bemessungswerte für diese Decke.
