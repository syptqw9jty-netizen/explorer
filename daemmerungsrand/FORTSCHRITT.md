# Fortschritt · Rechner-Fassung, Lauf vom 13. Dez. 2026 abends (Zwei-Stunden-Runden)

Regeln und Arbeitsteilung: `ZUSAMMENARBEIT.md` · Bedarf an Zulieferung: `BEDARF.md` · Wegweiser: `WEGWEISER.md`

## Runde 1 (17:20–19:20) · v13-119
- Prüfmodus `?pruef=x,z[,radius]`: Start ohne Ankunftsszene an einem festen Punkt, nur dessen Umgebung, ohne Bedienelemente.
  `&leer=1` ohne Figuren und Fahrzeuge, `&fx=roh` ohne Bildeffekte, `&stim=tag` neutrales Licht, `&haus=0` ohne Hausbauteile.
  Zwölf feste Kameras der Strecke: siehe `pruef/kameras.json`. Bilder je Runde in `pruef/`.
- Fenster am Rechner (`fensterRechner`): Rahmen, Stulp und Kämpfer in echten Maßen je Fenstergröße, helle Lackfarben, Gardinen,
  spiegelndes Glas (Abendhimmel aus HDR-DAEMMERUNG-01), abends Raumlicht. Greift jetzt auch beim häufigsten Glas der Stadt
  („Historisches Glas – Mittelgrund“, rund 9.500 Fenster, bisher dunkle Fläche) sowie bei „Glas dunkel“, „Scheibe“, „Fenster“.
- Hausbauteile (`HD`, `hdWand`, `hdScheibe`, `hdBau`): echte Leisten vor den Scheiben; an Häusern mit nur gezeichneten Fenstern
  Sohlbank, Fasche, Türgewände mit Schwelle, Sockel, Traufgesims und Rinne. Ein Zeichenvorgang je 64-m-Zelle, nur nahe Zellen sichtbar.
- Traufpflaster (`hdPflaster`, `tools/hausboden.py`): wo Wiese bis an die Hauswand reicht, liegt ein Streifen Kleinpflaster (MAT-GEHWEG-01).
- Bild: Voreinstellung am Rechner ohne Korn und Randschatten (Zahnrad → Ansicht → Bildeffekte, drei Stufen). Diagnosetafel mit F3.
- Zulieferung: zehn Lieferungen von ChatGPT in 17 Minuten; vier eingebaut, Status in `BEDARF.md`.

# Früherer Lauf · Vorzeige-Ausschnitt Rechner (13. Dez. 2026 nachmittags)

Ziel: Bahnhof → Westerntor → Westernstraße → Marienplatz in der Abenddämmerung, flüssig am Rechner (Vagon),
danach Windows-Build. Handy-Fassung bleibt unverändert (alle Änderungen hinter `QS.an`, d. h. nicht MOB, nicht Sparmodus).

## Erledigt
- v13-115 · Rechner-Stufen HD / Hoch / Ultra mit Automatik (`QS`, `qsRender`, `qsRegel`; Zahnrad → Ansicht → Grafik; `?qs=hd|hoch|ultra|auto`)
- v13-115 · Kinoqualität: silbergraue Figuren behoben (freigegebene Bilder wurden neu hochgeladen)
- v13-115 · Abenddämmerung als Grundstimmung am Rechner (`WET.man='daemmer'`, Zahnrad → Stimmung, `?stim=`), Fensterlicht, Laternen, Scheinwerfer
- v13-115 · Vorladen mit echtem Fortschritt (`VOR`, `vorSchritt`, `vorWarm`): Start erst, wenn Umkreis, Modelle und Vorzeichnen fertig sind
- v13-115 · Tastatur: Gehen als Grundtempo, Umschalt = Laufen; Gamepad: Schultertasten Gas/Bremse
- v13-115 · Diagnosefeld verdeckt das Zahnrad nicht mehr, Versionsanzeige stimmt

- v13-116 · Fensterlicht auch hinter den schlichten dunklen Scheiben (je Fenster verschieden), wärmerer Abendhimmel
- v13-116 · Strecke Bahnhof–Marienplatz im Testbrowser abgelaufen (7 Punkte × 4 Richtungen), Handy-Gegenprobe ohne Fehler
- Desktop 13.116.0 · startet im Vollbild, `--direkt` und `--fenster`, Anleitung in desktop/VAGON.md
- v13-117 · Bild schärfer (eine Probe + Nachschärfen unter 1,5-fach, weniger Schleier), drei echte Laternenlichter, Blickweite beim Fahren, Untertitel nicht mehr hinter „Weiter“
- v13-117 · Vorzeichnen rundum nur mit kräftiger Grafikkarte (sonst Blickrichtung + Schrägen), Umkreis 260 m; Ladeschlange am Rechner: beim Vorladen 8 zugleich, im Spiel 2 mit Pause
- Desktop 13.118.0 (Vorladen mit bis zu 24 Ladevorgängen zugleich)

## Offen (Reihenfolge)
1. Rückmeldung von Vagon abwarten (Bildrate, Vorladezeit, Auffälligkeiten) und nachbessern
2. Strecke bis Rathaus, Dom, Synagoge verlängern
3. Pader mit Boot, Landfahrt und Natur
4. Texturen packen (KTX2), vorberechnetes Licht – eigener Lauf

## Prüfen
- Testbrowser: `python3 shot.py "?ausflug=strassenrand&qs=hoch" name schritte.json` (Software-Grafik, ~10 Bilder/s)
- Auf Vagon: Adresse mit `?diag=1`, Stufe und Vorladezeit stehen in der Tafel oben Mitte
