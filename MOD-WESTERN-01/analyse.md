# Bürgerhaus mit zwei Gauben · Westernstraße · Nordseite

## Direkt am Spielbestand gemessen

Das schlichte, zweigeschossige Haus zwischen den höheren Nachbarn ist in t001 aus acht Materialgruppen aufgebaut. Es hat auf der Straßenseite vier Fenster und die mittige Tür im Erdgeschoss, fünf Fenster im Obergeschoss und zwei kleine Gauben. Beide Giebel und die Rückseite tragen je zehn weitere Fenster. Seine historische Adresse ist offen. Der Bau trägt deshalb weder Hotelreklame noch Hausnummer.

Die Vergleichsformen stammen aus der [Ortsansicht Westerntor 1915](https://commons.wikimedia.org/wiki/File:1915-Westerntor.jpg), dem [örtlichen Vergleichsblatt](https://github.com/syptqw9jty-netizen/explorer/tree/zulieferung/BEL-ECKHAUS-01) und dem [zweigeschossigen Paderborner Wohnhaus auf Seite 55](https://western-kompanie.de/wp-content/uploads/publikationen/Western-Heft-2012.pdf#page=55). Die Bindung an die Kachel hat Vorrang. Faschen, Füllungen des Türblatts, Werksteinton, Glaslicht und Fallrohre sind Vorschläge.

## Einbau zur Freigabe

1. Nur für die Rechner-Fassung und nach Nils’ Lageentscheidung. Die GLB an den in der Karte angegebenen Drehpunkt setzen. Alle Maße sind Meter. Die Tür liegt nahe der Mitte des lokalen Koordinatensystems.
2. Die Auswahl in `standort.ausschnitt` ist an den exakten Git-Blob gebunden. Nummern beginnen bei null und zählen Dreiecke pro Primitive. Die Grenzen sind inklusive. Die Bereiche umfassen 1.153 Dreiecke. Bei einem anderen Hash die Auswahl neu messen. Eine rechteckige Ausblendung nach Mittelpunkt allein erfasst auch Steine der rechten Nachbarwand.
3. Der abtrennbare Knoten `WS01_Anschluss` überbrückt die Lücke bis zu den Platten von t000. Die Breite des Streifens reicht von 94 bis 95 cm. An dieser Front die automatische Erzeugung von Traufpflaster auslassen oder den Knoten bei einer gleichwertigen Abdeckung abschalten. Der Belag endet vor dem Straßenraum. Er ändert keine Kollision.
4. Eine isolierte WebGL-Probe mit t000 und t001 verglich drei feste Blickpunkte jeweils mit und ohne das Haus bei zwei Lichtständen. Dabei blieben Nachbarfenster erhalten. Aus der exportierten GLB wurden alle 41 Fenster und die vier Ecken der Türöffnung gegen die Kachel geprüft. Der Unterschied in der jeweiligen Wandebene bleibt unter 0,01 mm. Das ist eine rechnerische Prüftoleranz. Die Kachel selbst ist quantisiert. Die tieferen Laibungen sind beabsichtigt.
5. Die Gegenprobe berücksichtigt keine Laufzeitobjekte, keine Straßenleuchten, Personen oder Autos und keine dynamische Ergänzung von Fensterrahmen. Die unmodifizierte Spielkamera zeigt einen Mast vor dem rechten Rand der Front. Vor Freigabe die Tür aus der Nähe, den Grasanschluss und beide Nachbarn bei Fahrt oder Fußweg im Vollspiel prüfen.

## Übergabe an Claude

- Vergleich aus v13-121, [t001.glb](https://github.com/syptqw9jty-netizen/explorer/blob/30b09faec8802ebe768e13a3b2191374aa9a2442/daemmerungsrand/w/t/t001.glb). Frontpunkte in x/z sind (96,409 / -57,904) und (108,679 / -63,552). Vorhanden sind Dunkles Holz, Eichenholz, Fensterlaibung, Historisches Glas – Mittelgrund, Holzrahmen, Kalkstein, Putz 1. Die Materialnamen allein reichen zum Ausschneiden eines Hauses nicht aus.
- WS01_Scheibe hat eine eigene Emissionskarte. Für jede Tageszeit die Werte aus den Material-Extras einblenden. Rahmen und Sprossen sind enthalten. Bitte keine automatischen Rahmen, Türen oder Lampen daraufsetzen.
- 20.194 Dreiecke und 2,28 MB. Feste Kamera in Chromium und Three.js r128 bei Tag und Dämmerung, zusätzlich zwei Nahansichten. Die untere Bildreihe rechts zeigt die Browserprüfung. Die großen Bilder sind Modellrenderings. Spielintegration, Kollision und Cloud-Bildrate sind offen.
