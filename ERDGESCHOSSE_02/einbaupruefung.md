# Erdgeschosse 02 · Einbauprüfung

Stand der Spielgeometrie auf [main, v13-137](https://github.com/syptqw9jty-netizen/explorer/tree/41ab6a218c0a5ed15ca5cc56990e6832037e9622/daemmerungsrand). Die neun Häuser wurden als Modelle geprüft. Der Einbau ins Spiel ist offen.

## Vor dem Einbau

- Nordseite. Die sechs GLB ersetzen die bisherigen Rathausplatz-Knoten 12, 10, 8, 6, 4 und 2. Die Fronten liegen schon auf der ab v13-135 gedrehten Linie. Keine zweite Transformation mit `zlKnoten`. Der bestehende Bankknoten 14 benötigt weiterhin seine bisherige Transformation.
- Südseite. Nur Nr. 19 im Platzring ersetzen. Marienplatz 1 und 3/5 sind zusätzliche Modelle. Die Platzierung erfolgt je Haus laut `karte.json`. Nr. 17 und der Zugang zur Jühengasse bleiben erhalten.
- In der Rechnerfassung zunächst im Nahbereich testen. Die Referenzen der 70 externen JPG der Nordseite zeigen auf denselben relativen Ordner `texturen/`. Beim Konvertieren `COLOR_0`, `TEXCOORD_1`, die bisherigen AO-Karten und `abend_emissive_linear` erhalten. Die Speicherwerte pro Modell in den Karten enthalten geteilte Bilddateien mehrfach.

## Geometrische Schnittprobe

Die Reichweiten aus `w/t/index.json` ergeben für die beiden Abschnitte fünf relevante Gebäudekacheln. Untersucht wurden t012, t013, t022, t023 und t028. t000 ist der Boden. Zuerst wurden die Dreiecksprojektionen über 2 m mit den Hausgrundrissen abgeglichen. Der statische RCUT-Filter wurde nach Dreiecksschwerpunkt berücksichtigt. Danach wurden für die verbliebenen Dachkandidaten die Dreieckskanten in beiden Richtungen gegen die Flächen der platzierten GLB geprüft.

Die Nummern unten sind nullbasiert je Materialprimitiv der unveränderten Kachel. Dies sind Schnittbefunde, keine pauschale Löschliste. Sie beziehen sich auf die Rohgeometrie. Andere Laufzeitfilter, Sichtbarkeit im fertigen Spiel, Laufwege und Kollision sind getrennt zu prüfen.

| Kachel | Material | Haus | Schneidende Dreiecke | Höhen der Schnittpunkte im Spiel |
|---|---|---|---|---|
| t022 | Schiefer | Marienplatz 1 | 333–335 | 4,89–7,70 m |
| t022 | Schiefer | Marienplatz 3/5 | 334–336 | 4,89–7,70 m |
| t022 | Ziegel | Marienplatz 1 | 426 | 7,56–8,51 m |
| t022 | Ziegel | Marienplatz 3/5 | 426–429 | 7,56–9,56 m |
| t023 | Ziegel dunkel | Rathausplatz 12 | 10–11 | 9,76–10,80 m |
| t023 | Ziegel dunkel | Rathausplatz 10 | 10–11 | 9,75–10,80 m |

Bei t023 hat Dreieck 9 nur eine Überschneidung in der Draufsicht. Für dieses Dreieck wurde kein räumlicher Schnitt mit dem Modell Nr. 10 gemessen. Die rückwärtigen Dächer jeweils nur im tatsächlichen Konfliktbereich kürzen. Beim Wechsel der Distanzstufe dürfen keine offenen Rückseiten entstehen.

## Abnahme

1. Die Anschlusskante am Café zu Nr. 17 und die Eingänge am Marienplatz aus Augenhöhe kontrollieren. Für den Bereich westlich von x = 420 m reicht die bisherige Vorprüfung von `imSchnitt` für die RCUT-Liste nicht.
2. An der Bank Nr. 14, zwischen Nr. 12 und 10 sowie an der äußeren Ecke Nr. 2 die Fugen und die rückwärtigen Dachlinien vergleichen.
3. Bei Tag und Dämmerung auf doppelte Schaufenster, Restdächer, Laufwege, schwebende Auslagen und das Umschalten zwischen den Entfernungsstufen achten. Bildrate und Grafikspeicher erst nach Einbau beurteilen.

Die Datei `SHA256SUMS.txt` enthält die Prüfsummen des Modellpakets. Die dort aufgeführten Pfade sind relativ zur gemeinsamen Wurzel der beiden Modellordner.
