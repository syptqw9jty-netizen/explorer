> Archivstand 06. Die folgende Beschreibung gilt nur für die damalige Einzelprüfung. Die neue Messung für Kamp 3 und 11 sperrt den damaligen Straßenvorschlag für eine direkte Übernahme. Siehe [Fassung 07](analyse.md).

# Theodorianum · Kamp 4 · Paderborn 1933

## Vom Kamp auf den Schulhof

Im Modell liegt das Hofpflaster am Tor 84 cm über dem Gehweg. Der Weg führt über fünf Steigungen von je 16,8 cm durch die vorhandene Öffnung. Vier Auftritte von je 33 cm und ein 46 cm tiefes oberes Podest ordnen sich zwischen die Pfeiler ein. Die 3,04 m breite Treppe hat einzeln ausgearbeitete Trittplatten, vorgezogene Kanten, seitliche Wangen und Decksteine. Das Pflaster im oberen Anschluss verläuft bündig. Zur Kontrolle lässt sich im Betrachter die Kamerafahrt „Treppe gehen“ abspielen.

Ein durchgehender Unterbau schließt Hof und Außenwände zum Gelände. Auch die seitliche Treppe am Querflügel hat unter ihrem alten Antritt einen Anschluss bis zum Boden. Hofwege, Hauptportal, Gitter, Bäume und Madonna behalten ihre relative Lage. An der Toröffnung wurde die Fläche des Hofpflasters neu in Dreiecke zerlegt. Der alte Dreiecksfächer überdeckte den Knick der Hofkante und ragte in den neuen Aufgang.

## Was die Bilder belegen

Die historische Nordansicht von Albert Ludorff (Q12, 1894, Tafel 79) zeigt unregelmäßige Steinlagen unter der eisernen Einfriedung und kräftige gemauerte Pfeiler. Auf der in der Vorgängerfassung ausgewerteten Ansicht um 1930 (Q06) sind Einfriedung und Bäume am Kamp zu erkennen. Der Lageplan und die Hofansicht der Festschrift von 1912 (Q01 und Q02) begründen die räumliche Ordnung der Gebäudeflügel und die Wege im Hof. Die frühere Auswertung steht in archiv05/analyse.md.

Die Vergleichsaufnahme von A. Savin (Q13, 2024) zeigt rechts des Aufgangs zunehmend sichtbares Mauerwerk. Sie liefert einen Hinweis auf die Neigung der Straße. Der heutige breite Treppenlauf und der heutige Standort der Madonna wären als unmittelbare Vorlage für 1933 ungeeignet. Das Modell behält die Vorkriegsposition der Figur im Hof bei. Die Bilder Q12 und Q13 wurden anhand der bereits vorliegenden Gegenüberstellung Theo_Kamp_Hoehenanalyse.pdf beurteilt. Die verlinkten Bildquellen stehen in quellen/quellen.csv.

## Entscheidungen für das Modell

Die Öffnung von 05 gibt die Treppenachse vor. Die Höhe, die Anzahl der Stufen, die Position des Tors, die Materialfarben, der Verband der Steine, die Rinnen und der angepasste Straßenquerschnitt sind Annahmen. Für 1933 liegt kein vermessenes Straßenprofil vor. Die sechs Höhen beziehen sich auf das Modell, jeweils vom benachbarten Gehweg bis zur Deckplatte unter dem Eisen. Der in 05 vorhandene Sockel über dem Hofpflaster ist darin enthalten.

| Gitterfeld von links | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Sichtbare Höhe in m | 1,012 | 1,071 | 1,132 | 1,204 | 1,242 | 1,326 |

Die erste und die letzte Messung unterscheiden sich um etwa 31 cm. Unter der profilierten Abdeckung liegen gebrochene, unterschiedlich tiefe Kalksteine mit zurückliegendem Mörtelbett. Der Gehweg besitzt einzeln gesetzte Platten, eine Bordsteinkante, zwei Rinnenreihen und vier Roste. Die sechs neuen Materialbilder für Kalkstein und Kleinpflaster sind prozedural erzeugt. Pro Material gibt es Farbe, Normalen und Rauheit. Die neuen Modelle speichern zusätzlich die lokale Verschattung in den Vertexfarben.

## Übergabe für den Einbau

1. Die Schulgruppe der bisherigen Aufstellung bei X 575 und Z −85 zusammen mit dem Gelände auf Y 1,145 m setzen. Drehung um Y 3,016580274820314 rad, Maßstab 1. Der Höhenversatz gegenüber der Gruppenhöhe 0,14 m im untersuchten Spielstand beträgt 1,005 m. Der Höhenunterschied zwischen Gehweg und Hof ist davon unabhängig. Die entfernte, hypothetische Turnhalle bleibt separat.
2. Die Spielfassung verwendet neun Außenmodule. Für die Hofkante müssen mindestens die neue hof.glb, das bisher fehlende gitter.glb, stuetzmauer.glb, unterbau.glb und gehsteig.glb zusammen geladen werden. Die Vollansicht enthält außerdem die Bäume, Hofdetails und Madonna. Siehe karte.json für die komplette Außenliste. Die Einzelansicht Theodorianum_Kamp_06.glb enthält bereits alle 22 Außenmodule mit Bildkarten bis 512 px. Sie ist eine separat ausgegebene Vorschau. Die einzelnen GLBs sind die modularen Quelldateien.
3. Der Spielboden t000 liegt am Gehweg bei 0,125 m und auf der Fahrbahn bei 0,015 m. Bisher liegt die Fahrbahnkante nur rund 81 cm von der Tormitte entfernt. Der alte Fahrweg überdeckt im Grundriss 47,03 m² des neuen Baukörpers mit Hof und 4,36 m² des Treppenfelds. Den Korridor aus hoehenprofil.json lokal mit der vorhandenen Geometrie verschneiden. Nur dort den alten Belag, die Bordsteine und die Fahrbahn ausnehmen. Die Datei kampfahrbahn.glb liefert den neuen Belag in diesem Bereich. Ein bloßes Darüberlegen lässt alte Kanten durchscheinen.
4. Der Vorschlag hält die Fahrbahn im Grundriss von Hof und Treppe frei. Vor den Wangen verbleiben mindestens 1,66 m bis zur Fahrbahn. Am schmalsten modellierten Querschnitt bei konstantem lokalem X beträgt die Fahrbahnbreite 4,235 m. Straßenverkehr, seitliche Übergänge und genaue Trassierung müssen im Spiel geprüft werden. Der rückwärtige Nachbar in t022 schneidet weiterhin den Bereich des Turmflügels. Die Wanddreiecke 318 und 319 des Materials Sonderbau sind in kachelprobe.json markiert. Der Nachbarbau blieb erhalten.
5. Die Laufhöhe im Hof beträgt in Weltkoordinaten 1,180 m, die Gehweghöhe vor dem Antritt 0,340 m. Das alte Höhenraster ist dafür ungeeignet. Die Stufenhöhen und Weltkoordinaten sind in hoehenprofil.json enthalten. Für die Spielfigur einen eigenen Höhenverlauf über der Treppe auswerten. Die bestehenden Gebäude- und Türregeln haben Vorrang. Die Sperrflächen für Gitter und Wangen ergänzen. Die Toröffnung und die Hofwege bleiben passierbar. Der Gebäudeumriss ist eine grobe Außensperre für die Fassung ohne Innenzugang.

## Nachweise und Grenzen

- 22 der 23 bisherigen GLB-Dateien sind bytegleich. Die Änderung an hof.glb betrifft die Dreiecksaufteilung und die zugehörigen Normalen, Tangenten und UV-Daten. Die vier zusätzlichen Module haben zusammen 36.394 Dreiecke.
- Die drei Lichtstimmungen sind aus der eigenständigen Three.js-Szene gerendert. Der Vergleich 05 blendet die Ergänzungen aus und setzt die ebene Vorschaufläche wieder ein. Die korrigierte Hofkante bleibt in diesem Vergleich aktiv. Die Aufnahmen zeigen das Schulmodell ohne die umliegende Stadt.
- 5.280 senkrechte Strahlproben über 2,70 m Breite ergaben lückenlosen Trittgrund. Die Prüfung umfasst 2,05 m Kopffreiheit. An der Podestkante wurde beidseits mit 1,5 cm Abstand an 40 Stellen gemessen. Die sechs Wege im Hof sind zusätzlich gegen die exportierte Geometrie geprüft.
- 27 GLB-Module bestanden den Khronos-Validator ohne Fehler oder Warnungen. Der Betrachter lädt 26 Module und lässt die Turnhalle aus. Der lokale Dateidialog und die Kamerafahrt wurden im Chromium-Browser mit Three.js r128 geprüft. Blender 4.3.2 öffnet die Datei mit 27 Objekten und 192 eingebetteten Bildern.
- Die Kachelprüfung nutzt t000, t022, t023 und t028 sowie zwei Höhenraster des Projekts. Sie vergleicht Grundrisse und ausgewählte Dreiecke. Ein Test der echten Spielphysik und der Bildrate im Spiel steht aus. Keine öffentliche Veröffentlichung und keine Änderung am Spielcode.
