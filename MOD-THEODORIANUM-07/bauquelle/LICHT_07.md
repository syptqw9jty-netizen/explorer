# 07 erneut erzeugen

Die GLBs sind bereits fertig. In einer Kopie arbeiten. Für die Höhenbasis gilt die ältere [Baufolge](NEUBAU_06.md). Für eine reine Lichtänderung sind keine neuen Höhenberechnungen nötig.

- Das Skript licht07.py verwendet Python 3 mit NumPy, Pillow und Shapely 2. Die Datei ph_street_lamp_01.glb ist die CC0-Vorlage im Projekt. Die beiden benötigten Original-Fensterdateien der 06 stimmen mit denen aus dem Git-Ordner MOD-THEODORIANUM-05 überein. Aus dem Modellverzeichnis `python bauquelle/licht07.py ../MOD-THEODORIANUM-05` ausführen. Als Eingabe immer die unveränderten Fenster verwenden.
- In bauquelle die in package.json aufgeführten Pakete installieren. `node validieren.cjs` prüft die Hauptmodule. `node gesamt.mjs` erzeugt eine zusammengefasste Außenansicht im aktuellen Verzeichnis. Sie enthält verkleinerte Bildkarten und eine statische Abendemission, keine Nahlichter. Für den Vergleich bei Tag den modularen Betrachter verwenden.
- Mit Blender 4.3.2 aus bauquelle `blender -b -P assemble_blend.py` ausführen. In den benutzerdefinierten Szeneneigenschaften steuert Abend von 0 bis 1 die sechs Materialgruppen. 29 Meshobjekte und 198 gepackte Bilder. Die optionale Turnhalle ist ausgeblendet.
- Bei Verschiebungen die Fußhöhen, die zwei Sperrpolygone, Anschlussmessungen, Bilder und Prüfsummen neu ermitteln. Die Straßenvariante aus 06 bleibt in der Einzelprüfung sichtbar. Keine automatische Übernahme.
