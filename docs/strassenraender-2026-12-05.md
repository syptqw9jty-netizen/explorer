# Straßenränder – Stand 5. Dezember 2026

Die bisherige Bordstein-Ergänzung am Westerntor wurde durch ein stadtweites System ersetzt. Der Bestand bleibt begehbar wie zuvor; Kollisionsdaten und Figurenmodelle werden nicht verändert.

## Ergebnis

- Aus der vollständigen Fahrweg-/Fahrbahnfläche in `w/t/t000.glb` abgeleitete Außenkanten: **23.199 Teilstücke, 56.383 m Randlänge**. Diese Zahl zählt beide Straßenseiten und ist keine neu gebaute Straßenlänge.
- Davon 1.627,4 m Ergänzung bestehender erhöhter Gehwege, 31.587,4 m niedrige städtische Steinkante mit Pflasterrinne und 23.168,2 m weicher Rand an peripheren Straßen. Die Einteilung ist eine gestalterische Rekonstruktion, kein historischer Ausbauplan.
- 251 vorbereitete Gitterrost-Standorte und 65 Schachtdeckel-Standorte. Zur Laufzeit werden nur nahe, freie, geladene Stellen dargestellt. Wasser, bekannte Gebäudeflächen, Gleise und ausgeschnittene Ersatzmodelle sind ausgenommen. Eigene Bordsteine in Sondermodellen werden nicht überschrieben.
- Unterschiedliche Steinlängen und Tönungen, abgefaste Kanten, Fugen, Schmutz am Steinfuß, kleine lose Steine, Feuchtigkeitsreaktion und verwittertes Metall. Gitter haben echte Zwischenräume über einer dunklen Fläche. Runde Deckel erhalten einen separaten Ring aus Reparatursteinen.
- Landstraßen bekommen weiche Randdetails direkt auf ihren geladenen Straßen-Dreiecken. Höhenwechsel, Querneigung, neue Geländekacheln und gewechselte Detailstufen werden berücksichtigt. An Kreuzungsmitten werden durchgehende Schotterränder unterdrückt.
- Direkter Start: `westerntor.html?ausflug=strassenrand`; Ortsmenü: **Westerntor · Bordsteine und Rinne**. Weitere Kontrollen über Westernstraße, Liboriberg, Haxtergrund und Haxterberg.

## Höhen und historische Sicherheit

**ABGELEITET:** Lage und Höhe der vorhandenen Fahrbahn-Dreiecke. Das städtische Ausgangsnetz liegt nahezu eben bei 0,015–0,030 m Modellhöhe. Diese Arbeit rekonstruiert keine fehlenden echten Stadthöhen. Auf den Landstrecken werden die tatsächlich gerenderten, geneigten Straßenflächen verwendet; die spielerabhängige Höhenabfrage für Schwimmen/Innenräume wird bewusst nicht verwendet.

**BELEGT:** Zeitgenössische Straßen hatten unterschiedliche erhöhte Fußwege und Rinnen. Die Kanalisation in Paderborn war in den 1930ern noch nicht flächendeckend. Gusseiserne runde Deckel existierten bereits vor 1912.

**REKONSTRUIERT:** Materialverteilung, genaue Entwässerungsstandorte, Metallmuster, Abnutzung und Straßenrandtypen. Für März 1933 liegt hier kein hausgenauer Kanalplan vor. Deshalb kein erfundenes Stadtwappen, keine moderne Belastungsklasse und keine fremdsprachige Beschriftung auf den Deckeln. Die Rekonstruktion kombiniert offene Pflasterrinnen mit vereinzelten Einläufen.

## Originalvorlagen und Asset-Prüfung

| Quelle | Verwendung und Grenze |
|---|---|
| [LWL / Stadt- und Kreisarchiv: Paderborn – Stadt im Wandel, S. 6–8](https://backend.westfalen-medien-shop.lwl.org/media/pdf/8f/bd/8d/Booklet_Paderborn.pdf) | Lokaler Kontext zur vor 1933 begonnenen Kanalisation; 1939 waren erst 14.000 von 43.000 Einwohnern angeschlossen. Kein Beleg für einzelne Deckelstandorte. |
| [Bauwelt 26.2020, Westernstraße, historische Ansicht 1930](https://www.bauwelt.de/dl/1625729/artikel.pdf) | Bildvergleich von Gehwegen, Straßenraum und Straßenbahnumfeld. Referenz wird verlinkt, nicht als Textur kopiert. |
| [Meyers Konversationslexikon 1888/89: Straßenbau](https://de.wikisource.org/wiki/MKL1888:Stra%C3%9Fenbau) | Zeitgenössischer Bautyp: Fußwege 5–20 cm über der Rinne, Stein-/Pflaster-/Kiesausführungen. Keine lokale Vermessung. |
| [Museum Neukölln: Kanaldeckel, vor 1912](https://schloss-gutshof-britz.de/museum-neukoelln/ausstellungen/99x-neukoelln/kanaldeckel) | Früher gusseiserner Deckel, Durchmesser 62,5 cm. Nur typologischer Vergleich, kein Paderborner Original. |
| [Poly Haven: Water Manhole Cover](https://polyhaven.com/a/water_manhole_cover) | CC0-Scan geprüft; englische Beschriftung und etwa 6.000 Dreiecke passen schlechter als ein kleines eigenes Modell. Nicht übernommen. |
| [Poly Haven: Cobblestone Pavement](https://polyhaven.com/a/cobblestone_pavement) | CC0-Material als Vergleich geprüft. Kein zusätzlicher Download zur Laufzeit. |
| [ambientCG: ManholeCover010](https://ambientcg.com/view?id=ManholeCover010) | CC0-Scan geprüft; kein Nachweis für Paderborn 1933. Nicht unverändert eingebaut. |
| Vorhandenes `v/m/gully.glb` | Bestehendes CC0-Asset geometrisch geprüft. Die alte, unbegrenzt klonende Verteilung ist bei aktiviertem neuen System abgeschaltet. |

Die neuen Geometrien und Materialmuster entstehen aus eigenem Code in `strassenraender.js`. Keine fremden Fotos oder lizenzpflichtigen Texturen wurden übernommen.

## Laufzeit und Prüfung

Sieben gemeinsam genutzte Geometrie-/Materialgruppen, höchstens sieben zusätzliche Draw Calls. Mobil maximal 384 Bordsteine, 160 Rinnenstücke, acht Gitter plus Unterlagen, fünf Deckel, 190 Randflächen und 100 kleine Steine gleichzeitig. Sichtbereich 43 m mobil / 62 m Desktop; Sparmodus 27 m mit niedrigeren Obergrenzen. Keine zusätzlichen Bildtexturen: verwendet wird das bereits vorhandene Rauschbild. Die JSON-Datei wird erst nach Spielstart geladen.

Die statische Datei hält Kanten, nicht sämtliche Einzelsteine. Einzelsteine entstehen deterministisch nur in der Nähe. Instanz-Farbpuffer werden ausdrücklich vor einer Nullsetzung der sichtbaren Instanzzahl angelegt. Beim Kachelwechsel werden alte Straßenkanten-Caches freigegeben.

Geprüft mit `node tools/check-road-edges.cjs`: Daten/Normalen, wiederholbare Ortswechsel, begrenzte Instanzen, Sparmodus, Farb- und Matrixpuffer, 12 % Längsneigung plus 4 % Querneigung, Geometriewechsel, Entladen, verzögerte Antworten und Wiederholung nach HTTP-Fehler. Bei der Neigungsprobe liegt der Landstraßenrand 2–14 mm über der gerenderten Fahrbahn.

Zusätzlich wurden die tatsächlichen Three-r128-Materialshader einschließlich Spiel-Tonemapping, Wetter- und Wolkenzusätzen unter EGL kompiliert: mobil, Desktop und ohne Wetter. Ein isolierter Render mit der originalen Straßen-Geometrie wurde visuell kontrolliert. **Das ist kein vollständiger Spieltest auf einem iPhone.** Der verfügbare Cloud-Browser konnte keinen WebGL-Kontext erzeugen; Mobil-FPS und der vollständige Bildeindruck im Spiel sind hier nicht bestätigt.

Weitere Prüfungen: HTML-/JavaScript-Syntax, `tools/pruefen.sh` und bestehende Figuren-/Bordstein-Prüfungen. Neu erzeugen: `python tools/build-road-edges.py` (numpy, shapely). Optionaler Shadervergleich: `node tools/check-road-edges.cjs /tmp/road-render.json`, anschließend `python tools/render-road-review.py` (moderngl, Pillow, numpy).

## Als Nächstes: Figuren – Nutzerfeedback verbindlich festgehalten

Nils meldet: **Die Körperproportionen stimmen noch nicht, dadurch wirkt das Laufen seltsam. Das Gesicht sieht im Einzelmodell deutlich besser aus als im Spiel.**

Nächster Arbeitsschritt nach den Straßenrändern:

1. Körpermaße, Schulter-/Beckenbreite, Hals, Arm- und Beinlängen aller drei Figuren im Stand und in Bewegung korrigieren.
2. Gang nach den korrigierten Proportionen prüfen: Schrittlänge, Fußkontakt, Knie, Hüfte, Armbewegung und Verhältnis von Bewegungsgeschwindigkeit zu Animationszyklus.
3. Gesicht im Einzelmodell und im Spiel unter vergleichbarer Kamera/Beleuchtung vergleichen: Texturauflösung und Kompression, Normalen, Material, Tonemapping, Belichtung und Gesichtsausdruck. Qualität im Spiel herstellen.

Diese Figurenkorrekturen sind in diesem Straßen-Commit **noch nicht umgesetzt**.

## Zweiter Durchlauf: Kontinuität

- Die städtischen Anschlussstraßen verwenden jetzt das gleiche Kopfsteinmaterial wie Fahrweg. Das spätere Ersetzen durch das Umland-Schottermaterial wurde entfernt.
- Nur tatsächlich akzeptierte alte Bordsteinabschnitte sperren neue Kanten. Dadurch 17 zusätzliche Abschnitte / 22 m Rand geschlossen.
- Städtische Bordsteine werden nicht mehr pauschal in der Nähe einer Umland-Straßenachse ausgeblendet. Keine Schotter-Randauflagen aus dem Landstraßensystem auf städtischen Anschlussstraßen.
- Einheitlicher Nahbereich für Bord und Rinne: 32 m mobil / 46 m Desktop. Rinnenbudget 240 / 360. Lücken für Gitter werden nur für tatsächlich dargestellte Gitter ausgespart.
- 141 prozedurale Dekorationen aus Fahrbahn und innerem Gehweg entfernt. Reproduzierbare Flächenregel in `tools/clear-street-furniture.py`; bewusst gestaltete Szenenobjekte bleiben erhalten.
- Offen: Bäume mit fest eingebauten Kronen benötigen gemeinsame Bearbeitung von Stadtgeometrie und separaten Baumdarstellungen. Nicht als gelöst gemeldet. Vollständige visuelle Stadt-/iPhone-Abnahme weiterhin offen.
