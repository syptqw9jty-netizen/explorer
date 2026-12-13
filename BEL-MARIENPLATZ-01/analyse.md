# Marienplatz 4 bis Rathausplatz 2 · Stand 1933

**Die Bank gehört an den Übergang zum Rathausplatz.** Die Adresse lautet Rathausplatz 14. Sie folgte dort Mitte der 1920er Jahre dem Hessischen Bankverein im früheren Hotel Gerbaulet. Der Eckturm mit geschweifter Haube ist im Platzbild neben der Sparkasse zu sehen. Für die Bank ist ein Schaufenster mit Buch- oder Hutverkauf nicht belegt. Die Städtische Sparkasse ist unter Marienplatz 2 **und** 2a eingetragen. Ihr Vorderbau von 1927/28 steht rechts von Heising. Die Gegenreihe mit den ungeraden Hausnummern liegt außerhalb dieses Plans.

## Korrektur der Lageprobe für v13-122

- Die sichtbare Bank ist Knoten 0 „Rathausplatz 14“ in `v/m/platzring.glb`, Material 28 „COMMERZ- UND PRIVATBANK“. Der Mittelpunkt der Schrift liegt etwa bei Welt-X/Z 445,27 / −200,71. Die anschließenden Knoten 1–6 sind die geraden Nummern 12 bis 2. `ringLaden` setzt den Ring auf 528,01 / 0,16 / −167,42. Die ersten sieben Grundrisse sind in `RING` enthalten.
- Die oft genannten 9,19 m bzw. 83,24 m² stammen von der **älteren t023-Hülle**. Ihre Front läuft lokal von 10,952 / 3,302 bis 23,013 / 0,165. Mit der Sparkasse überlappen sich am sichtbaren Bankgrundriss `RING[0]` rechnerisch **33,44 m²**. Dieser Wert vergleicht den rechteckigen Sparkassenkörper mit der Spielfläche der Bank. Vorsprünge bleiben gesondert zu prüfen.
- Der Bestandsbau zeigt vier Hauptgeschosse und eine flache Ecke. Im Vorkriegsbild sind am Turm EG und zwei Obergeschosse sowie eine kurze Fensterzone unter der Haube erkennbar. Hohmann beschreibt für Nr. 12 Rundbogenöffnungen. Diese Abweichungen bleiben auch nach einer Verschiebung bestehen.

## Einbauvorschlag · keine historischen Katastermaße

1. Haus 4, Haus 2 und die 10,72 m breite Sparkassenfront bleiben am Bezugspunkt MP2. Vor dem Zusammenfassen der Meshes die vollständige Bank samt Schildern, Dach und Waren **10,00 m parallel zur Rathausplatzzeile** versetzen. Weltversatz +9,764 / 0 / −2,159 m. Der errechnete Grundriss schneidet die Sparkasse dann mit 0 m². Die kleinste lokale X-Koordinate aller Bankvertices beträgt danach 19,16 m. Die rechte Wand der Sparkasse endet bei 17,01 m. Das ist eine horizontale Reserve, keine geprüfte Gehwegbreite.
2. Für den Anschluss Nr. 12 bis 2 verteilt der Plan die fehlenden 10 m auf sechs Parzellen. Der äußere Eckpunkt von Nr. 2 bleibt stehen. Je Front ca. 1,67 m aus freien Wandfeldern oder Parzellentiefen neu entwickeln. Öffnungsbreiten, Ladeninventar, Achsen und Schrift erhalten. Kein pauschales Skalieren. Wo keine freie Breite vorhanden ist, Zeile neu stellen. Alle Maße in der CSV und den Polygonen sind Modellwerte. Für Nr. 12 bis 2 sind die Geschosse aus den oberen Fensterreihen des vorhandenen Modells gezählt.
3. Alte Hülle und Restfenster in t023 getrennt behandeln. `MP2.frei` reicht zurzeit bis lokal X 23,30 und würde in der vorgeschlagenen Bank einen Laufweg freigeben. Die Freigabe und das Hofpflaster an der neuen Gebäudegrenze beschneiden. Den alten Schnitt davon trennen. `RING`, dessen Begrenzungsrahmen, `RFREI`, Sperrflächen, Straßenbelag und Figurenwege der neuen Lage nachführen. Bei gleicher Bodenhöhe Schwellen prüfen.
4. Rechts von 2a den Hofzugang und die seitliche Tür ablaufen. Eingänge, Geschäftsauslagen und Figurenstopps bei Tag und Dämmerung prüfen. Die öffentlich begehbaren Räume von Steinberg & Grünebaum gegenüber (Rathausplatz 7), deren Auftrag und der Straßenbahnweg sind unverändert zu lassen. Ein begehbarer Banksaal ist im untersuchten Knoten nicht nachgewiesen. Probe aus den vier Kameras von R4 wiederholen.

## Quellen

- A · [Einwohnerbuch Paderborn 1933/34, S. 63, Marienplatz](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=35)
- B · [Ebenda, S. 75, Rathausplatz](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=41)
- C · [Rainer Decker, Geschichte des Hauses Rathausplatz 14, S. 26–27 und S. 21 zur Nachbarschaft](https://digital.ub.uni-paderborn.de/download/pdf/6219476.pdf#page=29)
- D · [Klaus Hohmann, Rathausplatz, S. 20–21](https://www.klaus-hohmann-paderborn.de/_files/ugd/7da78a_bc6379f48bf140228b1710a474f635a6.pdf?index=true#page=21)
- E · [Stadt Paderborn, Marienplatz und Rathaus, Blatt 7](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=7)
- F · [Platzfoto mit sichtbarem Bankturm und Schriftband](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/09cf16f0-247c-47cd-86d0-8504fbcb7f99/l0,t0,w805,h520/image.jpg)
- G · [Zweite Schrägansicht, Anschluss an die Sparkasse](https://werkstaetten-bernard-stadler.de/wp-content/uploads/go-x/u/2d18b5ee-985d-4d61-9c40-ec831fac6321/l0,t0,w1637,h1034/image.jpg)
- H · [Bildsammlung K. J. Rhode, Marienplatz](https://werkstaetten-bernard-stadler.de/marienplatz/)
- I · [Spiel v13-122, Grundrisse und Platzring](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/westerntor.html#L1269-L1302)
- J · [GLB des Platzrings · geprüft nach Git-Blob cd4b49b220f13f78167fc773c16b2c908350c791](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/v/m/platzring.glb)
- K · [Feste Kameras der vierten Runde](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/pruef/r4-marienplatz-zeile.jpg)
- L · [MP2 und Freifläche](https://github.com/syptqw9jty-netizen/explorer/blob/9c29ff392dd8374e522d509562fa0382ba59ea44/daemmerungsrand/westerntor.html#L1324-L1357)

Die Register nennen Eigentümer und Bewohner. Eine Berufsbezeichnung allein belegt kein Ladenschild. Die Fotos dienen der Form- und Reihenfolgeprüfung und sind nicht taggenau auf März 1933 datiert.
