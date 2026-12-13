# Gelbes Eckhaus · Westerntor

**MOD-LEITBAU-03 · Nahmodell für die Rechner-Fassung**  
Das zweigeschossige Haus am Kopf der Zeile ist über die Türseite, den freien Giebel mit vier Fensterachsen und die zwei Gauben identifiziert. Die Türseite und der freie Giebel sind in den Prüfkameras „Ecke“ und „Zeile“ gemeinsam zu sehen. Für das Haus fehlt eine sichere historische Adresse.

## Befund am Spielmodell

Grundlage ist [t001.glb aus v13-120](https://github.com/syptqw9jty-netizen/explorer/blob/95755ac684379d997ad7f386fe38b19d294402bd/daemmerungsrand/w/t/t001.glb). Der Kachelumriss von „Putz 2“ liefert die Außenkanten, „Historisches Glas – Mittelgrund“ die Fensterachsen. „Kalkstein“, „Dunkles Holz“, „Eichenholz“ und „Schiefer.001“ bestimmen Sockel, Eingang und Dach. Alle Maße sind Spielmaße.

| Teil | Befund | Ausführung |
|---|---|---|
| Wandkörper | Türseite 14,492 m, Tiefe zwischen 11,545 und 11,567 m, Wandhöhe 6,449 m | Rechtwinklig mit 11,556 m Tiefe. Die hinteren Eckpunkte weichen bis rund 1,5 cm ab. |
| Fenster | Türseite 4 + 5, freier Giebel 4 + 4, Rückseite 5 + 5, Anschlussgiebel 4 + 4, zwei Gauben | 35 + 2 offene Ausschnitte mit Laibungsflächen. Jede Scheibe ist ein Rechteck aus zwei Dreiecken, 14 cm hinter der jeweiligen Wandebene. Das Türoberlicht ist separat. |
| Höhe über Schwelle | Erdgeschoss 0,844 bis 2,554 m, Obergeschoss 3,722 bis 5,410 m, Gauben etwa 8,01 bis 8,81 m | Öffnungen der Vollgeschosse aus der Kachel ausgelesen. Unter den Fenstern profilierte Bänke mit Tropfkante. |
| Dach | Dunkle Deckung, zwei Giebelgauben, First auf etwa 10,17 m | Gestaffelte Schieferreihen mit Unterkante, Firstabdeckung, Traufprofil, Zinkrinnen und vier Fallrohre. Höhe mit Firstabdeckung 10,25 m. |

## Zeitschnitt und Grenzen

Die [Ansicht Am Westerntor, 1915](https://commons.wikimedia.org/wiki/File:1915-Westerntor.jpg) belegt die örtliche Bebauung. Eine Zuordnung dieser Ansicht zu genau diesem Haus ist offen. Vergleich für Fensterteilung, Rahmentür mit Oberlicht und Gesimse ist die [Gestaltungsfibel der Stadt Dortmund, Werkssiedlung Oberdorstfeld, Beilage 1, Abschnitte 3, 4 und 7](https://www.dortmund.de/dortmund/projekte/rathaus/verwaltung/stadtplanungs-und-bauordnungsamt/downloads/denkmalschutz/werkssiedlung-oberdorstfeld/beilagen-gestaltungsfibel-werkssiedlung-oberdorstfeld_03-2015.pdf). Siehe auch [BEL-ECKHAUS-01](../BEL-ECKHAUS-01/befund.md). **Vorschlag für März 1933** sind Farbton, Profile, Blechanschlüsse, Schieferformat, Beschläge und die genaue Gestaltung der Füllungstür. Kein Innenausbau.

## Anschluss für Claude

1. **Ort.** Mitte der Türfront in X/Y/Z bei 19,37445 / 0,12666 / −34,04312 m, Drehung um Y −1,686029515 rad. +Z zeigt aus der Tür. Im Ortsraster liegt der freie Giebel teilweise jenseits der groben Suchgrenze bei Z −30 m. Alle vier gemessenen Ecken und Kameras stehen in der Karte.
2. **Austausch.** Den alten Hauskörper samt Dach, Tür, Fensterbänken und Glas auf der Rechner-Fassung aus der Kachel herauslösen. Der nördliche Anschluss an die Häuserzeile ist eng. Gemeinsame Wand, Traufe, Eckrohre und den Baum vor der Tür im Spiel prüfen. Bestehende Kollision und Gehweg zunächst beibehalten. Die alte Glasgeometrie vor der Rahmenerzeugung ausnehmen.
3. **Fenster.** Nach der Welttransformation genau einmal die bestehende Fensterfunktion auf das Material `Scheibe` anwenden. Alle Rechtecke liegen in einem indizierten Mesh. Keine zusätzlichen Rahmen im GLB. Das separate Material `WT3_Oberlicht` besitzt eigene Leisten. Das Fensterlicht und die Spiegelung sollen vom Spiel kommen.
4. **Prüfung.** Im isolierten Chromium-Test mit den Fensterfunktionen aus [v13-120](https://github.com/syptqw9jty-netizen/explorer/blob/95755ac684379d997ad7f386fe38b19d294402bd/daemmerungsrand/westerntor.html#L1443) wurden 37 Rechtecke erkannt und 326 Leisten erzeugt. Das Einzelmodell umfasst 24.138 Dreiecke. Mit Leisten und Testboden wurden 28.052 Dreiecke in 27 Zeichenaufrufen ausgegeben. Kein WebGL-Fehler bei Tag oder Abend. Die Vorschau zeigt die berechneten Leisten im Renderstudio, unter 06 das Modell im Lieferzustand. Abendlicht, Pflaster und die Auswahl der leuchtenden Fenster dienen der Anschauung. Einbau, Farbwirkung im Spiel und Bildrate sind offen.
