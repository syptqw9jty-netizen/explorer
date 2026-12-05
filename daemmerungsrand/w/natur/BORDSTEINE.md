# Bordsteine – Nahdetails

Die Platzierung folgt den vorhandenen Gehweg-/Kalksteinkanten aus `w/t/t000.glb`: 311 Abschnitte, rund 2.943,5 Meter im Westerntor-Modell und seinen Straßenarmen. Keine neuen historischen Straßenverläufe. 3.461 wiederholbar angeordnete Steine mit leicht unterschiedlichen Längen und Farbtönen.

Die Zusatzgeometrie besitzt Fugen und gefaste Ober-/Endkanten. Das Material ergänzt Mineralstruktur, unteren Schmutzsaum, vereinzelte Grünverfärbung und Nässe. Maße und Gebrauchsspuren sind gestalterische Rekonstruktionen. Die ursprüngliche Boden- und Kollisionsgeometrie bleibt erhalten; die Zusatzsteine beginnen knapp vor deren Seitenfläche und reichen etwa 18 cm in den Gehweg.

Ein InstancedMesh / ein zusätzlicher Zeichenaufruf. Nahbereich 48 m auf Mobilgeräten (maximal 384 Steine), 68 m am Desktop (maximal 768), im sparsamen Modus 27 m / 160 Steine. 44 Dreiecke pro sichtbarem Stein. In der Ferne bleibt die vorhandene Kante sichtbar. Geometrie und Material werden gemeinsam genutzt; kein zusätzliches Texturbild. Bereits ausgeschnittene Gebäude-/Straßenbereiche werden ausgespart.

Start: `westerntor.html?ausflug=westernstrasse`, anschließend Richtung Westerntor gehen; die Details gelten auch für die Planungskamera. Diese Änderung deckt die genannten vorhandenen Kanten ab, nicht alle noch auszubauenden Straßen der Gesamtstadt.

Prüfung: `node tools/check-curbs.cjs`. Die daraus exportierbaren Vertex-/Fragment-Shader wurden zusätzlich mit einem EGL/OpenGL-Treiber kompiliert und die tatsächliche Geometrie samt Material offscreen gerendert. Ein vollständiger Spieltest im Prüfbrowser war nicht möglich, da dieser keinen WebGL-Kontext erzeugen konnte. Ein Test auf einem physischen iPhone steht aus.

Reproduktion: `python3 tools/build-curb-lines.py` (numpy, shapely). Ausgangsdatei und belegte Geometrie bleiben unverändert.
