# Der Besucher auf Vagon

Zwei Wege. Für die tägliche Arbeit reicht Weg A, weil die Webversion immer aktuell ist.
Weg B und C brauchen den Windows-Build von der Release-Seite des Repos.

## A · Webversion im Cloud-Rechner (immer aktuell)
1. Vagon-Rechner starten (Planet reicht, Spark für „Ultra“), verbinden, Chrome öffnen.
2. Adresse: `https://syptqw9jty-netizen.github.io/explorer/daemmerungsrand/westerntor.html?diag=1`
3. F11 für Vollbild. Einmal ins Bild klicken, dann führt die Maus die Kamera.
4. Die Tafel oben in der Mitte zeigt Bilder je Sekunde, Stufe und Vorladezeit. Screenshot davon schicken.
5. Nach dem Spielen im Vagon-Dashboard „Shut Down“.

## B · Windows-Build auf dem Cloud-Rechner
1. Im Chrome des Cloud-Rechners die Release-Seite öffnen:
   `https://github.com/syptqw9jty-netizen/explorer/releases`
2. Die Datei `Der-Besucher-<Version>-x64.zip` laden (rund 1,5 GB), entpacken, `Der Besucher.exe` starten.
   Windows warnt beim ersten Start: „Weitere Informationen“ → „Trotzdem ausführen“.
3. Das Programm startet im Vollbild und lädt alles von der Platte. F11 wechselt Vollbild/Fenster, F5 lädt neu.
4. Diagnose: im Spiel Zahnrad → Zum Prüfen → „Diagnose ein/aus“.
   Ab 13.119 schneller: Taste **F3** blendet die Tafel oben in der Mitte ein und aus (Bilder/s, Stufe, Vorladezeit).
   Vergleich ohne Hausbauteile: Zahnrad → Ansicht → „Hausbauteile: aus“, dann neu starten. Bildeffekte: Zahnrad → Ansicht → „Bildeffekte“.

## C · Streaming-Link (Vagon Streams)
Damit spielen andere über einen Link, ohne eigenes Vagon-Konto.

1. In app.vagon.io oben das Produkt wechseln: **Streams** (Free-Plan genügt zum Testen).
2. **Applications → Upload**: dieselbe Zip-Datei hochladen. Die `.exe` liegt im Hauptordner der Zip, so verlangt es Vagon.
3. Als ausführbare Datei **`Der Besucher.exe`** wählen. Name: „Der Besucher“.
4. Leistung: **T4 Starter** zum Anfang (entspricht Planet), bei Bedarf A10G.
5. Steuerung: **Mouse Control**.
6. **Streams → New Stream**, die Anwendung wählen, Region Frankfurt. Bei der Kapazitätsverwaltung die Variante wählen, bei der Rechner erst bei Bedarf starten
   (keine dauerhaft wartenden Rechner, sonst laufen Kosten auch ohne Spieler).
7. Link kopieren und testen.

### Kosten Streams (Stand 13.12.2026, vagon.io/streams/pricing)
- Nutzung: T4 Starter 0,025 $/Minute (1,50 $/Stunde), A10G Starter 0,036 $/Minute (2,16 $/Stunde), je gleichzeitigem Spieler
- Anwendung bereithalten: 0,67 $ pro Tag und Region (rund 20 $/Monat)
- Free-Plan: 0 $ Grundgebühr, bis 25 GB je Anwendung

### Grenzen
- Am iPhone kommt die Rechner-Fassung an, ohne die Touch-Knöpfe des Spiels. Am besten mit Bluetooth-Controller,
  oder am iPad/Laptop mit Tastatur und Maus.
- Jede neue Spielversion muss als neue Zip hochgeladen werden (Applications → neue Version).
- Startparameter des Programms: `--direkt` überspringt das Hauptmenü, `--fenster` startet ohne Vollbild.
  Ob Vagon Streams Startparameter anbietet, steht nicht in der Anleitung; ohne Parameter startet das Hauptmenü im Vollbild.
