# Innenstadtboden · Review und Korrektur · 5. Dezember 2026 (Claude, v13-106)

Übernahme des ChatGPT-Stands `codex/landschaft-paderborn` (24 Commits seit v13-98).

## Befund

| Fehler | Ursache | Folge im Spiel |
|---|---|---|
| Westerntor-Ensemble gelöscht | `build-urban-surfaces.py` hat die handgebauten Flächen (`Fahrbahn · historisches Kopfsteinformat`, Gehwegplatten, Kalksteinkanten) entfernt und nur den groben `Fahrweg` als Wahrheit genommen. | Kreisverkehr weg, Arme verschoben. |
| Westernstraße versetzt | Der grobe `Fahrweg` liegt im Westerntor-Bereich 8–20 m neben der handgebauten Straße. | Nordgehweg (+12,5 cm) über den Gleisen, Südhäuser stehen auf der Fahrbahn, Nordarm-Häuser ebenso. |
| „Häuser fehlen“ | Häuser waren noch da, standen aber auf bzw. neben einer falsch liegenden Straße; zusätzlich 30 Bäume und 29 Fernstämme entfernt, die nicht auf Verkehrsflächen standen. | Straßenbild wirkte zerrissen. |
| Querkanten | Gehweg-Splitter und Fugen in der Fahrbahn | 37 Bordsteinflächen quer über Fahrbahnen. |

Belege: Draufsichten `p2zw_base/p2zw_codex` (Material- und Hausplan), Kollisionsgrundrisse aus `stadt_nav.json`, Straßenbahnlinie aus `leben.json`.

## Korrektur

- **Westerntor im Rundgang gilt wieder** (Projektkarte, vom Nutzer als verbindlich festgelegt): Originaldreiecke der handgebauten Fahrbahn samt Pflasterrichtung; im Ensemble (14 m um Straßen und Häuser) entfällt das grobe Netz.
- **Anschlüsse ohne Querabschluss** an Westernstraße → Marienplatz und Bahnhofstraße → Bahnhof; die Franziskanermauer (Karte) bleibt als eigene Straße am Park.
- **Westernstraße durchgehend**: Großpflaster bis vor den Marienplatz, beidseitig Plattengehweg bis an die Fassaden, Gleise überall in der Fahrbahn (Prüfung entlang der Linie).
- **Gehwegplatten** im Maß der Vorlage (≈ 6 m Bildwiederholung statt 2 m), nahe dem Westerntor in deren Verlegerichtung.
- **Aufräumen in der ganzen Innenstadt**: Fugen bis 10 cm geschlossen, Gehweg-Splitter < 1,2 m an der Fahrbahn → Fahrbahn, Streifen < 0,8 m entfernt, 73 Rasenzwickel im Straßenraum gepflastert, Gehweg-Inseln ohne Anschluss entfernt, geschützte Grünflächen frei.
- Bordsteine, Rinnen, Einläufe (246), Schachtdeckel (68), Gras- und Höhenmasken neu abgeleitet; Vegetation aus dem Ausgangsstand neu gefiltert (51 statt 81 Bäume entfernt).

## Bodenplan 1933 (Begründung)

- **Fahrbahnen**: Kopfsteinpflaster; Hauptstraßen mit Straßenbahn (Westerntor, Westernstraße, Bahnhofstraße) im regelmäßigen Großpflaster, Nebenstraßen im rauen Kopfstein. „Paderborner Pflaster“ war 1930 sprichwörtlich (Heimatborn 10/1930) – **kein Asphalt** in der Altstadt.
- **Gehwege**: Platten mit Kalkstein-Bordstein und Pflasterrinne an Hauptstraßen; enge Gassen ohne Hochbord.
- **Entwässerung**: offene Rinnen mit vereinzelten Einläufen; Kanalisation 1939 erst teilweise (siehe `strassenraender-2026-12-05.md`).

## Prüfung

`check-urban-surfaces.py` (angepasst: Westerntor-Ensemble, Gleise nie über Gehweg, 170 Querschnitte Westernstraße ≥ 7,9 m), `check-city-tiles.cjs`, `check-road-edges.cjs`, `check-curbs.cjs`, `check-historical-figures.cjs`, `pruefen.sh` – alle bestanden. Querliegende Bordsteinflächen 37 → 3 (Restfälle außerhalb der Innenstadt, < 1,5 m). Echte Spielansichten im Testbrowser (WebGL/SwiftShader): Kreisverkehr, Westernstraße West/Ost, Übergang am früheren Ende; der Marienplatz lädt im Testbrowser nicht (gleich im Ausgangsstand, Speichergrenze des Testbrowsers). iPhone-Test steht aus.

## Grenzen

Das grobe Straßennetz außerhalb des Westerntors stammt weiter aus der alten Stadtgrundlage; Gehwegbreiten dort sind abgeleitet. Zwischen Marienplatz und Rathausplatz läuft die Straßenbahnlinie über Gehweg und durch fünf Füllhäuser (Stand vor ChatGPT) – nächster Schritt.

Erzeugen: `python tools/build-urban-surfaces.py` und die Folgeschritte aus `innenstadt-boden-pruefung.md`.
