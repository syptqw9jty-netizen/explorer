# Dom zu Paderborn · Paradiesportal

Die Lieferung bildet die innere Südwandöffnung am Ende der Vorhalle als geschlossene Nahansicht ab. Die bereits gelieferte Doppelarkade steht weiter südlich. Der Test zeigt beide Teile zusammen mit der Domhülle und dem Westbau. Der Einbau ins Spiel ist offen.

## Welcher Zustand?

- [A. Ludorff, Die Bau- und Kunstdenkmäler des Kreises Paderborn, 1899, Tafel 32, Südportal und Details](https://digital.ub.uni-paderborn.de/ihd/content/pageview/429734). Die obere Aufnahme zeigt zwei Kleeblattöffnungen, die mittlere Figur über dem Trumeau, die gestaffelten seitlichen Figuren und drei breite Archivolten mit wiederkehrenden kleinen Reliefs. Auf den Holzflügeln erscheinen je ein Ringgriff und zwei markante lange Querbänder. Diese Anordnung bestimmt die Rekonstruktion.
- [Vergleichsaufnahme 2024](https://commons.wikimedia.org/wiki/File:Paderborn_Dom_asv2024-05_img03.jpg). Die farbige Ansicht hilft bei der räumlichen Trennung von Diensten, Baldachinen, Figuren, Türreliefs und Bogenprofilen. Die zusätzlichen Bänder und das heutige Türzubehör wurden nicht übernommen.
- [Stadt Paderborn, Die Pilgerherberge im Dom zu Paderborn](https://www.paderborn.de/microsite/naturkundemuseum/download/Pilgerherberge_im_Dom_zu_Paderborn.pdf). Lage des Zugangs in der verkürzten Vorhalle und seitlicher Achsversatz. [Überblick zum Figurenprogramm](https://de.wikipedia.org/wiki/Paderborner_Dom#Paradiesvorhalle_und_Paradiesportal).

Für 1933 wird der ältere fotografierte Aufbau angenommen. Kein gesicherter Farbbefund und kein exaktes Aufmaß aus diesem Jahr. Bogenradien, Tiefenstaffel, Steinfarben, Holzhelligkeit, Plattenstöße, Sockel, heller Wandanschluss und Versatz um 40 cm nach Osten sind Vorschläge. Die acht Gewändefiguren, Maria mit Kind, die beiden hölzernen Bischofsfiguren und Engel sind vereinfachte räumliche Lesarten. Gesichter, Gewandfalten, Hände, Attribute, Kreuz, Blattwerk und Baldachine sind abstrahiert. Keine Behauptung einer exakten Kopie der Skulpturen oder ihrer Fassung.

## Einbau bei Claude

1. Unveränderte Weltmatrix zu dom.glb und dom_paradies.glb. Die Einheit ist ein Meter. Der Anker in der Karte dient zur Kontrolle. Keine zusätzliche Verschiebung.
2. Die alten Türplatten und Gewändeteile ragen nach vorn. Nur für den in der Karte genannten Blob wurden in der Testkopie von Mesh 0 die letzten 21 Dreiecke von Primitive 0, die letzten 153 von Primitive 1 sowie Primitive 8 und 9 ausgeblendet. Zusammen 219 Dreiecke. Alle Indizes zählen ab null. Bei anderer Basis neu bestimmen. Keine veränderte Hülle im Paket.
3. Der helle Wandabschluss überdeckt den alten Sockel lokal. Den Wanddurchbruch, die beweglichen Türflügel und eine Fortsetzung des Bodens erst mit dem Innenraum abstimmen. Kollision vor den geschlossenen Flügeln halten, Figurenwege im Vorraum enden lassen. Der südliche Mittelpfeiler der Vorhalle bleibt separat zu sperren.
4. Nur in der Nahstufe um die Vorhalle laden. Bei anderer Detailstufe den bisherigen Eingang sichtbar lassen. Kein gesondertes Fernmodell. Mobil bis zur Messung deaktiviert lassen.

## Prüfung

Die linke Spalte von vergleich.jpg zeigt den bisherigen Eingang, rechts dieselben Kameras mit dem neuen Portal. Für die Endfassung wurden Wandanschluss und Holztöne nach dem ersten Test überarbeitet. Tag und Abend verwenden die Spiellichtparameter im lokalen Three.js-r128-Test mit einer Sonne und Himmelslicht ohne GI. Die Studioansicht dient der Geometrieprüfung. Kein zusätzliches Licht im GLB. Die AO wurde mit der gefilterten Hülle und der aufbereiteten Vorhalle als Verdeckern berechnet. Für die gekachelten Oberflächen liegt der Rotkanal in einer eigenen AO-Karte auf UV1, die Rauheit bleibt auf UV0.

Die Dreiecksgrenzen aller vier Testmodelle schneiden keine der vier in der Karte genannten Wegboxen. Die kurzen Boxen enden vor den Holzreliefs. Keine Aussage zu einer durchgehenden Spielfigurroute, zur Physik, zum Gelände außerhalb der Halle oder zur Bildrate auf dem Handy. Keine Änderung an main.
