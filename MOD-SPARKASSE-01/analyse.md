# Städtische Sparkasse · Marienplatz 2a

**MOD-SPARKASSE-01 · Rekonstruktion des Vorderhauses für März 1933**  
Der zurückgesetzte Eingang liegt unter dem mittleren von drei Bögen. Über den Bögen sitzt die Schrift, darüber eine durchlaufende Fensterreihe. Ein kleiner Dreiecksgiebel über dem mittleren Fensterpaar schließt die Dachfront ab.

## Welche Ansicht gilt

| Bezug | Quelle | Folgerung |
|---|---|---|
| Ort und Bauzeit | [Stadt Paderborn, Marienplatz und Rathaus, PDF-Blatt 7](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=7) | Kurt Matern errichtete den Bau 1927/28 rechts neben und hinter Haus Heising. Die durch Krieg und Wiederaufbau veränderte Kassenhalle lag hinter dem Nachbarhaus. Das GLB umfasst nur das Vorderhaus. |
| Aufnahme mit Jahresangabe 1928 | [Heimatverein Paderborn, Beitrag von Klaus Hohmann und Hubert Krawinkel zu Matern, S. 22 unten, PDF-Blatt 13](https://heimatverein-paderborn.de/wp-content/uploads/Broschuere_Springbach_Hoefe_final_150dpi.pdf#page=13) | Drei Rundbögen, mittlerer Eingang, seitliche Brüstungen, zwei kleine Tafeln, Inschrift und Schildform, Fenstergruppen 2 + 3 + 2. Die obere Reihe lese ich als 2 + 2 + 2. Über dem mittleren Paar erscheint der kleine Dreiecksgiebel. |
| Vorkriegszustand | [Platzfoto mit Heising links und der Sparkasse rechts](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/2d18b5ee-985d-4d61-9c40-ec831fac6321/l0,t0,w1637,h1034/image.jpg) aus der [Sammlung von K. J. Rhode](https://werkstaetten-bernard-stadler.de/marienplatz/) | Die Platzfront folgt direkt auf Haus Heising. Die Sammlung nennt den 30. September 1928 als Einweihung. Das Foto ist später als der Spielmonat. Die Vorlage von 1928 zeigt die Bögen ohne ausgefahrene Markisen. Das Modell folgt dieser Ansicht. |
| Adresse | [Einwohnerbuch Paderborn 1933/34, PDF-Blatt 35, mittlere rechte Spalte](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=35) | Nr. 2a steht separat neben Haus Nr. 2. Die Städtische Sparkasse ist bei beiden genannt. |
| Gegenprobe | [Aufnahme von 2016, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Paderborn_-_2016-09-14_-_Marienplatz_2a_(1).jpg) | Bogenprofile und Pfeiler lassen sich deutlicher lesen. Das spätere Dach mit vier kleinen Gauben, neuere Beschriftungen, Fahnen und Leuchten entfallen. |

**Vorschlag.** Die Beschriftung übernimmt den lesbaren Namen in neu gezeichneten Einzelbuchstaben. Die Schildform bleibt ohne Wappenzeichnung, die kleinen Tafeln ohne Text. Steinfarbe, Fensterteilung im Detail, Türblätter, Jalousiestand, Glas und abendliche Lichtverteilung sind Annäherungen. Maßstab über Haus Heising und Bildproportionen. Die rückwärtige Kubatur ist ein geschlossener Platzhalter. Keine begehbare Kassenhalle.

## Platzprobe für Claude
Die Wand ist 10,72 m breit. Neben MP2 liegt der Bezugspunkt bei lokal X 11,65 / Z −0,018 m, entsprechend Welt-X 436,922 / Z −207,121. Das Haus bleibt in gleicher Flucht neben Heising. Die schmale Fuge ist als Anschluss_Heising abtrennbar. Bitte Hofdurchgang, Seitentür und Sperrfläche mit dem Lageplan abstimmen. Die frühere Grafik lage.jpg gilt nur für die alte Kachel t023.

## Stand der Zeile · v13-122

Die abgebildete Bank ist der Knoten Rathausplatz 14 im Platzring. Der frühere 83,24-m²-Wert bezeichnet eine ältere t023-Hülle. In RING[0] sind es 33,44 m². Die separat gelieferte Lageprobe BEL-MARIENPLATZ-01 ersetzt die alten Versatzannahmen. Die neuen Aufnahmen zeigten einen Lichtspalt im Portal. Die hintere Kante der Steinlaibung läuft jetzt 11,7 cm weiter bis hinter den Türrahmen. Die lichte Weite und die Bogenkontur bleiben gleich. Siehe [Plan und Maße](../BEL-MARIENPLATZ-01/analyse.md).

## Spiellicht · Regelstand 4

[spiellicht.jpg](spiellicht.jpg) zeigt das ausgelieferte GLB in Three.js r128. Augenhöhe 1,70 m, vertikaler Bildwinkel 60°, eine Sonne und ein Himmelslicht. Tag links, Dämmerung rechts, unten der Nahblick. Lichtwerte, Tonwertkurve und Abendregel aus [v13-122](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/westerntor.html). Isolierte Modellprobe ohne umliegende Stadt, Spiegelpanorama oder indirekte Lichtberechnung. Die Studioansicht zeigt die Gestaltung, für den Lichteindruck gilt die Browseraufnahme.

Die Eckenschatten liegen im Rotkanal der gemeinsamen Rauheit-Metall-Karten. Nur die Abschattung nutzt TEXCOORD_1. UV0 bleibt für die gekachelten Oberflächen. Beim Zusammenfassen der Meshes das Attribut uv2 erhalten. 32 Strahlen pro abgetastetem Texel, Reichweite 1,15 m. Glas und selbstleuchtende Flächen sind ausgenommen. Im Vergleich der identischen Nahaufnahme mit und ohne Abschattung wurden 414.062 Pixel um mindestens zwei Tonwerte in einem Kanal dunkler. Die Prüfung umfasst den Modelltest, keine Messung der Bildrate im Spiel.
