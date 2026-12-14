# Paderborner Dom · Studie 03 · Teillieferung

Innenraum, Glocken und Westturm, Kernbau und Süd-Details. Die Bereiche jeweils einzeln über die in karte.json angegebenen Pfade laden. Das optionale Lademodul Szenen.mjs gehört zur Modellstudie. 

Die Außenstudie ist nur in Teilen verfügbar. Die Ansicht turm nutzt 27 GLBs für den Westturm unter anderem mit Helm, Treppen und Uhr. Die GLBs für die vier Schallwände sind bereits in glocken enthalten. Szenen einzeln anzeigen. Die Gruppe kern enthält bereits den Westturm. Die Gruppe sued_details enthält sieben separate Aufsätze für Fenster und Pfeiler. Sie ist ohne die südliche Bestandsfassade unvollständig und nur zur Weiterbearbeitung vorgesehen. Die Außenaufnahmen und deren Laufwerte beziehen sich nur auf das Quellpaket. Für die neu getrennten Außengruppen wurde kein eigener Browserdurchgang durchgeführt. Die Bildvergleiche und Angaben zur Gesamtzahl im folgenden ursprünglichen Analysebericht beziehen sich auf das vollständige Ausgangspaket. Für den hier gelieferten Teil sind die Einzelwerte unter Messung und die Szenenliste in karte.json maßgeblich.

# Dom zu Paderborn · Modellstudie 03

Diese eigenständige Fassung zeigt drei getrennte Bereiche. Das ZIP enthält die hochaufgelösten Modelle, Aufnahmen, eine Ladehilfe und Messwerte. Für den Rundgang eignen sich die separaten HTML-Dateien oder das PDF. Frühere Übergaben und Spielwelt sind unverändert.

## Was die Zahlen bedeuten

| Bereich | Referenz | Fassung 03 | Faktor |
| --- | ---: | ---: | ---: |
| Innenraum ab Portal mit Chor und Krypta | 223.239 | 539.233 | 2,42 |
| Außenbau einschließlich Turmwänden | 268.358 | 574.724 | 2,14 |
| Ausstattung der beiden Turmetagen | 0 | 56.932 | neu |
| Geometrie insgesamt | 491.597 | 1.170.889 | 2,38 |

Gezählt wurden indizierte Dreiecke aus den GLBs der Fassungen Innen 02 und Außen 07 einschließlich der Dachreiter. Die Wände des Glockenraums zählen nur einmal. Die Szenenliste für den Glockenraum lädt diese Wände ebenfalls und hat daher 198.668 Dreiecke. Testboden und Markthäuser zählen nicht mit. Die Verhältnisse beschreiben den Geometrieumfang. Der Zuwachs ist je nach Bauteil verschieden. Er erlaubt keine Aussage über die historische Genauigkeit.

## Westturm

Das frühere Westrelief saß vor einer geschlossenen Wand. Die neue Hülle führt die Laibungen durch beide Wandseiten. Zwei Ebenen haben je 16 Schallöffnungen. Diese sind unverglast und mit schrägen Holzlamellen besetzt. Dazu kommen die Turmuhr auf zwei Seiten, Eckquader, Treppentürme, gegliederte Helme, Falze und ein neues Sockelprofil. Weitere Fensterreihen gehören nur zur Außenansicht. Die [Stadt Paderborn, Abschnitt 5](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=14) unterscheidet den Vorkriegshelm vom Wiederaufbau. Auch [Ludorffs Schnitte](https://digital.ub.uni-paderborn.de/ihd/content/pageview/429716) und die [historische Südostansicht](https://commons.wikimedia.org/wiki/File:Ludorff-PB-Paderborn-Dom-Suedostansicht.jpg) dienen als Anhaltspunkte. Die konkrete Bogenstellung folgt dem Projektmodell. Maße, Kupferfarbe, Verwitterung, Lamellen und Zeigerstellung sind Annäherungen.

Im Modell liegt der Dielenboden auf 40,452 m. Auf 42,152 m Blickhöhe passieren 16 von 16 horizontalen Prüfstrahlen die oberen Öffnungen. Auf der unteren Ebene trifft der waagerechte Strahl auf eine Lamelle. Bei sechs Grad Neigung nach unten passieren alle 16 Strahlen die Wand. Aus den zwei südlichen Detailpositionen geht der Blick zum Marktausschnitt P03. Die Testhäuser und der neutrale Boden dienen der Orientierung. Der historische Ausblick und heutige Zugang sind offen.

Die [Domverwaltung](https://www.dom-paderborn.de/hoher-dom/glocken/) beschreibt das heutige Geläut. Dessen Besetzung lässt sich nicht auf 1933 übertragen. Die fünf unterschiedlich großen Glocken mit Hohlkörper, Schlagring, Krone, Joch, Rad, Seil und Klöppel sind eine **freie Einbaustudie**. Zahl, Dimensionen, Holzstuhl, Aufhängung und beide Treppenläufe sind ungesichert. Es fehlen insbesondere ein historischer Glockenstuhlplan und ein datiertes Inventar. Keine erfundenen Inschriften, keine Klangaussage, keine Schwingungsanimation.

## Kirche

Die alten Pläne und Ansichten bei [Albert Ludorff 1899](https://digital.ub.uni-paderborn.de/ihd/content/titleinfo/365562), Tafeln 22–23 und 26–28, zeigen Grundriss, Schnitte und ältere Innenräume. Die Pfeiler und Fensterflächen von P02 sind die Maßgrundlage. Weitere Quellen stehen in karte.json.

- Die zwölf Apostel auf Konsolen und die neun Gruppen am Paradiesportal erhielten modellierte Gesichter, Hände, Mantelfalten und Sockel. Für die Mittelgruppe ist Maria mit Kind das Motiv. Die Darstellung einzelner Personen und ihrer Attribute ist frei. Siehe [Dehio zum Portal](https://de.dehio.org/ausstattungsobjekt/paderborn-kath-dom-st-maria-st-liborius-und-kilian-rokokoaltar) und [Pilgerführer des Diözesanmuseums](https://dioezesanmuseum-paderborn.de/wp-content/uploads/2019/01/pilgerflyer_pb_dom.pdf#page=2).
- Die Rippen der Seitenschiffe und des Chors folgen den gemessenen Gewölbeflächen. Hinzu kommen Säulenprofile in der Krypta, die Schwellfront im Westwerk und Details an den 38 Bänken des Projekts. Ihre Anzahl und die Holzfarben sind geschätzt. Siehe [Feith-Orgel](https://www.orgel-owl.de/pb_dom_t.htm).
- [Dehio zur Kanzel](https://de.dehio.org/ausstattungsobjekt/paderborn-kath-dom-st-maria-st-liborius-und-kilian-dreikoenigsrelief) beschreibt die Weiß-Gold-Fassung und die vier Evangelisten mit Weltenrichter. Der Entwurf übersetzt die Motive in kleine plastische Studien. Kanzeltreppe und Schalldeckel bleiben vereinfacht.
- Für den Hochaltar nach der Wiederaufstellung 1931 wurden [Wilhelm Tack](https://www.lwl.org/westfaelische-geschichte/txt/wz-5699.pdf#page=33), die [Stadtdokumentation](https://www.paderborn.de/rathaus-service/download/Flyer_Bombenangriff.pdf#page=19) und der [Museumsnachweis M 957 und M 822.3](https://dioezesanmuseum-paderborn.de/anbetung-der-hirten/) herangezogen. Die Ranken, Kirchenväter und der Bildrahmen sind Annäherungen. Das kleine Tafelbild ist eine stark vereinfachte eigene räumliche Skizze des Bildthemas. Die bekrönende Gruppe bleibt unvollständig. Die Innenansicht von 1890 zeigt einen früheren Zustand.
- Am südlichen Langhaus liegen Bleiruten, Halteklammern und Werksteinprofile vor den vorhandenen Fensterflächen. Die Strebepfeiler erhielten neue Kanten und Details der Entwässerung. Fensterfarben, Bleinetz und Fugenverlauf sind Vorschläge. Der Kreuzgang, die Kapellen, die Altarausstattung, die Randbebauung und der vollständige Platz sind offene Arbeiten.

## Laden und Einbau

Szenen.mjs erwartet Three.js und den passenden GLTFLoader. Die folgenden Zeilen laufen mit dem entpackten Ordner über einen lokalen HTTP-Server. Die separaten HTML-Ansichten benötigen keinen Server.

~~~js
import { ladeDom } from './Szenen.mjs'
const dom = await ladeDom(THREE, new THREE.GLTFLoader(), 'innen', false, true)
scene.add(dom)
~~~

Der vierte Parameter wählt Abendwerte. Der fünfte Parameter wählt lokale Koordinaten für die Kameras in Messung/Kameras.json. Für die Projektposition ist dieser Parameter false. Die Auswahl lautet innen, aussen oder glocken. Vor dem Wechsel die vorige Szene samt Ressourcen freigeben. Die Marktgebäude des separaten Turmrundgangs sind im GLB-Paket ausgespart.

- **Innen** verwendet die Projektachse P02 mit Y-Rotation +4,9 Grad. Basis und Innen bilden eine Einheit. Die alten Apostel und die reduzierten Portal- und Altarfiguren wurden in dieser Kopie ersetzt. Die alte Innenfassung nicht dazuladen.
- **Außen** verwendet einen lokalen Ursprung in der Westturmmitte bei (608,5235 / 0 / −381,86945) und +5 Grad um Y. Turm, Kern und Detail verwenden diesen Anker. Bestand liegt bereits in Weltmetern. Die Ladehilfe berücksichtigt den Unterschied. Die Indexfolgen mit Buchstaben sind jeweils vollständige Teile einer gemeinsamen Gruppe.
- **Glocken** verwendet denselben Turmanker. Diese Auswahl lädt beide Geschosse und dieselben vier Wände wie die Außenansicht. Bei einem eigenen Streaming-System die Wände nur einmal halten. Für einen Sektorwechsel am Fenster auch die Umgebung laden.
- **Kern** ist ein eigenständiger, vereinfachter Mauerkern für die Außenstudie. Er ersetzt im Test die alte Grundhülle. Weder alte Grundhülle noch das frühere Westrelief darüberlegen. Die Vorhallen beider Modelle stehen in unterschiedlichen Achsen. Vor einem gemeinsamen Einbau muss die Öffnung der Außenwand auf den Innenraum abgestimmt werden. Kein durchgehender Weg von der Straße in den Glockenraum. Die Kollisionspolygone sind Vorschläge. Die Turmtreppe braucht einen eigenen Stufen- und Geländerabgleich, die unteren Läufe zum Kirchenboden fehlen. Platzboden, Wegfindung und Kollision bleiben Aufgaben der Integration.

## Prüfung und Leistung

137 GLBs, 0 Fehler und 0 Warnungen im Khronos-Validator. Die 16 Informationsmeldungen betreffen Bildabmessungen außerhalb von Zweierpotenzen bei den übernommenen Modulen LanghausNord und Meinolphus. Die Prüfung umfasst Normalenorientierung, Tangentenorthogonalität und AO-Dichte nach Export. Sie ist keine vollständige Prüfung auf Selbstüberschneidungen. Die neu berechneten AO-Karten nutzen 24 Strahlen je belegtem Texel. Die Mindestdichte aller tatsächlich belegten AO-Flächen liegt bei 30,72 Texel/m oder höher. In Teilen der übernommenen Innenbasis sind Kanten und Schatten über Vertexfarben angelegt.

Die drei GLB-Auswahlen wurden separat im Chromium-Testbrowser mit Three.js r128 und Software-WebGL geladen. Die Studioaufnahmen und die Tag- und Abendpaare zeigen die Modelle mit verschiedenen Beleuchtungswerten. Die Spiellichtprobe nutzt eine Sonne und Himmelslicht ohne GI, FOV 60 Grad und Augenhöhe 1,70 m. Das Innere ist darin deutlich dunkler als im Studio. Die Offline-Rundgänge enthalten reduzierte Texturen und feste Kamerastationen mit freiem Blick. Sie wurden auch bei 390 × 844 CSS-Pixeln bedient. Kein physischer iPhone-Test, kein Lauf im vollständigen Spiel und keine FPS-Zusage.

Die Detailfassung ist für den Rechner gedacht. Einzeldateien bleiben unter 5 MB und 60.000 Dreiecken. Das gemeinsame Laden aller ungekürzten Atlanten wäre sehr speicherintensiv. Die Obergrenzen in karte.json summieren RGBA8 mit Mipmaps vor Wiederverwendung. Die HTML-Ansichten verwenden kleinere Karten. Mobil die vorhandene Fernfassung beibehalten, Details nur räumlich begrenzt zuschalten. Eine eigene, vollständige LOD-Kette steht aus.

Messung/Wege.json enthält Strahlenproben durch die GLBs. Bei den Trittproben bezeichnet „frei“ einen Strahl ohne Stufe im 25-mm-Suchraum. Alle 224 Trittproben fanden Deckung und alle 224 nach oben gerichteten Prüfstrahlen hatten mindestens 1,90 m Platz. Die geraden Probekorridore umfassen beide Portaldurchgänge, das Mittel- und die Seitenschiffe, Chor, Krypta und drei Abschnitte im Westturm. Für diese Tests wurde keine Spielfigur bewegt.
