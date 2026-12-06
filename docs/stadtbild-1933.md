# Sichtbare NS-Herrschaft im Paderborner Stadtbild

## Bedienung

Hauptmenü → **Orte** bietet vier direkte Einstiege. Im Spiel öffnet **Zahnrad → Stadtbild 1933 · Orte und Zeiten** das Quellenfenster. Eine kleine Datumsanzeige führt ebenfalls dorthin. „Ort ansehen“ setzt Ort und passende Zeitansicht gemeinsam. „Der Erzählung folgen“ beendet die Vorschau.

| Einstieg | URL-Parameter | Neue Darstellung |
|---|---|---|
| Rathaus, 21. März | `?ausflug=ns-rathaus` | Zwei an der Fassade befestigte Fahnen: schwarz-weiß-rot und NS-Fahne |
| Kaufhaus, 1. April | `?ausflug=ns-kaufhaus` | Zwei Papieranschläge auf den vorhandenen Scheiben; vorhandener Boykottaufsteller und Posten zeitlich begrenzt |
| Heiersburg | `?ausflug=ns-heiersburg` | Rekonstruiertes SS-Geschäftsschild am vorhandenen Gebäude |
| Heiersstraße 32 | `?ausflug=ns-nsbo` | Rekonstruiertes NSBO-Geschäftsschild am vorhandenen Gebäude |

Die beiden Geschäftsstellen erscheinen ausschließlich in **1933/34 · Geschäftsstellen**, nicht als behaupteter Zustand vom März. Der Buchjahrgang liefert kein Eröffnungsdatum. Die Vergleichsansicht vom 17. März enthält keine dieser späteren Ereignisaufbauten.

Die Vorschau verändert weder Szenenknoten noch gespeicherte Erzählung. Sie pausiert deren Fortschritt. Bereits vorhandene, undatierte Stadtkulissen und Testfiguren werden dadurch nicht zu einer vollständigen Rekonstruktion des gewählten Tages.

## Quellen und Grenzen

Das Primärdokument ist das [Einwohnerbuch 1933/34](https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf). Die Einträge wurden nicht nur aus der fehlerhaften Fraktur-OCR übernommen, sondern auf der gescannten Druckseite geprüft.

| Befund | Beleg | Umsetzung |
|---|---|---|
| NSDAP-Ortsgruppe, Geschäftsstelle Kötterhagen 8 | S. 370, PDF-Seite 200 | Im Quellenfenster. Hausgenaue Zuordnung zu einem überprüften Spielmodell offen. |
| SA-Standarte 158, Geschäftsstelle Kötterhagen 10 | S. 370 | Im Quellenfenster. Keine erfundene Parteiarchitektur. |
| SS-Geschäftsstelle Heiersburg, Meinwerkstraße 16 | S. 370 | Vorhandenes Modell `P07/Heiersburg`; Außenschild **rekonstruiert**, nicht als Fotobefund behauptet. |
| NSBO-Geschäftsstelle Heiersstraße 32 | S. 370 | Vorhandenes Modell `P04/HEI32`; Außenschild **rekonstruiert**. |
| NSDAP-Kreisleitung im Landratsamt; dieses im Kreishaus Busdorfwall 42 | S. 370 und S. 351, PDF-Seite 190 | Adresse aus zwei Einträgen zusammengeführt. Modellzuordnung offen. |
| Namensänderungen während des Drucks | Berichtigungsblatt, PDF-Seite 2 | Beleg dafür, dass der Buchstand nicht pauschal auf März datiert werden darf. |

Adressen von Funktionären sind **keine** automatisch daraus abgeleiteten Geschäftsstellen. Besonders Sturmiusstraße 12 wird nicht als SS- oder HJ-Dienststelle dargestellt. Die NSBO wird nicht mit der DAF verwechselt.

Weitere Nachweise:

- [Wolfgang Stüken, *Hirten unter Hitler*](https://www.friedensbilder.de/KathDisk/_K%26W12_digitalbibliothek.pdf), S. 77: Stadtbeflaggung, Aufmärsche und Fackelzüge am 21. März. **Der konkrete Montageort am Rathaus ist eine räumliche Interpretation**, kein behaupteter Bildbeleg.
- [Stadt Paderborn, Besuch der Nachkommen der Familie Grünebaum 2012](https://www.paderborn.de/pressearbeit/pressemitteilungen/2012/juli/109010100000130914.php): antisemitische Einschüchterung vor Rathausplatz 7 am 1. April, überlieferte Fotografierdrohung. Schrift, Papier und genaue Positionen sind neu gestaltet.
- [Margit Naarmann, Paderborn](https://www.lwl.org/hiko-download/OA_DT/Paderborn_%28Naarmann%29_573-590.pdf): lokale Boykottaufrufe und SA-/Parteitrupps.
- [LWL / Edu_Westfalen, 11. März 1933](https://eduwestfalen.lwl.org/lernressource/boykott-juedischer-geschaefte/): vier genannte Bildsignaturen; die frei zugängliche Abbildung zeigt eine Front „Friedmann“. Daraus wurden ausdrücklich **keine vier bekannten Ladenadressen** gemacht. Das Originalbild wurde nicht als Spieltextur übernommen.
- [LWL, nationalsozialistische Straßennamen in Paderborn](https://www.lwl.org/westfaelische-geschichte/nstopo/strnam/Kommune_170.html): spätere Umbenennungen. Keine pauschale Rückdatierung auf den März.

Pius-Haus/HJ, Straßenumbenennungen und die ungeklärten März-Ladenfronten bleiben als recherchierbare Einträge sichtbar. Stürmerkästen, WHW-Sammler, Volksempfänger, neue Partei-Großbauten oder frei platzierte Propagandaplakate wurden ohne passenden Orts- und Zeitbeleg nicht hinzugefügt.

## Umsetzung

- `stadtbild-1933-daten.js`: Fakten, Quellen, Zeitregeln, geprüfte Gebäudeanker und Sprungpunkte.
- `stadtbild-1933.js`: gemeinsame Materialien, Papier mit leichten Falten, Emailbeschilderung mit Befestigungen, genähte Stoffdarstellung und dezente Fahnenbewegung; Quellenfenster mit nativen Dialog- und Auswahlfeldern.
- `stadtbild-1933.css`: Desktop und Telefon im Querformat, Tastaturfokus und ausreichend große Bedienelemente.
- Keine zusätzlichen Gebäude-Downloads. Die kleinen Ergänzungen entstehen erst am geladenen Zielgebäude und innerhalb von 95 Metern. Sie verschwinden mit dessen Entladung oder beim Zeitwechsel. Die begrenzten Materialien werden für weitere Besuche wiederverwendet.
- Ergänzungen stehen außerhalb der Gebäudewurzel und übernehmen deren Weltmatrix. Dadurch folgen sie Gelände- und Modelländerungen; die Gebäudefreigabe kann ihre gemeinsam verwendeten Materialien nicht zerstören.
- Kein Laufzeit-Raycast auf bereits freigegebene CPU-Geometrie. Die Montagepunkte werden gegen Original-GLBs geprüft. Fensteranschläge wurden sowohl an Desktop- als auch Telefongeometrie geprüft, Geschäftsschilder an beiden Nahstufen.
- Der bisherige Schaumodus erzwang den Aprilboykott unabhängig von der Szene. Aufsteller, Posten und Kundin am Boykottort werden nun auch nach verspätetem Laden vor dem Rendern zeitlich gefiltert.
- Die Heiersburg hatte im Bestandsregister einen Geländeoffset von −7,44914 Metern, obwohl die innerstädtische Höhenkachel am Eingang null liefert. Der Offset wird für dieses Gebäude in beiden Nahstufen und anhand der Gebäude-ID auch in der gemeinsamen Ferngeometrie ausgeglichen. Der Quellenanker folgt anschließend der korrigierten Gebäudematrix. Andere Baukörper bleiben unverändert.

Beim vollständigen Browsertest trat außerdem ein Bestandsfehler auf: `besRaeum` prüfte nur Passanten und Story-Rollen. Weitere Figuren aus `ALLF` verwendeten die Geometrie weiter, während ihr Cache bereits entsorgt wurde. Beim nächsten Rendern fehlte dann das zuvor freigegebene CPU-Array (`BYTES_PER_ELEMENT`). Die Bereinigung berücksichtigt jetzt auch diese Figuren und deren Aliasnamen. Nicht mehr verwendete Modelle werden weiterhin entfernt.

Die Sichtkontrolle zeigte außerdem halbe, schwebende Fassaden aus drei generischen Ersatzhäusern über der Heiersburg. Ihre vollständigen Grundrisse wurden aus der bestehenden Kachel `t025.glb` ermittelt und als drei zusätzliche Schnittflächen ans Ende des Registers angefügt. Dadurch bleiben sämtliche bisherigen Gebäude-IDs erhalten. Der vorhandene Kachelzuschnitt entfernt die alten Hüllen vollständig; die vorhandene Kollisionsbereinigung öffnet deren Restflächen außerhalb der tatsächlichen Heiersburg. Diese Schnittflächen sind technische Modellkorrekturen, keine neu behaupteten historischen Baukörper.

## Prüfung

`node tools/check-stadtbild-1933.cjs` prüft tatsächliche THREE-r128-Modelle: Fassadenkontakt an Mitte und Ecken, Glasuntergrund der Papieranschläge, Quellen-/Zeitregeln, verspätete Gebäudeladung, Geländehöhe, Entladung, 100 Zeitwechsel ohne Ressourcenzuwachs sowie die alten Boykottobjekte. `sh tools/pruefen.sh` prüft doppelte globale Funktions- und Variablennamen.

`python tools/stadtbild-smoke.py` ist der Browserdurchlauf für das vollständige Spiel: direkte Einstiege, Desktop- und Telefonansicht, Dialogfokus, gesperrte Weltsteuerung im Dialog, Datumwechsel, unveränderte gespeicherte Erzählung und Bildschirmfotos der tatsächlichen Spielobjekte. `PB_CHROME` bestimmt den Browser, `PB_REVIEW_DIR` das temporäre Ergebnisverzeichnis. Die GitHub-Aktion **Stadtbild 1933 browser review** führt diesen Test auf dem Arbeitsbranch aus und bewahrt die Prüfbilder sieben Tage auf.

Ein erfolgreicher CPU-Test allein ist kein Nachweis einer geprüften Browserdarstellung. Die Ergebnisse des Browserdurchlaufs sind im jeweiligen Actions-Lauf und dessen `report.json` nachvollziehbar.

`node tools/check-figure-cache.cjs` reproduziert diesen Fehler mit der tatsächlichen Schulvater-LOD1-Geometrie (11.432 Vertices) und der Attributverwaltung von THREE r128. Er prüft aktive und ausgeblendete Nutzer, Aliasnamen, Passanten, Story-Rollen und die abschließende Freigabe. Der Browserdurchlauf verwendet anschließend wieder die unveränderte THREE-Datei.
