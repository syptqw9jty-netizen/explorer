# Baufolge für den Höhenanschluss

Die 23 vorhandenen GLBs der Fassung 05 bilden den Ausgangspunkt. Alle Bearbeitungsschritte in einer eigenen Arbeitskopie ausführen. Für die Höhenänderung werden nur das Hofpflaster und die vier neuen Module benötigt. Die übrigen älteren Bauquellen dokumentieren die Herkunft der Schule.

1. In diesem Verzeichnis mit Python 3, NumPy, Pillow, SciPy, Shapely ab 2.1, trimesh und embreex arbeiten. Die Skripte bestimmen den Modellordner relativ zum eigenen Pfad.
2. `python hofkante06.py` korrigiert die Dreiecke der alten Pflasterfläche. Der Schritt prüft die ursprüngliche Indexfolge. Die mitgelieferte Datei ist bereits korrigiert.
3. `python kamp06.py` baut die Materialkarten, vier GLBs und das Höhenprofil. Die Variable pos setzt den Weltbezug. Die Tabelle control enthält die lokalen Querschnitte in Metern. Die Funktionen wall, stair und lay beschreiben Mauer, Treppe und Straßenflächen.
4. `python raumlicht06.py` einmal unmittelbar nach dem Neubau ausführen. Die Kontaktverschattung multipliziert die Vertexfarben.
5. `python niveauprobe.py` und `python wegprobe.py` prüfen das Ergebnis. Der Kachelvergleich läuft zusätzlich, wenn t000.glb, t022.glb, t023.glb, t028.glb sowie 7_4.png und 7_5.png im Arbeitsverzeichnis vorliegen. Diese Projektdateien sind nur externe Prüfreferenzen. Ihre Herkunft und die verwendeten Dateistände sind in kachelprobe.json bzw. quellen/quellen.csv benannt.
6. Mit Node.js und den in package.json aufgeführten Abhängigkeiten schreibt `node validieren.cjs` die Khronos-Prüfung. `node gesamt.mjs` führt die Außenmodule zu einer einzelnen Ansicht mit reduzierten Texturen zusammen. Das Ausgabeziel ist das aktuelle Arbeitsverzeichnis. Diese Gesamtdatei ist separat erhältlich.
7. `blender -b -P assemble_blend.py` erzeugt die Blender-Datei mit den gepackten Materialien. Die gelieferte Datei wurde mit Blender 4.3.2 geprüft.
8. Nach Geometrieänderungen die Höhen im Betrachter, die Metadaten, die Renderings und die Prüfsummen aktualisieren. Die Kamera im Betrachter verwendet die Maße des aktuellen Entwurfs. Die mitgelieferten Prüfergebnisse beschreiben ausschließlich Fassung 06.

Die ältere Bauquelle build_theo.py rekonstruiert den früheren Grundstand. Sie gehört bei einer reinen Änderung der neuen Topografie nicht zum erforderlichen Ablauf.
