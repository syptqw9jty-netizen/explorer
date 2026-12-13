# Heisingsches Haus · Marienplatz 2

**MOD-HEISING-02 · Rekonstruktionsvorschlag für März 1933**  
Außenmodell für die Rechner-Fassung. Im Blick von der Westernstraße prägen der gestaffelte Giebel und der weit vorspringende Erker die Silhouette. Aus Fußgängerhöhe zählen die Tiefenfolge von Schwelle, Portal und Oberlicht sowie die beiden Schaufenster.

## Was die Quellen tragen

| Bauteil | Beleg | Umsetzung und Grenze |
|---|---|---|
| Platzfront | [Stadt Paderborn, Marienplatz und Rathaus](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=6) und [Ludorff, Tafel 104](https://commons.wikimedia.org/wiki/File:Ludorff-PB-Paderborn-Heisingsches_Haus.jpg) | Renaissancehaus aus dem 16. Jahrhundert, Portal von Franz Christoph Nagel aus dem Jahr 1741. Säulen, Korbbogen der Tür, Fächeroberlicht und Erker sind räumlich ausgeführt. |
| Giebel | [LWL, Bettina Heine-Hippler, Denkmalpflege in Westfalen 2/2009, S. 87](https://www.lwl.org/302a-download/PDF/DWL/2009-2.pdf#page=41) und Ludorffs Aufnahme | Geschwungene Kontur, sechs Obelisken, Gesimse und plastischer Schmuck. Figuren und Löwenköpfe sind vereinfachte Reliefs. Keine frei erfundene Inschrift oder Wappenzeichnung. |
| Fenster | [Historische Karte aus der Sammlung zum Marienplatz](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/d65ad2dd-b875-43af-88a2-a60f7a400f36/l0,t0,w526,h821/image.jpg) | Unter dem Erker zwei kleine Fensterpaare zwischen den Konsolen. Seitlich je drei Fenster. Darüber 3 + 4 + 3, im Giebel 2 + 3 + 2, dann 2 + 2 und 2. Die Stellung der Jalousien ist variabel gedacht. |
| Erdgeschoss | Bei Ludorff noch kleine Fenster. Die spätere Karte zeigt zwei breite Auslagen und gefaltete Markisen. [Platzansicht mit Sparkasse](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/09cf16f0-247c-47cd-86d0-8504fbcb7f99/l0,t0,w805,h520/image-768x496.jpg) aus der [Sammlung zum Marienplatz](https://werkstaetten-bernard-stadler.de/marienplatz/). | Die breite Ladenfront ist für die Spielzeit plausibel. Das genaue Sortiment und die Öffnungsstellung im März 1933 sind ungeklärt. Schriftlose Auslage als Vorschlag. |

**Zeitgrenze.** Die Sparkasse entstand 1927/28 rechts neben und hinter Haus Heising. Das Nachbargebäude Nr. 2a ist vom Modell ausgenommen. [Zeitreise Paderborn](https://www.zeitreise-paderborn.de/detail/1007) zeigt das frühere Umfeld. Eine [Sekundärquelle zur Baugeschichte](https://de.wikipedia.org/w/index.php?title=Heisingsches_Haus&oldid=266809313#Geschichte) datiert eine Erneuerung der beiden oberen Giebelgeschosse auf 1933/34. Der Baubeginn im Jahr ist offen. Die Spielfassung zeigt den intakten Vorkriegsgiebel ohne Gerüst. Farben, Höhe, Tiefe, Dachdeckung und Beleuchtung sind Annäherungen. Rückwand und Anschlusswände bleiben geschlossen, die Innenräume fehlen.

## Änderung gegenüber der eingebauten Fassung 01

- **Werkstein.** Bei gleicher Messmethode stieg die mittlere Helligkeit der Farbkarte mit Materialfaktor von 128,8 auf 147,7 von 255. Das entspricht einem Plus von 14,7 %. Die übrigen bisherigen Materialkarten und die Geometrie aller bisherigen Bauteile sind unverändert.
- **Schaufenster.** Zwei Flächen im selben Knoten, je 2,18 m breit, 1,041 m hinter der Fassadenebene. Die Waren stehen davor. Zusammen vier Dreiecke und ein zusätzlicher Zeichenaufruf. Die neue Lichtkarte dunkelt zu den Seiten ab. Die Leuchtwirkung ist ein Gestaltungsvorschlag.
- **Anschluss für Claude.** Dieselbe Datei heising.glb, derselbe Pivot, identische Ausdehnung und Ausrichtung wie MP2 in v13-120. Die aus t012 ermittelte Front verläuft in X/Z von 419,445 / −208,548 bis 431,174 / −207,578. Position und Schnitt können bleiben. MOD-HEISING-02 ersetzt MOD-HEISING-01.

## Stand der Zeile · v13-122

Die Fassung 02 ist seit v13-121 aktiv. Ihre Materialextras steuern jetzt Scheiben und Auslagen. Die Datei enthält weiterhin beide Lichtflächen hinter den Waren. Siehe [Plan und Maße](../BEL-MARIENPLATZ-01/analyse.md).

## Spiellicht · Regelstand 4

[spiellicht.jpg](spiellicht.jpg) zeigt das ausgelieferte GLB in Three.js r128. Augenhöhe 1,70 m, vertikaler Bildwinkel 60°, eine Sonne und ein Himmelslicht. Tag links, Dämmerung rechts, unten der Nahblick. Lichtwerte, Tonwertkurve und Abendregel aus [v13-122](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/westerntor.html). Isolierte Modellprobe ohne umliegende Stadt, Spiegelpanorama oder indirekte Lichtberechnung. Die Studioansicht zeigt die Gestaltung, für den Lichteindruck gilt die Browseraufnahme.

Die Eckenschatten liegen im Rotkanal der gemeinsamen Rauheit-Metall-Karten. Nur die Abschattung nutzt TEXCOORD_1. UV0 bleibt für die gekachelten Oberflächen. Beim Zusammenfassen der Meshes das Attribut uv2 erhalten. 32 Strahlen pro abgetastetem Texel, Reichweite 1,15 m. Glas und selbstleuchtende Flächen sind ausgenommen. Im Vergleich der identischen Nahaufnahme mit und ohne Abschattung wurden 634.144 Pixel um mindestens zwei Tonwerte in einem Kanal dunkler. Die Prüfung umfasst den Modelltest, keine Messung der Bildrate im Spiel.
