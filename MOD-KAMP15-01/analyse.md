# Kamp 15 · Schuhmacher Störmann

## Quellen

[Einwohnerbuch 1933/34, Blatt 25, Straßenverzeichnis](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf#page=25) führt unter 15 den Schuhmachermeister Störmann. [Westfalenhöfe, Hofstelle 64](https://pb.westfalenhoefe.de/doku.php?id=wiki:paderborn_paderborn_stadt_0064) zeigt die schräg angeschnittene Straßenfront nach Nordwesten und zwei Luftbilder der 1930er. Die Jahreszahl des Straßenbilds innerhalb des Jahrzehnts bleibt offen. Der Eigentümervermerk von 1897 wurde nicht auf 1933 übertragen.

Im Bild erkennbar sind die helle Front unter einer dunkleren oberen Zone, zwei engere Fenster links und eine abgesetzte Öffnung rechts sowie eine helle Markise. Das Modell deutet den oberen Streifen als niedriges zweites Obergeschoss und die Dachkante als Traufe. Im Anschnitt bleibt die Grenze zum rechten Nachbarn unsicher. Der Hof, Dachwinkel und Schlot sind Annahmen. Die Werkstattnutzung legt Schuhe nahe. Schaufensterbreite, zurückgesetzte Haustür, 19 Paar in drei Reihen, Kartons und Licht sind ein Vorschlag. Kein lesbares Firmenschild, daher keine Beschriftung.

[Kamp 13](https://pb.westfalenhoefe.de/doku.php?id=wiki:paderborn_paderborn_stadt_0063) bleibt offen. Die Schrägluftbilder lassen die Ladenzone nicht erkennen. Als Nächstes gezielt die benachbarte Straßenansicht in voller Breite sowie das Bildarchiv des Stadtarchivs nach einer Ansicht vom Hotel zum weißen Schwan Richtung Rathaus prüfen.

## Einbau und Konflikte

Maßstab und Mitte aus P04/KAM15. Der vorgeschlagene Baukörper misst 5,54 × 8,23 m im Grundriss. Seine Front hat im Register rund 1,57 m Abstand zum rechten Frontende von Nr. 13 und 3,70 m zum linken Frontende von Nr. 17. Diese Abstände belegen keine historischen Gassen. Vor Einbau die ganze Zeile anhand der Parzellen ausrichten. Den Registerplatzhalter nicht doppelt aktivieren. Der Mittelpunkt liegt innerhalb der Rathaus-Sperre von gkGeschuetzt.

Die 2D-Prüfung der Wandfläche gegen die projizierten Mesh-Dreiecke von t022 zeigt im rückwärtigen Bereich Überschneidungen ab ca. 4,74 m Tiefe rechts und 5,50 m links. t023 ohne Treffer. Vor Nutzung mit Claude die zwei hinteren Baukörper in t022 und ihre Kollisionsflächen abgleichen. Dachüberstände zusätzlich prüfen. Bodenhöhe +0,16 m als Vorschlag, Stufe bis 0,27 m vor der Wand. Unterkante Markise lokal 2,344 m. Durchgang davor und Figurenwege prüfen. Keine begehbare Innenwelt.

## Abnahme

Khronos Validator ohne Fehler oder Warnungen. Three.js r128 in Chromium mit SwiftShader, feste Kamera bei Tag und Abend, Studiobild und Nahansicht. Testebene ohne Nachbarobjekte, keine GI oder Punktlichter. Für den Wechsel die Materialwerte aus abend_emissive_linear und tag_emissive_linear lesen. AO auf UV1 für deckende Materialien, Glas ausgenommen. Zahlen in karte.json. Keine Prüfung im vollständigen Spiel oder auf Mobilgeräten.
