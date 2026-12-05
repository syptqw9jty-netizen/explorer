# Innenstadtboden · Umsetzung und Prüfung · 5. Dezember 2026

Die bisher getrennten Straßenflächen und örtlichen Gehwegstücke sind zu einem zusammenhängenden Bodenaufbau verbunden. Die Fahrbahnachsen stammen weiterhin aus der vorhandenen Spielkarte. Der frühere Gehwegabschluss in der Westernstraße wird nicht mehr als Querstreifen über die weiterführende Fahrbahn gebaut.

## Ursachen und Korrekturen

- Die detaillierte Westerntor-Geometrie endete mitten in der Westernstraße, während die allgemeinere Straßenfläche weiterlief. Fahrbahn und Gehwege werden jetzt aus einer gemeinsamen Flächentopologie erzeugt.
- Millimeterbreite Risse an Dreiecksnähten wurden beim Ableiten der Gehwegbreite zu breiten Querstreifen. Die Ausgangsfläche wird vor der Ableitung bis zu einem Zentimeter verschweißt. Ein unabhängiger Vergleich prüft anschließend, dass die inneren Fahrbahnbereiche offen bleiben.
- Kollisionsgrundrisse sind teilweise größer als die sichtbaren Gebäude. Sie dürfen keine Graslöcher aus dem Pflaster schneiden. Vorflächen werden an nahen Fassaden befestigt und laufen etwas unter die Häuser. Der maximal neun Meter breite Suchbereich beginnt an der vorhandenen Straßenhülle, nicht an einer neu erfundenen Achse. Die ausgewiesene Gehwegfläche enthält deshalb auch verdeckte Flächen unter Gebäuden.
- Flussflächen, Ufergrün, ausdrücklich modellierte Grünflächen und die separat ausgearbeitete Rosenstraße begrenzen die Erweiterung. Der große allgemeine Wiesenuntergrund gilt nicht als ausgewiesene Parkfläche.
- Die senkrechte Bordsteinkante ist Bestandteil der Grundgeometrie. Einzelsteine, Rinne und Einläufe ergänzen sie in der Nähe. Das Ausschöpfen des Detailbudgets lässt die Grundkante bestehen.
- Grasbelegung und 20 Höhenraster wurden nachgeführt. 153 prozedurale Dekorationen und 81 Bäume auf Verkehrsflächen wurden entfernt. 53 entfernte Fernstämme wurden mit den zusammengefassten Kronenfragmenten abgeglichen, damit keine zugehörigen Kronen allein zurückbleiben. Die Zuordnung der Kronenfragmente erfolgt zum nächsten ursprünglichen Kronenmittelpunkt.

## Schmutzmaterialien und Referenzen

Zwei freie Materialien von Lennart Demes / ambientCG, beide CC0:

| Quelle | Verwendung |
| --- | --- |
| [Ground049C](https://ambientcg.com/view?id=Ground049C) | Dreck, Körnung und Sedimentfarbe in Fugen, Rinnen und wenigen Ablagerungen |
| [Leaking009](https://ambientcg.com/view?id=Leaking009) | Ausschließlich die Deckkraftmaske für dunkle Ablaufspuren; keine Übernahme der grünen Algenfarbe |

Die RGB-Farbe und die unabhängige Ablaufmaske sind in einer gemeinsamen Textur gepackt. Mobil 512 px / 115.370 Bytes, Desktop 1024 px / 345.146 Bytes. Sie benötigen einen zusätzlichen Textursampler, keine zusätzlichen Bodenobjekte. Bei acht verfügbaren Samplern oder im Sparmodus wird diese zusätzliche Schicht ausgelassen. Solange das Bild nicht geladen ist, bleibt der vorhandene Belag sichtbar.

Download-URLs, Archivprüfsummen, Ausgabedateien und Lizenzlink stehen in `daemmerungsrand/w/natur/strassenschmutz-quellen.json`.

Historische Orientierung: [Bauwelt, Westernstraße im zeitlichen Vergleich](https://www.bauwelt.de/dl/1625729/artikel.pdf), darunter eine Ansicht von 1930; [Western-Heft 2012](https://western-kompanie.de/wp-content/uploads/publikationen/Western-Heft-2012.pdf), historische Straßenansichten. Diese Bilder stützen die gestalterische Orientierung an Pflaster und getrennten Gehwegen, belegen jedoch keine einzelnen Schachtstandorte oder die hier abgeleiteten Breiten.

## Nachgewiesene Prüfungen

| Prüfung | Ergebnis |
| --- | --- |
| Fahrbahn und Gehweg im exportierten GLB | Überlappung 0,000017 m² durch Float32-Rundung; keine flächigen Überlagerungen |
| Neuer Gehweg im inneren ursprünglichen Fahrbahnkorridor | 0 m² |
| Westernstraße | 53 Querschnitte; engste geprüfte Fahrbahnbreite 8,507 m |
| Grasmaske innerhalb befestigter Flächen | 0 aktive Zellmittelpunkte |
| Bewahrung ausdrücklich modellierter Grünflächen und Gewässer | Bestanden, einschließlich gestreamter Stadtkacheln |
| Geh-/Fahrhöhen | 4.453 Stichproben abseits der Rasterkanten; höchstens 1,5 cm Differenz |
| Einläufe / Schachtdeckel | 243 / 65; vollständige Grundflächen auf trockener Fahrbahn geprüft |
| Three.js GLTFLoader des Spiels | Beide geänderten Kacheln erfolgreich geladen; Positionen und Indizes gültig |
| Bodenmaterialien | 16 Shaderkombinationen erfolgreich kompiliert: Desktop, Mobil, Sparmodus, acht Sampler; Straßen-Normalmap eingeschlossen |
| Straßendetails | Sieben Shader sowie Desktop- und wetterfreie Varianten erfolgreich kompiliert |
| Detailbudgets | Maximal sieben Zeichenaufrufe; Instanzpuffer unter 160 KB; im Routentest maximal 70.712 Detaildreiecke |
| Detail-Lebenszyklus | Wiederholte Besuche stabil; Sparmodus, Entladen, erneutes Laden und verzögerte Antworten geprüft |
| Topografie | Detailanschluss an synthetische Straße mit 12 % Längsneigung und 4 % Querneigung bestanden |

Die 243/65 Einträge sind die erzeugten Platzierungskandidaten. Das Spiel blendet sie zusätzlich bei Kollisionen, Wasser und separat geladenen Gebäuden aus. Sie werden abhängig von Entfernung und Gerätebudget angezeigt.

Technische EGL-Ansichten der Westernstraße, ihrer Anschlüsse, des Rathausbereichs und einzelner Rinnen/Deckel wurden geprüft. Sie verwenden die tatsächliche exportierte Straßengeometrie und die Materialfunktionen des Spiels. Die Gebäude dienen dort nur als neutrale Orientierung; die vollständigen Landmarken-Ersetzungen, Spielfiguren und Spielbeleuchtung sind nicht Bestandteil dieser Ersatzansichten. Beispielsweise liegt das gesonderte Rathausplatzpflaster im Spiel über dem allgemeinen Boden.

## Grenzen

Die Straßen folgen der bestehenden Karte. Gehwegbreiten, Vorflächen und Kanalbauteile sind daraus abgeleitete Rekonstruktionen, keine hausgenaue historische Vermessung. Die ursprüngliche Innenstadt-Fahrbahn ist weitgehend eben (1,5–3 cm Modellhöhe); dieser Durchlauf ersetzt sie nicht durch ein neues Höhenmodell. Ein vollständiger Spieltest im Prüfbrowser war nicht möglich: Bereits der unveränderte Ausgangsstand scheiterte dort beim Anlegen des WebGL-Kontexts. Ein iPhone-Spieltest und eine vollständige visuelle Abnahme jeder Hausfront bleiben daher offen.

## Reproduzieren

Die Erzeugung benötigt die im Skript festgehaltene Ausgangsversion `89fb126b3c58d749f75d52a2760d520da3a308b1`, alle Stadtkacheln, das GK-Register, die Höhenraster sowie NumPy, Shapely ≥ 2.1, SciPy und Pillow. Technische Renderings benötigen zusätzlich ModernGL/EGL. Matplotlib wird nur für die optionale Übersichtskarte benötigt.

```sh
python tools/build-urban-surfaces.py
python tools/build-curb-lines.py
python tools/build-road-edges.py
python tools/stadtrand.py
python tools/clear-street-furniture.py
python tools/clear-removed-tree-crowns.py
node tools/check-city-tiles.cjs
python tools/check-urban-surfaces.py
node tools/check-street-materials.cjs /tmp/street-materials.json
python tools/render-urban-review.py
node tools/check-road-edges.cjs /tmp/urban-edge-render.json
python tools/render-road-review.py /tmp/urban-edge-render.json /tmp/urban-edge-review.png
node tools/check-curbs.cjs
```

Die Kronenbereinigung folgt nach dem Bodenaufbau, weil der Bodenaufbau `t000.glb` aus der Ausgangsversion rekonstruiert. Die NAT-Bereinigung entfernt nur vorhandene Einträge; bei einer späteren Verkleinerung der befestigten Flächen müssen gewünschte entfernte Einträge gezielt aus der Ausgangsversion zurückgeführt werden.
