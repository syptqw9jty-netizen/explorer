# Dom zu Paderborn · Meinolphuskapelle · Fassung 02

Beide GLBs liegen in Weltmetern. Version 02 ersetzt die jeweilige Fassung 01. Die Nordjoche werden mit der Süd-Nahstufe geladen. Die Kapelle setzt die Nordjoche 02 voraus. Die Detailmodelle sind für die Nahansicht am Rechner vorgesehen. Auf Mobilgeräten bleibt die Bestandshülle aktiv.

## Zeitliche Einordnung

Das westlichste nördliche Langhausjoch ist im [Grundriss von 1899, Ludorff, Tafel 22](https://digital.ub.uni-paderborn.de/ihd/content/pageview/429714) mit einem flachen Vorbau besetzt. Die [Reihenfolge der Nordkapellen](https://de.wikipedia.org/wiki/Paderborner_Dom#Meinolphuskapelle) und der [Rückblick im Maspernheft von 1994, Abschnitt über die Schützenkapelle](https://www.maspern.de/wp-content/uploads/Maspernheft1994.pdf#page=59) stützen die Zuordnung. Der Rückblick nennt eine Instandsetzung 1906. Das spätere Altarbild gehört nicht zum hier modellierten Zustand.

Die [jüngere Nordwestaufnahme](https://commons.wikimedia.org/wiki/File:90691_PB_Dom_v_N_Westquerhaus_%2B_3_Langhausfenster.JPG) zeigt außen zwei hohe rechteckige Fenster und in der Mitte drei enge Bahnen mit kleinen Bögen. Übernommen sind diese Anordnung, Gitter vor zurückgesetztem Glas, Pultdach und Fallrohr links. Die Übertragung auf 1933 ist ein Vorschlag. Es fehlt eine datierte Vorkriegsnahaufnahme. Dachfalz, Neigung, Steinformat, Eisen, Bleiraster, genaue Profile, Farbtöne und Höhen sind angenähert. Neuere Leuchte und Dachaufbauten fehlen bewusst. Kein Innenraum oder neuer Zugang.

## Einbau und Kontrolle

Metrische Weltkoordinaten, keine Transformation. Nur bei gleichzeitig aktiven Nord- und Südjochen einsetzen. Die Kapelle bringt keine zusätzlichen Ausblendungen mit. Die vorhandene Langhauswand schließt den Bau hinten. Überschneidungen im unmittelbaren Sockel- und Wandansatz sind dafür vorgesehen. Die Anschlussansicht zeigt die getrennt modellierte Nordwestseite, die gefilterte Kachel t024 und die Kapelle unter dem westlichen Zweibahnfenster. Die Rinne steht über die senkrechte Vorderwand hinaus.

Sperre und Teststreifen in der Karte. Nach dem örtlich nachgerechneten domFrei-Filter gegen t000, 023, 024, 033 und 034 nur zwei Berührungen mit Pflasterdreiecken am Fuß. Kein Kontakt zu einem Nachbarhaus. Der Prüfstreifen von 7,70 × 1,41 m ist zwischen Y 0,18 und 2,20 m geometrisch frei. Bodenhöhe und Figurenwege vor Einbau abgleichen.

## Material und Abnahme

Die seitlichen Öffnungen und das dreiteilige Mittelfenster haben gestufte, nach innen abgeschrägte Gewände. Die Ecksteine wechseln in der Breite. Hinzu kommen einzeln abgesetzte Sockelplatten, Sohlbänke, Gitterbefestigungen, Rinnenhalter, eingerollte Rinnenkante und Verbindungen des Fallrohrs. Die Details sind ein Gestaltungsvorschlag. Die benachbarte Nordwand wirft Schatten in den AO-Atlanten der Kapelle.

Eigener heller Mauerverband mit ungleichen Schichthöhen, gebrochenen Fugen, schwachen Ablagerungen am Fuß und seitlich versetztem Verband je Joch. Werkstein, Metall und Glas reagieren über getrennte Normalen, Rauheit und Metallanteile auf das Licht. Die Poly-Haven-Oberflächen liefern Mikrostruktur und Farbvariation. Sie dienen nicht als Beleg für den Zustand von 1933. Links, Eingabekarten und Herkunft siehe materialquellen.json.

7.526 Dreiecke, 2.784.516 Byte, 13 Bilder und 28,72 MB geschätzter Texturspeicher mit Mipmaps. Fünf kombinierte Texturen. Rot enthält AO auf UV1, Grün und Blau verwenden UV0. 64 Strahlen je abgetastetem Texel, insgesamt 45.677.056 Strahlen, mindestens 46,007 Texel je Meter nach Export. Gemessen als kleinerer Singulärwert je Dreieck. Normalen und Tangenten sind quantisiert. Der Validator meldet keine Fehler oder Warnungen. Alle 8 Hinweise betreffen Bildabmessungen außerhalb der Zweierpotenzen. WebGL 2 vorausgesetzt.

Die Vorschau und das Abendbild verwenden dieselbe Kamera bei 1,70 m und 60° in Three.js r128. Eine Sonne, ein Himmelslicht, kein GI. Nur das Glas reagiert über abend_emissive_linear. Die Nordseite liegt im Schatten. Im Studio fällt das Licht von der Nordseite auf das Mauerwerk. Für den direkten Vergleich bleibt die Kamera fest. Der Prüfstand verwendet eine ebene Pflasterfläche. weg_tag und weg_abend zeigen die Sicht im örtlich geprüften Streifen. Anschluss und Weg zeigen zusätzlich den Bestand, die gefilterte Kachel t024 und die Entwürfe für Nordwestportal, Ostchor, Sakristei und Hasenkamp. Die beiden Lieferungen enthalten diese Nachbarmodelle nicht.

Grundlage für die eigene Testszene war 58e92ae. Der Nachabgleich mit b19646d bestätigt unveränderte Domdateien. Die zusätzliche Tiefenschattenstufe von v13-130 ist im Testbrowser nicht enthalten. Kein Test des vollständigen Spiels, der automatischen LOD-Schaltung, von Figurenwegen oder Mobilgeräten. Vor Einbau den Pflasterkontakt in t000 an den Dreiecken 3341 und 3374 und die Domgrenze prüfen.
