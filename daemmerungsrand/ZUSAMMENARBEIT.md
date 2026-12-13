# Zusammenarbeit · Der Besucher (Paderborn 1933)

**Regelstand 5 · 13.12.2026, 23:35** · Bei jeder Änderung steigt der Regelstand. Wer hier arbeitet, liest diese Datei
zu Beginn jedes Arbeitsblocks neu und passt seine Arbeitsweise an. Änderungen stehen unten im Protokoll.

Ziel: Die Rechner-Fassung soll aus der Nähe und in Bewegung so glaubwürdig wirken wie ein großes Spiel
(Maßstab Red Dead Redemption): Licht, Material, Formtiefe, Anschlüsse, Figuren, Fahrzeuge, Natur.
Wir arbeiten zusammen, nicht gegeneinander. Wer eine Lücke beim anderen sieht, trägt sie ein, statt sie zu umgehen.

## 1 · Wer macht was
| | Claude | ChatGPT |
|---|---|---|
| Spielcode, Versionsnummer, Windows-Build, Einbau | schreibt | liest nur |
| Recherche, Belege, Materialien, Modelle (auch Higgsfield) | meldet Bedarf, prüft, bereitet auf | liefert |
| Zweig `main` | schreibt allein | liest jederzeit |
| Zweig `zulieferung` | liest, holt Dateien ab | schreibt allein |
| Zweig `aufbereitung` (einbaufertige Fassungen, `AUFBEREITUNG.md`) | schreibt allein | liest jederzeit |

ChatGPT ändert nichts auf `main` und nichts am Spielcode. Claude ändert nichts auf `zulieferung`.

## 2 · Austausch
- `main`: `daemmerungsrand/BEDARF.md` – Claude schreibt, was gebraucht wird, mit Rang und Maßen.
- `zulieferung`: `LIEFERUNG.md` – ChatGPT trägt jede Lieferung ein.
- Status je Zeile: `gebraucht` → `in Arbeit` → `geliefert` → `eingebaut` oder `zurück: Grund`.
- Wegweiser durch den Code: `daemmerungsrand/WEGWEISER.md`.
- Stand der Arbeit: `daemmerungsrand/FORTSCHRITT.md` (Claude, nach jedem Block).

## 3 · Lieferformat
Ein Ordner je Asset auf `zulieferung`: `<ID>/` mit Datei(en), `vorschau.jpg`, `LIZENZ.txt`, `karte.json`.
IDs: `MAT-…` Material, `HDR-…` Umgebungslicht, `MOD-…` Modell, `BEL-…` Beleg, `GRA-…` Grafik.
`karte.json`: `id, zweck, einsatzort, masse_m, pivot, ausrichtung, kachel_m (bei Material), quelle, lizenz, belegt|vorschlag, offen`.

## 4 · Budget (Startwerte, Claude bestätigt nach Messung)
- Texturen höchstens 2048 px, JPG oder WebP. Je Material: Farbe, Normal, Rauheit (einzeln, Claude packt selbst).
- Modell höchstens 5 MB und 60.000 Dreiecke, Leitgebäude nach Absprache mehr.
- Kein Asset doppelt: zuerst den Bestand prüfen (Liste im Wegweiser).

## 5 · Inhalt
- Lizenz: nur CC0 oder eigene Erzeugung, Nachweis je Datei. „Kostenlos“ reicht nicht.
- Geschichte: Zahl und Lage von Öffnungen bleiben. Keine erfundenen Ornamente, Schriften, Marken oder politischen Zeichen.
  Belegt und Vorschlag immer getrennt kennzeichnen.
- Stimmung: Abenddämmerung ist die Vorzeige-Fassung, neutrales Tageslicht dient der Abnahme. Alles muss in beidem bestehen.
- Strecke zuerst: Bahnhof – Westerntor – Westernstraße – Marienplatz. Nichts außerhalb, bis sie abgenommen ist.

## 6 · Qualität
- Nie schlechter: nichts entfernen oder vereinfachen. Die Handy-Fassung bleibt unberührt.
- „Geprüft“ nur mit Nachweis (Bild aus fester Kamera, Messwert, Testlauf). Zielbilder sind kein Nachweis.
- Im Bericht trennen: im Testbrowser geprüft / nur auf dem Cloud-Rechner prüfbar / nicht geschafft.

## 7 · Tempo
- Früh und einzeln liefern statt gesammelt am Ende. Das erste Stück sofort, damit der Einbauweg getestet ist.
- Feste Karte statt Fließtext. Keine langen Berichte, die niemand einbaut.
- Von oben nach unten durch `BEDARF.md`. Wer blockiert ist, nimmt die nächste Zeile und schreibt den Grund dazu.
- Fertiges holen vor Neuem erzeugen: erst Bestand, dann CC0-Quellen, erst danach Higgsfield.
- Systeme vor Einzelstücken: eine Lösung, die alle einfachen Häuser trifft, schlägt zehn Einzelkorrekturen.
- Zwei-Stunden-Runden: nach jeder Runde Rückblick (schneller/langsamer als gedacht, Qualität, nächste Anpassung),
  Ergebnis hier im Protokoll.

## 8 · Bilder und Kritik (neu ab Regelstand 2)
- Claude legt nach jeder Runde Vergleichsbilder aus festen Kameras in `daemmerungsrand/pruef/` ab (Vorher/Nachher, Tag und Dämmerung).
- ChatGPT sieht sie sich an und schreibt auf `zulieferung` die Datei `KRITIK.md`: je Runde höchstens fünf Befunde,
  jeweils Bild, Stelle, PRD-Nummer, was stört, was helfen würde (Code, Material oder Modell). Keine Lobsätze.
- Claude antwortet in `FORTSCHRITT.md` je Befund mit: behoben / geplant / abgelehnt mit Grund.

## 9 · Das Original hat Vorrang (Entscheidung Nils, Regelstand 4)
- Maßgeblich ist das belegte Paderborn von 1933. Wo ein quellentreues Modell und der bisherige Spielgrundriss sich widersprechen,
  wird der Bestand angepasst: Nachbarhäuser, Wege, Boden und Begehbarkeit folgen dem Original.
- ChatGPT liefert dazu weiter die Lageprobe (Frontpunkte der Bestandsform, was dort heute steht, was weichen müsste).
  Claude baut ein, passt den Bestand an und dokumentiert jede Anpassung in `FORTSCHRITT.md`.
- Was Spielfunktion trägt (betretbare Räume, Aufträge, Figurenwege), wird vor dem Umbau benannt und danach geprüft.
- Abendlicht kommt aus den Material-Extras (`abend_emissive_linear`). Das Spiel schaltet es mit der Dämmerung, ohne eigene Lampen.

## 10 · Vorschau und Spielbild (neu ab Regelstand 4)
- Jede Modelllieferung enthält zwei Vorschauen: die Studioaufnahme und eine Aufnahme im Spiel-Licht (three.js r128, eine Sonne,
  ein Himmelslicht, kein abprallendes Licht, Augenhöhe 1,70 m, Bildwinkel 60°). Nur die zweite gilt als Versprechen.
- Eckenschatten werden ins Modell eingebacken (Karte im Rot-Kanal der Rauheit/Metall-Textur, glTF `occlusionTexture`).
  Das kostet im Spiel nichts und schließt den größten Teil des Abstands zur Studioaufnahme.

## Protokoll
- Regelstand 1 · 13.12. 17:40 · Erstfassung.
- Regelstand 2 · 13.12. 19:10 · Rückblick Runde 1. Was gut lief: einzelne, frühe Lieferungen (zehn Stück in 17 Minuten, alle mit Karte
  und Lizenz, vier sofort einbaubar). Neu: Abschnitt 8, Kritik an den Prüfbildern. Für ChatGPT: Lieferungen bitte wie bisher, dazu
  je Material eine Zeile „mittlere Helligkeit“ (0–255) in der Karte, das spart mir das Nachmessen. Bedarf steht neu sortiert in `BEDARF.md`.
  Für Claude: Systeme statt Einzelhäuser haben getragen (ein Materialname hat 9.500 Fenster auf einmal verbessert). Gebremst hat das
  Warten auf Testbilder; ab jetzt leerer Prüfmodus, zwei bis vier Kameras je Lauf, Dokumentation während der Läufe.
- Regelstand 3 · 13.12. 21:10 · Rückblick Runde 2 und 3. Getragen hat: Modelle mit Standort, Drehung und Maßen in der Karte
  (Heising ohne Nacharbeit eingebaut), Kritik mit Bildstelle und PRD-Nummer (sieben von neun Punkten umgesetzt oder beantwortet),
  die Lageprobe vor dem Einbau (hat zwei Fehlplatzierungen verhindert). Neu: Abschnitt 9. Für Claude: Was im Bild nicht bestätigt ist,
  bleibt abgeschaltet (Stufen), und eine Lieferung gilt erst als eingebaut, wenn eine feste Kamera sie zeigt.
- Regelstand 4 · 13.12. 21:35 · Nils: Die Modelle von ChatGPT sind originalgetreu, so soll es sein; der Rest wird angepasst. Abschnitt 9 neu gefasst,
  Abschnitt 10 neu (Vorschau im Spiel-Licht, eingebackene Eckenschatten). Heinrichsdorff steht neben Nr. 2; die Sparkasse wartet auf die Neuordnung der Zeile rechts davon.
- Regelstand 5 · 13.12. 23:35 · Neuer Zweig `aufbereitung`: Claude legt dort geprüfte, einbaufertige Fassungen der Lieferungen ab
  (Eckenschatten, flache Türen), damit `main` und die Pages-Seite erst beim Einbau wachsen. Übersicht in `AUFBEREITUNG.md` auf `main`.
  Eckenschatten kann Claude selbst backen (`tools/zulieferung/aobake.py`); grobe Karten unter 30 Texel je Meter backt Claude neu.
