# Allplan-Palette

Modus: Operate. Native Allplan-Eigenschaftenpalette, deutsche kurze
Beschriftungen, sichtbare mm-Einheiten, Status vor Parametern. Darstellung
folgt Allplan; keine eigenen Schriftarten oder Web-Komponenten.
Matten und Rundstahl exklusiv sichtbar. Nicht verfügbare Aktionen sind
gesperrt und durch den Status erklärt. Erzeugung darf später ausschließlich
nach geprüfter Vorschau und expliziter Bestätigung angeboten werden.
Technische SVG-Hilfen: dunkle Kontur #172d3d, unten #12628a, oben #a14215,
Hintergrund weiß. Farben immer durch Texte/Lagennamen ergänzen.

Version 0.2: ASF-Dateiauswahl ist aktiv; Ergebnisstatus nennt Strukturzahlen
und ungeprüfte Spaltenzuordnung. UK/OK/Dicke sind bis zum erfolgreichen
Geometrietest nicht ermittelt. Keine Erfolgsmeldung zur Bewehrungserzeugung.

Version 0.4: Vorschau und explizite Erzeugung für native Grundbewehrung.
Mattenfelder sind aktiv; Übergreifungen erhalten keine ungeprüften Normdefaults.
Status unterscheidet erfolgreiche Grundbewehrung von noch fehlenden FEM-Zulagen.
Bewusste FEM-Idealisierung und Koordinatenbezug sind getrennt zu bestätigen;
unbekannte Ergebnisflächen werden als Fläche angezeigt, nicht als As=0.
