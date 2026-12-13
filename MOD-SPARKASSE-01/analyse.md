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

1. **Nur im separaten Modelltest** mit MOD-HEISING-01 als Ursprung und gleichem Drehwinkel aufstellen. Die Sparkasse steht lokal bei X +11,65 m, Y 0, Z −0,018 m. Die Wand ist 10,72 m breit. Das GLB enthält zusätzlich die schmale Anschlussfuge und die Vorsprünge. Der Knoten Anschluss_Heising lässt sich für eine eigene Baunaht ausblenden.
2. **Konflikt im Spielstand v13-119.** Auf Basis der bisherigen Heising-Mitte in t012 liegt die Fassadenmitte rechnerisch bei X 436,922 / Z −207,121. An dieser Position würde die Sparkasse den Nachbarbau überdecken. In t023 beginnt der linke Rand des Nachbarbaus bereits bei lokal X 7,82 m, die Sparkasse reicht bis X 17,01 m. Ihr angenommener Grundriss schneidet die projizierte Hülle der Commerz- und Privatbank um ca. 83 m². Die reale feste Kamera zeigt hier eine Gasse und einen seitlichen Eingang. Beide erhalten.
3. **Zweite Probe.** 10 m Versatz der gesamten Zeile nach links würde die Bank freihalten, überdeckt aber den diagonal verlaufenden Fahrweg in t000. Auch diese Variante ist verworfen. Vor dem Einbau den Block als Ganzes mit Straßen und Spielzugängen abgleichen. Fensterteilung und Bogenbreite beim Anpassen erhalten.
4. **Licht und Test.** Bereits modellierte Leisten, keine zusätzlichen Rahmen. MP2A_Scheibe und MP2A_Opalglas besitzen Tag- und Abendwerte in den Materialextras. Die Schrift ist als eigener Knoten schaltbar. In der Vorschau kommen externe Leuchten und ein separater Boden hinzu. Browserwerte und Kameras stehen in karte.json. Keine Änderung der Spielwelt.

## Zuordnung Runde 3

**MOD-LEITBAU-02** verwendet dieselben Dateien wie MOD-SPARKASSE-01. In v13-120 übernimmt MP2 den aus t012 ermittelten Anker von Haus Heising. Die Referenzfront reicht in X/Z von 419,445 / −208,548 bis 431,174 / −207,578. Die anschließende Sparkassenfront von 431,580 / −207,563 bis 442,264 / −206,679 ist aus dem Maßvorschlag im Fotovergleich abgeleitet. Ein eigener gesicherter Gebäudeumriss für die Sparkasse fehlt in der Kachel. t000, t012 und t023 haben in v13-120 denselben Inhalt wie in der ersten Probe. Der oben beschriebene Konflikt besteht fort. Die rechnerischen Frontpunkte sind keine Freigabe zur Platzierung.

## Flächenvergleich für den Einbau

[Maßstäbliche Lageprobe mit zwei Stellungen der Zeile](lage.jpg). Lokale X-Achse parallel zur Front von Heising, positive Z-Achse zum Platz. Grundrisse als Wandrechtecke ohne Dachüberstand, Erker, Markisen und Anschlussfugen. Die blaue Fläche umfasst die projizierte konvexe Hülle des Bankkörpers aus „Putz grau“ in t023. Die Fahrwegflächen stammen aus dem Material „Fahrweg“ in t000. Gemessen wurde jeweils der Flächenschnitt in der XZ-Ebene. Die Kollisionsdaten und die tatsächlich befahrenen Wege können davon abweichen.

| Versatz der Zeile | Sparkasse auf Bank | Nr. 4 auf Fahrweg | Nr. 2 auf Fahrweg | Nr. 2a auf Fahrweg |
|---|---:|---:|---:|---:|
| kein Versatz | 83,24 m² | 79,09 m² | 21,54 m² | 0 m² |
| 9,19 m links | 0 m² | 36,54 m² | 98,06 m² | 5,23 m² |
| 10 m links | 0 m² | 33,07 m² | 100,77 m² | 8,95 m² |

Der linke Rand der Bank liegt bei X 7,820 m. Das vorgeschlagene Vorderhaus der Sparkasse reicht von X 6,29 bis 17,01 m. Um die beiden projizierten Wandkörper bei festem Winkel und gleicher Bauflucht gerade zu trennen, müsste die Zeile rund 9,19 m nach links. Dann bliebe am engsten Punkt kein Durchgang. Zuerst die Lage der Bank und der benutzten Zugänge abgleichen. Heising 02 lässt sich unabhängig davon am vorhandenen Anker prüfen.
