# Heisingsches Haus · Marienplatz 2

**MOD-HEISING-01 · Rekonstruktionsvorschlag für März 1933**  
Außenmodell für die Rechner-Fassung. Im Blick von der Westernstraße prägen der gestaffelte Giebel und der weit vorspringende Erker die Silhouette. Aus Fußgängerhöhe zählen die Tiefenfolge von Schwelle, Portal und Oberlicht sowie die beiden Schaufenster.

## Was die Quellen tragen

| Bauteil | Beleg | Umsetzung und Grenze |
|---|---|---|
| Platzfront | [Stadt Paderborn, Marienplatz und Rathaus](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=6) und [Ludorff, Tafel 104](https://commons.wikimedia.org/wiki/File:Ludorff-PB-Paderborn-Heisingsches_Haus.jpg) | Renaissancehaus aus dem 16. Jahrhundert, Portal von Franz Christoph Nagel aus dem Jahr 1741. Säulen, Korbbogen der Tür, Fächeroberlicht und Erker sind räumlich ausgeführt. |
| Giebel | [LWL, Bettina Heine-Hippler, Denkmalpflege in Westfalen 2/2009, S. 87](https://www.lwl.org/302a-download/PDF/DWL/2009-2.pdf#page=41) und Ludorffs Aufnahme | Geschwungene Kontur, sechs Obelisken, Gesimse und plastischer Schmuck. Figuren und Löwenköpfe sind vereinfachte Reliefs. Keine frei erfundene Inschrift oder Wappenzeichnung. |
| Fenster | [Historische Karte aus der Sammlung zum Marienplatz](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/d65ad2dd-b875-43af-88a2-a60f7a400f36/l0,t0,w526,h821/image.jpg) | Unter dem Erker zwei kleine Fensterpaare zwischen den Konsolen. Seitlich je drei Fenster. Darüber 3 + 4 + 3, im Giebel 2 + 3 + 2, dann 2 + 2 und 2. Die Stellung der Jalousien ist variabel gedacht. |
| Erdgeschoss | Bei Ludorff noch kleine Fenster. Die spätere Karte zeigt zwei breite Auslagen und gefaltete Markisen. [Platzansicht mit Sparkasse](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/09cf16f0-247c-47cd-86d0-8504fbcb7f99/l0,t0,w805,h520/image-768x496.jpg) aus der [Sammlung zum Marienplatz](https://werkstaetten-bernard-stadler.de/marienplatz/). | Die breite Ladenfront ist für die Spielzeit plausibel. Das genaue Sortiment und die Öffnungsstellung im März 1933 sind ungeklärt. Schriftlose Auslage als Vorschlag. |

**Zeitgrenze.** Die Sparkasse entstand 1927/28 rechts neben und hinter Haus Heising. Das Nachbargebäude Nr. 2a ist vom Modell ausgenommen. [Zeitreise Paderborn](https://www.zeitreise-paderborn.de/detail/1007) zeigt das frühere Umfeld. Eine [Sekundärquelle zur Baugeschichte](https://de.wikipedia.org/w/index.php?title=Heisingsches_Haus&oldid=266809313#Geschichte) datiert eine Erneuerung der beiden oberen Giebelgeschosse auf 1933/34. Der Baubeginn im Jahr ist offen. Die Spielfassung zeigt den intakten Vorkriegsgiebel ohne Gerüst. Farben, Höhe, Tiefe, Dachdeckung und Beleuchtung sind Annäherungen. Rückwand und Anschlusswände bleiben geschlossen, die Innenräume fehlen.

## Einbauprobe für Claude

1. **Standort gegenprüfen.** Die Frontpunkte der vermuteten Bestandsform in `w/t/t012.glb` liegen bei X/Z 419,445 / −208,548 und 431,174 / −207,578. Daraus folgen 11,77 m Wandbreite und die Drehung der Karte. Zuordnung aus Grundriss und Bauform, kein eigenes Haus-Objekt in der Kachel. Terrainhöhe am Portal abgreifen.
2. **Überlagerungen vermeiden.** Nur die zugehörige Außenhülle im Nahbereich wechseln. Innengeometrie, Zugänge, benachbarte Häuser und Kollisionen erhalten und prüfen. Die neue Spitze liegt bei 19,61 m, die alte bei etwa 16,26 m. Dachanschlüsse und den Wechsel zur Ferne prüfen. Die vorhandene Tür ist am Modell geschlossen.
3. **Fenster erhalten.** Alle Materialien tragen das Präfix `MP2_`. Keine weiteren Standardrahmen darüberlegen. Am Material `MP2_Scheibe` liegen eine Emissionskarte und zwei lineare Farbwerte in den Extras. Standard ist aus. Schaufensterlicht in der Vorschau stammt von separaten Leuchten. Die Jalousien haben einen eigenen Knoten.
4. **Prüfen.** Vom Marienplatz frontal und schräg an der Tür vorbeigehen, jeweils tags und abends. Auf verschwindende Sprossen, Glassortierung, Bodenkontakt und die alte Silhouette am neuen Dach achten. Test im Spiel und Leistung auf dem Cloud-Rechner stehen aus.

Die Vorschau zeigt das erneut importierte GLB in Blender Cycles. Beide Gesamtansichten verwenden dieselbe Kamera. Himmel, Pflaster und Prüfleuchten gehören zur Vorschau.
