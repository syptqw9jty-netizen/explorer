# Theodorianum · Abend am Kamp · Fassung 07

[Vergleich am Aufgang](abend.jpg) · [Bei Tag](spiellicht.jpg) · [Straßenblick](vorschau.jpg) · [Standorte für Claude](../BEL-LATERNEN-07/CLAUDE.md) · [Messungen und Grenzen](analyse.md)

**Zwei Masten, sieben abends erhellte Scheiben.** Die Beleuchtung ist ein Entwurf für 1933. Das Tor und der Schulhof erhalten keine zusätzlichen Leuchten. Die hohe Mauer, die fünf Steigungen und das Gefälle der Fassung 06 sind vollständig enthalten. Der frühere Straßenvorschlag überschneidet zwei Häuser. Den Belag für die Spielintegration zurückhalten.

## 3D-Ansicht

Beide Ordner zusammen herunterladen. In diesem Ordner `ansicht.html` lokal öffnen und alle 28 GLBs direkt aus dem Hauptordner gemeinsam wählen. 27 werden geladen, die optionale Turnhalle bleibt aus. Alternativ `python start_preview.py` ausführen. Die Bibliotheken liegen unter viewer und laufen lokal.

**Straßenblick** zeigt beide Laternen. Über **Am Aufgang** und **Ohne Lichtupdate** lässt sich bei gleicher Kamera die Wirkung auf den Treppenstufen vergleichen. **Lampenkopf** zeigt das Glas und den Guss. **Treppe gehen** führt auf Augenhöhe zum Tor. Die Schaltfläche für den Lichtkegel isoliert den Beitrag der beiden simulierten Nahlichter.

## Für Claude

1. **Nur Licht testen.** Die Projektlaterne als Einzelstück liegt in [wiederverwendung](wiederverwendung/Kamp_Laterne_07.glb). Für den neuen Gehweg alternativ [kamplicht.glb](kamplicht.glb) am gemeinsamen Gruppenursprung laden. Die Positionen stecken bereits im Modul. In beiden Fällen nur zwei Punkte im vorhandenen Lichtsystem registrieren. Die Weltkoordinaten der Masten stehen in [licht.json](licht.json).
2. **Fenster testen.** Die zwei Fenstermodule der 07 ersetzen die bisherigen Dateien. Die Scheiben haben die gleiche Geometrie, vier zusätzliche Materialgruppen und eingebettete Emissionskarten. Im Spiel die Extras der K07-Materialien mit der Dämmerung steuern. Die Auslieferung startet ohne Emission, der externe Betrachter startet bei Abend.
3. **Höhe getrennt prüfen.** Für das vollständige Prüfmodell gilt die Außenliste in [karte.json](karte.json). Der gemeinsame Ursprung liegt bei (575 / 1,145 / −85) mit Y-Drehung 3,016580275 rad. Beim alten Boden die Höhen neu bestimmen. [anschluss07.json](anschluss07.json) dokumentiert die Hindernisse. Keine Grundrisse oder Gleise automatisch verschieben.

## Arbeitsdateien

Git enthält die 28 Module, die einzelne Laterne, alle eingebetteten Materialien, die neuen Bildkarten, den Betrachter, Vorschaubilder, Prüfdaten und Bauquellen. Die erweiterte ZIP enthält zusätzlich die gepackte Blender-Datei, ältere Texturkopien und das zusammengeführte Außenmodell. Letzteres dient nur zur Sichtprüfung. Die Baufolge steht in [bauquelle/LICHT_07.md](bauquelle/LICHT_07.md). Die früheren Lieferungen bleiben erhalten.
