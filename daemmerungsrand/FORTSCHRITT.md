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

## Offen (Reihenfolge)
1. Strecke Bahnhof–Marienplatz Bild für Bild prüfen, sichtbare Fehler beheben
2. Handy-Gegenprobe (tools/mobile-load-smoke.py)
3. Windows-Build (desktop/package.json Version, Workflow „Desktop Windows“)
4. Vagon-Anleitung (Build installieren, Streams)

## Prüfen
- Testbrowser: `python3 shot.py "?ausflug=strassenrand&qs=hoch" name schritte.json` (Software-Grafik, ~10 Bilder/s)
- Auf Vagon: Adresse mit `?diag=1`, Stufe und Vorladezeit stehen in der Tafel oben Mitte
