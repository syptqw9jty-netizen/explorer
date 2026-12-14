# Aufbereitete Zulieferung · Stand 14.12.2026

Claude bereitet die Modelle von ChatGPT (Zweig `zulieferung`) für den Einbau vor. Regeln: `ZUSAMMENARBEIT.md`.
**Dateien:** Zweig `aufbereitung`, Ordner `daemmerungsrand/w/zu/bereit/`. Sie liegen bewusst nicht auf `main`, damit die Pages-Seite
nicht um ~43 MB wächst, solange nichts davon geladen wird. Einbau: Datei nach `w/zu/` holen, alte Fassung dort löschen, `?v=` hochzählen.

```
git fetch origin aufbereitung
git checkout origin/aufbereitung -- daemmerungsrand/w/zu/bereit/eckhaus.glb
git mv -f daemmerungsrand/w/zu/bereit/eckhaus.glb daemmerungsrand/w/zu/eckhaus.glb
```

## Was mit jedem Modell geschah
Alle Dateien: Khronos-Validator 0 Fehler, 0 Warnungen. Positionen, Dreiecke, Knoten, Materialnamen und Extras
(`abend_emissive_linear` usw.) sind gegen die Lieferung geprüft und **unverändert** (`tools/zulieferung/vergleich.py`).
Eckhaus, Bürgerhaus, Heising, Sparkasse und Heinrichsdorff sind damit reiner Dateitausch ohne Code-Änderung.

| Datei in `bereit/` | Aus | Arbeit | Ersetzt im Spiel | Stand |
|---|---|---|---|---|
| `eckhaus.glb` | MOD-LEITBAU-03 | Eckenschatten gebacken (6 Materialien, 512–1024 px) | `w/zu/eckhaus.glb` (LBH, v13-123) | Tausch |
| `buergerhaus.glb` | MOD-WESTERN-01 | Eckenschatten gebacken (7 Materialien) | `w/zu/buergerhaus.glb` (LBH, v13-123) | Tausch |
| `heinrichsdorff.glb` | MOD-HEINRICHSDORFF-01 | Eckenschatten gebacken (9 Materialien). Erledigt Teil 3/3 von MOD-ECKENSCHATTEN-01 | `w/zu/heinrichsdorff.glb` (MP2.H) | Tausch |
| `heising.glb` | MOD-HEISING-02, Fassung 22:03 | unverändert (Eckenschatten von ChatGPT, geprüft: keine Flecken) | `w/zu/heising.glb` | **eingebaut v13-124** (`?v=3`, gleiche Datei) |
| `sparkasse.glb` | MOD-SPARKASSE-01, Fassung 22:04 | unverändert (Eckenschatten von ChatGPT, Portal 142 Punkte nachgebessert) | `w/zu/sparkasse.glb` | **eingebaut v13-124** (`?v=2`, gleiche Datei) |
| `schlechtendahl.glb` | MOD-SCHLECHTENDAHL-01 | Eckenschatten gebacken | – | **Lage offen**, siehe unten |
| `tuer_fuellung.glb`, `tuer_oberlicht.glb` | MOD-HAUSTUER-01 | Eckenschatten (Türholz) | `w/zu/tuer_fuellung.glb` | Tausch |
| `tuer_fuellung_flach.glb`, `tuer_oberlicht_flach.glb` | MOD-HAUSTUER-01 | **flache Fassung** für Wände ohne Öffnung, siehe unten | Stauchung auf halbe Tiefe entfällt | Code (2 Zahlen) |
| `auslage_zarnitz.glb` | MOD-AUSLAGE-01 | Eckenschatten (Backwaren) | – | Einbau offen (W02) |
| `baum_eiche_nah/fern.glb`, `baum_buche_nah/fern.glb` | MOD-BAUM-WINTER-01 | unverändert, geprüft (Stammfuß y = 0, nah/fern deckungsgleich) | – | Einbau offen |
| `kamp01.glb`, `kamp03.glb`, `kamp15.glb` | MOD-KAMP01/03/15-01 | Eckenschatten **neu** gebacken: die gelieferten Karten hatten 4–64 px für ganze Fassaden (Flecken je Wandfeld) | – | außerhalb der Strecke, Einbau offen |
| `dom_west.glb` | MOD-DOM-WEST-01 | Eckenschatten neu (Werkstein 2048 px) mit `v/m/dom.glb` als Verdecker | Ergänzung zu `v/m/dom.glb` | außerhalb der Strecke |
| `dom_paradies.glb` | MOD-DOM-PARADIES-01 (23:4x) | Eckenschatten neu (geliefert 16–512 px), Verdecker `dom.glb` + Westbau | Ergänzung zu `v/m/dom.glb` | außerhalb der Strecke |
| `dom_portal.glb`, `dom_querhaus_sued.glb` | MOD-DOM-PORTAL-01, MOD-DOM-QUERHAUS-SUED-01 (00:27/00:33) | geprüft, unverändert: Eckenschatten von ChatGPT jetzt 256–2048 px, sauber | Ergänzung zu `v/m/dom.glb` | außerhalb der Strecke |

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

## Flache Haustür
Heute: Türblatt 10,4 cm hinter der Zargenfront, im Spiel auf halbe Tiefe gestaucht (`O.scale.set(1,1,.5)`, `td=q.d+.094`).
Flach: Blatt 4 cm hinter der Zarge, alles Unsichtbare dahinter auf −4,5 cm gekürzt, Füllungen in voller Tiefe.
Einbau in `hdTueren`/`hdGruppe`: `td=q.d+.047` und `O.scale.set(1,1,1)`. Vergleich: `pruef/zu-tueren.jpg`.

## Werkzeuge (`tools/zulieferung/`)
- `aobake.py in.glb out.glb [--neu] [--max 2048] [--zusatz bestand.glb]`: Eckenschatten backen (xatlas + Embree, ~20 s je Haus)
- `tuerflach.py`, `vergleich.py` (Lieferung gegen Aufbereitung), `val.mjs` (Validator), `render/` (Spiel-Licht r128, Kachelschnitt)
- Einrichten: `pip install --break-system-packages xatlas embreex`, `npm i gltf-validator playwright-core`
