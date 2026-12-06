# v13-110 · Gesamtschau und schlankere Modelle (6. Dez. 2026)

## Gesamtschau (Standard beim Start)
- Neuer Zeitstand `alle` („Gesamtschau · alles gleichzeitig“) in `stadtbild-1933-daten.js`, Standard in `westerntor.html` (`standard:'alle'`).
- Sichtbar ohne Datumswahl: Beflaggung am Rathaus, Boykott am Kaufhaus (Posten, Aufsteller, Plakate), Emailschilder Heiersburg/NSBO, Szenenfiguren.
- Historische Figuren: Jenny (Paderquellen), Paul (Rathaus) und Fritz (Kaufhaus, sonst nur Testfigur). Nebenfiguren in 40 m laden nacheinander, ab 52 m frei; iPhone höchstens 1, Rechner 2.
- Erzählung läuft weiter; Menü „Zeitspuren“ schaltet auf „Der Erzählung folgen“ oder einen einzelnen Tag zurück.
- „Ort ansehen“ und `?ausflug=ns-*` wählen weiterhin den Tag des Eintrags (Prüfansichten bleiben unverändert).

## Dreiecke und Ladezeit
| Modell | vorher | nachher |
|---|---|---|
| Jenny | 154 k Dreiecke, 22 MB | 67 k, 7,5 MB |
| Fritz | 138 k, 20 MB | 58 k, 6,4 MB |
| 15 Tripo-Passanten (`v/b/*_t.glb`, Nahstufe) | z. B. Marktfrau 77 k, ~4,5 MB | 35 k, ~3 MB (−55 %) |
| Synagoge `v/m/syb.glb` | 266 k, 18,3 MB | 185 k, 15,5 MB |

- Verfahren: meshoptimizer-Vereinfachung mit Fehlergrenze 0,002, Morphs/Skelett erhalten, Fernstufen (LOD1) unberührt, getrenntes Vertex-Layout (CPU-Freigabe bleibt wirksam).
- Figurentexturen PNG → JPEG bei gleicher Auflösung (Farbe q92, Normalen q95).
- Vorher/Nachher-Bilder ohne sichtbaren Unterschied.
- Bewusst nicht angefasst: Spielerfigur, Fahrer, Architektur, Wald/Gelände, Rosenstraße, Auto (nur `viertel.html`).

## Prüfungen
- Alle Prüfskripte grün (Figuren, Ladebudget, Stadtbild inkl. `alle`, Figuren-Cache, `pruefen.sh`, Kacheln, Bordsteine, Straßenränder, Materialien).
- `mobile-load-smoke.py`: keine Fehler, keine Abstürze (iPhone-Profil Rathaus und Start, Rechner Rathaus).
- `stadtbild-smoke.py` ohne Fehler; Rundgang im Testbrowser: Flaggen, Paul, Fritz, Boykott, Plakate, Jenny sichtbar.
