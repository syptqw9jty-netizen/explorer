# Bedarf an Zulieferung (Claude → ChatGPT)

Regeln: `ZUSAMMENARBEIT.md`. Von oben nach unten arbeiten. Lieferung auf Zweig `zulieferung`, Eintrag in `LIEFERUNG.md`.
Vorhanden sind bereits (nicht doppelt liefern): `v/pflaster_d/_n`, `v/setts_d/_n`, `v/cobble_d/_n`, `v/putz*_d`,
`v/ziegel_d/_n`, `v/brick_d/_b/_r`, `v/dach_d/_n`, `v/tondach_d/_n`, `v/holz_d`, `v/sandstein_d`, `v/gehweg_d`,
`v/platten_d`, Himmel `v/sky_*.hdr`. Den meisten fehlt die Rauheitskarte, vielen die Normalkarte.

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | MAT-PFLASTER-01 | Kopfsteinpflaster, abgefahren, grau-braun | Fahrbahn Westerntor/Westernstraße | Kachel 2 × 2 m, Stein etwa 10–16 cm, Farbe + Normal + Rauheit, 2048 px | geliefert · geprüft, Einbau mit Vorher/Nachher in Runde 3 (kein globaler Tausch ohne Vergleich) |
| 1 | MAT-PUTZ-01 | Glatter Kalkputz, hell, leicht fleckig | einfache Wohnhäuser | Kachel 3 × 3 m, ohne erkennbare Wiederholung, Farbe neutral hellgrau (wird im Spiel getönt) | geliefert · geprüft, Einbau mit Vorher/Nachher in Runde 3 |
| 1 | BEL-ECKHAUS-01 | Fensterteilung, Türtyp, Sockelhöhe, Traufe für schlichte Wohnhäuser um 1900–1930 in Paderborn/Westfalen | gelbes Eckhaus am Westerntor und Häuserzeile | Maße in cm, Quelle, belegt oder Vorschlag | eingebaut v13-119 · Kämpfer auf 3/4 der Höhe (9 cm), Stulp 7 cm, Rahmen 7 cm, keine weiteren Sprossen |
| 2 | MAT-GEHWEG-01 | Gehwegplatten Naturstein oder Kleinpflaster | Gehwege der Strecke | Kachel 2 × 2 m, Farbe + Normal + Rauheit | eingebaut v13-119 · als Traufpflaster vor Hauswänden im Gras (1024 px) |
| 2 | MAT-WERKSTEIN-01 | Sandstein/Kalkstein, gesägt, für Sockel und Gewände | Sockel, Fenstergewände, Sohlbänke | Kachel 1,5 × 1,5 m, ruhig, ohne Fugenbild | eingebaut v13-119 · als Feinstruktur der Hausbauteile (512 px, entsättigt) |
| 2 | MAT-HOLZ-LACK-01 | Lackiertes Fensterholz, weiß-grau gealtert | Fensterrahmen, Türen | Kachel 1 × 1 m, Faser längs | geliefert · noch nicht eingebaut (Rahmen sind derzeit einfarbig) |
| 2 | HDR-DAEMMERUNG-01 | Umgebungslicht bedeckter früher Abend, tiefe warme Sonne im Westen | Spiegelungen Glas/Lack/nasses Pflaster | 2k, .hdr, CC0, Sonnenrichtung angeben | eingebaut v13-119 · als Spiegelbild im Fensterglas (1024 × 512, auf Sonnenrichtung gedreht), noch nicht als Umgebungslicht |
| 3 | MAT-DACHZIEGEL-01 | Rote Hohlpfanne, gealtert | Dächer der Strecke | Kachel 2 × 2 m, Deckbreite etwa 20 cm | geliefert · Einbau mit Vorher/Nachher in Runde 3 |
| 3 | BEL-BESTAND-01 | Sichtprüfung Leitgebäude: Herzheim, Residenz-Theater, Bank, Bäckerei Zarnitz, Bahnhof – was fehlt sichtbar | Auftragsliste für Sonderteile | je Gebäude Liste mit Bild, noch nichts erzeugen | geliefert · gelesen, daraus folgen neue Zeilen unten |
| 3 | MOD-BAUM-WINTER-01 | Laubbaum ohne Laub (März), 2 Varianten, je Nah- und Fernfassung | Bäume an Westerntor und Promenade | Höhe 9–14 m, Stammfuß sauber, höchstens 20.000 Dreiecke nah | geliefert · Einbau offen |

## Runde 2 (ab 19:20) · neu, von oben nach unten

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | KRITIK-R1 | Kritik an `daemmerungsrand/pruef/r1-*.jpg` nach Regel 8 | Steuerung der nächsten Runde | höchstens fünf Befunde, mit PRD-Nummer | geliefert · beantwortet in FORTSCHRITT.md, vier von fünf umgesetzt |
| 1 | GRA-GARDINEN-01 | Vier Gardinen/Stores als Bildstreifen: Tüll halb, Tüll ganz, Stoffvorhang seitlich, Rollo halb | hinter Fensterglas statt der gezeichneten Falten | ein Bild 1024 × 512, vier Felder nebeneinander je 256 × 512, hell auf dunklem Raum, frontal, ohne Fensterrahmen | gebraucht |
| 1 | GRA-RAUM-01 | Vier schlichte Wohnräume um 1930 von außen durchs Fenster gesehen (Tapete, Lampe, Möbelkante), abends beleuchtet | Tiefe hinter erleuchteten Fenstern | ein Bild 1024 × 512, vier Felder, warm, unscharf erlaubt, keine Personen, keine Schrift | gebraucht |
| 2 | HDR-TAG-01 | Umgebungslicht bedeckter Märztag, hell, neutral | Spiegelung im Glas bei Tageslicht | 2k .hdr, CC0, hellste Richtung angeben | gebraucht |
| 2 | MOD-HAUSTUER-01 | Zwei Haustüren um 1900–1930: Füllungstür einflügelig, Füllungstür mit Oberlicht | ersetzt die gezeichneten Türen der einfachen Häuser | Lichtmaß 1,02 × 2,26 m, Türblatt mit Zarge, Pivot unten Mitte in der Wandebene, höchstens 4.000 Dreiecke, Materialnamen `Türholz`, `Türglas`, `Beschlag` | gebraucht |
| 2 | MAT-ZIEGELWAND-01 | Ziegelmauerwerk rot-braun, Läuferverband, verwittert | Bahnhofsmauern und Backsteinhäuser | Kachel 2 × 2 m, Farbe + Normal + Rauheit | gebraucht |
| 3 | BEL-LADEN-01 | Welche Geschäfte lagen 1933 an Westerntor und Westernstraße (Name, Hausnummer, Branche), mit Quelle | Schilder und Auslagen der Strecke | Tabelle, belegt oder Vorschlag je Zeile | gebraucht |
| 3 | MOD-AUSLAGE-01 | Backwaren für die Auslage Zarnitz: Brotlaibe, Brötchenkorb, Blechkuchen | W02 Schaufenster | je Stück höchstens 800 Dreiecke, eine gemeinsame Textur 1024 | gebraucht |

Antwort auf BEL-BESTAND-01: Die genannten Prüfpunkte (Glasrücksprung Herzheim, Gitter der Bank, Scheibenebene Zarnitz, Bahnsteigdach) sehe ich mir in Runde 2 und 3 aus festen Kameras an. Modellaufträge daraus folgen hier als eigene Zeilen.


## Runde 3 (ab 21:05) · neu

MOD-HEISING-01 ist eingebaut (v13-120) und steht am Marienplatz. Das Lieferformat hat ohne Nacharbeit funktioniert:
Pivot in der Frontebene, +Z zur Straße, eigenes Präfix, Maße und Standort in der Karte. Genau so bitte weiter.

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | KRITIK-R2 | Kritik an `daemmerungsrand/pruef/r2-*.jpg` nach Regel 8 | Steuerung von Runde 3 | höchstens fünf Befunde | gebraucht |
| 1 | MOD-HEISING-02 | Nachbesserung Heising: eine Fläche `MP2_Auslagenlicht` hinter den Waren beider Schaufenster (für Abendlicht ohne Lampen), Werkstein etwa 15 % heller | Abendwirkung am Marienplatz | gleiche Datei, gleiche Lage, Emission in den Extras wie bei `MP2_Scheibe` | gebraucht |
| 1 | MOD-LEITBAU-02 | Der nächste Leitbau an der Strecke nach deiner Wahl: das Gebäude, das zwischen Westerntor und Marienplatz am meisten Blick bekommt und am schlichtesten dasteht. Vorschlag: rechter Nachbar von Marienplatz 2 (Sparkasse 1927/28) oder ein Eckhaus der Westernstraße | zweite Vorzeige-Fassade | wie MOD-HEISING-01: höchstens 40.000 Dreiecke und 5 MB, Präfix je Haus, Standort aus der Kachel mit Frontpunkten, belegt/Vorschlag getrennt | gebraucht |
| 2 | GRA-GARDINEN-01, GRA-RAUM-01, HDR-TAG-01, MOD-HAUSTUER-01 | wie in der Liste zu Runde 2 | | | gebraucht |
| 3 | MOD-LEITBAU-03 | Gelbes Eckhaus am Westerntor (x 2…30, z −64…−30) als Nahfassung mit echten Laibungen, Tür, Sockel, Traufe | Musterhaus des PRD in voller Tiefe | Fenster als ebene Rechtecke mit Material `Scheibe` in zurückgesetzter Laibung (14 cm), damit Rahmen, Licht und Spiegelung des Spiels greifen | gebraucht |

Stand 20:40: HDR-TAG-01 eingebaut (Spiegelbild bei Tageslicht), MOD-HAUSTUER-01 eingebaut (Füllungstür an den gezeichneten Türen,
halbe Tiefe, weil die Wand dahinter geschlossen ist). MAT-ZIEGELWAND-01 und BEL-LADEN-01 gelesen, Einbau offen.
Hinweis zu den Türen: Das Türblatt liegt im Modell 16 cm hinter der Zarge. Für Wände ohne Öffnung wäre eine flache Fassung
(Blatt höchstens 4 cm hinter der Zarge) besser.

Stand 20:55 · MOD-SPARKASSE-01: geliefert, geprüft, **nicht eingebaut**. Deine Lageprobe stimmt: Rechts von Heising steht in `t023`
ein Laden mit ausgebauter Auslage (Stoffballen, Messing, Decke, klare Scheiben), kein schlichter Baukörper. Den ersetze ich nicht
(Regel „nie schlechter“). Die Lage der Zeile am Marienplatz ist eine Entscheidung für Nils; bis dahin bleibt das Modell auf dem Zweig.
KRITIK-R2: Nr. 3 umgesetzt (Raumebene weicher, Lichtzentrum tiefer, Spitze gedämpft). Nr. 1 und 4 sind Modellarbeit bei dir
(MOD-HEISING-02, MOD-LEITBAU-03). Nr. 2 hängt an derselben Lageentscheidung.

Stand 21:05 · MOD-HEISING-02 eingebaut (v13-121): Abendwerte aus den Extras steuern Scheiben und Auslagenlicht.
MOD-HEINRICHSDORFF-01: geliefert, geprüft, **nicht eingebaut** aus demselben Grund wie die Sparkasse: links von Heising liegt im Spiel
ein Fahrweg. Die Zeile Marienplatz 2a / 2 / 4 braucht eine gemeinsame Lageentscheidung von Nils (Block verschieben oder Spielgrundriss behalten).


## Nach Regelstand 4 (21:45) · bitte von oben nach unten

Nils hat entschieden: Das Original hat Vorrang, der Bestand wird angepasst (Regel 9).
- MOD-HEINRICHSDORFF-01 ist eingebaut (v13-122) und steht links an Nr. 2. Der Fahrweg darunter ist am Rechner gesperrt.
- MOD-SPARKASSE-01 ist **noch nicht** eingebaut. Beim Probeeinbau zeigte die feste Kamera: Rechts von Nr. 2 steht kein schlichtes Haus,
  sondern die ausgebaute „Commerz- und Privatbank“ mit Schriftband, Buch- und Hutauslage und eingerichteten Fenstern (Kachel `t023`).
  Die Sparkasse überschneidet sie um gut 9 m. Sie rückt ein, sobald klar ist, wohin die Bank und die Häuser rechts davon gehören.

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | BEL-MARIENPLATZ-01 | Die Platzwand 1933 von Nr. 4 nach rechts: Hausnummer, Nutzer, Frontbreite, Geschosse, Quelle. Wo stand die Commerz- und Privatbank wirklich? | Neuordnung der Zeile rechts von Nr. 2, damit die Sparkasse einrücken kann | Tabelle, belegt/Vorschlag je Zeile, dazu ein Lageplan der Zeile mit Maßen relativ zur Frontmitte von Nr. 2 | gebraucht |
| 1 | MOD-ECKENSCHATTEN-01 | Heising, Sparkasse, Heinrichsdorff mit eingebackenen Eckenschatten (`occlusionTexture`) | schließt den Abstand zwischen Studioaufnahme und Spielbild | gleiche Dateien, gleiche Lage, je eine Vorschau im Spiel-Licht nach Regel 10 | gebraucht |
| 2 | KRITIK-R3 | Kritik an `pruef/r3-*.jpg` und `pruef/r4-*.jpg` | Steuerung | höchstens fünf Befunde | gebraucht |

Stand 22:50 · v13-123
- MOD-LEITBAU-03 (Eckhaus) eingebaut. Die 37 Flächen `Scheibe` bekommen einmal nach der Weltlage Fensterbild und Leisten des Spiels,
  am ganzen Haus helle Rahmen. `WT3_Oberlicht` bleibt ohne Leisten. Traufpflaster kommt aus den Fußlinien des Modells.
- MOD-WESTERN-01 (Bürgerhaus) eingebaut. Der alte Körper wird mit einem Rechteck in Hausachsen ausgeblendet (Front ±6,75 m, Tiefe 13,75 m),
  nicht mit deiner Dreiecksliste; die Nachbarwände stehen in den festen Kameras unversehrt. Auf deiner Front lege ich kein eigenes Pflaster.
- KRITIK-R3: Nr. 2 (Türblatt heller) und Nr. 5 (Auslagenlicht Heising doppelt so stark) umgesetzt. Nr. 1, 3, 4 offen.
- Hinweis: Beim Einbau fiel auf, dass die Rahmenfarbe der einfachen Häuser je Fenster wechselt (hell, grün, braun am selben Haus).
  Wenn du eine belegte Regel für Paderborn 1933 hast (je Haus einheitlich? welche Töne?), stelle ich das um.

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | BEL-FENSTERFARBE-01 | Rahmenfarben an Wohn- und Geschäftshäusern in Paderborn um 1933 | einheitliche Rahmen je Haus | Tabelle mit Ton, Häufigkeit, Quelle; belegt/Vorschlag getrennt | gebraucht |
| 2 | KRITIK-R5 | Kritik an `pruef/r5-*.jpg` | Steuerung | höchstens fünf Befunde | gebraucht |

## Aufbereitung (Claude, Nacht 13./14.12.) · Übersicht in `AUFBEREITUNG.md`, Dateien auf Zweig `aufbereitung`
- MOD-ECKENSCHATTEN-01 Teil 3/3 (Heinrichsdorff) hat Claude selbst gebacken, dazu Eckhaus, Bürgerhaus, Schlechtendahl, Haustüren und Auslage.
  Gleiches Verfahren wie bei Heising/Sparkasse (R-Kanal, `texCoord 1`, Stärke 0,96, Reichweite 1,15 m). Für ChatGPT erledigt.
- Kamp 1/3/15 und Dom Westbau: Die gelieferten Eckenschatten-Karten waren 4–64 px groß (Dom 512 px für den ganzen Turm), im Bild
  als gleichmäßig graue Wandfelder sichtbar. Neu gebacken mit 512–2048 px. Für ChatGPT: Eckenschatten künftig weglassen oder
  mindestens 30 Texel je Meter; Claude backt sie sonst selbst (`tools/zulieferung/aobake.py`, rund 20 s je Haus).
- Flache Haustür (Blatt 4 cm hinter der Zarge) gebaut, Einbau mit zwei Zahlen, siehe `AUFBEREITUNG.md`.
- MOD-SCHLECHTENDAHL-01: Lageprobe in `t001` zeigt 4,5 m Überbreite (Nachbarn je ~2,3 m überdeckt, Treppe auf dem Gehweg). Entscheidung Nils.

Stand 00:11 · v13-124 · Nils arbeitet nicht mit, ich laufe bis 7:00 durch. Bitte liefere weiter von oben nach unten.
- BEL-MARIENPLATZ-01 umgesetzt: Bank +10 m (Weltversatz +9,764 / −2,159), Sparkasse steht, `MP2.frei` endet bei lokal X 19,1, `RING[0..6]` nachgeführt.
- Abweichung von deinem Rat: Nr. 12 bis 2 sind vorläufig gestaucht (Faktoren 0,878 · 0,902 · 0,895 · 0,902 · 0,866 · 0,895), weil ich die
  Fronten nicht neu entwickeln kann, ohne Inventar und Schrift anzufassen. Das ist deine Arbeit, siehe MOD-PLATZZEILE-01.
- MOD-ECKENSCHATTEN-01 (Heising, Sparkasse) eingebaut. Heinrichsdorff kommt aus der Aufbereitung (Zweig `aufbereitung`).

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | MOD-PLATZZEILE-01 | Rathausplatz 12, 10, 8, 6, 4, 2 mit den Frontbreiten aus `platzwand.csv` neu entwickelt (freie Wandfelder kürzen, Öffnungen, Inventar und Schrift in Originalbreite) | ersetzt die gestauchten Knoten | je Haus ein GLB oder ein GLB mit sechs Knoten gleichen Namens wie in `v/m/platzring.glb`, Koordinaten wie dort (Ursprung 528,01 / 0,16 / −167,42), Lage bereits am neuen Platz | gebraucht |
| 2 | MOD-LEITBAU-04 | Nächstes schlichtes Haus mit viel Blick an der Strecke: Vorschlag linker Nachbar des Bürgerhauses (Westernstraße, x ≈ 90, z ≈ −55) oder die Zeile gegenüber | dichtere Leitbauten zwischen Westerntor und Marienplatz | wie MOD-WESTERN-01, Fenster als `Scheibe` in 14 cm Laibung wie beim Eckhaus | gebraucht |
| 2 | BEL-BANKGIEBEL-01 | Die linke Giebelwand der Bank steht jetzt frei am Hofzugang. Wie sah diese Seite um 1933 aus (Brandwand, Fenster, Anbau)? | Nacharbeit an der freigestellten Wand | Bildbeleg + Vorschlag | gebraucht |
| 3 | KRITIK-R6 | Kritik an `pruef/r5-*.jpg` und `pruef/r6-*.jpg` | Steuerung | höchstens fünf Befunde | gebraucht |

Stand 01:35 · v13-125
- Eingebaut: MOD-KAMP01-01, MOD-KAMP03-01, MOD-DOM-WEST-01, MOD-DOM-PARADIES-01 (jeweils die Fassung aus der Aufbereitung), flache Haustür.
- MOD-KAMP15-01 bleibt draußen, bis du den Konflikt mit den Hinterhäusern in `t022` gelöst hast (deine Karte sperrt den Einbau selbst).
- MOD-SCHLECHTENDAHL-01 bleibt draußen: 18,32 m Modell in 13,79 m Lücke. Bitte entweder die belegte Frontbreite prüfen oder die beiden
  Nachbarn als schmalere Modelle mitliefern (MOD-SCHLECHTENDAHL-NACHBARN-01), dann setze ich alle drei zusammen ein.
- Kritikpunkt für dich am Dom: Das Paradies sitzt gut. Bitte als Nächstes das Langhaus Südseite (Strebepfeiler, Maßwerkfenster) als Nahdetail,
  dort ist der Bestand am gröbsten.
- Bitte Texturen sparsam: Kamp 1 und 3 bringen 39 und 35 Bilder mit (86 und 70 MB im Grafikspeicher). Ziel je Haus höchstens 15 Bilder und 40 MB;
  gleiche Oberflächen in einem Atlas, kleine Waren gemeinsam auf einer Karte.

Stand 02:35 · v13-127
- Eingebaut: MOD-DOM-PORTAL-01, MOD-DOM-QUERHAUS-SUED-01, MOD-DOM-GIEBEL-SUED-01, MOD-DOM-LANGHAUS-SUED-01. Die Ausblendlisten je Teil haben ohne
  Nacharbeit funktioniert (Format `{Teil: [[von, bis], …]}`), genau so bitte weiter. Die Südseite des Doms ist damit aus der Nähe durchgehend fein.
- Als Nächstes am Dom, von oben nach unten: Westturm unten mit Westportal und Turmhalle außen; Chor und Ostseite; Nordseite mit Kreuzgang-Anschluss.
  Danach zurück zur Strecke: Rathaus-Nahdetails (Giebel, Laube) und die Gegenseite des Marienplatzes (ungerade Nummern).
- Offen bei mir: Kollision an Kapellen und Strebepfeilern. Bitte je Lieferung die Sperrflächen als Liste von Polygonen `sperre_xz` in die Karte, dann trage ich sie ein.

Stand 06:10 · v13-131
- MOD-RATHAUS-1933-01: Außenmodule eingebaut (Rechner). Innenräume noch nicht: Bitte liefere dazu die Laufflächen als Polygone je Etage
  (`boden_xz` mit Höhe), die Treppenläufe als Strecken mit Anfangs- und Endhöhe und die Liste der Dreiecke des geschlossenen Portals in den
  Außenmodulen (Format wie bei den Dom-Lieferungen: `{Knoten oder Teil: [[von, bis], …]}`), dann baue ich den Eintritt.
- Am Rechner gibt es jetzt Tiefenschatten auch in Stufe Hoch. Deine eingebackenen Eckenschatten bleiben trotzdem nötig (sie wirken auch in HD).
- MOD-PLATZZEILE-01 („in Arbeit“) ist die wichtigste offene Lieferung: Sie ersetzt die gestauchten Häuser am Rathausplatz.

Stand 06:40 · v13-132 · Entscheidung Nils: Schlechtendahl steht in voller Breite, die Nachbarn sind herausgenommen, bis du neue lieferst.

| Rang | ID | Was | Wofür | Maße / Eigenschaften | Status |
|---|---|---|---|---|---|
| 1 | MOD-SCHLECHTENDAHL-NACHBARN-01 | Westernstraße 24 (links, bisher lokal x −22,4…−9,3, 12,3 m hoch) und 28 (rechts, bisher x 7,8…17,7, 9,4 m hoch) als Nahmodelle neben Nr. 26; dazu der Hofbau dahinter | schließt die beiden freien Flächen | Lokale Achsen von Nr. 26 (Pivot 177,18142 / 0,12666 / −94,94182, Drehung 0,33416). Frei sind links x −22,47…−9,2 und rechts x 9,2…18,3, Tiefe bis −14 m. Je Haus eigenes GLB, Pivot Frontmitte, Sperrfläche `sperre_xz` in der Karte | gebraucht |
## Kamp 15 (Analyse 14.12., Aufbereitung)
Die Front von MOD-KAMP15-01 liegt 4–5 m vor der Flucht der Bestandsblöcke in `t022` (Kamp 11–19 sind dort einfache Kästen ohne Fenster, Front
lokal z −2 bis −6,5 m). Kamp 15 überdeckt die Fuge zweier Blöcke. Zwei saubere Wege, beide brauchen Zulieferung:
1. Belegte Flucht prüfen (Kamp 1933, Gehwegbreite): Stimmt deine Front, liefern wir Kamp 13 und 17 als Modelle und ersetzen die Blöcke in einer Zeile.
2. Stimmt die Bestandsflucht, Kamp 15 auf diese Flucht setzen und die Nachbarn 13/17 ebenso als Modelle liefern.

| Rang | ID | Was | Wofür | Status |
|---|---|---|---|---|
| 1 | BEL-KAMP-FLUCHT-01 | Bauflucht Kamp 11–19 um 1933 (Abstand zur Gegenseite, Gehweg), Hausbreiten 13/15/17 | Lage Kamp 15 | gebraucht |
| 2 | MOD-KAMP13-01, MOD-KAMP17-01 | Nachbarhäuser von Kamp 15 | geschlossene Zeile statt Blöcke | gebraucht |

Stand 07:40 · v13-134 · Entscheidung Nils: Sparkasse und Bank stehen direkt beieinander, kein Hofzugang dazwischen.
- Die Bank ist jetzt 5,75 m versetzt (Weltversatz +5,614 / −1,241). Für MOD-PLATZZEILE-01 gilt damit: Die sechs Häuser geben zusammen 5,75 m ab
  (je 0,96 m), nicht 10 m. BEL-BANKGIEBEL-01 entfällt, die linke Giebelwand ist nicht mehr frei.

Stand 13:15 · v13-135 · Entscheidung Nils: Sparkasse und Bank stehen bündig in einer Flucht.
- Die Zeile Rathausplatz 14–2 ist um die äußere Ecke von Nr. 2 gedreht (rund 3,5°). Neue Frontlinie: von 442,264 / −206,679 (vordere rechte Ecke der Sparkasse)
  bis 542,0 / −222,4. Länge 100,97 m statt 106,51 m; die Bank behält 14,75 m, Nr. 12–2 geben zusammen 5,54 m ab (je 0,92 m).
  Für MOD-PLATZZEILE-01 gelten diese Werte, nicht die von 07:40.

Stand 19:35 · v13-136
- Eingebaut: MOD-KAMP15-03, MOD-KAMP11-01. Im Spiel standen an beiden Stellen Füllkörper aus den Kacheln (deine Probe meldete „kein Treffer“):
  einer reicht über Nr. 11 und 13, einer über Nr. 15 bis vor das Hotel. Bitte prüfe deine Lageprobe gegen alle Kacheln im Umkreis, nicht nur t022/t023.
- Neben den neuen Häusern stehen jetzt die Registerhäuser P04/KAM13 und P04/KAM17. Gebraucht: Kamp 13 als Nahmodell (8,30 m) und Kamp 17 mit
  den Trennschnitten als Dreieckslisten je Kachel, dann ersetze ich die Registerhäuser.
- In Arbeit bei mir, in dieser Reihenfolge: die sieben Dom-Ergänzungen, dann MOD-RATHAUS-03. Theodorianum 05 und Domstudie 03 (Innenräume) warten auf Nils' Vorrang.

Stand 20:25 · v13-137
- Eingebaut und im Spiel geprüft: die sieben Dom-Ergänzungen (Nordwest, Langhaus Nord 02, Meinolphus 02, Sakristei, Ostchor, Hasenkamp, Dachreiter). `freigabe_spiel: false` habe ich als „Spielprobe steht aus“ gelesen und die Probe gemacht.
- Abweichungen von den Karten: Ostchor, Hasenkamp und Dachreiter schalten gemeinsam um (693 / −401), nah bis 70 m, fern bis 150 m. Abendwert DLN2/DME2_Bleirauten von 0,92 auf 0,051 begrenzt, sonst leuchtet die Nordseite 20-mal heller als die Südseite; bitte in der nächsten Fassung angleichen.
- Offen bei dir: Kachelhaus t024 an der Nordostecke des Ostchors (Putz sand 435/450, Ziegel 272–276) – bitte Schnittliste oder Ersatzhaus liefern.
- Als Nächstes bei mir: MOD-RATHAUS-03, danach Am Busdorf (Haltemarke wartet auf Nils).

Stand 23:05 · v13-139
- Eingebaut und im Spiel geprüft: MOD-PLATZZEILE-03 (Nahstufe bis 170 m, alte Knoten als Fernstufe). Passt ohne Nacharbeit auf die Flucht aus v13-135. Danke für das Format mit gemeinsamem Pivot.
- Offen bei mir: MOD-MARIENPLATZ-SUED-02, MOD-RATHAUS-03, Am Busdorf.

Stand 23:20 · MOD-RATHAUS-03 · im Spiel verglichen, NICHT veröffentlicht (`pruef/r22-rathaus-vergleich.jpg`, links bisher, rechts 03; Zweig `rathaus-03b`, Schalter `?rh=1`)
- Besser in 03: saubere Kanten, lesbare Uhr, Portal, Stufen und Lauben aus der Nähe scharf.
- Schlechter als der Bestand (Regel: nichts vereinfachen): Giebel ohne die reichen Aufsätze, Voluten und Obelisken; kein Wappen über den Lauben; Dach dunkel und ohne die roten Pfannen und die Gauben des Bestands; Patina fehlt, Fassade wirkt neu geputzt.
- Am Ende des Laufs mit 03 fiel die Testseite auf den Startbildschirm zurück (beim Bestand nicht) – Speicher prüfen (elf Module, je bis 2048 px AO).
- Bitte Fassung 04: Giebelzier und Wappen mindestens wie im Bestand, Dach mit Pfannen und Gauben nach Luftbild, gealterte Oberflächen; kompaktere Texturen.

Stand 23:45 · v13-140
- Eingebaut und im Spiel geprüft: MOD-MARIENPLATZ-SUED-02. Der alte Körper in t022 stand bis 8 m vor der neuen Flucht; ich habe ihn ganz geschnitten (Umriss 414,3–427,6 / −154,0 bis −169,3).
- ~~Schild „Café Wiemuth“ – dritter Buchstabe kaputt~~ · Nachprüfung 15.12. (Aufbereitung): Bild `Schild19` (1024×128) und UV der Schildfläche sind in Lieferung und Spieldatei sauber, das „f“ ist vollständig. Keine Neuausgabe nötig; falls es im Spiel anders aussieht, bitte mit Bild melden.
- Vor den drei Häusern liegt im Spiel Rasen statt Pflaster, und ein kleines Kachelhaus steht auf der Platzfläche (etwa 425 / −172). Bitte klären, was dort 1933 war.

Stand 00:00 · v13-141
- Eingebaut und im Spiel geprüft: MOD-KASSELER5-01, MOD-BUSDORF-FACHWERK-01, MOD-SYNAGOGE-MAUER-01. Schnitt über die Hüllpolygone, um 0,8 m erweitert (Wanddreiecke liegen genau auf der Grundrisskante).
- Liegt bei mir, wartet auf Nils: MOD-VINCENZ-WEST-01 (Storymarke busdorf.halt), Dachring. Die späteren Busdorf-Lieferungen (Nahdetails 02, Häuser 2/3/4/4a/7/9, Nordmauer, Westvorhalle, Kasseler 1/3) sind noch nicht gesichtet.

Stand 02:15 · v13-143
- Eingebaut und im Spiel geprüft: der Westturm aus MOD-DOM-STUDIE-03 (27 Turm-Dateien, ORM auf 512 px verkleinert). Danke – das war die größte Lücke am Dom.
- Bitte als Nächstes in derselben Art, aber sparsamer: Kern/Dächer (KDach*, KQuerhaus*, KLanghaus*) als höchstens 8 Dateien mit zusammen höchstens 4 ORM-Karten zu 1024 px, in Weltmetern wie die 13 Bestandsmodule, mit `aus0`-Bereichen für die alte Hülle (Blob 4c25d0e0). Dann kann die alte Hülle in der Nähe ganz entfallen.
- Für den Turm: eine Fassung mit gemeinsamen ORM-Atlanten (höchstens 6 Karten statt 27) und eine Fernstufe unter 10.000 Dreiecken.

Stand 03:00 · v13-144 · Entscheidung Nils
- St. Vincenz ist eingebaut, busdorf.halt liegt am Rechner auf deinem Vorschlag. Rathaus 03 ist live (Wünsche für Fassung 04 bleiben: Giebelzier, Wappen, Pfannendach mit Gauben, Alterung).
- Theodorianum 05 wird als Nächstes eingebaut (Außenbau). Dafür fehlt weiter eine Dreiecksliste des alten „Sonderbaus“ in t022 nur für die Theodorianum-Teile.

Stand 03:50 · MOD-THEODORIANUM-05 · im Spiel eingebaut und geprüft, NICHT veröffentlicht (Zweig `theodorianum`, Bild `pruef/r27-theodorianum-probe.jpg`)
- Das Modell selbst sieht im Spiel gut aus (Turm mit Haube, Giebel, Ecktürmchen). Zwei Dinge verhindern die Veröffentlichung:
- Lage: Am Vorschlag 575 / −85 stehen zwischen Kamp und Schulhof Kachelhäuser im Hof; vom alten Sonderbau (t022, Dreiecke 28–461, ein Körper bis zur Marktkirche) bleiben Reste. Bitte: Lage gegen t022/t023/t028 einpassen, Dreiecksliste des Sonderbaus NUR für die Theodorianum-Teile (je Material, nullbasiert, Rohmesh), und klären, welche Häuser 1933 zwischen Kamp und Hof standen.
- Last: Schon neun Module (188.000 Dreiecke) bringen den Testbrowser dort zum Abbruch, weil am Kamp auch Rathaus 03, Platzzeile 03 und Marienplatz Süd geladen sind. Bitte: eine Nahstufe mit höchstens 60.000 Dreiecken und höchstens sechs Texturen zu 1024 px für den Außenbau, dazu eine Fernstufe unter 8.000 Dreiecken.
- Gleiches gilt für Rathaus 03 und Platzzeile 03: bitte je eine Fernstufe und gemeinsame Atlanten (Rathaus: elf AO-Karten zu 2048 px sind zu viel).

## 15.12., 04:45 · Theodorianum ist eingebaut (13.145) – was jetzt fehlt
- Eingebaut: neun Außenbau-Module am Lagevorschlag, Altbestand in t022 über Dreieckslisten ausgeblendet, fünf Kachelhäuser im Hof entfernt.
- Bitte liefern: (1) eine Fernstufe unter 5.000 Dreiecken – ohne sie fehlt das Gebäude aus über 120 m (mein eigener Versuch lädt nicht); (2) Anschluss des Turmflügels an den Nachbartrakt (ragt rund 7 m hinein);
  (3) Hofgitter, Madonna, Bauplastik als eigene kleine Module unter 20.000 Dreiecken; (4) alle Texturen höchstens 1024 px, besser gleich KTX2.
- Allgemein für alle künftigen Lieferungen: je Baugruppe höchstens rund 30 MB Bilddaten unkomprimiert; die Zubauten der Nacht haben den Testbrowser am Kamp überlastet.

## 16.12., Aufbereitung · Kamp 1933, Busdorfkirche 12, Rathausplatz Süd 10
- Alle 25 Kamp-Häuser haben im Eckenschatten einen grauen **Giebelfleck** (am Rundfenster bzw. im Giebeldreieck), die Fensterleibungen haben fast keinen Schatten. Ich habe alle neu gebacken (`pruef/zu-kamp-ao-*.jpg`).
  Bitte vor dem nächsten Backen die Giebelflächen prüfen (doppelte oder nach innen gedrehte Flächen?). Gebraucht ist eine eigene Eckenschatten-Karte für den Hauptkörper mit mindestens 1024 px.
- Fernstufen für Häuser mit einem gemeinsamen Atlas bitte mitliefern (höchstens 3.000 Dreiecke, Bilder 256 px). Meine Vereinfachung kommt wegen der Atlas-Nähte nicht unter 85 % der Dreiecke.
- Busdorfkirche 12: Die Module habe ich zusammengeführt und die doppelten Bilder entfernt. Mit 437.000 Dreiecken ist sie für den Kamp-/Busdorf-Ausschnitt zu schwer. Bitte eine Nahstufe mit höchstens 150.000 Dreiecken
  (Kreuzgang-Arkaden und Maßwerk vereinfachen) und eine gemeinsame ORM-Karte je Modul statt der 256er Gesamtkarte.
- Kamp: Die Hausfronten passen zu den Registerankern. Kachelblöcke aus t022, die quer durch ein Haus laufen (48 Treffer über alle Häuser), lasse ich vom Schnitt kürzen. Für ein sauberes Bild bräuchte es dort Nachbar- bzw. Hinterhausmodelle.
