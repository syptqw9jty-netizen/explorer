# STRATEGIE · Der Besucher · Wachsen ohne Ruckeln

Stand 2. Dez. 2026, v13-71. Ziel: Die Stadt darf auf das Zwei- bis Dreifache wachsen, das Spiel startet schnell,
läuft auf dem iPhone flüssig und stürzt nicht ab. Qualität bleibt dort, wo man hinschaut.

## Befund (gemessen, iPhone-Simulation)
| Thema | Zahl | Ursache |
|---|---|---|
| Startdownload | 35 MB, davon 25 MB Stadtkacheln | Kacheln sind 250-m-Blöcke, alles zusammengeklebt, Zahlen ungepackt (C_-1_-1 allein 8 MB) |
| Ruckler beim Laufen | ~110–140 Shader-Programme beim ersten Anblick übersetzt, ~1.000–1.500 Bilder nachgeladen | jedes Modell bringt eigene Materialien mit |
| Speicher | 210 MB Texturen am Start → 400 MB nach einer Runde | vieles wird nie wieder freigegeben |
| Größte Posten | Straßenausstattung 75 MB (1,2 km entfernt noch geladen), Laternen 56, Autos 52, Passanten 51, Rathaus 43 | 1K-Bilder am Telefon, eigene Ladelogik je Baustein |
| Architektur | 4 Ladewege (Kacheln, Gesamtkarte, eigene Module, Requisiten) mit je eigenen Regeln | darum kehren dieselben Probleme wieder |

## Grundsätze
1. **Ein Weltregister.** Jedes Ding in der Welt ist ein Eintrag: Ort, Zelle, Detailstufen, Budgetklasse, Priorität.
   Ein einziger Ladeweg lädt und entlädt alles nach Abstand und Budget. Bausteine laden nichts mehr selbst.
2. **Eine Baustraße für Material.** Gelieferte Rohdaten gehen nie direkt ins Spiel. `tools/` baut daraus:
   gemeinsame Materialbibliothek, Bildstufen (1K/512/256), gepackte Geometrie, Detailstufen, Fern-Atlas,
   Prüfbericht (Bodenkontakt, Größe, Budget). Rohdaten liegen außerhalb der Webseite (GitHub Pages: max. 1 GB).
3. **Wenige Materialien.** Bibliothek mit rund 60 Materialien statt tausender. Dadurch wenige Shader, die
   im Ladebildschirm einmal vorab übersetzt werden. Keine Ruckler beim ersten Anblick mehr.
4. **Zellen mit drei Ringen.** 125-m-Zellen. Nah: volle Modelle. Mitte: je Zelle ein zusammengefasstes Netz.
   Fern: eine Fernstadt mit Atlas (wie die Fernstadt der Gesamtkarte, 2 Zeichenaufrufe für 300 Häuser).
5. **Feste Budgets je Gerät.** iPhone: Texturen ≤ 250 MB, Zeichenaufrufe ≤ 400, Dreiecke ≤ 800 k. Der Wächter
   spart zuerst in der Ferne, nie in der Nähe. Jede neue Lieferung muss ins Budget ihrer Zelle passen.
6. **Start mit einer Zelle.** Nur die Startzelle (Ziel ≤ 8 MB), alles andere lädt im Spiel nach.
7. **Messen vor jeder Auslieferung.** `profil.py` misst Start, Bildzeiten, Shader, Speicher; `?diag=1` misst auf dem
   Gerät. Wird eine Zahl schlechter, geht die Version nicht raus.

## Reihenfolge
| # | Schritt | Wirkung |
|---|---|---|
| 1 | Materialbibliothek für Stadtkacheln, Laternen, Straßenausstattung, Autos; Shader im Ladebildschirm vorab | Ruckler ↓ |
| 2 | Abstandsentladen für alle Bausteine (Ausstattung, Laternen, Autos, Passanten, Requisiten) | Speicher ↓, Abstürze ↓ |
| 3 | Bildstufen am Telefon: Autos/Passanten/Ausstattung 512, Relief/Rauheit 256 | Speicher ↓ |
| 4 | Stadtkacheln neu bauen: 125-m-Zellen, gepackte Geometrie, Mittel- und Fernstufe | Start ↓, Speicher ↓ |
| 5 | Weltregister + ein Ladeweg; Module auf Einträge umstellen | Wachstum ohne neue Probleme |
| 6 | Baustraße für die 2 GB neues Material (Prüfbericht, Budgets) | sicheres Einbauen |
| 7 | Aufräumen: tote Zweige, doppelte Systeme, Testschalter | Wartbarkeit |

## Regeln für neues Material
- Hochladen als ZIP, je Paket ≤ 300 MB; Rohdaten bleiben außerhalb der Webseite.
- Jedes Paket läuft durch die Baustraße und bekommt einen Prüfbericht: was eingebaut, was Baustein, was archiviert.
- Nichts wird gelöscht. Was nicht im Spiel ist, steht in ASSETS.md mit Grund.

## Boden und Bewuchs für neue Spielgebiete

Stand 4. Dezember 2026. Vom Bahnhof bis zum Feldrand soll man aus Augenhöhe erkennen, worauf man geht und wo Menschen, Wasser oder Pflanzen die Oberfläche verändert haben.

| Fläche | Aus der Nähe | Am Übergang |
|---|---|---|
| Stadtpflaster und Gehweg | Einzelsteine, eingelaufene Kanten, Fugen und Platten | Kies und Erde am Grünstreifen. Moos in feuchten Fugen folgt der Nähe zum tatsächlichen Bewuchs. |
| Gartenweg und Dorfhof | Verdichteter Sand, heller Splitt, festgetretene Erde | Vor der Tür und in der Laufspur drängt die Nutzung das Gras zurück. |
| Wiese, Rasen und Brache | Kurze grüne Halme unter längerem Altgras, höhere Bestände in unregelmäßigen Gruppen | Stadtgarten kurz halten, Feldsäume auswachsen lassen, Stoppelfelder und offene Krume getrennt behandeln. |
| Wald sowie Ufer | Blätter und Zweige auf Humus, Seggen auf feuchtem Sediment | Die Streu liegt unter Gehölzen. Sand, Schlick und Kies folgen dem Uferprofil. |

**Ein neues Gebiet anschließen.** In den Stadtmodellen Fahrbahn, Pflaster, Gehweg, Kies, Weg, Wiese und Ufer als getrennte Materialien auszeichnen. Die Zuordnung läuft in `westerntor.html` über `ground` und `gfx`. Nach einer Änderung der Stadtgeometrie zuerst `python tools/stadtgras.py`, anschließend `python tools/stadtrand.py` aus dem Repository ausführen. Beide erzeugten Dateien mit der geänderten Stadt ausliefern. Wenn sich der Stadtrahmen verschiebt, die Grenzen im Grasgenerator mitführen. Im Umland bestimmen Straße, Feldnutzung, Wald, Uferprofil und Ortsgrundriss den Boden. Ein zusätzlicher Wiesenabschnitt innerhalb der Spielwelt übernimmt diese Regeln automatisch.

**Variieren und verankern.** Wiederkehrende Büschel, Rosetten, Zweige und Kiesgruppen bekommen feste Weltpositionen. Höhe, Neigung und Farbe benachbarter Exemplare folgen derselben Stelle im Bestand. Beim Einbau eines weiteren Kleinteils den Standort in `streuStandort` und den Bodenkontakt mit `umZellenBoden` beziehungsweise dem modellierten Ufer abfragen.

**Aus Spielhöhe prüfen.** Einmal aus beiden Richtungen auf einen Materialwechsel zulaufen. Grashalme sollen am Hang aufsetzen, an Fahrspuren ausdünnen und beim Nachladen am selben Ort bleiben. Nach einer Fahrt vom Haxterberg in die Westernstraße dieselben Stellen im normalen und im leichten Grafikmodus ansehen. Den tatsächlichen Gerätebetrieb getrennt von Browser-Simulationen bewerten.

## Fassaden der Westernstraße

Der Pilot setzt auf die 32 modellierten Fensteröffnungen von sechs Straßenfronten. Die Achsen und Fenstergrößen stammen aus der Stadtkachel. Rahmenprofil, Oberlichtsprosse, Sohlbank und Deckleiste sind kombinierbare Typenrekonstruktionen. Das vorhandene Ladenschaufenster verwendet seine modellierte Auslage und seinen Bronzerahmen. Die Glasdurchsicht reagiert auf den Blickwinkel.

Eine weitere Straßenfront braucht einen Punkt auf der Wand, einen Punkt auf der Straßenseite und die Wahl des Profils. Für einen anderen Straßenabschnitt ist zusätzlich seine Quellkachel anzugeben und in die Nahbereichsladung aufzunehmen. Nach Veränderungen an der Kachel aus dem Repository `python tools/fassaden.py` ausführen und die erzeugte `daemmerungsrand/w/westernstrasse-profile.json` mit ausliefern. Der Generator prüft die Lage jeder Scheibe zur Wand. Maßgeblich für eine historische Zuordnung bleiben zeitnahe Fotos und Pläne. Rücksprünge von Türen und Geschäftsschriftzüge brauchen eigene Belege.


## Globale Materialbibliothek und Planungskamera · 4. Dezember 2026

16 CC0-Scans in vier Atlanten für Putz, Ziegel, Dach und Naturstein. 1024 Pixel je Atlas im Telefonprofil, 2048 am Desktop. Farbaufnahme und normalisierte Höhe teilen eine RGBA-Datei; keine eigene Textur pro Gebäude. Die Maßstäbe stehen in `w/material/sources.json`. Drei Werkzeuge bleiben getrennt: eindeutige historische Fassadenbilder, generische Materialzuweisung und die Rekonstruktion modellierter Fensterprofile.

Die Zuweisung gilt für 132 Stadtkacheln und generische Oberflächen in 433 Gebäudeeinträgen mit Detailmodell (statische Prüfung des vorhandenen Registers; nicht gleichzeitig geladen). Nicht jedes Gebäude hat alle vier Materialarten. `stadtMaterialArt` wählt ausschließlich generische Klassen. Gebackene Fernfassaden, Schilder, Fenster und eigens angelegte Bildfassaden bleiben ihre eigenen Materialien. Dachklassen unterscheiden Schiefer und Ton. `stadtOberflaechen` legt stabile Varianten und die lokale Sockelhöhe je ebener Fläche fest. Scanrelief nimmt im Abstand ab; seine maximale Normalenneigung ist begrenzt.

Die Stadtwiesen bekommen dichtere, breitere kurze Büschel mit höheren Nestern. Die Instanzobergrenzen bleiben gleich. Niedrige Blattrosetten, Altgrasflecken und Erde ergänzen die Narbe. Pflaster bekommt eingetragenen Fugenschmutz und leicht aufgehellte abgeriebene Köpfe. Das ist keine neue historische Vegetationskartierung.

Die Planungskamera ist direkt im Zahnradmenü erreichbar, am Rechner auch mit P. WASD/Maus, E/Q für Höhe, Umschalt für doppeltes Tempo. Am Telefon gelten linker Bewegungsstick, rechts umsehen und die Höhenknöpfe. Vier Tempi: 5, 20, 60 und 150 m/s. Die Rückkehr stellt die Ausgangsposition wieder her. „Hier zu Fuß weiter“ sucht eine freie Stelle in höchstens 16 Metern Umkreis; in der Kernstadt müssen Kollisions- und Höhenkachel geladen sein. Während der Planung pausieren Spielfigur und normale Spielaktionen, die Welt wird weiter nachgeladen. Keine historische Flugmaschine wird simuliert.
