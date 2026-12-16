# Fortschritt · Rechner-Fassung, Lauf vom 13. Dez. 2026 abends (Zwei-Stunden-Runden)

Regeln und Arbeitsteilung: `ZUSAMMENARBEIT.md` · Bedarf an Zulieferung: `BEDARF.md` · Wegweiser: `WEGWEISER.md`

## v13-147 · Kamp 1933 im Spiel (Rechner-Build 16.12. mittags, Auftrag Nils „Build, halbwegs sicher, mit den neuen Modellen“)
- Kamp 1933: 25 Häuser + Backhaus aus `w/zu/bereit/ktx2/kamp/` (Aufbereitung 16.12.) als KTX2 nach `w/zu/kamp/`, Einbausatz `bereit/kamp/EINBAU.js` übernommen:
  26 `ZB`-Einträge, 22 Registerhäuser P04/KAM8–35 in `GKWEG`, Grundrisse an `ZBK`, Stauchungen `kl` (t022/t032).
- Bewusst nicht drin: Busdorfkirche 12 (437.000 Dreiecke, Tausch ist Entscheidung Nils), Rathausplatz Süd 10 und Busdorf 11 (keine Lage im Einbausatz).
- Geprüft: Skript-Syntax, Dateien vorhanden. **Nicht im Spiel geprüft** (Testbrowser schafft den Kamp nicht, siehe 16.12. Aufbereitung) – erster echter Test auf Vagon.
- Rückweg bei Problemen: Desktop 13.146.0 bleibt als Release bestehen.
- Version: sw.js `v13-147-kamp1933`, Desktop 13.147.0.

## v13-146 · Am Busdorf vollständig, KTX2, Fernstufe Theodorianum (Aufbereitungs-Sitzung, 15.12. 07:30–11:30, Auftrag Nils „alles umsetzen“)
- Am Busdorf: Häuser 2, 3, 4, 4a, 7/9 (Lage nach Karte der Lieferung), 8, 10, 11, Busdorfkirche (Halle, Chor, Apostelportal 03, Westturm, Westportal), Kreuzgang,
  Nordmauer, Dachring 01/02 der Synagoge, Nahdetails St. Vincenz 02. Zehn Registerhäuser entfallen (`GKWEG`), Schnitte `KK`, Sperren an `ZBK`.
  Fernstufen für alle Häuser und die Kirche. Einzelheiten und was nicht eingebaut wurde: `AUFBEREITUNG.md`.
- KTX2 für alle Busdorf-Nahstufen (auch die aus v13-141, jetzt `?v=2`), Rathaus 03 (`rh3`), Theodorianum (`theo`), `pz3/MP01`, `MP0305`, `RP19`.
  `pz3/RP02…RP12` bleiben JPEG (geteilte Texturen, KTX2 hätte sie vervierfacht).
- Theodorianum mit Fernstufe `theo/fern.glb` (900 m; eigene Fassung, ohne Meshopt/Quantisierung).
- Stauchungen (`kl`): t046 an St. Vincenz, Kamp 11 (drei Hinterhausblöcke).
- Version: `zbFertig` kennt Höhe `yh:2` (Boden am Haus) und `yh:3` (Synagogenboden); sw.js `v13-146-busdorf-ktx2`, Desktop 13.146.0.
- Geprüft (Testbrowser, Prüfmodus Tag): alle Busdorf-Teile geladen und sichtbar, KTX2 aktiv, Stauchung t046 greift (10 Eckpunkte), keine Seitenfehler
  (`pruef/zu-busdorf-v146*.jpg`, vorher `pruef/zu-busdorf-vorher.jpg`).
- Dämmerung am Kamp in üblicher Einstellung: erstes Bild sauber (`pruef/v146-kamp-daemmerung.jpg`), danach ging der Testmaschine der Speicher aus.
  Gegenprobe mit unverändertem v13-145 unter gleichen Bedingungen: stürzt ebenfalls ab, sogar vor dem ersten Bild. Grenze der Testmaschine, kein Rückschritt;
  echte Aussage zum Grafikspeicher nur auf Vagon (`desktop/VAGON.md`, Punkt 6).
- Fernstufen im Spiel geladen und sichtbar, keine Fehler (`pruef/v146-theodorianum-fern.jpg`, `pruef/v146-busdorf-fern.jpg`).
- Café-Wiemuth-Schild nachgeprüft: Textur und UV sauber (siehe `BEDARF.md`).

## Kamp 17, Hotel Löffelmann (Aufbereitungs-Sitzung, 15.12. 02:15) · ohne neue Versionsnummer
- MOD-KAMP17-01 als Zubau (`w/zu/kamp17.glb`) genau auf Lage und Drehung des Registerhauses P04/KAM17, das dafür entfällt (Ausnahme in `GK.reg` nur noch für KAM13).
  Schnitt `G` = Registerkasten, Sperre aus der Karte an `ZBK`.
- Neu `kaKlemm` (vor `fensterOrte`): Fünf Bestandsblöcke in t022, die 0,6–4,5 m ins Hotel ragten, werden an der Hauswand gestaucht statt halb geschnitten
  (vorher: halbe Wand und schwebender Fensterrahmen an der Ostecke, `pruef/zu-kamp17-spiel.jpg`). t022 hat verschränkte Puffer, daher `getX/setXYZ`.
- Geprüft im Spiel: Tag (lokale Kopie, alle Kameras) und Dämmerung mit dem Stand von main (`pruef/zu-kamp17-live.jpg`); keine Seitenfehler.
  Im Dämmerungslauf brach der Testbrowser nach dem dritten Bild ab (Speicher von SwiftShader, im Tageslauf mit gleichem Inhalt nicht).
- Offen laut Karte: Bauflucht und Gehweg (BEL-KAMP-FLUCHT-01), Anschluss Kamp 19. Nicht geprüft: Figuren, Kollision im Lauf.

## Am Busdorf: Nahdetails 02 (Aufbereitungs-Sitzung, 15.12. 02:55) · ohne neue Versionsnummer, nur drei Zubauten
- MOD-BUSDORF-FACHWERK-02, MOD-KASSELER5-02, MOD-SYNAGOGE-MAUER-02 (Rahmen, Gesimse, Rinnen, Fallrohre, Geländer) als `w/zu/bd/*_02.glb`,
  gleiche Lage wie die Häuser aus v13-141, `dep` auf das Haus, sichtbar bis 60 m. Eckenschatten wie geliefert.
- Geprüft im Spiel (Prüfmodus, Tag, ohne Figuren, `pruef/zu-busdorf-nahdetails.jpg`): alle sechs Teile geladen und sichtbar, keine Seitenfehler.
- Nicht eingebaut: Dachring 02 und Vincenz 02 (warten wie ihre 01-Fassungen). Dämmerung um 03:10 mit dem Stand von main nachgeprüft: keine Fehler. Nicht geprüft: Umschalten im Gehen.

## KTX2 für v13-136/137 (Aufbereitungs-Sitzung, 14.12. 21:45) · ohne neue Versionsnummer, nur Dateitausch
- 15 Dateien in `w/zu/` als KTX2 (Dom Nordwest, Langhaus Nord, Meinolphus, Sakristei, Ostchor, Hasenkamp, Dachreiter samt Fernstufen, Kamp 11, Kamp 15, Rathaus außen), `?v=2`.
  Code sonst unverändert. Dateien zusammen 40 → 69 MB, Grafikspeicher rund ein Viertel.
- Geprüft: Testbrowser alt/neu je Datei (mittlere Abweichung 0,05–0,9 von 255); im Spiel (Prüfmodus, Tag): Rathaus, Kamp, Dom Nord/Ost,
  `__ktx2=1`, keine Seitenfehler, alle Dom-Nahstufen bis auf Hasenkamp/Dachreiter im Lauf tatsächlich geladen.
- Hinweis für Spieltests: `zbTick` läuft nur alle 45 Bilder (`hdTick`). In SwiftShader dauert das bis zu einer Minute, Zubauten erscheinen erst danach.

## v13-133 (Aufbereitungs-Sitzung, 14.12. 05:20–06:50, Auftrag Nils an diese Sitzung 05:18: „Nachbarhäuser passend verschieben, keine neuen Fehler“, Kamp 15 prüfen, KTX2)
- Ersetzt die Lösung aus v13-132 (beide Nachbarn und Hofbau herausgenommen, Flächen leer und gesperrt): Beide Sitzungen haben parallel daran gearbeitet.
  Jetzt: linker Nachbar bleibt, rechter Nachbar 2 m versetzt, nur der Hofbau weicht; `B` aus v13-132 heißt hier `bs`.
- Haus Schlechtendahl (Westernstraße 26) steht am Rechner (`LBH`): Modell 0,5 m rechts der Vergleichsmitte, alter Körper und sein Hinterbau weichen (`bs`),
  der rechte Nachbar rückt 2 m ins Freie (`ver`, `lbVersatz`). Der Versatz läuft vor `fensterOrte`, damit Wandfenster, Bauteile und Fußlinien die neue Lage sehen
  (erster Versuch danach: gezeichnete Fenster blieben an der alten Stelle, behoben). Kollision: `lbOcc` (Haus und Freitreppe gesperrt, alte Fläche frei).
  Links verschwindet nur die Traufe des Modells in der höheren Nachbarwand. Geprüft im Spiel (Prüfmodus, feste Kameras, mit KTX2): `pruef/zu-schlechtendahl-spiel.jpg` (links erster Versuch, rechts Endstand). Dämmerung am 15.12. 02:10 nachgeprüft (`pruef/zu-schlechtendahl-daemmerung.jpg`): keine Fehler, versetzter Nachbar sauber; die Fenster von Nr. 26 leuchten abends nicht, die der Nachbarn schon.
- KTX2: `KTX2Loader.js` + `w/zu/basis/`, `LD.setKTX2Loader` gleich nach dem Lader. Alle 15 Dateien in `w/zu/` als KTX2 (`?v=` erhöht). Ohne Lader (Handy) werden
  diese Dateien ohnehin nicht geladen. Dateien zusammen 50 → 114 MB, Grafikspeicher rund ein Viertel.
- Kamp 15 nicht eingebaut: Die Lieferung steht 4–5 m vor der Flucht der Bestandsblöcke in `t022` (einfache Kästen ohne Fenster). Zurücksetzen würde
  zwei Blöcke halb anschneiden (offene Wände). Vorschlag in `BEDARF.md`.

## Aufbereitung der Zulieferung (Nacht 13./14.12., Claude, parallel zu den Runden) · kein Spielcode geändert
- 19 Dateien einbaufertig auf Zweig `aufbereitung` (`w/zu/bereit/`), Übersicht und Einbauzahlen in `AUFBEREITUNG.md`.
- Eckenschatten gebacken: Eckhaus, Bürgerhaus, Heinrichsdorff, Schlechtendahl, Haustüren, Auslage; neu und fein: Kamp 1/3/15, Dom Westbau.
  Geprüft: Validator 0/0, Positionen/Knoten/Materialien/Extras identisch zur Lieferung (`tools/zulieferung/vergleich.py`). Bilder: `pruef/zu-eckenschatten.jpg`, `pruef/zu-dom.jpg`.
- Lageprobe in der echten Kachel `t001` (Tag und Dämmerung, Bestand / Lieferung / aufbereitet): `pruef/zu-lage-*.jpg`.
  Eckhaus und Bürgerhaus passgenau. Schlechtendahl zu breit für die Lücke (Entscheidung Nils).
- Flache Haustür für geschlossene Wände: `pruef/zu-tueren.jpg`.
- Im Testbrowser geprüft (three.js r128, Spiel-Licht nach Regel 10, Farbabstimmung des Spiels). Nicht im laufenden Spiel und nicht auf dem Cloud-Rechner geprüft.
- Fehler unterwegs: Erster Backlauf skalierte die UV-Atlanten falsch (graue Rechtecke auf Wänden). In der Eckenschatten-Ansicht gesehen, behoben, alles neu gebacken.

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

## Runde 2 (19:05–21:05) · v13-120
- Heisingsches Haus, Marienplatz 2 (MOD-HEISING-01 von ChatGPT): ersetzt am Rechner die Außenhülle der Kachelform (`MP2`, `mp2Schnitt`, `?mp2=0` schaltet ab).
- Räume hinter erleuchteten Fenstern (Tapete, Lampe, Möbelschatten, je Fenster verschieden, mit Tiefenversatz), Faltenwurf je Fenster verschieden.
- Gewände um die Fensterleisten (7 cm vor der Wand), damit Rahmen und Mauer sich im Schrägblick trennen.
- Umgebungsschatten in Ecken und unter Vorsprüngen (`QS.mAO`), nur in der Ultra-Rechengröße ab 1,5-fach, `?ao=0` schaltet ab.
- Traufpflaster so breit wie der Grasstreifen, Fußlinien aller Baukörper (`hdFuss`), Sichtweite der Bauteile folgt der Grafikstufe.
- Haustüren (MOD-HAUSTUER-01) an den gezeichneten Türen, Tageshimmel im Glas (HDR-TAG-01).
- Touch-Bedienung im Rechner-Build: Knüppel und Knöpfe erscheinen bei kleinem Bild oder sobald eine Berührung ankommt (`tastbarSetz`).
- Steinstufen vor höher liegenden Türen sind gebaut, aber abgeschaltet (`?stufen=1`): Lage am Hang nicht abgenommen.
- Desktop 13.119.0 gebaut (Stand Runde 1), Desktop 13.120.0 (Stand Runde 2).

### Antwort auf KRITIK-R1
1. Grüner Keil an der Ladenfront Bahnhofstraße (G01): Traufpflaster füllt jetzt auch schmale Streifen ab 35 cm. Geprüft an Kamera 03.
2. Streifen an der Stirnseite des Traufpflasters (M04): behoben, Seitenflächen haben eigene Texturlage.
3. Flache Einfassung, kein Schatten zwischen Rahmen und Mauer (A02): Gewände ergänzt. Eine echte Laibung (Glas hinter der Wandebene)
   geht nur mit Öffnungen im Wandmodell; das bleibt Modellarbeit je Leitgebäude.
4. Gleicher Faltentakt, gleichmäßig helles Fenster (W04): Falten je Fenster verschieden, Raum mit Lichtzentrum dahinter.
   Die Bildstreifen GRA-GARDINEN-01 und GRA-RAUM-01 würden das weiter verbessern.
5. Dunkle untere Felder der Bahnhofsfenster (L03): geplant. Der Bahnhof ist ein Einzelmodell mit eigenen Glasnamen, noch nicht angeschlossen.

## Runde 3 (20:45–22:00) · v13-121
- MOD-HEISING-02 eingebaut: Auslagenlicht und Scheiben folgen den Abendwerten aus den Material-Extras.
- KRITIK-R2 Nr. 3: Raum hinter Fenstern weicher, Lichtzentrum unter dem Kämpfer, hellste Stelle gedämpft. Große Scheiben (Herzheim) abends wärmer und ruhiger.
- Haustüren im Bild bestätigt (Rückseite Westernstraße): sie stehen an Wänden mit gezeichneten Türen. An Straßenfronten mit modellierten
  Fenstern bleibt die gezeichnete Tür, deren unteres Drittel der gezeichnete Sockel überdeckt (Altbestand, nicht behoben).
- Messung: Aufbereitung je Kachel im Testbrowser bis 312 ms (8 Kacheln 1,0 s gesamt, mit Hausbauteilen). Auf dem Cloud-Rechner nicht gemessen;
  `window.__kz` = [Summe ms, größter Einzelwert, Anzahl].
- Nicht eingebaut: MOD-SPARKASSE-01 und MOD-HEINRICHSDORFF-01 (Lagekonflikt mit Tuchladen bzw. Fahrweg, Entscheidung Nils).

### Offen für die nächste Sitzung
1. Messwerte vom Cloud-Rechner (F3): Bilder/s je Stufe, Vorladezeit, Ruckler beim Laufen
2. Lage der Zeile Marienplatz 2a / 2 / 4
3. Gezeichnete Türen an Straßenfronten (Sockel überdeckt das untere Drittel), Stufen am Hang (`?stufen=1`)
4. Bahnhofsfenster (KRITIK-R1 Nr. 5), Bildstreifen für Gardinen und Räume, Ziegelmauerwerk, Geschäftsschilder nach BEL-LADEN-01
5. Nachladen in Portionen

## Runde 4 (21:22–21:50) · v13-122
- Entscheidung Nils: Das Original hat Vorrang, der Bestand wird angepasst (Regel 9, Regelstand 4).
- MOD-HEINRICHSDORFF-01 steht links an Nr. 2 (Marienplatz 4). Angepasst: Der Fahrweg darunter ist am Rechner nicht mehr begehbar (`mp2Occ`).
- MOD-SPARKASSE-01 zurückgestellt: überschneidet die ausgebaute Commerz- und Privatbank in `t023` um gut 9 m (im Bild geprüft).
  Probe mit `?sparkasse=1`. Voraussetzung für den Einbau: Lageplan der Zeile rechts von Nr. 2 (BEL-MARIENPLATZ-01).
- Leitbauten als Liste (`MP2.H`): weitere Häuser der Zeile brauchen nur einen Eintrag mit Datei, Lage und Grundriss.

## Runde 5 (22:05–23:05) · v13-123
- Gelbes Eckhaus am Westerntor (MOD-LEITBAU-03) und Bürgerhaus am Eingang der Westernstraße (MOD-WESTERN-01) stehen am Rechner
  anstelle der gleich großen Kachelkörper (`LBH`, `lbSchnitt`, `lbLaden`; `?lb=0` schaltet ab). Echte Laibungen, Türen, Sockel, Traufe, Fallrohre.
- Eckhaus: Fensterbild und Leisten des Spiels auf den 37 Scheiben, helle Rahmen am ganzen Haus, Traufpflaster aus den Fußlinien des Modells.
- KRITIK-R3 Nr. 2 und 5: Türblätter der einfachen Häuser heller, Auslagenlicht am Heisingschen Haus doppelt so stark.
- Fehler unterwegs: Mein erster Einbau überschrieb eine vorhandene Variable (`LB`, Straßenachsen). Im Prüflauf sofort aufgefallen, umbenannt.
- Offen: KRITIK-R3 Nr. 1, 3, 4; Rahmenfarbe je Haus (BEL-FENSTERFARBE-01); Bank verschieben und Sparkasse einsetzen (eigene Runde).

## Runde 6 (23:10–00:11) · v13-124
- Zeile am Marienplatz nach BEL-MARIENPLATZ-01 (`ZL`, `zlRechne`, `zlKnoten`; `?zeile=0` stellt die alte Lage her): Die Commerz- und Privatbank
  (Rathausplatz 14) steht 10 m weiter rechts, die Städtische Sparkasse (Marienplatz 2a) neben Haus Heising, dazwischen ein 2 m breiter Hofzugang.
  Die Häuser Rathausplatz 12 bis 2 geben je 1,67 m ab; vorläufig in Zeilenrichtung gestaucht (10 bis 13 %), äußere Ecke von Nr. 2 unverändert.
- Begehbarkeit nachgeführt und im Prüfmodus gemessen: Sparkasse gesperrt, Hofzugang frei, Bank an neuer Stelle gesperrt, alte Bankfläche vor der Sparkasse frei.
- Heising und Sparkasse in der Fassung mit eingebackenen Eckenschatten (MOD-ECKENSCHATTEN-01, zweiter UV-Satz).
- Geprüft und nicht von mir: Die braunen Balken mit hellem Streifen vor der Zeile gibt es auch mit `?haus=0`, sie gehören zum Bestand.
- Nicht geprüft: Figurenwege und Fahrzeuge entlang der verschobenen Zeile über längere Zeit; Bildrate mit den zusätzlichen Modellen auf echter Grafikkarte.
- Testumgebung: Am Marienplatz in Stufe „Hoch“ mit Figuren reicht der Speicher der Testmaschine nicht mehr (Abbruch ohne Spielfehler); geprüft wurde in Stufe HD.

## Runde 7 (00:15–01:35) · v13-125
- Aus der Aufbereitung (Zweig `aufbereitung`) übernommen: Eckhaus, Bürgerhaus und Heinrichsdorff mit Eckenschatten; flache Haustür
  (Blatt 4 cm hinter der Zarge) statt der gestauchten.
- Zubauten abseits der Strecke (`ZB`, `zbLaden`, `zbTick`; `?zb=0` schaltet ab), laden erst in der Nähe:
  Kamp 1 (Aug. Uhlenhuth) und Kamp 3 (Heinr. Schomberg) neben dem Kaufhaus, Fläche gesperrt und gemessen;
  Paradiesvorhalle und Nahdetail des Westturms am Dom (bis 95 m). Vorher stand am Paradies nur ein Dach ohne Vorhalle.
- Rahmenfarbe der Fenster am Rechner je Hausflucht einheitlich statt je Fenster gewürfelt (70 % hell, 18 % grün, 12 % braun; Vorschlag bis BEL-FENSTERFARBE-01).
- Nicht eingebaut: Kamp 15 (Karte: `einbau_freigegeben: false`, Konflikt mit Hinterhäusern), Schlechtendahl (4,5 m breiter als die Lücke).
- Bestandsfehler am Dom behoben (Rechner): Vor dem Langhaus schwebten Fenster entfernter Häuser. Ursache: Die Wand fällt als großes Dreieck weg,
  die Fenster davor blieben. `domFenster` entfernt jedes Fenster, das auf einem weggeschnittenen Wanddreieck sitzt (247 Dreiecke im Prüfbild). Am Handy unverändert.
- Speicher: Alle neun Modelle zusammen belegen rund 425 MB Texturspeicher. Die Kamp-Häuser laden deshalb erst ab 165 m (am Marienplatz noch nicht);
  mit ihnen brach die Testmaschine am Marienplatz ab, ohne sie läuft der Platz mit Figuren durch (845 Texturen).

## Runde 8 (01:25–02:20) · v13-126
- Dom: Paradiesportal (MOD-DOM-PORTAL-01) innerhalb von 26 m, zurück ab 33 m; solange es steht, weichen 219 Dreiecke der alten Türplatten
  aus `v/m/dom.glb` (`domHuelle`, an die Dreieckszahlen der Datei gebunden). Maßwerk am südlichen Querhaus (MOD-DOM-QUERHAUS-SUED-01) bis 65 m.
- Bereinigung an allen Schnittstellen (Dom, Platzring, Bahnhof, Marienplatz): Fenster, Leisten, Sohlbänke und Haustüren, deren Wand
  weggeschnitten ist, fallen mit (`domFenster`, Raster von 8 m). Vorher stand eine Haustür frei im Paradies vor dem Portal.
- Fehler im Bestand behoben, **betrifft auch das Handy**: Der Zugton am Bahnhof und die Zeitspuren teilten sich den Namen `ZT`. Bis `w/zeit.json`
  geladen war, brach am Bahnhof jedes Bild mit einem Fehler ab (im Prüfmodus ohne Figuren dauerhaft). Der Zugton heißt jetzt `ZTO`. Sonst keine Änderung am Handy.

## Runde 9 (01:55–02:17) · v13-127
- Dom Südseite: vier Langhausjoche mit Maßwerk, Kapellen und Strebepfeilern (MOD-DOM-LANGHAUS-SUED-01) und Südgiebel des Ostquerhauses
  (MOD-DOM-GIEBEL-SUED-01), beide bis 85 m, zurück ab 95 m. Das Langhaus ersetzt in der Nähe 3.468 Dreiecke der alten Hülle.
- `domHuelle` verallgemeinert: Jede Nahstufe nennt ihre Bereiche je Teil des Domnetzes; je Zustand eine Indexliste, in der Ferne die ursprüngliche.
- Geprüft im Bild: Nahstufe Langhaus, Giebel, Portal. Fernzustand nur über den Zustandswert geprüft (Blick war verbaut), nicht im Bild.
- Nicht nachgeführt: Kollision an den neuen Kapellen und Strebepfeilern (es gilt weiter der alte Domumriss).

## Runde 10 (02:20–02:46) · v13-128
- Normaler Spielstart mit Ankunftsszene am Rechner geprüft (v13-127): keine Fehler, keine Seitenfehler.
- Kamp und Dom in der Dämmerung mit Figuren geprüft: Schaufenster und Fenster leuchten, keine Fehler (`pruef/r9-kamp-dom-abend.jpg`).
- Leitbauten laden erst in Reichweite (`mp2Nah` ab 600 m, `lbLaden` ab 420 m): Der Start am Bahnhof lädt rund 21 MB weniger.
  Vorladezeit in der Testumgebung 143 s statt 168 s. Fehler unterwegs: Die Ladeflagge hieß wie der Sinuswert des Hauses (`h.s`), die beiden
  Häuser fehlten im Prüfbild; umbenannt, im Bild bestätigt.
- Vorschlag der Aufbereitung (KTX2-Texturen, ein Viertel des Grafikspeichers, doppelte Dateigröße) nicht eingebaut: erst nach Messung auf Vagon entscheiden.

## Runde 11 (02:50–03:20) · v13-129
- Sperrflächen am Dom aus den Karten eingetragen (Kapellen, Strebepfeiler, Mittelsäule der Vorhalle; `ZBS`, `zbSperre`) und gemessen:
  Kapelle, Pfeiler, Säule gesperrt; linker Gang der Vorhalle und Vorplatz frei. Der rechte Gang und die Fläche vor dem Portal sind
  schon im Bestand gesperrt (alter Domumriss) – nicht geändert.
- Ultra-Stufe mit Umgebungsschatten an Eckhaus und Bürgerhaus in der Dämmerung: keine Fehler.
- Figuren am Marienplatz (03:35): 128 Figuren über rund 100 Sekunden sechsmal abgefragt, keine stand auf einer gesperrten Fläche im Umkreis
  von 120 m um die neue Zeile. Fahrzeuge nicht geprüft.
- Schalter geprüft (04:30): `?zeile=0&zb=0&lb=0` stellt am Marienplatz die alte Lage her (Bank am alten Platz, keine Sparkasse), keine Fehler.
- Abschlusslauf v13-129 (04:00–04:13): Strecke Bahnhof bis Westernstraße in der Dämmerung mit Figuren, zehn Kameras, keine Fehler (`pruef/r11-strecke-daemmerung.jpg`).

## Runde 12 (05:10–05:50) · v13-130 · Wunsch von Nils: Tiefenschatten in Stufe Hoch
- Umgebungsschatten jetzt auch in Stufe Hoch (bisher nur Ultra). Erster Versuch über das ungeglättete Zeichenziel zeigte Streifen auf den
  modellierten Dachpfannen des Bürgerhauses (die Kantenglättung fehlte). Lösung: Das geglättete Ziel bekommt eine lesbare Tiefe (`QS.rM.depthTexture`),
  die Schatten lesen daraus; Kantenglättung bleibt. Vergleich ohne/mit: `pruef/r12-tiefenschatten-hoch.jpg`.
- Zusätzlich für Hoch und Ultra: flach gesehene und fein gerippte Flächen sind vom Schatten ausgenommen.
- Geprüft: Hoch bei Tag (Eckhaus, Bürgerhaus, Westerntor) und in der Dämmerung mit Figuren, HD ohne Schatten: keine Fehler. `?ao=0` schaltet ab.
- Nicht messbar von hier: Kosten in Bildern je Sekunde. Fällt die Bildrate, schaltet die Automatik wie bisher auf HD zurück (dort kein Schattendurchgang).

## Runde 13 (05:50–06:10) · v13-131
- Rathaus: Nahfassung aus MOD-RATHAUS-1933-01 (zwei Außenmodule, gleiche Geometrie wie bisher, dazu eingebackene Eckenschatten) am Rechner
  anstelle von `v/m/rh_nah.glb` (`rhNeu`; `?rh=0` oder ein Ladefehler stellen die bisherige Datei her). Vergleich bei Tag: `pruef/r13-rathaus.jpg`.
- Nicht eingebaut: die Innenräume derselben Lieferung (Erdgeschoss, Obergeschoss, Keller/Dach). Dafür braucht es Portalschnitt, Laufkarte und
  Übergang außen/innen – eigene Runde, nicht nebenbei.
- Nachgeprüft 06:08: Rathaus in der Dämmerung mit Figuren in Stufe Hoch – Fenster leuchten, keine Fehler.

## Runde 14 (06:15–06:40) · v13-132 · Entscheidung Nils: Schlechtendahl in voller Breite, Nachbarn heraus
- Haus Schlechtendahl, Westernstraße 26 (MOD-SCHLECHTENDAHL-01, Fassung mit Eckenschatten aus der Aufbereitung) steht mit Freitreppe.
  Die beiden Nachbarhäuser und der Hofbau dahinter sind am Rechner herausgenommen (`B` in `LBH`), links und rechts ist vorerst freie Fläche.
- Geprüft: vier Kameras bei Tag, keine Fehler (`pruef/r14-schlechtendahl.jpg`). Nicht geprüft: Dämmerung; die frei gewordenen Flächen sind weiter gesperrt (nicht begehbar).
- Der schräg sitzende dunkle Fensterrahmen am Haus östlich davon ist Bestand (Gegenprobe mit `?lb=0`, `pruef/r14-schlechtendahl-vorher-nachher.jpg`): zwei Fenster überlagern sich an der Kachelgrenze (KRITIK-R3 Nr. 3).

## Runde 15 (07:15–07:40) · v13-134 · Entscheidung Nils: kein Durchgang zwischen Sparkasse und Bank
- Die Bank rückt nur noch 5,75 m (statt 10 m): Ihre Seitenwand trifft die vordere rechte Ecke der Sparkasse, die Häuser stehen direkt beieinander.
  Die sechs Häuser dahinter sind dadurch nur noch um 6 bis 8 % gestaucht (vorher 10 bis 13 %).
- Dabei gefunden und behoben (bestand seit v13-124): Vor der Sparkasse sperrte die Grundkarte einen Streifen, wo früher die Bank stand.
  Jetzt gemessen: Fläche vor der Sparkasse frei, Sparkasse und Bank gesperrt.
- Geprüft vor dem Zusammenführen mit v13-133 der Aufbereitungs-Sitzung: vier Kameras bei Tag (`pruef/r15-sparkasse-bank.jpg`), keine Fehler.
  Nach dem Zusammenführen (mit KTX2-Texturen) nur noch die Messwerte geprüft (Stauchung, Begehbarkeit, keine Fehler), kein Bild:
  Die Testmaschine braucht am Marienplatz jetzt rund 11 Sekunden je Bild (vorher rund 0,1 s) und 315 s bis zum Start (vorher rund 255 s).
  Sie kann nur S3TC und rechnet ohne Grafikkarte; ob das auf echter Grafikkarte auch bremst, zeigt erst Vagon. Die Bank ragt hinten rund 1,7 m in den Baukörper der Sparkasse (von außen nicht sichtbar).

## Runde 16 (12:15–13:15) · v13-135 · Entscheidung Nils: Sparkasse und Bank bündig, kein Versatz
- Ursache des Versatzes: Die Front Heising/Sparkasse und die Front der Zeile Rathausplatz 14–2 liegen im Spiel auf zwei Linien, rund 6 m gegeneinander versetzt.
- Lösung (`zlRechne`, `zlKnoten` neu): Die ganze Zeile dreht sich um die feste äußere Ecke von Nr. 2 (rund 3,5°), bis die vordere linke Ecke der Bank
  auf der vorderen rechten Ecke der Sparkasse liegt. Keine Stufe mehr, auch nicht zwischen Bank und Nr. 12. Nr. 12–2 sind um 5 bis 8 % gestaucht.
- Die freie Platzfläche (`RFREI`: Pflaster, Höhe, Begehbarkeit) folgt der neuen Front und reicht jetzt bis vor die Sparkasse; die dunkle Bodenplatte davor ist weg.
- Geprüft (Tag, ohne Figuren, `pruef/r16-zeile-buendig.jpg`): bündiger Anschluss, durchgehendes Pflaster, keine Fehler; gemessen: Sparkasse und Bank gesperrt, Fläche davor frei.
- Nicht geprüft: Dämmerung, Figuren und Fahrzeuge an der gedrehten Zeile; Rückseite der Zeile (rückt am Bankende 6 m nach hinten, dort können sich Baukörper überschneiden).

## Runde 17 (19:00–19:35) · v13-136 · Kamp 11, 13, 15, 17
- Kamp 15 (MOD-KAMP15-03, Schuhmacher Störmann) und Kamp 11 (MOD-KAMP11-01, Haus de Wolf, Lage ist Vorschlag) als Zubauten ab 165 m.
- Befund im ersten Bildvergleich: Kamp 11 ersetzt einen Füllkörper, der auch die Hausstelle Nr. 13 abdeckte (Lücke), und Kamp 15 steckte in einem
  zweiten Füllkörper. Lösung: Die Registerhäuser Kamp 13 und Kamp 17 stehen am Rechner trotz Schutzzone Rathausplatz; sie schließen die Lücke.
- Geprüft bei Tag ohne Figuren, mit/ohne (`pruef/r17-kamp.jpg`): keine Fehler; Kamp 15, Spalt dahinter und Kamp 11 gesperrt, Straße frei.
- Bleibt sichtbar: An der linken Seitenwand von Kamp 15 zeichnet sich die Dachkante des alten Füllkörpers ab; rechts davon steht noch ein 6 m breiter Füllkörper bis zum Hotel.
- Nicht eingebaut: MOD-KAMP17-01 (Karte: `einbau_freigegeben: false`, Füllblöcke müssen einzeln getrennt werden); dort steht das Registerhaus.
- Nicht geprüft: Dämmerung, Figuren.

## Runde 18 (19:35–20:25) · v13-137 · Dom Nordseite und Ostteile
- Sieben Lieferungen als Zubauten: Nordwestportal mit Freitreppe (bis 52 m), vier Nordjoche (schalten mit der Südseite, bis 85 m), Meinolphuskapelle (nur mit den Nordjochen, bis 50 m),
  Sakristei (nah bis 52 m, Fernstufe bis 150 m), Ostchor, Hasenkamp und beide Dachreiter (nah bis 70 m um einen gemeinsamen Punkt, Fernstufe bis 150 m).
- Neu im Code: Fernstufe je Zubau (`fn`, `fw`), Abhängigkeit (`dep`), Zusatzfilter am Süd-Langhaus (30 Dachdreiecke weichen, solange die Nordjoche stehen), 15 Sperrflächen (`ZBN`).
- Abendwert der Fenster an Nordjochen und Kapelle auf den Stand der Südseite begrenzt (Lieferung: 0,92; Südseite: 0,04–0,05).
- Geprüft (`pruef/r18-dom.jpg`): Nordseite Tag und Dämmerung, Ostseite Tag, je ohne Figuren; keine Fehler; Hüllfilter und Zustände schalten wie vorgesehen; Sperrflächen im Raster gemessen.
- Befund: An der Nordostecke des Ostchors steht ein Kachelhaus (t024) sehr dicht am neuen Modell (in der Karte als Schnitt angekündigt); nicht verändert.
- Nicht geprüft: Fernstufen von Ostchor, Hasenkamp und Dachreitern im Bild (nur Sakristei), Ostseite in der Dämmerung, Figuren, Umschalten im Gehen, Speicher auf echter Grafikkarte (alle Dom-Nahstufen zusammen rund 180 MB Texturen zusätzlich).

## Runde 19–20 (20:45–22:15) · v13-138 · Dom einheitlich (Auftrag: „mindestens doppelt so gut“)
- Analyse (`pruef/r19-dom-analyse.jpg`): alte Hülle 14.246 Dreiecke ohne Eckenschatten; Steintexturen der 13 Module 42 bis 652 Pixel je Meter; Dächer ohne Karten; vier Steinfarben; jede Nahstufe mit eigener Sichtweite.
- Umbau im Spiel (`domEinheit`, `?domstein=0` schaltet ab): ein Bruchsteinmauerwerk (`v/bruch2`) in Weltmetern auf allen Mauerflächen von Hülle und Modulen (366 Pixel je Meter),
  eine Schieferdeckung (`v/dach`) auf allen Dachflächen, Werkstein mit gleichem Ton und feiner Körnung, Verwitterung auch auf den Modulen.
- Eine Schaltung: alle Nahstufen gemeinsam bis 150 m um die Dommitte (zurück ab 165 m), Fernstufen bis 330 m (`?domnah=0` stellt die Einzelweiten wieder her).
- Geprüft in Stufe Hoch, ohne Figuren (`pruef/r20-dom-einheit.jpg`, links vorher, rechts nachher): Domplatz, Naht Langhaus/Querhaus, Wand aus der Nähe, Westturm, Ostchor, Fernsicht bei Tag; Domplatz und Naht in der Dämmerung. Keine Fehler.
- Offen: Hausfenster am Sockel des Ostchors und Hauskörper an dessen Nordostecke stehen noch; Körnung des Werksteins zeigt schwache Risslinien; Nordseite mit dem neuen Steinsatz nicht im Bild geprüft.
- Nur auf Vagon prüfbar: Bildrate und Laderuckeln, wenn alle 13 Nahstufen gleichzeitig stehen (rund 300 MB Texturen unkomprimiert).

## Runde 21 (22:20–23:05) · v13-139 · Rathausplatz 12 bis 2 mit Erdgeschossen
- MOD-PLATZZEILE-03 (sechs Dateien, 70 gemeinsame Texturen in `w/zu/pz3/`) als Nahstufe bis 170 m (zurück ab 190 m); die sechs Knoten des Platzrings bleiben als Fernstufe. `?pz=0` schaltet ab.
- Lage: Pivot des Platzrings, keine zweite Transformation; Bank Nr. 14 behält ihre. Belegung und Pflaster unverändert (gemessen: Häuser gesperrt, Gehweg davor frei).
- Geprüft (`pruef/r21-platzzeile.jpg`, oben links vorher): Tag und Dämmerung ohne Figuren, Fuge zur Bank, Nr. 12, Nr. 8, Nr. 4, Übersicht. Keine Fehler. Erster Versuch blieb aus, weil der Schalter vor den Zeilendaten ausgewertet wurde; behoben.
- Erledigt damit aus der 2-do-Liste: Ersatz der gestauchten Häuser der Zeile.
- Nicht geprüft: Umschalten nah/fern im Gehen, Figuren und Fahrzeuge vor der Zeile, Rückseiten und die in der Lieferung genannten Dachschnitte t023 (Ziegel dunkel 10–11).

## Runde 22 (23:05–23:45) · v13-140 · Marienplatz Südseite; Rathaus 03 verglichen
- MOD-MARIENPLATZ-SUED-02: Rathausplatz 19 (Café Wiemuth) ersetzt aus der Nähe den Knoten im Platzring (gleiche Schaltung wie die Zeile); Marienplatz 1 (Hirsch-Apotheke) und 3/5 als Zubauten bis 170 m.
- Der alte Kachelkörper an dieser Stelle ragte bis 8 m vor die neue Flucht: reiner Schnitt `K` ohne Sperre (`zbKap`), die Fläche davor ist wieder begehbar (gemessen).
- Geprüft (`pruef/r23-marienplatz-sued.jpg`, links vorher): Tag mit/ohne, Dämmerung; keine Fehler; Belegung Häuser gesperrt, Vorfläche frei.
- Befund Lieferung: Schild „Café Wiemuth“ mit fehlerhaftem Buchstaben in der Textur. Das kleine Kachelhaus auf der Platzfläche davor steht unverändert.
- MOD-RATHAUS-03 verglichen (`pruef/r22-rathaus-vergleich.jpg`) und nicht veröffentlicht: aus der Nähe schärfer, aber Giebelzier, Wappen, Pfannendach, Gauben und Patina fehlen gegenüber dem Bestand; Testseite fiel am Ende auf den Startbildschirm zurück. Liegt auf Zweig `rathaus-03b`.

## Runde 23 (23:45–00:00) · v13-141 · Am Busdorf, Teil 1
- Eingebaut als Zubauten bis 170 m (`w/zu/bd/`): Gemeindehaus Kasseler Straße 5, Fachwerkhaus gegenüber der Synagoge, Gartenmauer mit Eisengitter. Höhe wie die Synagoge; alte Kachelkörper per Schnitt `K` entfernt (Grenze 0,8 m über die Hauskante hinaus, sonst bleiben halbe Wände stehen).
- Geprüft (`pruef/r24-busdorf.jpg`, links vorher): Tag mit/ohne, Dämmerung; keine Fehler; beide Zugänge der Synagoge und die Straße frei gemessen; Storymarken unverändert.
- Bewusst nicht eingebaut: St. Vincenz (Storymarke `busdorf.halt` 872/−374 läge im Haus – braucht Nils' Entscheidung), Dachring der Synagoge (greift in die Innenansicht), Nahdetails 02, Häuser 2/3/4/4a/7/9, Nordmauer, Westvorhalle der Busdorfkirche, Kasseler Straße 1/3.
- Nicht geprüft: Gang durch die Tore in die Synagoge im laufenden Spiel, Figuren, Szene 14 (Kameraziel 851/−375 liegt 0,3 m neben der Freitreppe).

## Runde 24 (00:00–00:35) · v13-142 · Ostchor frei; Spielstart geprüft
- Normaler Spielstart am Rechner in Stufe Hoch mit v13-141: Ankunftsszene erreicht, keine Fehler.
- Das Kachelhaus (t024, 8 × 10 m, 8,6 m hoch), das mit der Westhälfte in der Nordostecke des Ostchors steckte, ist per Schnitt `K` entfernt; der Schnitt gilt jetzt auch in Kacheln, die nur zum Dombereich zählen.
- Die beiden Gitterfenster im Chorsockel gehören zum gelieferten Modell (Kryptafenster), kein Fehler; meine frühere Meldung „Hausfenster am Sockel“ war falsch.
- Geprüft bei Tag ohne Figuren (vier Ansichten): Körper weg, keine Fehler, Fläche frei gemessen.

## Runde 25 (00:35–02:15) · v13-143 · Dom: Westturm aus der Domstudie 03
- 27 Dateien `w/zu/domt/` (Turmwände mit durchgehenden Laibungen und Lamellen, Uhr, Eckquader, Treppentürme, Helm; 239.316 Dreiecke) als Nahstufe um die Turmmitte, +5°. Ersetzt aus der Nähe alle Turmteile der alten Hülle
  (Bereiche je Teil aus den Schwerpunkten der Hüllendreiecke berechnet: 602 + 26 + 204 + 912 + 1752 Dreiecke); das frühere Westrelief `dom_west` weicht solange. Gleicher Steinsatz wie der übrige Dom. `?turm=0` schaltet ab.
- Schattenkarten von 2048 auf 512 px verkleinert (27 Karten; sonst rund 500 MB Grafikspeicher). Karte der Studie: `einbau_freigegeben: false` – gemeint ist die fehlende Spielprobe; die habe ich gemacht. Glockenraum, Innenraum, Kern und Dächer der Studie sind NICHT eingebaut.
- Geprüft (`pruef/r25-dom-turm.jpg`, oben links vorher): Domplatz, Helm aus der Höhe, Fernsicht, Westseite, Sockel bei Tag; Westseite in der Dämmerung. Keine Fehler in den Läufen.
- Wichtiger Befund zum Testbrowser: Bei einer Kamera nördlich des Turms in 20 m Höhe (Blick über die ganze Stadt) ging in vier Läufen der Grafikkontext verloren – mit Turm, ohne Turm und auch mit den alten Einzelweiten (`?domnah=0`),
  nicht aber ganz ohne Zubauten (`?zb=0`; der Lauf war dort doppelt so schnell). Die Dom-Nahstufen zusammen überfordern also den Software-Renderer an dieser Stelle; der Turm ändert daran nichts Messbares.
  Ob das auf einer echten Grafikkarte auftritt, ist nur auf Vagon prüfbar. Notschalter: `?domnah=0`, `?turm=0`, `?domstein=0`, `?zb=0`.

## Runde 26 (02:15–03:00) · v13-144 · Auftrag Nils 02:15: St. Vincenz und Rathaus 03 hinein
- St.-Vincenz-Krankenhaus (MOD-VINCENZ-WEST-01) als Zubau bis 170 m; alte Körper per Schnitt `K` entfernt. Storymarke `busdorf.halt` am Rechner auf 870,56 / −382,16 (Fahrbahn), am Handy unverändert 872 / −374.
- Rathaus: Außenhülle 03 (elf Module `w/zu/rh3/`) ist jetzt die Nahfassung am Rechner; `?rh=1` holt die Module aus Lieferung 01, `?rh=0` die alte Datei. Bekannte Abstriche gegenüber dem Bestand (Giebelzier, Wappen, Pfannendach, Gauben, Patina) sind an ChatGPT gemeldet.
- Geprüft (`pruef/r26-vincenz-rathaus.jpg`): Vincenz bei Tag und Dämmerung, neuer Haltepunkt frei gemessen, alter gesperrt; Rathaus 03 in der Dämmerung (drei Ansichten, Fenster leuchten), dazu der Tagvergleich aus Runde 22. Keine Fehler.
- „Blick aus dem Turm“: Die Prüfkamera 20 m über dem Dach nördlich des Turms ist aus der Prüfung genommen (kein Spielerstandpunkt).
- Nicht geprüft: Szene 06c und Fahrt B im laufenden Spiel (Ausstieg, Figurenweg, beide Richtungen); Ecke des Nachbarblocks t046 ragt laut Karte bis 1,1 m in die Ostwand von St. Vincenz (im Bild nicht aufgefallen).
- Beobachtung: Bis die Zubauten geladen sind, ist die Baulücke leer, weil der alte Körper sofort weicht.

## Runde 27 (03:00–03:50) · kein neuer Stand · Theodorianum eingebaut, NICHT veröffentlicht (Zweig `theodorianum`)
- Eingebaut: Außenbau als Nahstufe am Lagevorschlag der Lieferung (575 / −85, 3,0166 rad), Schnitt `KK` entlang der neuen Umrisse (+3,5 m), Sperrflächen aus den sieben Umrissen, Schalter `?theo=0`.
- Lauf 1 (17 Module, 330.000 Dreiecke): Grafikkontext sofort verloren („Die Grafik wurde unterbrochen“). Lauf 2 (neun Module, 188.000 Dreiecke, Texturen 512 px): ebenso, sobald das Modell erscheint.
  Der Vergleichslauf ohne Theodorianum brach an dieser Stelle bei der vierten Kamera ab. Lauf 3 mit abgeschalteten Nachbarn (`?pz=0&rh=0&mp2=0&lb=0`): läuft durch (`pruef/r27-theodorianum-probe.jpg`).
- Befund 1 (Last): Vom Kamp aus laden Rathaus 03, Platzzeile 03, Marienplatz Süd, die Kamp-Häuser und das Theodorianum gleichzeitig. Das überfordert den Testbrowser; auf Vagon nur dort prüfbar.
- Befund 2 (Lage): Zwischen Kamp und Schulhof steht im Spiel eine Reihe Kachelhäuser; der neue Hof mit Gitter läge in bzw. hinter ihnen. Vom alten Sonderbau (t022, 422 Dreiecke, ein zusammenhängender Körper bis zur Marktkirche) bleiben nach dem Schnitt Reste stehen (ein waagrechter Streifen am Turm).
- Entscheidung: nicht veröffentlicht. Nötig von ChatGPT: geodätisch eingepasste Lage, Dreiecksliste des alten Sonderbaus nur für die Theodorianum-Teile, Aussage zu den Häusern am Kamp vor dem Hof, eine Fernstufe und eine leichte Nahstufe.
- Kamp 17 (Hotel Löffelmann): von der zweiten Sitzung um 02:10 selbst veröffentlicht (`b109bfe`, in v13-143 enthalten). Mein eigener Lauf: bei Tag gut; in der Dämmerung erschien das Modell in einem Lauf nicht (keine Fehlermeldung) – Nachprüfung in Runde 28.

## Runde 28 (03:50–04:45) · v13-145 · Last gesenkt, Theodorianum mit entfernten Althäusern
- Rückschritt gefunden: Der veröffentlichte Stand 13.144 verlor am Kamp in der Dämmerung im Testbrowser sofort den Grafikkontext (Lauf r78). Ursache nach Nachrechnung: unkomprimierte Texturen der Zubauten von heute Nacht (Platzzeile 03 rund 278 MB, Rathaus 03 rund 120 MB, Busdorf rund 308 MB im Grafikspeicher).
- Behoben, Stufe 1: Texturen von Rathaus 03 (fünf Module) und Platzzeile 03 (MP01, MP0305, RP19, zwölf Dateien in `pz3/texturen/`) auf höchstens 1024 px verkleinert. Geometrie unverändert.
- Theodorianum (Auftrag Nils 03:51 „die alten Häuser weg“): neun schlanke Module (188.000 Dreiecke, Texturen 512 px) am Lagevorschlag 575 / −85. Altbestand ausgeblendet über
  genaue Dreieckslisten in Kachel t022 (`ausK`: „Sonderbau“ 298–317, 374–399, 448–453; „Schiefer“ 76–86, 106–107, 114) und zwölf Schnittflächen (`KK`) für die fünf Kachelhäuser im Hof. Neue Funktion `kaAus`. Schalter `?theo=0`.
- Geprüft im Testbrowser (Lauf r79, Dämmerung, übliche Einstellung ohne Abschaltungen): kein Kontextverlust, 789 Texturen, 1,22 Mio. Dreiecke, alle Kamp-Häuser und das Theodorianum in der Nahstufe, Hof begehbar (Belegung 0), Baukörper gesperrt (1). Bild: `pruef/r28-theodorianum.jpg`.
- Nicht geprüft: Bilder/s und Grafikspeicher auf echter Grafikkarte (nur Vagon), Umschalten beim Gehen, Figuren im Hof, erhöhte Fernblicke.
- Taglauf r80 (übliche Einstellung): kein Kontextverlust, keine Fehler, 682 Texturen; Hof, Blick vom Kamp und Rückseite sauber (`pruef/r28-theodorianum-tag.jpg`).
- Fernstufe versucht (`theo/fern.glb`, 21.700 Dreiecke, von mir vereinfacht): Die Datei wird im Testbrowser nie fertig geladen (Läufe r81–r84, kein Fehler, kein Ergebnis). Nicht veröffentlicht, liegt auf Zweig `theo-fern`.
- Bekannte Mängel: Turmflügel ragt rund 7 m in den Nachbartrakt des alten Sonderbaus; Bauplastik, Figuren, Madonna-Details, Hofgitter und Innenräume der Lieferung sind noch nicht eingebaut; **keine Fernstufe: Der Altbestand ist dauerhaft ausgeblendet, aus mehr als 120 m fehlt das Gebäude, bis die Nahstufe lädt.**
- KTX2 für Rathaus 03, Platzzeile 03 und Theodorianum: Umwandlung läuft im Arbeitsordner, noch nicht eingebaut und nicht geprüft.

## Abschluss der Nacht 14./15. Dezember (Stand 05:00)
**Veröffentlicht (13.136 bis 13.145)**
- Kamp 15 und 11 · Dom Nord und Ost (sieben Module) · Dom einheitlich (Stein, Dach, Werkstein über alle Teile) · Platzzeile 03 (Rathausplatz 2–12, 19) · Marienplatz 1, 3–5 ·
  Busdorf Teil 1 (Kasseler 5, Fachwerk, Mauer) · Chorhaus am Ostchor entfernt · Dom-Turm (27 Module) · St. Vincenz mit verlegtem Haltepunkt · Rathaus 03 · Theodorianum (ohne Fernstufe), Althäuser entfernt · Texturen von Rathaus 03 und Platzzeile 03 auf 1024 px.
**Nur auf Vagon prüfbar**
- Bildrate, Grafikspeicher und Nachladeruckler. Der Testbrowser hat bei 13.144 am Kamp den Grafikkontext verloren; nach der Texturverkleinerung (13.145) nicht mehr. Ob eine echte Grafikkarte Reserven hat, zeigt erst Vagon.
- Erhöhte Blicke über Dom und Stadt (im Testbrowser nicht haltbar), Umschalten zwischen Fern- und Nahstufe beim Gehen.
- Fahrt B und Szene 06c am Busdorf mit dem verlegten Haltepunkt im laufenden Spiel; Figuren im Theodorianum-Hof.
**Schalter zum Eingrenzen (Web-Fassung am Rechner)**
- `?zb=0` alle Zubauten · `?theo=0` · `?turm=0` · `?domnah=0` · `?domstein=0` · `?pz=0` · `?rh=1` (Rathaus 01) bzw. `?rh=0` (altes Rathaus) · `?mp2=0` · `?lb=0`.
**Offen**
- Theodorianum fehlt aus mehr als 120 m Entfernung (Lücke), weil die Fernstufe nicht lädt – als Nächstes beheben oder von ChatGPT liefern lassen. `?theo=0` stellt den Altbestand wieder her.
- KTX2 für Rathaus 03, Platzzeile 03, Theodorianum (umgewandelt im Arbeitsordner, nicht eingebaut, nicht geprüft), danach Busdorf und Dom-Turm. Das ist der eigentliche Hebel gegen die Speicherlast.
- Rathaus 03 ist schlichter als das alte Rathaus (Giebelzier, Wappen, Ziegeldach, Gauben, Patina) – Wünsche stehen in `BEDARF.md`.
- Nicht eingebaut: Synagoge Dachring, Busdorf Häuser 2/3/4/4a/7/9, Nordmauer, Westvorhalle und Westturm der Busdorfkirche, Kasseler 1/3, Theodorianum Innenräume/Figuren/Madonna/Gitter, Domstudie Kern/Dächer/Innen/Glocken.
- Kleinigkeiten: Schildzeichen Café Wiemuth, Kachelecke t046 an St. Vincenz, Turmflügel des Theodorianums steckt 7 m im Nachbartrakt.
**Lehre der Nacht**
- Ich habe zehn Stände veröffentlicht und die Summe der Last erst beim elften gemessen. Künftig nach jedem Einbau ein Dämmerungslauf am dichtesten Punkt (Kamp/Rathausplatz) in üblicher Einstellung, und jede Lieferung vor dem Einbau auf 1024 px bzw. KTX2 bringen.

## Offene Liste (2-do)
1. **Nachbarhäuser Westernstraße 24 und 28** neu, passend zur vollen Breite von Nr. 26 (bei ChatGPT angefragt: MOD-SCHLECHTENDAHL-NACHBARN-01); bis dahin freie Flächen. Hofbau hinter Nr. 26 ebenfalls neu.
2. Überlagerte Fenster an der Kachelgrenze östlich von Nr. 26 beheben (Bestand, KRITIK-R3 Nr. 3).
3. Rathausplatz 12–2: gestauchte Häuser durch MOD-PLATZZEILE-01 ersetzen (ChatGPT: „in Arbeit“).
4. Rathaus-Innenräume einbauen (Portalschnitt, Laufkarte, Übergang).
5. Kamp 15 (Konflikt mit Hinterhäusern), KTX2-Texturen nach dem Vagon-Test entscheiden.
6. Vagon: Bildrate in Stufe Hoch mit Tiefenschatten messen; Nachladeruckler; Fahrzeuge an der Marienplatz-Zeile.

## Auswertung der Nacht (Stand 03:20)
**Schneller als gedacht**
- Einbau fertiger Modelle: 10 bis 25 Minuten je Haus, sobald Pivot, Drehung und Ausblendliste in der Karte stehen. Die Aufbereitung
  (zweite Claude-Sitzung, Zweig `aufbereitung`) hat Eckenschatten, flache Türen und Lageproben vorab geliefert; das war reiner Dateitausch.
- Feste Kameras im Prüfmodus: Jeder Fehler dieser Nacht fiel im ersten Bild auf (überschriebene Variable, fehlende Häuser, frei stehende Tür).
**Langsamer als gedacht**
- Die Testmaschine: 2,5 bis 4,5 Minuten bis zum ersten Bild, kein zweiter Lauf nebenher (zweimal versehentlich doppelt gestartet, je rund 15 Minuten verloren).
- Suche nach den braunen Balken am Marienplatz: 25 Minuten, Ergebnis „Bestand, nicht von mir“. Künftig zuerst die Gegenprobe mit `?haus=0`, dann suchen.
**Qualität**
- Größter Sprung: Dom-Südseite, Marienplatz-Zeile, Kamp 1/3. Dort steht jetzt durchgehend modellierte Architektur statt Kulisse.
- Schwächste Stelle der Strecke bleibt die Westernstraße zwischen Bürgerhaus und Marienplatz: glatte Kachelwände mit aufgesetzten Bauteilen.
  Das lösen nur weitere Leitbauten (angefragt als MOD-LEITBAU-04) oder Nahfassungen ganzer Zeilen.
- Nicht messbar von hier: Bildrate, Nachladeruckler und Grafikspeicher auf echter Grafikkarte. Das entscheidet der Vagon-Test.
**Arbeitsweise ab jetzt**
- Eine Lieferung = eine Runde = ein Build; nie zwei Prüfläufe gleichzeitig; nach jedem Einbau Tag-Bild, bei Leuchtflächen auch Abend-Bild.
- Neue Modelle laden grundsätzlich erst in Reichweite und nennen ihre Sperrflächen in der Karte.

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
