# Aufbereitete Zulieferung · Stand 14.12.2026

Claude bereitet die Modelle von ChatGPT (Zweig `zulieferung`) für den Einbau vor. Regeln: `ZUSAMMENARBEIT.md`.
**Dateien:** Zweig `aufbereitung`, Ordner `daemmerungsrand/w/zu/bereit/`. Sie liegen bewusst nicht auf `main`, damit die Pages-Seite
nicht um ~43 MB wächst, solange nichts davon geladen wird. Einbau: Datei nach `w/zu/` holen, alte Fassung dort löschen, `?v=` hochzählen.

```
git fetch origin aufbereitung
git checkout origin/aufbereitung -- daemmerungsrand/w/zu/bereit/eckhaus.glb
git mv -f daemmerungsrand/w/zu/bereit/eckhaus.glb daemmerungsrand/w/zu/eckhaus.glb
```

## v13-146 · Am Busdorf vollständig, KTX2, Theodorianum-Fernstufe (Aufbereitung 15.12., 07:30–10:30, Auftrag Nils „alles umsetzen“)
- Häuser 2, 3, 4, 4a, 7/9 an der Lage der ChatGPT-Karte (Regel: ChatGPT-Modelle gelten als originalgetreu; Abstand zum Register 1,3–49,8 m),
  Häuser 8, 10, 11, Kirche (Halle, Chor, Apostelportal 03, Westturm, Westportal) und Kreuzgang auf den Registerankern. Die zehn Registerhäuser entfallen (`GKWEG`).
  Schnitt je Haus: Sperre der Karte bzw. Registergrundriss, 0,8 m gepuffert (`KK`); dieselben Flächen an `ZBK`.
- Nordmauer, Dachring 01/02 (Höhe = Synagogenboden, `yh:3`), Vincenz 02 (`dep` auf Vincenz). Fernstufen (`*_fern.glb`, 256 px) bis 700 m, Kirche bis 900 m.
- Nicht eingebaut: Kapellenerker (Detailersatz mit Schnittliste), Gartensaum, Klosterbäume, Kronenbaum, Nordgarten, Wege (Vorschläge), Apostelportal 01/02 (ersetzt durch 03),
  Kasseler Straße 1/3 (Karte: „nicht als belegte Fassade einbauen“).
- KTX2: siehe `w/zu/HERKUNFT.md`; `pz3/RP02…RP12` bewusst JPEG (geteilte Texturen).
- Stauchungen: t046 an der Schnittkante von St. Vincenz (0,64 m), Kamp 11 (drei Hinterhausblöcke von t022, Daten aus der Nacht).
- Gegenprobe ohne Einbau (`pruef/zu-busdorf-vorher.jpg`): um die alte Kirche standen Fensterrahmen ohne Wände (Reste geschnittener Kachelblöcke); jetzt verdeckt.
  Östlich der Kirche (x ≈ 1050–1100) bleiben solche Reste – Bestand, nicht Teil dieses Einbaus.

## Ergebnis der Aufbereitungs-Sitzung 14.12. 20:45 – 15.12. 04:45
Live (ohne eigene Versionsnummer, nur Dateien bzw. Zubauten): KTX2 für die 15 Dateien aus v13-136/137; Nahdetails 02 am Busdorf (Fachwerk, Gemeindehaus, Mauer).
Live: **Kamp 17** mit Stauchung der Nachbarblöcke (`kaKlemm`, unten). Geprüft und dokumentiert: Am Busdorf zweite Lieferung
(Lageentscheidung Register/Vorschlag offen), Theodorianum 05 (Lage, Gewicht). Nachgeprüft: Schlechtendahl in der Dämmerung.
Offen bei Nils: Haltemarke `busdorf.halt` (St. Vincenz, Dachring), Vorrang Theodorianum, Lage der Busdorf-Häuser 2 und 4a.
Hinweis: Fenster der ChatGPT-Leitbauten leuchten in der Standard-Dämmerung kaum (Schlechtendahl, ebenso Eckhaus in `pruef/r11-strecke-daemmerung.jpg`), die Kachelfenster schon.
Das Abendlicht der Zubauten hängt an `mp2Tick` und läuft nur, solange das Heisingsche Haus geladen ist (bis 600 m um den Marienplatz).

## Am Busdorf · Aufbereitung 14.12., 23:50 · **überholt: die Runden-Sitzung hat parallel v13-141 eingebaut (Schnitt `K`)**
Gilt weiter: Befund t046 an St. Vincenz, Einbauzeile für St. Vincenz und Dachring unten, KTX2-Fassungen. `kaAus` ist eine Alternative zum Schnitt `K` (trifft genau die Blöcke der Karte).
Fünf Lieferungen von ChatGPT (MOD-BUSDORF-FACHWERK-01, MOD-KASSELER5-01, MOD-VINCENZ-WEST-01, MOD-SYNAGOGE-MAUER-01, MOD-SYNAGOGE-DACHRING-01).
Validator 0/0, Eckenschatten hat ChatGPT selbst gebacken (256–2048 px, ohne Flecken), Dateien unverändert.
**Bild im Spiel:** `pruef/zu-busdorf-spiel.jpg` (lokale Kopie von v13-138 mit den Einträgen unten, Prüfmodus, Tag, ohne Figuren; keine Seitenfehler, 186 Dreiecke ausgeblendet).
**Lage gegen alle Kacheln im Umkreis** (t033, t034, t045, t046, Synagogenschnitte berücksichtigt): `pruef/zu-busdorf-lage.jpg`, Werkzeug `tools/zulieferung/kachelprobe.py` + `ausblendprobe.py`.
- ChatGPTs Ausblendlisten (C_3_2 in t034) treffen jeweils ganze Bestandsblöcke, nichts bleibt halb stehen.
- Verbleibende Überschneidung: Block in **t046** (C_4_2, Werkstein 0–11, Ziegel 0–3) ragt bis 1,1 m in die Hülle von St. Vincenz (Karte: 55 cm bis zur Wand). Im Bild nicht auffällig; sauber wäre die hintere Ecke zurücknehmen.
- Hinter Fachwerkhaus und St. Vincenz werden die alten Blöcke länger als die neuen Häuser (bis 4,3 m): dort entsteht ein freier Hof (Luftbild). Westlich vom Gemeindehaus bleibt an der Ecke eine Lücke bis 4 m.
- Boden: Gehweg 0,125, Fahrbahn 0,015 (aus t000). Fachwerk und Vincenz stehen auf 0,12, Gemeindehaus/Mauer/Dachring in der Probe auf 0,125 (Karte: „wie SYB“, also `hAt`).
- **Haltemarke** `busdorf.halt` (872 / −374) läge im Krankenhaus. ChatGPT schlägt 870,562 / −382,163 auf der Fahrbahn vor: **Frage an Nils gestellt**.

**Einbausatz** (so in der Testkopie gelaufen):
1. Neue Funktion `kaAus(f,o)` vor `lbVersatz` und Aufruf direkt vor `var FWo=fensterOrte(g.scene);`:
```js
function kaAus(f,o){var i,q,L=null;for(i=0;i<ZB.length;i++)if(ZB[i].ka&&ZB[i].ka[f]){var t=ZB[i].ka[f],nm=o.name,pn=o.parent&&o.parent.name,k;for(k in t)if(nm===k||pn===k||nm.indexOf(k+'_')===0){var r=t[k][o.material&&o.material.name];if(r)(L=L||[]).push.apply(L,r)}}
  if(!L)return;var g=o.geometry,ix=g.index,n=(ix?ix.count:g.attributes.position.count)/3,w=new Uint8Array(n),K=[];L.forEach(function(a){for(i=a[0];i<=a[1]&&i<n;i++)w[i]=1});for(i=0;i<n;i++)if(!w[i])for(q=0;q<3;q++)K.push(ix?ix.getX(i*3+q):i*3+q);g.setIndex(K);window.__kaus=(window.__kaus||0)+(n-K.length/3)}
/* Aufruf: */ if(ZBan)g.scene.traverse(function(o){if(o.isMesh)try{kaAus(best.f,o)}catch(x){window.__hdErr='kaus '+x}});
```
2. `ZB`-Einträge (ohne `G` braucht ein Eintrag `cx`/`cz`, sonst lädt er nie):
```js
{f:'w/zu/busdorf_fachwerk.glb',x:854.36991,y:0.12,z:-373.6839,r:3.31548898,cx:854.36991,cz:-373.6839,weit:150,hy:10,ka:{'t034.glb':{C_3_2:{'Putz sand':[[154,165]],'Ziegel':[[91,98]],'Putz grau':[[164,175]],'Ziegel dunkel':[[52,55]],'Werkstein':[[134,145]]}}}},
{f:'w/zu/busdorf_gemeindehaus.glb',x:840.84334,y:0.125,z:-388.2634,r:0.173896327,cx:840.84334,cz:-388.2634,weit:150,hy:10,ka:{'t034.glb':{C_3_2:{'Putz sand':[[0,11],[186,215]],'Ziegel':[[0,3],[105,113]]}}}},
{f:'w/zu/busdorf_vincenz.glb',x:882.56386,y:0.12,z:-379.49977,r:3.31548898,cx:882.56386,cz:-379.49977,weit:150,hy:10,ka:{'t034.glb':{C_3_2:{'Schiefer':[[66,69]],'Putz hell':[[172,183]],'Putz sand':[[166,185],[406,423]],'Ziegel':[[99,104],[220,224]],'Putz grau':[[176,189]],'Ziegel dunkel':[[56,59]]}}}},
{f:'w/zu/busdorf_mauer.glb',x:847.9334,y:0.125,z:-385.90456,r:0.173896327,cx:847.9334,cz:-385.90456,weit:150,hy:10},
{f:'w/zu/busdorf_dachring.glb',x:857.90974,y:0.125,z:-398.47019,r:-1.3969,cx:857.90974,cz:-398.47019,weit:150,hy:10}
```
3. Sperrflächen (12 Vielecke aus den Karten, für `ZBK` oder eine eigene Liste): `[[[869.162,-366.495],[842.914,-361.884],[841.225,-371.497],[867.473,-376.108]],[[851.066,-373.103],[843.354,-371.749],[843.03,-373.59],[850.742,-374.945]],[[833.604,-396.383],[844.882,-398.364],[846.482,-389.254],[835.205,-387.273]],[[832.969,-392.546],[834.239,-392.769],[834.57,-390.887],[833.299,-390.664]],[[881.413,-363.103],[870.107,-361.117],[867.285,-377.181],[878.591,-379.167]],[[900.541,-366.464],[890.967,-364.782],[888.145,-380.846],[897.719,-382.528]],[[890.711,-366.239],[881.157,-364.561],[878.875,-377.556],[888.428,-379.234]],[[835.364,-383.94],[845.095,-385.65],[845.178,-385.177],[835.447,-383.467]],[[847.636,-386.096],[850.059,-386.522],[850.142,-386.049],[847.719,-385.623]],[[853.407,-387.11],[870.762,-390.158],[870.845,-389.686],[853.49,-386.637]],[[834.691,-387.193],[844.52,-388.919],[845.095,-385.65],[835.265,-383.923]],[[853.305,-387.691],[870.66,-390.74],[870.762,-390.158],[853.407,-387.11]]]`
4. Dateien: Zweig `aufbereitung`, `w/zu/bereit/busdorf_*.glb` (JPG-Texturen wie geliefert, zusammen 15 MB) und `w/zu/bereit/ktx2/busdorf_*.glb`
   (KTX2, zusammen 56 MB, Grafikspeicher rund ein Viertel). ChatGPTs JPGs sind hier sehr stark gepackt; KTX2 lohnt sich erst, wenn der Grafikspeicher knapp wird.

Nicht geprüft: Dämmerung, Kollision im Lauf, Figurenwege, Story-Punkte (`gemeinde.haus`, Pfeiler 1,04 m vor der neuen Sperre).

## Am Busdorf, dritte Lieferung (02–03 Uhr) · Eckenschatten verbessert (Aufbereitung 15.12., 03:20)
Küsterei (8), Pfarrhaus (10), Hardehauser Hof (11), Busdorfkirche Chor, Halle, Kreuzgang, Apostelportal 02/03, Kapellenerker, Wege, Nordgarten, Klosterbäume.
Validator 0/0. Alle mit 256-px-Eckenschatten geliefert (graue Flecken und Schlieren auf ganzen Wänden): fein nachgebacken, Vergleich `pruef/zu-busdorf09-eckenschatten.jpg`.
- Besser und abgelegt (Zweig `aufbereitung`, `w/zu/bereit/bd09/`): Küsterei, Pfarrhaus, Hardehauser Hof, Chor, Halle, Kreuzgang, Apostelportal 03.
- **Wie geliefert lassen:** Apostelportal 02 (Nachbacken macht den Bogen schwarz), Kapellenerker, Wege, Nordgarten, Klosterbäume (Kleinteile, Laub).
- Lage nicht geprüft (Einbau liegt bei der Runden-Sitzung, St. Vincenz ist dort seit v13-144).

## Am Busdorf, zweite Lieferung (21–00 Uhr) · geprüft (Aufbereitung 15.12., 01:45) · **eingebaut v13-146, Lage nach Karte der Lieferung**
Häuser 2, 3, 4, 4a, 7/9, Nordmauer, Kasseler Straße 1/3, Busdorfkirche Westturm, Westvorhalle, Apostelportal, Gartensaum, Kronenbaum.
Validator 0/0, Eckenschatten von ChatGPT (192–2048 px). Westturm ohne Eckenschatten geliefert: hier gebacken (sauber). Apostelportal: Backen misslang
(Vorderseite schwarz, vermutlich Normalen nach innen), daher **unverändert** lassen. Lageplan: `pruef/zu-busdorf2-lage.jpg` (violett: Registerhäuser).
- Die fünf Häuser ersetzen **Registerhäuser** (`GK.reg`), nicht Kachelblöcke. ChatGPTs Vorschlag weicht teils stark vom Register ab:

| Lieferung | Register | Register-Mitte Front | Vorschlag | Versatz | Anmerkung |
|---|---|---|---|---|---|
| Haus 2 Mutterhaus | P05b/BU2 | 873,0 / −354,0 | 912,5 / −384,2 | **49,8 m** | ganz anderer Ort, Zuordnung klären |
| Haus 3 Wohnhaus | P05b/BU3 | 911,0 / −389,0 | 913,5 / −395,9 | 7,3 m | Register ragt 57 m² in die Fahrbahn, Vorschlag nicht |
| Haus 4 Diensttrakt | P05b/BU4 | 907,0 / −360,0 | 908,5 / −361,9 | 2,4 m | |
| Haus 4a | P05b/BU4a | 939,0 / −365,6 | 940,7 / −385,4 | **19,9 m** | |
| Haus 7/9 Gesellenhaus | P05b/BU7_9 | 945,0 / −395,0 | 944,1 / −396,0 | 1,3 m | |

- Sperrflächen der neuen Häuser überschneiden sich weder untereinander noch mit v13-141 (Kasseler 5 und Mauer berühren sich, 0,09 m²).
- Westturm und Westvorhalle ersetzen Dreiecke im eingebetteten Kirchenmodell P05a/Busdorf; ChatGPT liefert die Bereiche je Primitive (`einbau.alte_primitive`).
- St. Vincenz und Haus 2 liegen dicht nebeneinander (Hüllen überlappen um die Traufe, Sperren nicht).
- Gebraucht vor dem Einbau: Entscheidung, ob die Register-Lage oder ChatGPTs Vorschlag gilt (vor allem Haus 2 und 4a).

## Theodorianum 1933, Fassung 05 · Lage gesichtet (Aufbereitung 15.12., 02:45) · wartet auf Nils' Vorrang
- 23 Module, 416.000 Dreiecke (außen 359.000), Texturen bis 2048 px, Innenräume (29 Räume). Lage laut Karte **nicht freigegeben** (Vorschlag 575 / −85, 3,0166 rad).
- Lageplan gegen t022/t023/t028: `pruef/zu-theodorianum-lage.jpg`. Im Bestand steht dort schon ein grober Gesamtbau als **ein** zusammenhängender
  „Sonderbau“-Teil (t022, Dreiecke 28–461, 256 Dreiecke, reicht von x 515 bis 613): Er lässt sich nicht als Block weglassen, ohne Nachbarbauten
  (u. a. Richtung Marktkirche) mitzunehmen; nötig ist eine Dreiecksliste nur für die Theodorianum-Teile.
- Die Vorschlagsumrisse liegen nahe am Bestandskörper, aber nicht deckungsgleich (Turm/Turmanbau ragen in den heutigen Hof, Gymnasialflügel 1–3 m versetzt).
- Für das Spiel zu schwer, solange alles auf einmal lädt: Fern-/Nahstufe nötig (außen allein 359.000 Dreiecke).

## Kamp 17 (MOD-KAMP17-01) · **live seit 15.12. 02:15** (Einbau wie hier beschrieben)
- Modell steht genau auf Lage und Drehung des Registerhauses P04/KAM17 (617,958 / −123,561, 0,17219 rad). Einbau als Tausch:
  `ZB`-Eintrag mit `G` = Registerkasten, `P04/KAM17` aus der Ausnahme in `GK.reg` nehmen (`||e.k==='P04/KAM17'` streichen), Sperre aus der Karte an `ZBK` hängen.
- Befund im ersten Lauf (nur Schnitt `G`): Der 14,6 m hohe Block östlich (t022, Putz sand 72–83 + Ziegel 53–56) ragt bis 4 m ins Hotel; der Schnitt nach
  Dreiecksmitte lässt halbe Wände und einen schwebenden Fensterrahmen stehen. Vier weitere Blöcke ragen 0,6–4,5 m hinein (Westseite, Hof).
- Lösung `kaKlemm`: Diese Blöcke werden vor `fensterOrte` an der Hauswand gestaucht (alle Eckpunkte diesseits der Wandebene + 5 cm auf die Ebene).
  Danach liegen sie außerhalb von `G` und bleiben ganz. Im Spiel: 54 Eckpunkte verschoben, keine offenen Wände, keine Seitenfehler (`pruef/zu-kamp17-spiel.jpg`).
  Ebenen rechnet `tools/zulieferung/klemm.py` aus Grundriss und Blockliste. Wichtig: t022 hat verschränkte Puffer (`InterleavedBufferAttribute`), daher `getX/setXYZ`.
- Einbausatz:
```js
function kaKlemm(f,o){var L=[],i,q,j;for(i=0;i<ZB.length;i++)if(ZB[i].kl)ZB[i].kl.forEach(function(e){if(e.k===f)L.push(e)});if(!L.length)return;
  var g=o.geometry,p=g&&g.attributes.position,ix=g&&g.index;if(!p)return;var mn=o.material&&o.material.name;
  var a=p.isInterleavedBufferAttribute?p.data.array:p.array,k=p.normalized?(a instanceof Int16Array?32767:a instanceof Int8Array?127:a instanceof Uint16Array?65535:255):1,M=o.matrixWorld,Mi=null,w=new V3(),c=0;
  L.forEach(function(e){var r=e.m[mn];if(!r)return;var mv={};r.forEach(function(b){for(i=b[0];i<=b[1];i++)for(q=0;q<3;q++)mv[ix?ix.getX(i*3+q):i*3+q]=1});
    if(!Mi)Mi=new THREE.Matrix3().setFromMatrix4(M).invert();
    for(j in mv){j=+j;var x=p.getX(j),y=p.getY(j),z=p.getZ(j);w.set(x/k,y/k,z/k).applyMatrix4(M);var d=w.x*e.n[0]+w.z*e.n[1]-e.c;if(d>=0)continue;var dw=new V3(-d*e.n[0],0,-d*e.n[1]).applyMatrix3(Mi).multiplyScalar(k);
      x+=dw.x;y+=dw.y;z+=dw.z;if(k!==1){x=Math.round(x);y=Math.round(y);z=Math.round(z)}p.setXYZ(j,x,y,z);c++}});
  if(c){if(p.isInterleavedBufferAttribute)p.data.needsUpdate=true;else p.needsUpdate=true;g.boundingSphere=null;g.boundingBox=null;window.__kakl=(window.__kakl||0)+c}}
/* Aufruf (vor var FWo=fensterOrte(g.scene);): */ if(ZBan)g.scene.traverse(function(o){if(o.isMesh)try{kaKlemm(best.f,o)}catch(x){window.__hdErr='kakl '+x}});
{f:'w/zu/kamp17.glb',x:617.958,y:.16,z:-123.561,r:0.1721937273236659,weit:150,hy:10,G:[[605.64286,-121.185747],[630.351958,-125.483056],[626.81199,-145.83752],[602.102892,-141.540212]],kl:[{k: 't022.glb', m: {'Putz grau': [[102, 113]], 'Ziegel dunkel': [[34, 37]]}, n: [-0.985211, 0.171344], c: -617.4006}, {k: 't022.glb', m: {'Putz sand': [[72, 83]], 'Ziegel': [[53, 56]]}, n: [0.985211, -0.171344], c: 642.5806}, {k: 't022.glb', m: {'Putz hell': [[514, 525]]}, n: [-0.171344, -0.985211], c: 36.3302}, {k: 't022.glb', m: {'Putz hell': [[526, 537]]}, n: [-0.171344, -0.985211], c: 36.3302}, {k: 't022.glb', m: {'Putz sand': [[418, 439]]}, n: [0.985211, -0.171344], c: 642.5806}]}
/* an ZBK anhängen: */ [[[608.75613,-121.96065],[630.31255,-125.70965],[626.81199,-145.83752],[602.10289,-141.54021],[605.05515,-124.56502]],[[619.401977,-123.837506],[622.12116,-124.310416],[622.250525,-123.566581],[619.531342,-123.093672]],[[608.749273,-122.000055],[630.305695,-125.749063],[630.367379,-125.394387],[608.810957,-121.645379]]]
```
- Dateien: `w/zu/bereit/kamp17.glb` (geliefert, 4,5 MB), `w/zu/bereit/ktx2/kamp17.glb` (5,8 MB).
- Gleiches Verfahren für **Kamp 11** vorbereitet (drei Hinterhausblöcke ragen 1,8–5,7 m in den Grundriss, heute halb geschnitten): `kl:[{k: 't022.glb', m: {'Putz hell': [[198, 209]], 'Schiefer': [[135, 138]]}, n: [0.155969, -0.987762], c: 221.2289}, {k: 't022.glb', m: {'Putz sand': [[60, 71]]}, n: [0.987762, 0.155969], c: 559.2756}, {k: 't022.glb', m: {'Werkstein': [[60, 77]], 'Fenster': [[1550, 1562], [1564, 1564], [1566, 1566], [1600, 1600], [1604, 1604], [1608, 1608]]}, n: [-0.987762, -0.155969], c: -547.3756}]` am `kamp11`-Eintrag. Im Spiel geladen ohne Fehler; Wirkung nur von hinten/oben sichtbar, im Luftbild nicht eindeutig zu beurteilen, deshalb **nicht live**.
- Nicht geprüft: Dämmerung, Figuren, Kamp 19 (Registerhaus steht wegen Schutzzone nicht), offene Punkte der Karte (Bauflucht, Gehweg).

## KTX2 bei stark gepackten Lieferungen (Befund 15.12., 01:00)
- ChatGPTs neue Lieferungen (Am Busdorf, Platzzeile, Marienplatz Süd) haben JPG-Texturen um 150 KB je 2048er-Karte. KTX2 (UASTC) macht daraus 3,5–10-mal größere Dateien:
  Fachwerk 4,7 → 17,5 MB, Vincenz 4,9 → 21,2 MB. Stärkeres RDO (3,0) spart nur 8 %, Farbkarten als ETC1S (`MODUS=mix`) nur 16 %, weil Normalen und ORM überwiegen.
- Empfehlung: diese Dateien vorerst als JPG lassen (Pages-Grenze 1 GB, `w/` heute 520 MB); KTX2 erst, wenn Vagon Grafikspeicher als Engpass zeigt.

## Was mit jedem Modell geschah
Alle Dateien: Khronos-Validator 0 Fehler, 0 Warnungen. Positionen, Dreiecke, Knoten, Materialnamen und Extras
(`abend_emissive_linear` usw.) sind gegen die Lieferung geprüft und **unverändert** (`tools/zulieferung/vergleich.py`).
Eckhaus, Bürgerhaus, Heising, Sparkasse und Heinrichsdorff sind damit reiner Dateitausch ohne Code-Änderung.

| Datei in `bereit/` | Aus | Arbeit | Ersetzt im Spiel | Stand |
|---|---|---|---|---|
| `eckhaus.glb` | MOD-LEITBAU-03 | Eckenschatten gebacken (6 Materialien, 512–1024 px) | `w/zu/eckhaus.glb` | **eingebaut v13-125** |
| `buergerhaus.glb` | MOD-WESTERN-01 | Eckenschatten gebacken (7 Materialien) | `w/zu/buergerhaus.glb` | **eingebaut v13-125** |
| `heinrichsdorff.glb` | MOD-HEINRICHSDORFF-01 | Eckenschatten gebacken (9 Materialien). Erledigt Teil 3/3 von MOD-ECKENSCHATTEN-01 | `w/zu/heinrichsdorff.glb` | **eingebaut v13-125** |
| `heising.glb` | MOD-HEISING-02, Fassung 22:03 | unverändert (Eckenschatten von ChatGPT, geprüft: keine Flecken) | `w/zu/heising.glb` | **eingebaut v13-124** (`?v=3`, gleiche Datei) |
| `sparkasse.glb` | MOD-SPARKASSE-01, Fassung 22:04 | unverändert (Eckenschatten von ChatGPT, Portal 142 Punkte nachgebessert) | `w/zu/sparkasse.glb` | **eingebaut v13-124** (`?v=2`, gleiche Datei) |
| `schlechtendahl.glb` | MOD-SCHLECHTENDAHL-01 | Eckenschatten gebacken | – | **eingebaut v13-133**, rechter Nachbar 2 m versetzt |
| `tuer_fuellung.glb`, `tuer_oberlicht.glb` | MOD-HAUSTUER-01 | Eckenschatten (Türholz) | `w/zu/tuer_fuellung.glb` | Tausch |
| `tuer_fuellung_flach.glb`, `tuer_oberlicht_flach.glb` | MOD-HAUSTUER-01 | **flache Fassung** für Wände ohne Öffnung, siehe unten | Stauchung auf halbe Tiefe entfällt | **eingebaut v13-125** (Füllungstür) |
| `auslage_zarnitz.glb` | MOD-AUSLAGE-01 | Eckenschatten (Backwaren) | – | Einbau offen (W02) |
| `baum_eiche_nah/fern.glb`, `baum_buche_nah/fern.glb` | MOD-BAUM-WINTER-01 | unverändert, geprüft (Stammfuß y = 0, nah/fern deckungsgleich) | – | Einbau offen |
| `kamp01.glb`, `kamp03.glb`, `kamp15.glb` | MOD-KAMP01/03/15-01 | Eckenschatten **neu** gebacken: die gelieferten Karten hatten 4–64 px für ganze Fassaden (Flecken je Wandfeld) | – | Kamp 1/3 **eingebaut v13-125**, Kamp 15 offen |
| `dom_west.glb` | MOD-DOM-WEST-01 | Eckenschatten neu (Werkstein 2048 px) mit `v/m/dom.glb` als Verdecker | Ergänzung zu `v/m/dom.glb` | **eingebaut v13-125** |
| `dom_paradies.glb` | MOD-DOM-PARADIES-01 (23:4x) | Eckenschatten neu (geliefert 16–512 px), Verdecker `dom.glb` + Westbau | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |
| `dom_portal.glb`, `dom_querhaus_sued.glb` | MOD-DOM-PORTAL-01, MOD-DOM-QUERHAUS-SUED-01 (00:27/00:33) | geprüft, unverändert: Eckenschatten von ChatGPT jetzt 256–2048 px, sauber | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |
| `dom_giebel_sued.glb`, `dom_langhaus_sued.glb` | MOD-DOM-GIEBEL-SUED-01, MOD-DOM-LANGHAUS-SUED-01 (01:23/01:36) | geprüft, unverändert (Eckenschatten von ChatGPT gut; eigener Neubacken des Langhauses verworfen: schwarze Flecken an doppelten Flächen) | Ergänzung zu `v/m/dom.glb` | **eingebaut** (v13-125 bis v13-127) |

Eckenschatten wie bei ChatGPT (Regel 10): Rotkanal der Rauheits-/Metallkarte, glTF `occlusionTexture`, `texCoord 1`, Stärke 0,96,
Reichweite 1,15 m, 48 Strahlen je Texel, Boden als Verdecker, etwa 35–60 Texel je Meter. Die Eckfarben (`COLOR_0`) bleiben.
Neue Texturen höchstens 1024 px (Dom 2048), JPG 4:4:4. Größte Datei 4,7 MB (Heising, unverändert).

## Lage (Lageproben in `t001` bzw. `t022`/`t023` mit Platzring, Bilder `pruef/zu-lage-*.jpg`)
Lokale Achsen wie `MP2`/`LBH`: x entlang der Front, z zur Straße, Drehung = three.js `rotation.y`. Schnittbox = alter Baukörper + 5 cm.

| Haus | x | y | z | r | Schnittbox lokal [x0,x1,z0,z1] | Befund |
|---|---|---|---|---|---|---|
| Eckhaus | 19.37445 | 0.12666 | −34.04312 | −1.68603 | [−7.30, 7.30, −11.62, 0.30] | sitzt passgenau, Dach und Gauben wie Bestand |
| Bürgerhaus | 102.54379 | 0.12666 | −60.72840 | 0.43140 | [−6.80, 6.80, −13.77, 0.30] | sitzt passgenau, Nachbarn unberührt |
| Schlechtendahl | 177.18142 | 0.12666 | −94.94182 | 0.33416 | [−6.95, 6.95, −10.11, 0.30] | Modell 18,32 m breit, Lücke 13,79 m: überdeckt beide Nachbarn um je ~2,3 m, Treppe 2 m auf dem Gehweg. **Entscheidung Nils**: Nachbarn verschieben (Regel 9) oder anderes Haus |
| Kamp 1 | 539.5952 | 0.16 | −142.5523 | −0.97641 | aus `karte.json` | füllt die Lücke, die der Platzring heute lässt (`Kamp 1` ausgefiltert) |
| Kamp 3 | 543.9828 | 0.16 | −136.0611 | −0.97641 | aus `karte.json` | füllt die Lücke neben Kamp 1 (`Kamp 3` ausgefiltert) |
| Kamp 15 | 599.173 | 0.16 | −120.699 | 0.08314 | aus `karte.json` | steht vor dem glatten Block aus `t022`; dessen Front dort ausschneiden (Konflikt ab 4,74 m Tiefe) |

Eckhaus: Die Scheiben heißen `Scheibe` und bekommen Rahmen und Abendlicht erst durch `fensterRechner` im Spiel (im Probebild dunkel).

## Grafikspeicher (Befund Nacht 14.12., Anlass: Testmaschine brach am Marienplatz ab, v13-125)
Texturspeicher im Grafikspeicher (RGBA mit Mipmaps, ohne Kompression), in MB:

| Modell | geliefert | mit Eckenschatten je Material | KTX2 (BC7), geschätzt |
|---|---|---|---|
| Eckhaus / Bürgerhaus / Heinrichsdorff | 13 / 14 / 17 | 32 / 43 / 42 | 8 / 11 / 11 |
| Kamp 1 / 3 / 15 | 53 / 44 / 42 | 86 / 70 / 59 | 22 / 18 / 15 |
| Dom West / Paradies | 14 / 23 | 41 / 50 | 10 / 13 |
| Heising / Sparkasse (ChatGPT) | 26 / 34 | 26 / 34 | 7 / 9 |

- Die Eckenschatten verdoppeln den Texturspeicher (+230 MB über alle). Versuche, das zu senken, sind gescheitert:
  ein gemeinsamer Atlas je Haus (1024 oder 2048 px) und halbe Auflösung (512 px) zeigen dunkle Streifen an schmalen Profilen
  (`pruef/zu-atlas.jpg`). Die Fassungen je Material bleiben daher die saubere Wahl.
- **Lösung ohne Qualitätsverlust: KTX2.** Probe auf Zweig `aufbereitung`, `w/zu/bereit/ktx2/`: Bürgerhaus mit allen Texturen als
  UASTC (Farbe sRGB, Normalen eigenes Profil), im Grafikspeicher als BC7 (1 Byte je Pixel statt 4). Mit `three.min.js` und
  `GLTFLoader.js` des Spiels geladen: Bildabweichung 0,9 von 255, nicht sichtbar. Grafikspeicher 43 → 11 MB. Nachteil: Datei 4,7 → 8,5 MB.
- Einbau (Spielcode, Sache der Einbau-Runde): `ktx2/KTX2Loader.js` (r128, als klassisches Skript gebündelt, setzt `THREE.KTX2Loader`)
  nach dem GLTFLoader laden, Ordner `ktx2/basis/` mitliefern, dann einmal
  `LD.setKTX2Loader(new THREE.KTX2Loader().setTranscoderPath('w/zu/basis/').detectSupport(renderer))`.
  Erst danach KTX2-Dateien verwenden (die Erweiterung ist Pflicht, ohne Lader lädt das Modell nicht).
- Umwandeln: `node tools/zulieferung/ktx2.mjs in.glb out.glb` (2–7 min je Haus).
- **Seit v13-133 im Spiel** (Entscheidung Nils 14.12.): alle 15 Leitbau- und Zubaudateien in `w/zu/` als KTX2, Lader eingebaut.

## Flache Haustür
Heute: Türblatt 10,4 cm hinter der Zargenfront, im Spiel auf halbe Tiefe gestaucht (`O.scale.set(1,1,.5)`, `td=q.d+.094`).
Flach: Blatt 4 cm hinter der Zarge, alles Unsichtbare dahinter auf −4,5 cm gekürzt, Füllungen in voller Tiefe.
Einbau in `hdTueren`/`hdGruppe`: `td=q.d+.047` und `O.scale.set(1,1,1)`. Vergleich: `pruef/zu-tueren.jpg`.

## Werkzeuge (`tools/zulieferung/`)
- `aobake.py in.glb out.glb [--neu] [--max 2048] [--zusatz bestand.glb]`: Eckenschatten backen (xatlas + Embree, ~20 s je Haus)
- `tuerflach.py`, `vergleich.py` (Lieferung gegen Aufbereitung), `val.mjs` (Validator), `render/` (Spiel-Licht r128, Kachelschnitt)
- Einrichten: `pip install --break-system-packages xatlas embreex`, `npm i gltf-validator playwright-core`
- `kachelprobe.py cfg.json plan.png`: Lage neuer Modelle gegen **alle** Kacheln im Umkreis (zusammenhängende Blöcke, ganz innen / ragt hinein) und gegen Registerhäuser (`w/gk/reg.json`).
- `ausblendprobe.py cfg.json plan.json out.png`: prüft Ausblendlisten (Material + Dreiecksbereiche) samt vorhandener Schnitte: Löcher und Durchstoßungen.
- `klemm.py cfg.json`: Ebenen für `kaKlemm` (Blöcke an der Hauswand stauchen). `bodenhoehe.py x,z …`: Bodenhöhe aus t000.
- `spiel/spieltest.mjs "<query>" präfix '<kameras>'` mit `SEITE=…`: echtes Spiel im Prüfmodus, feste Kameras. Für Zubauten eine Testkopie mit
  `window.__ZB=ZB` und `if(window.__zbt)zbTick()` im `__cam`-Zweig verwenden (sonst läuft `zbTick` in SwiftShader nur etwa jede Minute); Kamera-Feld `bis` wartet auf eine Bedingung.
- `ktx2.mjs in out` (UASTC; `RDO=`, `MODUS=mix` für ETC1S-Farbkarten).
- `klein.mjs in out [px]`: eingebettete Bilder auf höchstens 1024 px (vor KTX2, sonst werden stark gepackte JPEG-Lieferungen 4–10× größer).
- `fern.mjs out.glb dreiecke px mod1.glb …` (`DROP=` Material-Regex, `SLOPPY=1`): Fernstufe aus mehreren Modulen – zusammenführen, Normalen neu, vereinfachen, Bilder klein, Glas dunkel und deckend.
- `einbau_bd.py ein.html aus.html [test]`: Einbau v13-146 (Am Busdorf, Theodorianum-Fernstufe, Stauchungen t046/Kamp 11, `?v=2`); mit `test` die Prüfhaken.
