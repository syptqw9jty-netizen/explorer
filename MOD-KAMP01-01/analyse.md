# Kamp 1 · Paderborn 1933

## Befund

Kamp 1, Geschwister Uhlenhuth. Anzeige Aug. Uhlenhuth auf S. 285, unter anderem Spazierstöcke, Kämme und Bürsten. Die Schrägaufnahme zeigt drei Fensterachsen und eine abgewalmte Giebelspitze.

## Rekonstruktion

Helle Putzfassade, einfacher Schaufenstereinbau, Tür links, Neusatz mit gesperrten Versalien und Auslage mit Stöcken, Bürsten, Kämmen und Dosen. Maße, Farben, Bauweise, Beschriftung am Gebäude, Ladeneinteilung und Warenanordnung sind geschätzt. Die Luftbilder erlauben keine Lesung der Schilder. Lage und Höhe sind im laufenden Spiel zu prüfen.

## Einbauvorschlag

Am Endpunkt der Kaufhausfront SGP [537.4, -145.8] beginnt Kamp 1. Kamp 3 schließt bündig an. An der Kaufhausseite läuft die Wand von Nr. 1 schräg nach hinten. Die Tiefe von Nr. 3 ist auf den vorhandenen hinteren Baukörper in t022 abgestimmt. Die Gebäudetiefen sind Modellannahmen.

Im geprüften Spielstand entfernt ringLaden die Knoten Kamp 1 und 3 sowie den Anschluss Kaufhaus. gkGeschuetzt filtert P04/KAM1 und P04/KAM3 im Rathausradius aus. Diese Varianten nicht parallel aktivieren. Beide neuen GLBs als eigene Nahmodelle, Maßstab 1, über karte.json platzieren. Die Höhe 0,16 m ist ein Vorschlag. Vor Einbau aktuellen Boden und Sichtachsen prüfen, Kollision auf die vorgeschlagenen Grundrisse abstimmen und den Zugang zu Steinberg & Grünebaum samt Figurenwegen und Szenen freihalten. Keine Änderungen am Spielcode, keine Innenraumbegehung.

Alle Materialien mit extras.tag_emissive_linear und extras.abend_emissive_linear berücksichtigen. Keine eigenen Lampen im GLB. Spiegelung benötigt Umgebung der Szene. Embree, 24 Richtungen pro Eckpunkt. glTF occlusionTexture auf UV1, Rotkanal. Gekachelte Oberflächen behalten auf UV0 ihre eigene Rauheitskarte.

## Tests

11412 Dreiecke, 2511960 Byte. Khronos glTF Validator ohne Fehler und Warnungen. Tag und Abend im eigenen Browseraufbau. 2D-Prüfung der Wandgrundrisse gegen die projizierten Dreiecke aus t022 ohne Überschneidung. Das schließt die Stufen und Dachüberstände nicht ein. Leistung, Höhe und Begehbarkeit im vollständigen Spiel sind offen.

## Quellen

- [Westfalenhöfe, Kamp 1](https://pb.westfalenhoefe.de/doku.php?id=wiki%3Apaderborn_paderborn_stadt_0057)
- [Einwohnerbuch 1933/34, S. 42](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=25)
- [Geschäftsanzeige, S. 285](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=154)

## Anschlussprüfung vom 13.12.2026

Abgleich mit main 79adad1. t022 ist bytegleich mit der Testkachel. Die Ausschlüsse in ringLaden und gkGeschuetzt bestehen weiter. Kamp 1 und 3 treffen sich im Plan bei (541,7904 / −139,304618) m. Höhe, Grundstückstiefe und Verlauf der Hinterhöfe sind keine Katastermaße. Die Normalen aller 11412 Dreiecke sind gleichgerichtet mit der jeweiligen Flächenorientierung. 19 deckende Materialien nutzen AO auf UV1. Glas bleibt transparent. 9 Materialien haben Abendwerte. Fensterrahmen einheitlich je Haus als Vorschlag, Farbton nicht historisch gesichert.

Die verlinkte Schrägaufnahme bei Westfalenhöfe ist auf die 1930er Jahre datiert. Die Anzeige belegt das Angebot. Der Neusatz ist kein Faksimile einer fotografierten Reklame.
