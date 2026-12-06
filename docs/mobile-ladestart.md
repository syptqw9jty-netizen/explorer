# Mobiler Ladestart, v13-109

Gemeldet: iPhone, Einstieg „Rathaus · 21. März 1933“, Seite kann beim Laden
nicht geladen werden. Der frühere Integrationstest erzwang `grafik=leicht`;
er deckte den normalen mobilen Einstieg deshalb nicht ab. Ein iOS-Prozessabbruch
wurde nicht auf realer Hardware reproduziert; Speicherüberlastung ist die
Arbeitshypothese, nicht eine aus Safari ausgelesene Absturzursache.

Die mobile Voreinstellung verwendet das vorhandene leichte Grafikbudget schon
vor WebGL-Erstellung: kein MSAA, Pixelverhältnis maximal 1, Schatten 1024,
kleinerer Streamingradius und weniger gleichzeitige Passantenmodelle. Desktop
behält seine bisherige Einstellung. Die Rathaus-Fassadenfarbe wird mobil auf
1024 statt 2048 begrenzt; Architektur und Fahnengeometrie bleiben erhalten.

`modell-ladebudget.js` begrenzt GLTFLoader.load über alle Instanzen auf ein
aktives Modell am Telefon, einschließlich Materialvorbereitung im Callback.
Eine kurze Freigabe an die Ereignisschleife gibt dem Renderer Zeit für Uploads.
GLTFLoader.parse (historische Figuren) und direkte TextureLoader-Aufrufe werden
nicht von dieser Warteschlange erfasst. Fehler und geworfene Callback-Ausnahmen
geben den belegten Platz frei. Desktop bleibt unverändert.

Der Absturzmerker wird vor der Renderer-Erstellung gesetzt, nicht erst im
laufenden Spiel. Reguläres Verlassen löscht ihn weiterhin. Er ist eine zusätzliche
Absicherung; das mobile Budget hängt nicht davon ab, ob iOS den Merker bei einem
Prozessabbruch erhält.

Prüfung: `check-model-load-budget.cjs` prüft mehrere Loader, rekursives Nachladen,
Fehler, Callback-Ausnahmen und Freigabe. `mobile-load-smoke.py` startet mit leerem
Browserprofil den unveränderten Rathaus-Link und den regulären Einstieg mit
iPhone-UA und DPR 3; außerdem den Desktop-Rathausstart. Keine erzwungene
`grafik=leicht`-Option. Chromium-Emulation ersetzt keinen Test in echtem iOS Safari.

Der erste vollständige Starttest zeigte außerdem zwölf getrennte Texturen für
Paul Michels, obwohl alle sechs texturierten Materialien dieselben zwei
2048er-Bilder mit identischem Sampler verwenden. Paul.gltf referenziert die
unveränderten Binärdaten der bisherigen GLB und fasst identische Texturdefinitionen
zusammen. Geometrie, Animation, Morphs, Materialien und Bildauflösung bleiben
identisch. Zwölf GPU-Texturen werden zu zwei (circa 224 MiB inklusive Mipmaps
weniger für diese Figur). Der Browser prüft anschließend die tatsächliche Zahl
der THREE-Texturen an der geladenen Figur.
