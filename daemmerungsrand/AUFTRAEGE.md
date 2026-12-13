# AUFTRÄGE · Der Besucher · Paderborn 1933

Eine Liste für alles, was bestellt wurde: Nacht-Prompts 1./2. Dez., 4-Stunden-Sprint, Bedienkonzept, offene Punkte v13-44.
Stand 2. Dez. 2026, 15:30, Version v13-66. Status: **erledigt** · **teilweise** · **offen** · **ungeprüft** (gebaut, nicht am iPhone geprüft).

## Speicher und Technik
| Auftrag | Status | Fundstelle |
|---|---|---|
| Texturen am Telefon je Kanal begrenzt | erledigt | v13-5x, 00:44 |
| CPU-Kopien der Modelle freigeben | erledigt | 01:07 |
| Bahnhof, Dom, Synagoge, Gelände entladen ab 900 m | erledigt | 01:24 |
| Speicherwächter + Absturzmerker | erledigt | 01:35 |
| Doppelte Texturen teilen | erledigt | 01:54 |
| sparsam=1 durch Automatik ersetzt | erledigt | 07:33 |
| Fehlermeldung statt schwarzem Bildschirm, Brotkrumenspur | erledigt | 06:39–07:22 |
| syn_aussen/syn_innen.glb + tote Zweige entfernt | erledigt | 06bf676 |
| Materialbibliothek (615 MB Kopien → 14 MB; Telefon 512/256) | erledigt · ungeprüft | v13-63, v13-66 |
| Fernstufen der Häuser (LOD2 mit Fassadenbild) als Ring um den Spieler | erledigt · ungeprüft | v13-63 |
| KTX2/Basis | offen (Werkzeug in dieser Umgebung nicht freigegeben) | – |
| Zonen-Raster mit festen Budgets, BUDGET.md, Prüfskript | offen | – |
| Fehler „reading 'r'“ beim Teleportieren | ungeprüft: in 30 Testsprüngen nicht aufgetreten | v13-63 |
| 404 auf w/occ|hoe 2_12…3_13 (Kartenrand) | offen (harmlos) | – |
| Basismessung an 6 Punkten | erledigt (Rechner, Testbrowser) | Bericht 2. Dez. |

## Sichtbare Fehler
| Auftrag | Status |
|---|---|
| Litfaßsäule auf den Gleisen | erledigt (v13-64, jetzt Bahnhofsvorplatz) |
| Requisitentafeln aus der Welt | erledigt (abgeschaltet; Code bleibt als Testhilfe) |
| Weidenkorb am Ballon | erledigt (08:21) |
| Synagoge im Ortsmenü | erledigt (08:21) |
| Lok vorne unvollständig | offen |
| Räder + Treibstangen drehen | offen |
| Ausstieg auf anderem Gleis, Intro +10–20 s | offen |
| Unterführung Bahnhof | offen |
| Schwebende Objekte (Prüfskript) | offen |
| Synagoge: Eingangstreppe links doppelt | offen (Stelle noch nicht gefunden) |
| Laufen in Gebäuden (Synagoge, Verlagshaus) | offen |
| Dom-Fenster in der Luft | offen |

## Stadt und Welt
| Auftrag | Status |
|---|---|
| Häuserfronten an echte Häuser (Zweck des 147-MB-Pakets) | teilweise: 368 hausgenaue Häuser aus P01–P11 ersetzen die Füllbebauung; Bausteine an bestehenden Häusern offen |
| Probefassade raus | offen (Schalter ab Werk aus) |
| Dom begehbar (P02) | offen – nächster Block |
| Marienplatz 16 (P03a) statt Kino; Kino an Stelle eines langen Füllhauses an der Pader | erledigt (v13-67) |
| P06a Inselbad, P08b, P09, P10 (äußere Viertel, Natur) | offen |
| Innenräume der Pakete (Erdgeschosse, Kirchen) | offen |
| Ortsklänge P12 | erledigt · ungeprüft (v13-65) |
| Ton Landfahrten (24 Rollen) | offen |
| Laternen/Bänke konsistent | offen |
| NPC-Dichte (Rathaus/Markt voller, keine leeren Gebiete) | offen |
| Regen: Spuren und Spritzer in Pfützen | offen |
| Stadtrand bis z≈900 ausdünnen | offen |
| Flugplatz-Übergang | offen |
| Ballon: Kollision mit Dächern, Kamera außen/innen | offen |
| Waldkulisse am Handy | offen |
| Jahreszeit: Laubkronen kahl | offen |

## Bedienung
| Auftrag | Status |
|---|---|
| Rechner: Pointer Lock, E/Q/M/Tab, Rechtsklick Kamera | erledigt · ungeprüft (v13-64) |
| Gamepad: Sticks, A/B/X/Y, Start/Select, Rütteln | erledigt · ungeprüft (v13-64) |
| Haptik-Modul | vorhanden (hap()), um Gamepad-Rütteln ergänzt |
| Aktionsschicht (Geräte → Aktionen) | teilweise (Rechner/Pad laufen über feste Plätze; Touch noch alt) |
| Interface „Rahmen und Bild“ (unsichtbare Zonen, R-Bogen, max. 3 Knöpfe) | offen |
| Kombinationen (Flanken, Abrollen, Lauschen, Serie …) | offen |

## Neue Spielwelten
| Auftrag | Status |
|---|---|
| Auto-Landfahrt Route A | offen |
| Pader schwimmen / Inselbad | offen |
| Flugzeug Klemm fliegbar | offen |

## Reihenfolge für den nächsten Block
1. Dom begehbar (P02) · 2. Synagoge-Treppe, schwebende Objekte, Laufen in Gebäuden · 3. Bahnhof (Lok, Räder, Ausstieg, Unterführung) · 4. Interface „Rahmen und Bild“ + Kombinationen · 5. P06a/P08b/P09/P10 in die Gesamtkarte · 6. Erdgeschoss-Innenräume · 7. KTX2 + Zonenbudgets · 8. NPC-Dichte, Laternen, Regenspuren · 9. Landfahrt, Pader, Flugzeug

## v13-75 · Pader (2. Dez. 2026, abends)
- erledigt: Pader-Arme in der Stadt gut 1 m unter Gelaende, Ufermauern Kalkbruchstein mit Abdeckplatten, unten nass/veralgt; 7 Bruecken mit Bruestung, Stirnseite, Unterseite; Wasser dunkel, spiegelnd, zieht in Fliessrichtung; Bodenplatte per Maske ausgespart (w/pader/maske.png); Wasser nicht begehbar.
- erledigt: Pader vor der Stadt bis Neuhaus (4,8 km) mit Boeschung, Aue, Schilf, Kopfweiden/Erlen, eingeschnittenem Bett, stetig fallendem Wasserspiegel; Ortsmenue „An der Pader, vor der Stadt"; Wassergeraeusch am Fluss.
- offen: Schwimmen; Muehlen/Wehre (P06a/P06b Inselbad, Ottilienquelle); Fliessrichtung je Arm; Gelaender an Mauern entlang der Strassen; Uferlinie draussen unregelmaessiger.
- Werkzeug: tools/pader_build.py (Quelle t000 Wasser + Fahrweg), Notschalter ?pader=0.

## v13-76 … v13-84 · Nacht 2./3. Dez. 2026
- v13-76 Pader-Wasser: Strömung je Arm (w/pader/fluss.png: Uferabstand + Fließrichtung), Flowmap, Schaum an Ufern, Grund am Rand, Spiegelung der Stadt (gespiegelte Kamera nur nahe am Wasser; Telefon ¼ Auflösung, jedes 2. Bild).
- v13-77 Wehr hinter dem Stadtausgang, Straßenbrücke Westerntor-Nord, unregelmäßige Ufer, natürlicheres Schilf.
- v13-78 Ruderboot (w/boot/ruderboot.glb, CC0): zwei Riemen mit eigenem Schlag, Anrucken/Ausgleiten, Drehen, Strömung, Krängung, Ringe/Tropfen/Bugwelle, Klang; Grenzen Mauer/Brücke/Wehr; Startfahrzeug je Ort im Menü (Boot/Wagen/Rad).
- v13-79/80 Natur nah nach Nils' RDR2-Referenzen: hohes Altgras im Wind (Instanzen nur im Umkreis), dunkle Erde darunter, Wolkenschatten, Gebüsch an Waldrändern, Wallhecken, Kies-Chausseen mit Spuren, dunkle Rinde, Luftperspektive im Nebel.
- v13-81 Ringstraße (~8,7 km) als Weltgrenze, Chausseen münden als T ein; außen Felsen/Zaun/Mauer/Holzleitplanken/Höfe, dahinter bewaldete Hügel; Grenze 7 m hinter dem Rand.
- v13-82 Boot: Kamera weiter weg, Startplatz auf geradem Stück.
- v13-83 Fix Namenskonflikt RING/ringTick (Rathausplatz-Ring war seit v13-81 überdeckt) + Altfehler doppelte rauchStep.
- v13-84 Abstandsentladen: Landfahrten-Ausstattung 60 s nach Verlassen freigeben, Umland-Ausstattung/Gras/Ringgrenze beim Verlassen des Umlands freigeben; Telefon: Autos und Figuren in 512.
- offen: Abstandsentladen Stadt (Straßenausstattung/Laternen/Passanten – Zuordnung der 75/56/51 MB je Modul fehlt noch, braucht Messung je Ladepfad), Gras auf Stadtwiesen, Schwimmen, Gras von oben (Kreuztafeln), Wasser je Arm feiner, Wehre/Mühlen in der Stadt.
- Prüfregel neu: vor jedem Push doppelte Funktions-/Variablennamen suchen (`grep -o "function [a-zA-Z_$]*(" | sort | uniq -d`).
- v13-85 Telefonstufe griff bei TextureLoader-Bildern nicht (Relief/Rauheit Böden, Ufermauern jetzt 512); Messhilfe `__texMem()`.
- v13-86 Messung Telefon (Route Bahnhof → Westerntor → Rathaus → Dom): Bilder v/m 279 MB, davon 131 MB > 400 m entfernt; größter Posten v/m/bstr.glb 75 MB, rosenstrasse_m 25, Autos (l/) 57 MB davon 50 weit weg. Bahnhofstraße wird jetzt ab 650 m (Telefon) freigegeben und nah neu geladen (getestet: weg am Dom, wieder da am Bahnhof).
- offen: Rosenstraße (hängt am Dachboden DA – vorsichtig), geparkte Autos weit weg, Passanten-Bilder 1K am Telefon (Held nutzt dieselben Modelle).

## v13-113 · Hochformat (9. Dez. 2026)
- erledigt: Spiel und Hauptmenü auch hochkant spielbar (Drehhinweis, Spielpause hochkant und Quer-Sperre entfernt; Manifest „any“).
- Kamera: Brennweiten bleiben fürs Querformat gesetzt; hochkant rechnet `PerspectiveCamera.updateProjectionMatrix` daraus den senkrechten Winkel (gut die Hälfte des Querformat-Ausschnitts, max. 90°, in Filmszenen 2/3 und max. 96°). Schulterblick hochkant 4,0 m Abstand, Figur näher zur Bildmitte (0,24 m statt 0,42 m seitlich).
- Sucher hochkant im Format 2:3, Abzüge dann 1000×1500.
- Oberfläche: eigener Block `@media (orientation:portrait)` am Ende des Stils (Ladebild unten, Untertitel über den Daumen, Antworten als Tafel unten, Dokumente volle Breite).
- Messung (Swiftshader, gleicher Ort): hochkant weniger Zeichenaufrufe und Dreiecke als quer (z. B. 741/990 Tsd. gegen 786/1,6 Mio.), Bildzeit nicht schlechter.
- offen: Schulterblick mit Figur hochkant am Gerät prüfen (Figur lädt im Testbrowser nicht).

## v13-114 bis v13-117 · Rechner-Fassung für Vagon (10.–13. Dez. 2026)
- v13-114 erledigt: Ladevorrang am Telefon (Spielfigur, Fahrer, Bewegungen vor Autos und Passanten); vorher kam die Figur als letztes von rund 70 Modellen.
- Auftrag 13. Dez.: Vorzeige-Ausschnitt Bahnhof → Westerntor → Westernstraße → Marienplatz in einer Abendstimmung, flüssig am Rechner, Windows-Build für Vagon. Alles nur am Rechner (`QS.an`), Telefon unverändert.
- erledigt: Stufen HD/Hoch/Ultra mit Automatik (`QS`), Kinoqualität repariert (silbergraue Figuren), Abenddämmerung als Grundstimmung (`WET.man='daemmer'`), Fensterlicht (auch schlichte Scheiben), Laternenlicht (drei echte Lichter), Scheinwerfer, Vorladen mit echtem Fortschritt (`VOR`), Gehen/Laufen an der Tastatur, Schultertasten am Gamepad, Blickweite beim Fahren, Diagnosefeld oben Mitte.
- erledigt: Windows-Build startet im Vollbild (`--direkt`, `--fenster`), Anleitung `desktop/VAGON.md`.
- ungeprüft (nur auf echter Grafikkarte prüfbar): Bildrate je Stufe, Vorladezeit, Ruckler beim Gehen, Speicherbedarf am Marienplatz. Im Testbrowser (Software-Grafik, 7 GB) bricht die Rechner-Fassung beim Ortswechsel über mehrere Viertel aus Speichermangel ab – ungepackte 2K-Bilder; Abhilfe ist der KTX2-Schritt.
- offen: Strecke bis Rathaus/Dom/Synagoge, Pader mit Boot, Landfahrt/Natur (Wind, Spuren, Schäden), Nachladen in Portionen (Kachelaufbereitung läuft am Stück), KTX2, vorberechnetes Licht.

## v13-119 · Hausbauteile, Fenster und Prüfmodus am Rechner (13. Dez. 2026 abends, Runde 1)
Auftrag (Nils): Ästhetik-PRD am Rechner umsetzen, parallel mit ChatGPT als Zulieferer, in Zwei-Stunden-Runden.
- Prüfmodus mit festen Kameras (`?pruef=`), leere Fassung ohne Figuren (`&leer=1`), Bildeffekte schaltbar (`?fx=`), Diagnose mit F3.
- Fenster: `fensterRechner` für alle Scheibenmaterialien der Stadtkacheln, darunter erstmals „Historisches Glas – Mittelgrund“.
- Hausbauteile: `HD`/`hdWand`/`hdScheibe`/`hdPflaster`, Wiesenraster `w/zu/wiese.png` aus `tools/hausboden.py`.
- Zulieferung eingebaut: BEL-ECKHAUS-01 (Maße als Vorschlag), MAT-GEHWEG-01, MAT-WERKSTEIN-01, HDR-DAEMMERUNG-01 (nur Spiegelbild).
- Alles hinter `QS.an` bzw. `HD.an` (nur Rechner). Abschaltbar: Zahnrad → Ansicht → Hausbauteile, `?haus=0`.
