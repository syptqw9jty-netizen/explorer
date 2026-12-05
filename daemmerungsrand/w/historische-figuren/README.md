# Historische Figuren: drei Testorte

Jenny Rosenbaum (später Aloni), Fritz Grünebaum und Paul Michels. Vollständige GLB-Figuren, Idle/Walk, Atmen/Blinzeln/einfache Sprechmimik. Körpermaße, Kleidung und die genauen Treffpunkte sind Rekonstruktionen. Quellen und Unsicherheiten stehen in `quellen/`.

Startmenü und Zahnrad → Ortsauswahl enthalten alle drei Namen. Direkter Einstieg mit `westerntor.html?ausflug=jenny`, `?ausflug=fritz` oder `?ausflug=paul`. Der normale Startknopf bleibt erforderlich. Wissenskarte und Bewegungsprüfung erscheinen in der Nähe. Gehen läuft zu Prüfzwecken auf der Stelle, Sprechmimik ohne Ton.

- Jenny: inszenierter Treffpunkt im westlichen Paderquellgebiet, keine hausgenaue Markierung von Bachstraße 2.
- Paul: inszenierter Treffpunkt am Rathaus, passend zur Tätigkeit als Stadtbaurat.
- Fritz: ausschließlich gekennzeichnete Testaufstellung am Kaufhaus; Quelle nennt Harwich für März 1933. Kein Beleg für seine Anwesenheit am Spieltag.

Es wird höchstens eine Figur als aktive Szene gehalten, innerhalb von 35 Metern geladen und außerhalb wieder freigegeben. Die eingebetteten Kopftexturen haben 2K, Körpertexturen bei Jenny/Fritz 1K, Pauls gemeinsamer Atlas 2K. Keine Vorab-Ladung der GLBs beim Spielstart und kein Service-Worker-Precache der Modelldateien. Standard-glTF/GLB ohne zusätzliche Decoder. Jenny und Fritz liegen verlustfrei als glTF mit separaten Bild- und Geometriedateien vor; die Modelldaten sind identisch zum GLB.

Geprüft mit dem tatsächlich verwendeten Three.js r128: Laden, Idle/Walk und alle fünf Morph-Ziele. Das behebt nicht automatisch die bereits gemeldeten Abstürze der übrigen Spielwelt. Keine GTA-6-Produktionsqualität oder exakt vermessene digitale Kopie behauptet.
