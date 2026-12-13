# Wegweiser durch das Spiel (für Mitlesende)

Stand 13.12.2026, v13-118. Zeilennummern wandern, deshalb stehen hier Namen zum Suchen.

## Aufbau
- Das Spiel ist eine Datei: `daemmerungsrand/westerntor.html` (three.js r128, `three.min.js`).
- Koordinaten in Metern: `x` = Ost, `z` = −Nord, `y` = Höhe. Westerntor liegt bei 0/0.
  Bahnhof x −402 z 230 · Westernstraße x 196 z −95 · Marienplatz x 376 z −177 · Rathausplatz x 520 z −178.
  Alle Orte: `w/stadt_nav.json` (`ost`, `nord`).
- Stufen: Handy und „leicht“ laufen ohne die Rechner-Extras. Alles Neue hängt an `QS.an` (nur Rechner).

## Wo liegen die Modelle
| Ordner | Inhalt |
|---|---|
| `w/t/t000…t133.glb` | Stadt in Kacheln, `t000` ist der Boden. Liste mit Lage: `w/t/index.json` |
| `w/gk/` | Gesamtkarte: `reg.json` (467 Häuser mit Lage und Detailstufen), `m/` Modelle, `tex/`, `tex512/`, `tex256/` Materialbibliothek |
| `v/m/` | Leitgebäude und Orte (Bahnhof `hbf.glb`, Bank, Kino, Presse …) |
| `v/h/`, `v/g/`, `v/gm/`, `v/r/`, `v/a/` | Häuser, Gebäudeteile, Requisiten |
| `v/b/`, `v/n/`, `v/p_*.glb`, `v/f/` | Figuren (`_d` Detail, `_m` mittel), Bewegungen `v/a_f_*.glb`, `v/a_m_*.glb` |
| `v/car/`, `v/l/`, `v/t/` | Auto, Bahn/Landschaft, Tiere |
| `v/*.jpg`, `v/*.hdr` | Texturen (`_d` Farbe, `_n` Normal, `_r` Rauheit) und Himmel (`sky_gold.hdr`, `sky_tag.hdr` …) |
| `w/material/`, `w/natur/`, `w/plakate/` | Material-, Natur- und Plakatdateien |
Herkunft und Status aller Pakete: `daemmerungsrand/ASSETS.md`.

## Wie Häuser aussehen
- Einfache Häuser stecken in den Kacheln. Ihr Aussehen hängt am **Materialnamen** im GLB:
  `Fenster`, `Glas dunkel`, `Scheibe`, `Putz…`, `Werkstein`, `Kalkstein`, `Ziegel`, `Sockel`, `Gesims`,
  `Fensterlaibung`, `Dachziegel`, `Schiefer`. Zuordnung: Funktion `kachelMaterial`.
- Ein Fenster ist ein flaches Rechteck (zwei Dreiecke) mit Material `Fenster`. Rahmen, Sprossen und Gardinen
  werden darauf gezeichnet (Schlüssel `fenst3`). Lage aller Fenster: Funktion `fensterOrte`.
- Wandflächen bekommen Putz- und Schmutzzeichnung über `stadtOberflaechen` und `wandAttr`.
- Neue Modelle für die Stadt sollten dieselben Materialnamen benutzen, dann greifen Licht und Fensterlogik sofort.

## Hausbauteile und Fenster (nur Rechner, ab v13-119)
- `fensterRechner`: Fensterbild auf der Scheibe (Rahmen, Stulp, Kämpfer, Gardine, Spiegelung, Abendlicht). Gilt für die Materialnamen
  `Fenster`, `Glas dunkel`, `Scheibe…`, `Historisches Glas…`. Größe je Fenster steht im Attribut `fgr` (Meter).
- `hdScheibe`: echte Leisten vor jeder Scheibe. `hdWand`/`hdGruppe`: Bauteile an Wänden mit gezeichneten Fenstern.
- Aufbereitete Zulieferung liegt in `w/zu/` (Herkunft: `w/zu/HERKUNFT.md`).
- Wer neue Hausmodelle liefert: Scheiben als ebene Rechtecke (zwei Dreiecke) mit einem dieser Materialnamen anlegen,
  dann bekommen sie Rahmen, Licht und Spiegelung von selbst.

## Licht und Bild (nur Rechner)
- Abenddämmerung: `abdStep`, Werte in `ABD`. Laternen: Liste `LAT`. Stufen HD/Hoch/Ultra: `QS`, `qsRender`.
- Vorladen und Ladebildschirm: `VOR`, `vorSchritt`. Kacheln laden: `pump`, `R_LOAD`.

## Prüfen
- Adresse mit `?diag=1` zeigt Bildrate und Stufe. `?stim=tag` schaltet neutrales Tageslicht.
- Prüfmodus: `westerntor.html?pruef=x,z&leer=1&fx=roh&stim=tag` startet am Punkt x/z ohne Figuren, Effekte und Bedienelemente.
  Feste Kameras der Strecke: `pruef/kameras.json`. Vergleichsbilder jeder Runde: `pruef/*.jpg` (zum Ansehen und Kritisieren).
- Werkzeuge: `tools/glbread.py` (GLB lesen), `tools/pruefen.sh`, `tools/mobile-load-smoke.py`.
