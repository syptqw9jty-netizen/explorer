# Kamp 11 · Rekonstruktionsvorschlag

Die 1930er-Luftbilder tragen Dachform und obere Front. Absolute Maße und die verdeckte Erdgeschossteilung bleiben Annahmen. Kein im Spiel abgenommenes Modell.

| Merkmal | Befund | Quelle / Sicherheit |
|---|---|---|
| Adresse / Besitzer | Kamp 11; de Wolf, Dortmund | Einwohnerbuch 1933/34, PDF Blatt 25, gedruckte S. 43 |
| Obere Front | Sechs Öffnungen, Gruppe 2 + 3 + 1 | Luftbild RW 0229, Nr. 32342; Bildlesung |
| Dach | Walmdach; hoher Schornstein | Nr. 32342 und Rückansicht Nr. 22182 |
| Erdgeschoss | Vier untere Felder im Modell | Unterteilung in Türen und Scheiben ungesichert |
| Nutzung | Ein Althändler im Straßenverzeichnis | Keine gesicherte Zuweisung aller Ladenfelder |
| Farben / Maße | Wand 11,80 × 12,40 m, Traufe 6,82 m | Unvermessener Vorschlag; keine Farbquelle |

## Konstruktion

Echte Öffnungen, rund 18 cm zurückgesetzte Scheiben, segmentförmige Fensterköpfe, vorspringende Sohlbänke, zwei zurückgesetzte Türen, Dachrinnen und Fallrohre. Seiten und Rückseite sind vereinfachte geschlossene Hüllen, weil Öffnungen dort nicht verlässlich lesbar sind. Innenräume nur für die Sicht durchs Schaufenster, keine begehbare Innenrekonstruktion. Einrichtung im eigenen Knoten `KAMP11_Raumvorschlag`, ohne behauptete historische Schilder. Obergeschoss: Gardinen und Rahmen ebenfalls Rekonstruktionsvorschläge.

## Lage und Übergabe

Bezugsstand `main` `58e92ae0764dd901c270185ff3f194a5ab7b9246`. Register `P04/KAM11` war 8,20 m breit und 14 m hoch; dieses Modell ist wegen der sechs gelesenen Fenster breiter und niedriger. Es ist **keine historische Vermessung**. Linken Register-Frontpunkt beibehalten, Mittelpunkt entlang der Front versetzt. Position, Drehung und Frontpunkte in `karte.json`; alle verglichenen Nachbarflächen und Überdeckungen in `lage.json`.

Gemessene 2D-Überdeckungen gegen benachbarte Registerformen: P04/KAM13: 0.268 m². Das sind Modellgrundrisse aus dem Register, keine verifizierten Spielkollisionen. Eine Überdeckung berechtigt nicht dazu, Nachbarn automatisch zu entfernen. Vor Einbau aktuellen Boden und Häuserzeile prüfen, historische Maße nachschärfen und die Lage gemeinsam mit Kamp 9/13 festlegen. Figurenwege, etwaige Räume und Spielfunktionen erfassen. Kachel-Hüllen und GK-Nah-/Fernfassungen erst nach diesem Abgleich ersetzen. `main` und Spielcode wurden hier nicht verändert.

## Prüfung

7,442 Dreiecke, 943,712 Byte. Khronos glTF Validator: 0 Fehler, 0 Warnungen, 0 Hinweise. 13 eingebettete Bilder, höchstens 2048 px. Berechnete RGBA8-Obergrenze einschließlich Mipmaps: 30.76 MB; keine Treibermessung. 19 opake Primitiven mit derselben AO-Karte und separatem UV2 im Testbrowser geladen. Der gemeinsame Atlas verwendet 32 nominelle Texel/m und tatsächlich berechnete Schatten pro Texel. Nach Quantisierung anhand sämtlicher opaker Dreiecke nachgemessen: mindestens 31.96 Texel/m, damit über den geforderten 30.

Feste Kamera, 1,70 m und 60°, eine Sonne und Himmelslicht, kein GI und keine weiteren Lampen; Tag und Dämmerung. Studio separat. AO an/aus unter identischer Kamera und Beleuchtung in `AO_Vergleich.jpg`. Bilder visuell auf Öffnungen, Scheiben, Waren und Übergänge geprüft. Sperrflächen in `sperre_xz` sind Lagevorschläge für das geschlossene Haus; erst nach der Lagefreigabe übernehmen. Kein vollständiger Spieltest; Bildrate, endgültige Weltlage und Begehbarkeit offen.

## Nächste Belege

Kamp 9 ist im Einwohnerbuch und in den Luftbildern auf Hausseite 0061 identifiziert; die untere Straßenfront ist dort verdeckt. Für ein zuverlässiges Modell eine ergänzende Straßenansicht suchen. Nicht mit einem beliebigen Laden auffüllen. Nach diesem Haus die nächste freie Adresse mit ausreichend Bildbeleg, etwa Kamp 13, prüfen; bestehende Aufträge und `LIEFERUNG.md` vorher abgleichen.

## Quellen

- [Westfalenhöfe, Kamp 11](https://pb.westfalenhoefe.de/doku.php?id=wiki:paderborn_paderborn_stadt_0062); LAV NRW RW 0229, Nr. 22182 und 32342, dort als 1930er geführt; genaues Jahr offen.
- [Einwohnerbuch 1933/34, Blatt 25](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=25).
- [Kamp 9, Recherchelücke](https://pb.westfalenhoefe.de/doku.php?id=wiki:paderborn_paderborn_stadt_0061).

Historische Referenzbilder verbleiben außerhalb der Lieferung. Enthalten sind nur eigenes Modell, eigene Modellansichten und eigene Befundtexte.
