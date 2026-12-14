# Theodorianum in Paderborn · Modellfassung 05

## Die Wege zu den fünf Hofeingängen

Im Vorgängermodell unterbrach der Sockel einen Weg, und ein schmaler Rasenkeil trennte ihn von der Verzweigung. Die neue Fassung führt die Wege am Denkmal vorbei. Die Tormitte am Kamp und die Antritte der fünf Treppen bestimmen den Verlauf. Die Verzweigung liegt auf der Achse des Hauptportals. Von dort führen zwei Diagonalen zu den Treppentürmen und ein weiterer Weg zum gemeinsamen Vorplatz von Uhrturm und Querflügel.

Die Madonnenfigur steht unverändert bei X 4,30 und Z 16,60 Metern. Eine quadratische Steinfläche von 3,40 Metern Seitenlänge fasst den Sockel ein. Bis zur nächsten Außenkante des Rasens bleiben mindestens 1,87 Meter. Aus neun kleinen und zum Teil keilförmigen Feldern wurden sechs zusammenhängende Rasenflächen mit abgerundeten Ecken. Der zusätzliche Pflasterkreis in der Verzweigung entfällt.

Die Hofaufnahme der Festschrift von 1912 (Q01, Bildtafel 118) zeigt Teile des Rasenfeldes hinter der Madonna, die steinerne Einfassung, die Diagonalen und den Hauptzugang. Die Grenzen des vorderen Hofteils liegen zum Teil außerhalb des Bildes. Die Zahl der Beete, ihr Zuschnitt, die Torbreite und die Detailmaße sind eine Rekonstruktion für das Zieljahr 1933.

## Überprüfung und Einbau

Im Betrachter zeigen „Draufsicht“, „Vom Kamp“, „Hofwege“ und „Madonnenbeet“ die Änderungen. Die Vergleichsbilder der Fassungen 04 und 05 verwenden dieselbe Kamera und dasselbe Licht. Die Bäume sind in beiden Draufsichten ausgeblendet. Die Baumscheiben bleiben sichtbar.

Die Grundrisse der Rasenfelder und die vorgeschlagenen Laufwege stehen in `hofwege.json`. Im Modell bleiben auf dem Hauptweg zwischen den Begrenzungen mindestens 2,43 Meter frei und auf den schmalsten Seitenwegen mindestens 1,85 Meter. Diese Werte betreffen Beetkanten, Sockel, Baumöffnungen und Torpfeiler. Bei der separaten Prüfung gegen die Außenmodule blieben alle fünf Mittellinien bis vor die Treppen frei. Die Prüfung umfasst die modellierten Dreiecke zwischen 10,5 Zentimetern und 2,05 Metern Höhe. Details stehen in `wegprobe.json`. Sie beschreibt die Modellgeometrie. Die Kollision und die Wegfindung innerhalb der Stadt sind offen.

Für den Wechsel von Version 04 zur neuen Geometrie werden `hof.glb`, `hofdetails.glb` und `madonna.glb` gemeinsam ausgetauscht. Die Madonna behält ihre Position und erhält neu berechnete Kontaktschatten. Die anderen 20 GLB-Dateien sind identisch mit Version 04. Alle Module teilen denselben Ursprung. Die vollständige Lieferung enthält zusätzlich die neu erzeugte Blender-Datei, den aktualisierten Betrachter, Fotos des 3D-Modells und die Bauquellen.

## Grundlagen der Rekonstruktion


Zieljahr ist 1933. Für die Anordnung der Bauteile wurden die Fotografien und Grundrisse der Festschrift von 1912 mit zwei als 1930 katalogisierten Ansichten verglichen. Ein vollständiges Aufmaß von 1933 liegt nicht vor. Die verwendeten Quellen sind in [quellen/quellen.csv](quellen/quellen.csv) aufgelistet.

### Gebäude und Skulpturen aus Fassung 04

Die Giebel zur Hofseite und zum Kamp haben jetzt geschlossene Seitenwangen und verlängerte Dachflächen. Die Walmdächer erhalten eine Untersicht und Kantenprofile. Weitere Mauerstücke schließen die Anschlüsse zwischen den Flügeln. Die Nebentür an der Stirnseite des Querflügels hat ein geschlossenes Blatt mit Stufen erhalten. In den schräg begrenzten Klassenzimmern liegen Tafeln und Podeste weiter innen. Das separate Modul für die Haupttür lässt sich im Betrachter ausblenden.

Die elf Wandfiguren tragen unterschiedliche Gewänder und Attribute. Die Stifterfigur über dem Hauptportal trägt Mitra und Krummstab. Gesichter, Bartlocken, Hände, Bücher, Körperhaltung und Falten sind räumlich ausgearbeitet. Q07 zeigt die Gestalt des Portals. Nach Q11 wurden die Fassadennischen 1912 zum Jubiläum der Schule mit Figuren ausgestattet. Zum Programm gehörten Allegorien sowie geistliche und weltliche Persönlichkeiten. Die einzelnen Gesichtszüge, Gesten und die Zuordnung der Attribute zu den Figuren sind freie Annäherungen. Das Schriftfeld und das Wappen bleiben ohne spekulative Inschrift oder Binnenzeichnung.

### Standort der Madonna

Die Stiftung Denkmalschutz nennt 1954 als Beginn des Standorts am Kamp (Q09). Der historische Bericht (Q10) nennt den älteren Platz auf dem Schulhof sowie vier Engel mit Röhrchen. Das Modell zeigt eine Madonna mit Kind und vier vereinfachten Engelköpfen am Sockel. Wasserbetrieb für 1933 ist nicht belegt. Ausrichtung zum Kamp, Krone, Zepter, Gewand, Patina, Höhe und Sockelprofile sind ergänzt.

Für die alte Position dient die gesamte reproduzierte Bildtafel 118 aus Q01 als Bezug. Über 23 Passpunkte an Fensterachsen, Gebäudeecken und Gesimsen wurde eine perspektivische Kamera mit getrennten horizontalen und vertikalen Brennweiten an die Modellkoordinaten angepasst. Die Wurzel des mittleren quadratischen Fehlers beträgt rund acht Pixel pro Bildkoordinate. Danach wurden Sockelfuß und Wegekreuzung auf die Bodenebene zurückprojiziert. Das Skript `bauquelle/hofposition.py` enthält die Messpunkte und benötigt SciPy und NumPy.

| Punkt im lokalen System | Fassung 03, X / Z in m | Fassung 05, X / Z in m |
| --- | --- | --- |
| Sockelmitte | 1,62 / 18,86 | 4,30 / 16,60 |
| Wegekreuzung | 7,21 / 18,86 | 11,40 / 18,83 |

Gegenüber Fassung 03 ist der Standort der Madonna um rund 3,5 Meter verschoben. Die aus dem Foto geschätzte Wegekreuzung bei 11,44 / 18,58 m wurde in Fassung 05 um rund 25 Zentimeter auf die Portalachse gelegt. Schon eine um vier Pixel geänderte Auswahl des Sockelfußes verschiebt den geschätzten X-Wert um rund 0,6 Meter. Unsicherheiten des Grundrisses, der Perspektive und mögliche Veränderungen zwischen Aufnahme und Zieljahr kommen hinzu. Das Ergebnis ist eine Annäherung. Der Platz vor dem Portal bleibt frei. Die Platteneinfassung um den Sockel, Entwässerungsrinnen, Baumscheiben, die genaue Ausformung der sechs Rasenfelder sowie Laub und Grasbüschel sind gestalterische Ergänzungen.

### Rundumprüfung

Die Vorschauen sind Aufnahmen der ausgelieferten 3D-Geometrie. Die zwölf Blickrichtungen im Rundumbild sind um jeweils 30° versetzt. Der Betrachter bietet zusätzliche Nahansichten an den Giebeln und der rückseitigen Tür. Für die geometrische Stichprobe wurden die Außenmodule mit eingebauten Scheiben und Türen ohne Möbel geladen. Alle 257.288 horizontalen Messstrahlen und 77.999 Dachproben haben die Geometrie im vorgesehenen Bereich getroffen. Die Maschenweite liegt bei etwa zwölf bis dreizehn Zentimetern. Das prüft größere, durchgehende Öffnungen. Haarfeine Spalten, ein durchgehend wasserdichtes Netz und Kollisionen lassen sich daraus nicht ableiten. Einzelheiten stehen in `huellprobe.json` und `bauquelle/huellprobe.py`. Letzteres benötigt zusätzlich Shapely 2, Trimesh und Embreex.


## Das Modell ansehen

Nach dem Entpacken im Ordner MOD-THEODORIANUM-05 mit Python 3 den Befehl `python3 start_preview.py` ausführen. Der Betrachter läuft auf dem eigenen Rechner und enthält seine Abhängigkeiten. Die Schaltfläche „Hof frontal“ zeigt die Ansicht der Bildtafel ohne die ergänzten Bäume. „Überblick“ zeigt den Bau von schräg oben. In der Portalansicht blendet „Tür ausblenden“ beide Türflügel aus. Mit Maus oder Touch kann man sich umsehen. In der freien Ansicht bewegen W, A, S, D sowie Q und E die Kamera. Esc löst den Mauszeiger.

Die Kameras „Hof frontal“, „Überblick“, „Geschosse“ und „Studio“ sind als erhöhte Architekturansichten angelegt. Für die Nahaufnahmen von Figuren und Dachanschlüssen sind erhöhte Kameras gesetzt. Die Kameras auf Augenhöhe stehen in 1,66 bis 1,70 Metern Höhe. Die neutral beleuchteten Aufnahmen dienen dem Vergleich. Tag und Abend verwenden die Lichtwerte der bisherigen Prüfszene mit einer Richtungslichtquelle und Himmelslicht. Es wurden keine zusätzlichen Punktlichter gesetzt. Der graue Boden außerhalb des Grundstücks und der Himmel dienen als Hintergrund des Betrachters.

## Was aus den Aufnahmen hervorgeht

| Bauteil | Bild- und Planbefund | Ergänzungen im Modell |
| --- | --- | --- |
| Hoffassade | Q01, PDF-Bildtafel 118, zeigt je vier Fensterpaare zwischen den vorspringenden Treppentürmen. Sieben Figuren gliedern die mittlere Fassade. Oberhalb der zwei Figuren im ersten Obergeschoss steigt das Gesims stufenartig an. | Die Achsen, das Portal und der Giebel wurden gemeinsam verschoben. Die Glasflächen sitzen zurück. Sprossen und Teilung orientieren sich an der Abbildung. |
| Portal | Auf Q07 sind Rundbogen, dunkle Flügel, Nische, Figur und der stark gegliederte obere Abschluss zu erkennen. | Einzelne Steine des Bogens, Säulenprofile und Voluten sind modelliert. Die beiden Türblätter mit Füllungen und Ringgriffen sind rekonstruiert. Die Schriftfläche und das Schild bleiben ohne erfundene Beschriftung oder Wappenzeichnung. |
| Türme und Dach | Q01, PDF-Bildtafeln 110 und 118, zeigen gestufte Hauben, Uhr, Laterne, Schornsteine und zwei kleine Dachöffnungen. | Geschwungene Profile, Ecksteine und kleine Fenster wurden nach den Ansichten angenähert. Die Zeigerstellung hat keine historische Aussage. Gaubenmaße und rückwärtige Dächer bleiben unsicher. |
| Schulplatz | Auf Q01 sind diagonale Wege, Pflanzfelder und ein hoher Figurensockel zu sehen. Q06 zeigt eine Einfriedung mit Mauerpfeilern und Bäumen. Q02 gibt den Knick zum Kamp vor. | Die Aufteilung der Beete, das Pflaster, die genaue Torbreite und die Position der drei Bäume sind Vorschläge. Der Winterzustand ist für die Spielszene gewählt. |
| Materialien | Dunklere Einfassungen, heller Putz und helle Sprossen sind auf den historischen Ansichten unterscheidbar. | Farbtöne, Werkstein, Holzart, Metalldetails, die Stärke der Verwitterung und die Zahl der Außenstufen sind Schätzungen. Die Skulpturen sind im Umriss und in den Gewandfalten angenähert. |

Die Hofaufnahme von 1912 liefert das vollständigste Fassadenbild. Der Fortbestand aller Einzelheiten bis 1933 ist offen. Die Fotos aus dem Jahr 1930 sind klein und zeigen nur Ausschnitte. Sie wurden als Vergleich verwendet. Die historischen Scans sind nicht als Texturen eingebaut.

## Innenräume und Grenzen

Die bisherige Raumordnung mit 18 Klassenräumen, drei Schulgeschossen, Bibliothek, Aula, Fachräumen und vier Treppenkernen bleibt erhalten. Am Turm folgen die Deckenränder jetzt der schrägen Außenwand. Im Erdgeschoss wurde die Vertäfelung an der neuen Position des Haupteingangs ausgespart. Die Möbel sind Vorschläge. Der Ausbau der Turnhalle ist hypothetisch und separat beigelegt. Keller, Marktkirche und Räume der Theologischen Fakultät sind nicht enthalten.

## Übergabe für den Einbau

Alle Module haben denselben Ursprung nahe dem Turm. Die Einheit ist ein Meter, +Y zeigt nach oben, +Z zum Kamp. Die alte Fassung am selben Ort ersetzen. Die in lageprobe.json eingetragenen Punkte sind ein Vorschlag. Die Lage, die Straßenhöhe und die Anschlüsse an die Nachbargebäude müssen im Stadtmodell geprüft werden.

- Zur vollständigen Fassade gehören aussen, rueckfassaden, fenster_hof, fenster_rueck, werkdetails, dach, anschluesse, portal, plastik, figuren_mitte, figuren_turm, stifter und fluegel. Das Modul fluegel kann für den offenen Durchgang ausgeblendet werden. Die anderen Türblätter sind statisch.
- Hof, Gitter und die optionalen Bäume liegen in hof.glb, hofdetails.glb, madonna.glb, gitter.glb und baumreihe.glb. Die Öffnung zur Straße und die Baumstandorte beim Einpassen prüfen.
- erdgeschoss, erstes_og, zweites_og und treppen nach Bedarf laden. nebenbauten ist im Betrachter standardmäßig deaktiviert. Der Betrachter zeigt für die Sichtkontrolle auch alle Schulgeschosse gleichzeitig.
- Alle GLBs enthalten ihre Texturen. Die zweite UV-Karte für gebackene Kontaktschatten muss erhalten bleiben. Am Außenbau sind ausgewählte Rauheitskarten als Grünkanal der Materialtextur eingebettet. Die vollständigen Quellkarten liegen unter texturen. Die originalen Schattenkarten sind im Ordner texturen enthalten. Die Kontaktverschattung liegt im GLB je nach Detailgrad bei 512, 1024 oder 2048 Pixeln. Der Betrachter verwendet identische Materialkarten mehrfach.

Der Test mit Chromium und Three.js r128 prüft das Laden, die Ansichten und den Wechsel der sichtbaren Module. Das Modell wurde nicht in die laufende Stadt eingebaut. Kollision, Wegfindung, Geländeanpassung, Türanimation und der Betrieb auf einem echten iPhone wurden nicht geprüft.

## Bearbeitbare Quellen

Theodorianum_1933.blend enthält alle 23 Module und die zugehörigen gepackten Texturen. Die Quelldateien unter bauquelle sind für Python 3 mit NumPy, Shapely ab 2.1, Pillow, DejaVu Serif und Blender 4.3.2 ausgelegt. Die Skripte in einer Kopie des entpackten Ordners in dieser Reihenfolge aufrufen.

```
python3 bauquelle/build_theo.py
blender -b --python-exit-code 1 --python bauquelle/bake_ao.py
python3 bauquelle/compact.py
python3 bauquelle/ao_pack.py
python3 bauquelle/add_tangents.py
python3 bauquelle/compact_normals.py\npython3 bauquelle/rauheit.py\npython3 bauquelle/speicher.py
blender -b --python-exit-code 1 --python bauquelle/assemble_blend.py
```

Der Neuaufbau übernimmt treppen.glb und nebenbauten.glb aus der Lieferung. Die übrigen 21 GLBs werden neu erzeugt. Die Rohdateien mit der Endung _roh.glb sind Zwischenergebnisse. Die Prüfdaten und Bilder beziehen sich auf die gelieferten Dateien. Bei einem Neuaufbau können die gebackenen Schatten leicht abweichen.
