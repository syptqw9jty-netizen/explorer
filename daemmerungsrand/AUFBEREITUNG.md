# Aufbereitete Zulieferung · Stand 14.12.2026

Claude bereitet die Modelle von ChatGPT (Zweig `zulieferung`) für den Einbau vor. Regeln: `ZUSAMMENARBEIT.md`.
**Dateien:** Zweig `aufbereitung`, Ordner `daemmerungsrand/w/zu/bereit/`. Sie liegen bewusst nicht auf `main`, damit die Pages-Seite
nicht um ~43 MB wächst, solange nichts davon geladen wird. Einbau: Datei nach `w/zu/` holen, alte Fassung dort löschen, `?v=` hochzählen.

```
git fetch origin aufbereitung
git checkout origin/aufbereitung -- daemmerungsrand/w/zu/bereit/eckhaus.glb
git mv -f daemmerungsrand/w/zu/bereit/eckhaus.glb daemmerungsrand/w/zu/eckhaus.glb
```

## Laufend: Aufbereitungs-Sitzung 14.12. 20:45 – 15.12. 04:45 (Auftrag Nils: 8 Stunden weiter)
Damit sich die Sitzungen nicht in die Quere kommen: Ich ändere am Spielcode nur `?v=` für getauschte Dateien.
1. KTX2-Fassungen der 15 Dateien aus v13-136/137 (Dom Nord/Ost samt Fernstufen, Kamp 11/15, Rathaus außen): reiner Dateitausch.
2. Am Busdorf (fünf Modelle), Kamp 17, Theodorianum 05, Rathaus 03: prüfen, Lageprobe gegen **alle** Kacheln im Umkreis, KTX2,
   Einbauzahlen im Format von `ZB` hier in dieser Datei. Einbau selbst bleibt bei der Runden-Sitzung.

## Was mit jedem Modell geschah
Alle Dateien: Khronos-Validator 0 Fehler, 0 Warnungen. Positionen, Dreiecke, Knoten, Materialnamen und Extras
(`abend_emissive_linear` usw.) sind gegen die Lieferung geprüft und **unverändert** (`tools/zulieferung/vergleich.py`).
Eckhaus, Bürgerhaus, Heising, Sparkasse und Heinrichsdorff sind damit reiner Dateitausch ohne Code-Änderung.

| Datei in `bereit/` | Aus | Arbeit | Ersetzt im Spiel | Stand |
|---|---|---|---|---|
| `eckhaus.glb` | MOD-LEITBAU-03 | Eckenschatten gebacken (6 Materialien, 512–1024 px) | `w/zu/eckhaus.glb` | **eingebaut v13-125** |
| `buergerhaus.glb` | MOD-WESTERN-01 | Eckenschatten gebacken (7 Materialien) | `w/zu/buergerhaus.glb` | **eingebaut v13-125** |
| `heinrichsdorff.glb` | MOD-HEINRICHSDORFF-01 | Eckenschatten gebacken (9 Materialien). Erledigt Teil 3/3 von MOD-ECKENSCHATTEN-01 | `w/zu/heinrichsdorff.glb` | **eingebaut v13-125** |
| `heising.glb` | MOD-HEISING-02, Fassung 22:03 | unverändert (Eckenschatten von ChatGPT, geprüft: keine Flecken) | `w/zu/heising.glb` | **eingebaut v13-124** (`?v=3`, gleiche Datei) |
| `sparkasse.glb` | MOD-SPARKASSE-01, Fassung 22:04 | unverändert (Eckenschatten von ChatGPT, Portal 142 Punkte nachgebessert) | `w/zu/sparkasse.glb` | **eingebaut v13-124** (`?v=2`, gleiche Datei) |
| `schlechtendahl.glb` | MOD-SCHLECHTENDAHL-01 | Eckenschatten gebacken | – | **eingebaut v13-133**, rechter Nachbar 2 m versetzt |
| `tuer_fuellung.glb`, `tuer_oberlicht.glb` | MOD-HAUSTUER-01 | Eckenschatten (Türholz) | `w/zu/tuer_fuellung.glb` | Tausch |
| `tuer_fuellung_flach.glb`, `tuer_oberlicht_flach.glb` | MOD-HAUSTUER-01 | **flache Fassung** für Wände ohne Öffnung, siehe unten | Stauchung auf halbe Tiefe entfällt | **eingebaut v13-125** (Füllungstür) |
| `auslage_zarnitz.glb` | MOD-AUSLAGE-01 | Eckenschatten (Backwaren) | – | Einbau offen (W02) |
| `baum_eiche_nah/fern.glb`, `baum_buche_nah/fern.glb` | MOD-BAUM-WINTER-01 | unverändert, geprüft (Stammfuß y = 0, nah/fern deckungsgleich) | – | Einbau offen |
| `kamp01.glb`, `kamp03.glb`, `kamp15.glb` | MOD-KAMP01/03/15-01 | Eckenschatten **neu** gebacken: die gelieferten Karten hatten 4–64 px für ganze Fassaden (Flecken je Wandfeld) | – | Kamp 1/3 **eingebaut v13-125**, Kamp 15 offen |
| `dom_west.glb` | MOD-DOM-WEST-01 | Eckenschatten neu (Werkstein 2048 px) mit `v/m/dom.glb` als Verdecker | Ergänzung zu `v/m/dom.glb` | **eingebaut v13-125** |
| `dom_paradies.glb` | MOD-DOM-PARADIES-01 (23:4x) | Eckenschatten neu (geliefert 16–512 px), Verdecker `dom.glb` + Westbau | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |
| `dom_portal.glb`, `dom_querhaus_sued.glb` | MOD-DOM-PORTAL-01, MOD-DOM-QUERHAUS-SUED-01 (00:27/00:33) | geprüft, unverändert: Eckenschatten von ChatGPT jetzt 256–2048 px, sauber | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |
| `dom_giebel_sued.glb`, `dom_langhaus_sued.glb` | MOD-DOM-GIEBEL-SUED-01, MOD-DOM-LANGHAUS-SUED-01 (01:23/01:36) | geprüft, unverändert (Eckenschatten von ChatGPT gut; eigener Neubacken des Langhauses verworfen: schwarze Flecken an doppelten Flächen) | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |

Eckenschatten wie bei ChatGPT (Regel 10): Rotkanal der Rauheits-/Metallkarte, glTF `occlusionTexture`, `texCoord 1`, Stärke 0,96,
Reichweite 1,15 m, 48 Strahlen je Texel, Boden als Verdecker, etwa 35–60 Texel je Meter. Die Eckfarben (`COLOR_0`) bleiben.
Neue Texturen höchstens 1024 px (Dom 2048), JPG 4:4:4. Größte Datei 4,7 MB (Heising, unverändert).

## Lage (Lageproben in `t001` bzw. `t022`/`t023` mit Platzring, Bilder `pruef/zu-lage-*.jpg`)
Lokale Achsen wie `MP2`/`LBH`: x entlang der Front, z zur Straße, Drehung = three.js `rotation.y`. Schnittbox = alter Baukörper + 5 cm.

| Haus | x | y | z | r | Schnittbox lokal [x0,x1,z0,z1] | Befund |
|---|---|---|---|---|---|---|
| Eckhaus | 19.37445 | 0.12666 | −34.04312 | −1.68603 | [−7.30, 7.30, −11.62, 0.30] | sitzt passgenau, Dach und Gauben wie Bestand |
| Bürgerhaus | 102.54379 | 0.12666 | −60.72840 | 0.43140 | [−6.80, 6.80, −13.77, 0.30] | sitzt passgenau, Nachbarn unberührt |
| Schlechtendahl | 177.18142 | 0.12666 | −94.94182 | 0.33416 | [−6.95, 6.95, −10.11, 0.30] | Modell 18,32 m breit, Lücke 13,79 m: überdeckt beide Nachbarn um je ~2,3 m, Treppe 2 m auf dem Gehweg. **Entscheidung Nils**: Nachbarn verschieben (Regel 9) oder anderes Haus |
| Kamp 1 | 539.5952 | 0.16 | −142.5523 | −0.97641 | aus `karte.json` | füllt die Lücke, die der Platzring heute lässt (`Kamp 1` ausgefiltert) |
| Kamp 3 | 543.9828 | 0.16 | −136.0611 | −0.97641 | aus `karte.json` | füllt die Lücke neben Kamp 1 (`Kamp 3` ausgefiltert) |
| Kamp 15 | 599.173 | 0.16 | −120.699 | 0.08314 | aus `karte.json` | steht vor dem glatten Block aus `t022`; dessen Front dort ausschneiden (Konflikt ab 4,74 m Tiefe) |

Eckhaus: Die Scheiben heißen `Scheibe` und bekommen Rahmen und Abendlicht erst durch `fensterRechner` im Spiel (im Probebild dunkel).

## Grafikspeicher (Befund Nacht 14.12., Anlass: Testmaschine brach am Marienplatz ab, v13-125)
Texturspeicher im Grafikspeicher (RGBA mit Mipmaps, ohne Kompression), in MB:

| Modell | geliefert | mit Eckenschatten je Material | KTX2 (BC7), geschätzt |
|---|---|---|---|
| Eckhaus / Bürgerhaus / Heinrichsdorff | 13 / 14 / 17 | 32 / 43 / 42 | 8 / 11 / 11 |
| Kamp 1 / 3 / 15 | 53 / 44 / 42 | 86 / 70 / 59 | 22 / 18 / 15 |
| Dom West / Paradies | 14 / 23 | 41 / 50 | 10 / 13 |
| Heising / Sparkasse (ChatGPT) | 26 / 34 | 26 / 34 | 7 / 9 |

- Die Eckenschatten verdoppeln den Texturspeicher (+230 MB über alle). Versuche, das zu senken, sind gescheitert:
  ein gemeinsamer Atlas je Haus (1024 oder 2048 px) und halbe Auflösung (512 px) zeigen dunkle Streifen an schmalen Profilen
  (`pruef/zu-atlas.jpg`). Die Fassungen je Material bleiben daher die saubere Wahl.
- **Lösung ohne Qualitätsverlust: KTX2.** Probe auf Zweig `aufbereitung`, `w/zu/bereit/ktx2/`: Bürgerhaus mit allen Texturen als
  UASTC (Farbe sRGB, Normalen eigenes Profil), im Grafikspeicher als BC7 (1 Byte je Pixel statt 4). Mit `three.min.js` und
  `GLTFLoader.js` des Spiels geladen: Bildabweichung 0,9 von 255, nicht sichtbar. Grafikspeicher 43 → 11 MB. Nachteil: Datei 4,7 → 8,5 MB.
- Einbau (Spielcode, Sache der Einbau-Runde): `ktx2/KTX2Loader.js` (r128, als klassisches Skript gebündelt, setzt `THREE.KTX2Loader`)
  nach dem GLTFLoader laden, Ordner `ktx2/basis/` mitliefern, dann einmal
  `LD.setKTX2Loader(new THREE.KTX2Loader().setTranscoderPath('w/zu/basis/').detectSupport(renderer))`.
  Erst danach KTX2-Dateien verwenden (die Erweiterung ist Pflicht, ohne Lader lädt das Modell nicht).
- Umwandeln: `node tools/zulieferung/ktx2.mjs in.glb out.glb` (2–7 min je Haus).
- **Seit v13-133 im Spiel** (Entscheidung Nils 14.12.): alle 15 Leitbau- und Zubaudateien in `w/zu/` als KTX2, Lader eingebaut.

## Flache Haustür
Heute: Türblatt 10,4 cm hinter der Zargenfront, im Spiel auf halbe Tiefe gestaucht (`O.scale.set(1,1,.5)`, `td=q.d+.094`).
Flach: Blatt 4 cm hinter der Zarge, alles Unsichtbare dahinter auf −4,5 cm gekürzt, Füllungen in voller Tiefe.
Einbau in `hdTueren`/`hdGruppe`: `td=q.d+.047` und `O.scale.set(1,1,1)`. Vergleich: `pruef/zu-tueren.jpg`.

## Werkzeuge (`tools/zulieferung/`)
- `aobake.py in.glb out.glb [--neu] [--max 2048] [--zusatz bestand.glb]`: Eckenschatten backen (xatlas + Embree, ~20 s je Haus)
- `tuerflach.py`, `vergleich.py` (Lieferung gegen Aufbereitung), `val.mjs` (Validator), `render/` (Spiel-Licht r128, Kachelschnitt)
- Einrichten: `pip install --break-system-packages xatlas embreex`, `npm i gltf-validator playwright-core`
