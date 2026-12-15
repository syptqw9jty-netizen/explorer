# Warum am Theo zwei Laternen stehen

Bei Abendlicht soll der Weg vom Kamp über die fünf Steigungen erkennbar bleiben. **Mast A steht seitlich vor der Mauer**, 1,64 m von der Außenkante des Treppenfelds. So bleiben die Pfeiler und die Blickachse zum Hauptportal frei. Mast B fasst den weiteren Straßenverlauf. Zwischen den beiden Füßen liegen 14,70 m. Die Konzentration auf zwei Lichtpunkte lässt das Pflaster vor der Schule heller erscheinen als die Mitte des Hofs.

![Aufgang bei Dämmerung](abend.jpg)

## Was belegt ist

Die Aufnahmen Q06, Q12, Q18 und Q19 und die Pläne von 1912 begründen die räumliche Ordnung der Schule und Einfriedung. Die historischen Ansichten reichen für eine genaue Zuordnung von Masttyp, Anzahl oder Leuchtmittel am Kamp nicht aus. Lakmann beschreibt Gasglühlicht für Paderborn ab 1894. Hohmann nennt für die schrittweise Umstellung ab 1926 zuerst Bahnhofstraße und Westernstraße. Die örtliche Umstellung zog sich bis 1965 hin. Beides lässt die Energiequelle einer bestimmten Lampe im Jahr 1933 offen. [Quellen mit Fundstellen](quellen/quellen.csv).

Die Form folgt dem vorhandenen Projektmodell Street Lamp 01 von Josh Dean, Poly Haven. Mastabstand, warmes Licht, Helligkeitsverlauf und Zimmerbelegung sind Vorschläge. Der sichtbare Leuchtkörper des 3D-Modells ist kein Nachweis einer historischen Glühlampe am Kamp. Die 84 cm am Tor sind ein Höhenentwurf. Siehe [Archivstand 06](HOEHE_06.md).

## Variantenvergleich

| Blick | Tag | Abend ohne Änderung | Abend 07 |
|---|---|---|---|
| Beide Masten | [Straße](ansichten/laternen_tag.jpg) | [Straße](ansichten/laternen_abend_06.jpg) | [Straße](ansichten/laternen_abend.jpg) |
| Aufgang | [Stufen](ansichten/lichtweg_tag.jpg) | [Stufen](ansichten/lichtweg_abend_06.jpg) | [Stufen](ansichten/lichtweg_abend.jpg) |
| Glas und Guss | [Nahansicht](ansichten/leuchte_tag.jpg) | entfällt | [Nahansicht](ansichten/leuchte_abend.jpg) |

Der Vergleich schaltet Masten, Leuchthöfe, simulierte Nahlichter und Fensteremission bei unverändertem Umgebungslicht um. Die Aufnahmen stammen aus dem isolierten Three.js-Betrachter. Die seitlich offene Kulisse zeigt die Grenzen des Prüfmodells.

## Messung am Boden

| Punkt | Welt X / Fuß Y / Z in m | Abstand zum Bord 06 | zur Tramachse | zur nächsten geprüften Fläche in t022 |
|---|---|---:|---:|---:|
| A | 575,775 / 0,356 / −116,026 | 1,343 m | 3,060 m | 2,423 m |
| B | 590,360 / 0,309 / −114,193 | 0,769 m | 4,283 m | 1,613 m |

Je 34 senkrechte Proben prüfen den Standring auf dem Gehweg. Die Fußplatten reichen am Mittelpunkt 9 und 27 mm in den ansteigenden Belag. Der alte Gehweg liegt an beiden Punkten auf Y 0,125 m. Bei Beibehaltung der alten Topografie die Einzellaterne am neu gemessenen Boden aufsetzen. Die flachen Sperrpolygone der beiden Masten stehen am Ende der Sperrliste in karte.json.

## Offene Anschlüsse

**kampfahrbahn.glb bleibt eine gesperrte Prüfvariante.** In der XZ-Projektion überlagert die modellierte Fahrbahn die Grundrisse von Kamp 3 um 13,894 m² und Kamp 11 um 52,536 m². Der modellierte Gehweg hat mit diesen beiden Grundrissen 0 m² Überdeckung. Auch der alte Belag t000 läuft unter Teilen der Häuser weiter. Die Flächenmessung sagt daher nichts über einen sichtbaren Durchstoß im endgültig verschnittenen Spiel aus.

Die Mittellinie aus leben.json reicht bis auf 1,03 m an das Treppenfeld und bis auf 0,46 m an die Grundfläche von Kamp 11 heran. Vor einer Übernahme muss Claude die verfügbare Breite mit Wagenkörper, Kurvenfahrt und Fußweg prüfen. Ein zusätzlicher Konflikt aus der Höhenprüfung betrifft den rückwärtigen Nachbarn in t022. Kein Nachbar wurde verändert. Siehe [Anschlussprüfung](anschluss07.json) und [älteren Kachelvergleich](kachelprobe.json).

## Technische Prüfung

20 der 23 GLBs aus 05 sind bytegleich erhalten. Das Hofpflaster stammt aus 06, die beiden Fensterdateien wurden neu gruppiert. Zur Höhenvariante kamen vier Module hinzu, zur Lichtvariante ein Doppelmodul. Das Einzelstück ist separat abgelegt. Das Doppelmodul verwendet zwei Knoten mit einem gemeinsamen Mesh aus 4.284 Dreiecken. Die sieben von 188 geprüften Glasflächen liegen in zwei Modulen. Fünf zeigen zum Hof und zwei liegen in der rückwärtigen Gruppe. Die 204 Öffnungseinträge des Gesamtmodells werden separat gezählt.

Alle 28 Module und der Einzelmast bestanden den Khronos-Validator ohne Fehler oder Warnung. Das größte Modul hat 4.338.144 Byte, das komplexeste 50.496 Dreiecke. Die 23 Außenmodule ergeben 404.005 Dreiecke mit den beiden Instanzen. Für die Spielfassung passende Sichtstufen wählen und Bildkarten gemeinsam nutzen. Die Prüfergebnisse liegen in [testbericht.json](testbericht.json), [browser_test.json](browser_test.json) und [gltf_validator.json](gltf_validator.json). Keine Aussage zur Bildrate oder Abnahme in der laufenden Stadt.
