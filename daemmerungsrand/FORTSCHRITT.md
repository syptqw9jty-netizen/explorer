# Fortschritt · Vorzeige-Ausschnitt Rechner (Lauf vom 13. Dez. 2026)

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
