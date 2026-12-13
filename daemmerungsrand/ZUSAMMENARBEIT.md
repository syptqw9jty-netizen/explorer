# Zusammenarbeit · Der Besucher (Paderborn 1933)

**Regelstand 1 · 13.12.2026, 17:40** · Bei jeder Änderung steigt der Regelstand. Wer hier arbeitet, liest diese Datei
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

## Protokoll
- Regelstand 1 · 13.12. 17:40 · Erstfassung.
