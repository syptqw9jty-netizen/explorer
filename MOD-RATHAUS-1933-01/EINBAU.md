# Einbaukarte für Claude

Diese Lieferung verändert keinen Spielcode und kein `main`.

1. Außenmodule gemeinsam an die bisherige RH-Position setzen. Vorherige Hülle dabei genau einmal ersetzen. Geometrievergleich: 94.453 Dreiecke, bitidentische Positionen. AO, UV2 und Materialkarten erhalten; keine zusätzliche generische Fenstertextur auf die neuen Innenfenster legen.
2. Innenmodule erst bei Eintritt laden. Erdgeschoss und Treppe, Obergeschoss sowie Keller/Dach unabhängig schalten. Dachstudie und Keller sind benannte Gruppen in einem Modul; Dach im Keller ausblenden.
3. Portal gezielt öffnen. Die Hülle enthält `RH_Doppelportal` und Rücklageflächen. Türholz, Beschläge und die im Originalmesh geschlossenen Flächen im Portal prüfen und lokal trennen. Die Innenstudie hat offene Durchgänge. Ein simples Einblenden der neuen Räume hinter der geschlossenen alten Hülle genügt nicht.
4. Laufkarte aus den geometrischen Böden und den drei Treppenläufen erstellen. Augenhöhe 1,70 m. Türbreiten und Treppen stehen in `karte.json`. Der Kellerzugang ist ein Vorschlag. Die Deckenüberschneidung mit dem bisherigen Dach und die Ausluchten müssen vor einem nahtlosen Eintritt per Schnitt geprüft werden.
5. Rathaus-Storyaktion/Bote und Fahrzeughalt bei 521/-187 erhalten; keine bestehende Aufgabe entfernen. Bei Eintritt außen/innen über einen Übergang trennen, bis sämtliche Anschlüsse überprüft sind. Handy-Fassung vorerst beim Bestand belassen.
6. Abnahme im Hauptspiel aus festen Kameras: Westportal, Halle zur Treppe, Museum, Festsaal zur Uhr, Keller; jeweils Tag und Dämmerung. Extras `abend_emissive_linear` nur an den Leuchtglas-Materialien anwenden. Keine weiteren Echtzeitlampen nötig.

Die separate Besichtigung verwendet three.js r128, eine Sonne, ein Himmelslicht, Augenhöhe 1,70 m und 60° Bildwinkel. Die frei bewegliche Draufsicht ist eine Ausnahme für die Raumkontrolle. Studioaufnahmen mit indirektem Licht sind als solche zu verstehen.
