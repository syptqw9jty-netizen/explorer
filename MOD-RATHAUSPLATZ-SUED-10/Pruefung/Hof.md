# Hofanschluss · Prüfung am 15. Dezember 2026

**Empfehlung für die Integration**  
Die Datei hofschnitt09.json ersetzt alle vorigen Varianten. Sie beschreibt die Änderungen an t022.glb mit der Git-Blob-ID f843df3d27fe49546bbe0edd83e2fe0e05fbed25. Nur gegen genau diesen Rohbestand anwenden, jeweils mit nullbasierten Indizes innerhalb eines Materials. Erst alle Originalkoordinaten prüfen. Vor einer Umsortierung oder einem Laufzeitfilter alle acht Einträge gemeinsam verarbeiten, anschließend den Platzfilter ausführen. Die Dateien hofschnitt.json und dachanschnitt.json dokumentieren die Vorstufen.

## Warum acht Flächen betroffen sind

Die sechs aus dem Kachelindex ermittelten Dateien sind gegen GitHub geprüft. Der Suchraum von X 430–496, Z −178 bis −148 und Höhe 0,28–19 m umfasst 272 Dreiecke, nach simuliertem RCUT noch 40. Alle 40 liegen auf t022. Ein beidseitiger Kantentest gegen die sechs Gebäude findet neun Kombinationen aus Haus und störendem Dreieck. Ziegel 488 und Putz sand 780 und 781 berühren Nr. 13 und 11. Putz sand 782, 783 und 787 betreffen nur Nr. 11.

Bei der Aufnahme aus dem Inneren der Kulisse blieb nach dem ersten Zuschnitt ein dunkles Fenster vor der alten Wand stehen. Es liegt vollständig innerhalb des Grundrisses von Nr. 11. Deswegen treffen seine Kanten die Fassade nicht. Die ergänzende Flächenprüfung bestätigt, dass Fenster 2896 und 2897 eingeschlossen sind. Beide entfallen in der Probe. Das Fenster im äußeren Hof bleibt bestehen.

## Geometrie, Dateiformat und Kontrolle

Die sechs durchdringenden Dreiecke werden durch elf Teilflächen ersetzt. Ihre geneigte bzw. vertikale Fläche geht von 112,33 auf rund 66,84 m² zurück. Die 4,68 m² aus der älteren Dachprüfung bezeichnen die horizontale Überdeckung. Die zwei eingeschlossenen Fensterdreiecke entfallen zusätzlich. Insgesamt steigt die Zahl der Dreiecke der Prüfkopie von 17.538 auf 17.541, im lokalen Bereich nach RCUT von 40 auf 43.

Beim Rückschreiben in das ursprüngliche 16-Bit-Raster ragen die beschnittenen Eckpunkte rechnerisch bis zu 2,018 mm in den Grundriss. Auch bei lokaler Float32-Speicherung der zwei betroffenen Positionsfelder führen Rundungen noch zu einer Abweichung nach innen von bis zu 0,00236 mm. In der Vorstufe von Stand 07 erzeugte diese geringe Abweichung in der neu geladenen Datei fünf Paare mit Kantentreffern. Sie ist keine visuell erkennbare Lücke. Die Zwischenmessung steht in vor_toleranz.json.

Vor der Zugabe meldet kontakt.json für Stand 09 noch einen einzelnen Kantentreffer bei Nr. 11. In der letzten Probe werden nur neue Schnittpunkte um 0,06 mm in Richtung Hof verschoben. Die Weltkoordinaten xyz_m in hofschnitt09.json enthalten diese Zugabe bereits. Die beiliegenden Gewichte für Normalen und UVs gelten für die ursprünglichen drei Punkte. Normalen nach der Interpolation normieren. Immer erst die Weltkoordinaten in die lokalen Koordinaten des Kachelknotens umrechnen. Die Positionsfelder der beiden betroffenen Materialgruppen bleiben in Float32. Ein Rückexport mit neuer Quantisierung erfordert einen erneuten Test.

Die Prüfkopie wurde als GLB gespeichert, wieder geöffnet und nach RCUT gegen alle sechs Häuser getestet. Alle 43 verbliebenen Dreiecke blieben ohne offene Kantendurchdringung. Die Prüfung deckt keine koplanaren Doppelungen, dynamischen Filter oder Kollisions- und Wegedaten ab. Der Validator meldete null Fehler und Warnungen. Ansicht/Einbau.html vergleicht die zwei geladenen Kachelfassungen in Three.js r128. Die erste Kamera steht bewusst im nicht für Spieler vorgesehenen Inneren der Kulisse. Die übrigen zeigen den Anschluss von außen. Vereinfachte Materialien, keine Freigabe im laufenden Spiel.

## Rückwände und Übergänge

2.405.811 horizontale Strahlen in 10 mm Abstand längs der Wände und 25 mm Höhe bis zur jeweiligen Traufe treffen innerhalb von 40 cm hinter der Rückwand auf die Gebäude. Weitere 685.950 Strahlen prüfen die fünf Anschlüsse zwischen Nachbarn frontal und aus ±50°. Keine Fehlstelle wurde im Toleranzbereich von 65 cm hinter der Fuge gefunden. Die für die Messung verwendeten hinteren Bezugspunkte aus Stand 07 von Café und Baumhoer liegen wegen der unterschiedlichen Gebäudetiefen 5,92 cm auseinander. Die vorhandene Seitenwand deckt den Versatz im Sichttest ab. Die Prüfung schließt die Fensterflächen als Treffer ein. Sie besagt nichts über die Volumendichtheit der Modelle.



Der kürzere hintere Prüfbereich von Nr. 17 berücksichtigt in Stand 09 die Trennung am Café. Die bisher doppelt erfassten rund 24 mm sind dort der Caféseite zugeordnet.
