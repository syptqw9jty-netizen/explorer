/* Historical facts and scenic interpretation are deliberately separate.
   No date is inferred from the publication year of the address book. */
(function (root) {
  'use strict';
  var book='https://lwl-archiv.paderborn.de/595-Adressbuch/595-Adressbuch_1933-1934.pdf';
  var sources={
    adressbuch:{title:'Einwohnerbuch Paderborn 1933/34, S. 370 (PDF-Seite 200)',url:book+'#page=200'},
    kreishaus:{title:'Einwohnerbuch Paderborn 1933/34, S. 351 (PDF-Seite 190)',url:book+'#page=190'},
    berichtigung:{title:'Einwohnerbuch 1933/34, Berichtigung während des Drucks',url:book+'#page=2'},
    stueken:{title:'Wolfgang Stüken: Hirten unter Hitler, S. 77',url:'https://www.friedensbilder.de/KathDisk/_K%26W12_digitalbibliothek.pdf#page=78'},
    boycott:{title:'Stadt Paderborn: Nachkommen der Familie Grünebaum zu Besuch (2012)',url:'https://www.paderborn.de/pressearbeit/pressemitteilungen/2012/juli/109010100000130914.php'},
    lwl:{title:'LWL / Edu_Westfalen: Boykott jüdischer Geschäfte, 11. März 1933',url:'https://eduwestfalen.lwl.org/lernressource/boykott-juedischer-geschaefte/'},
    naarmann:{title:'Margit Naarmann: Paderborn, Historisches Handbuch der jüdischen Gemeinschaften',url:'https://www.lwl.org/hiko-download/OA_DT/Paderborn_%28Naarmann%29_573-590.pdf'},
    strassen:{title:'LWL: Nationalsozialistische Straßennamen in Paderborn',url:'https://www.lwl.org/westfaelische-geschichte/nstopo/strnam/Kommune_170.html'},
    plakate:{title:'Gelieferte Vorlagen: Boykottzettel (Fotografie eines Originals und saubere Fassung), Lieferung 6. Dez. 2026',url:'quellen.html#plakate-1933'},
    pius:{title:'Fotoüberlieferung: Pius-Haus, An der Wasserkunst',url:'https://www.umbruch-bildarchiv.de/bildarchiv/pdf/mein_blick_auf_paderborn.pdf'}
  };
  var periods=[
    {key:'auto',label:'Der Erzählung folgen',note:'Die datierten Ergänzungen folgen der aktiven Szene, Chronik oder dem Arbeitstag.'},
    {key:'1933-03-17',label:'17. März 1933 · Vergleich',note:'Vergleichsansicht ohne die späteren Ereignisaufbauten. Andere, bereits vorhandene Spielkulissen sind keine tagesgenaue Rekonstruktion.'},
    {key:'1933-03-21',label:'21. März 1933 · Beflaggung',note:'Schwarz-weiß-rote und Hakenkreuzfahnen sind für diesen Tag in der Stadt beschrieben. Die Montage am Rathaus ist eine räumliche Interpretation.'},
    {key:'1933-04-01',label:'1. April 1933 · Boykott',note:'Einschüchterung vor Steinberg & Grünebaum. Überlieferte Drohung, rekonstruierte Aushänge und Positionen.'},
    {key:'adressbuch-1933-34',label:'1933/34 · Geschäftsstellen',note:'Adressbuchansicht ohne behaupteten Stichtag. Die Geschäftsstellen sind belegt; Aussehen und Existenz der hier gezeigten Außenschilder sind nicht fotografisch nachgewiesen.'}
  ];
  var records=[
    {id:'rathaus',title:'Rathaus · Beflaggung',address:'Rathausplatz',period:'1933-03-21',building:'rathaus',
      fact:'Am 21. März wird die Stadt mit schwarz-weiß-roten und Hakenkreuzfahnen beschrieben. Dazu kommen Aufmärsche und Fackelzüge.',
      interpretation:'Zwei Fahnen am bestehenden Rathausmodell; Halter, Stoff, Maße und genaue Montageorte sind rekonstruiert. Keine Behauptung einer fotografisch belegten Rathausbeflaggung.',sources:['stueken'],
      visit:{key:'ns-rathaus',name:'Stadtbild · Rathaus am 21. März',ost:501,nord:201,zo:516,zn:201},
      props:[{type:'flag',design:'reich',position:[-15.133,7,-9],yaw:-1.5047},{type:'flag',design:'ns',position:[-13.876,7,10],yaw:-1.5047}]},
    {id:'kaufhaus',title:'Steinberg & Grünebaum · Boykott',address:'Rathausplatz 7',period:'1933-04-01',building:'kaufhaus',
      fact:'Am 1. April 1933 wurde die Kundschaft des jüdischen Kaufhauses bedroht. Für das Haus ist „Wer hier kauft wird photografiert“ überliefert. Die Schilder waren Teil der antisemitischen Verfolgung.',
      interpretation:'Zwei Papieranschläge liegen auf den vorhandenen Schaufensterscheiben. Typografie, Material und Verteilung sind rekonstruiert. Zwei weitere Zettel zeigen Wortlaute antisemitischer Boykottaufrufe aus gelieferten Vorlagen; dass genau diese Zettel an diesem Haus hingen, ist nicht belegt. Der vorhandene Aufsteller und die gestellten Personen erscheinen nur in der Aprilansicht.',sources:['boycott','naarmann','plakate'],
      visit:{key:'ns-kaufhaus',name:'Stadtbild · Kaufhaus am 1. April',ost:526,nord:156,zo:532,zn:159},
      props:[{type:'paper',design:'boycott',position:[2.7718,1.50,5.9896],yaw:-1.1571,width:.48,height:.62},{type:'paper',design:'boycott',position:[5.1838,1.63,11.4835],yaw:-1.1571,width:.44,height:.57},{type:'paper',design:'bild:w/plakate/boykott_hundsfott.webp',position:[2.9527,1.42,6.4016],yaw:-1.1571,width:.40,height:.55},{type:'paper',design:'bild:w/plakate/boykott_volksverraeter.webp',position:[5.0029,1.56,11.0715],yaw:-1.1571,width:.42,height:.53}]},
    {id:'heiersburg',title:'SS-Geschäftsstelle · Heiersburg',address:'Meinwerkstraße 16',period:'adressbuch-1933-34',building:'P07/Heiersburg',
      fact:'Das Einwohnerbuch nennt ausdrücklich die SS-Geschäftsstelle in der Heiersburg, Meinwerkstraße 16. Sturmiusstraße 12 steht dort als Adresse des Truppführers; sie wird hier nicht zu einer Geschäftsstelle umgedeutet.',
      interpretation:'Das vorhandene Gebäude erhält in der Adressbuchansicht ein kleines rekonstruiertes Geschäftsschild neben der Tür. Belegt ist die Nutzung, nicht dieses Schild und nicht ein Bezug im März 1933.',sources:['adressbuch','berichtigung'],
      visit:{key:'ns-heiersburg',name:'Stadtbild · Heiersburg 1933/34',ost:704.7,nord:825,zo:704,zn:836},
      props:[{type:'enamel',design:'ss-office',position:[1.4,1.85,5.25],yaw:0,width:.62,height:.40}]},
    {id:'nsbo',title:'NSBO-Geschäftsstelle',address:'Heiersstraße 32',period:'adressbuch-1933-34',building:'P04/HEI32',
      fact:'Das Einwohnerbuch nennt Heiersstraße 32 als Geschäftsstelle der Nationalsozialistischen Betriebszellenorganisation (NSBO). Genannt werden Kreisobmann Thiede und Ortsgruppenleiter Joseph Struwe.',
      interpretation:'Kleines rekonstruiertes Schild am vorhandenen Hausmodell. Die Betriebszellenorganisation wird nicht mit der späteren Deutschen Arbeitsfront gleichgesetzt. Ein Eröffnungsdatum ist nicht belegt.',sources:['adressbuch','berichtigung'],
      visit:{key:'ns-nsbo',name:'Stadtbild · NSBO Heiersstraße 32',ost:761,nord:728,zo:767,zn:720},
      props:[{type:'enamel',design:'nsbo-office',position:[-1.15,1.90,0],yaw:0,width:.50,height:.38}]},
    {id:'ortsgruppe',title:'NSDAP-Ortsgruppe · Geschäftsstelle',address:'Kötterhagen 8',period:'adressbuch-1933-34',
      fact:'Die Geschäftsstelle der Ortsgruppe ist im Einwohnerbuch an dieser Adresse verzeichnet.',interpretation:'Adresse belegt. Noch keine hausgenaue Zuordnung zu einem überprüften Spielmodell; deshalb kein frei erfundenes Parteigebäude.',sources:['adressbuch']},
    {id:'sa',title:'SA-Standarte 158 · Geschäftsstelle',address:'Kötterhagen 10',period:'adressbuch-1933-34',
      fact:'Das Einwohnerbuch nennt hier die Geschäftsstelle der SA-Standarte 158.',interpretation:'Adresse belegt. Gebäudezuordnung und damalige Fassadenbeschriftung sind noch offen.',sources:['adressbuch']},
    {id:'kreisleitung',title:'NSDAP-Kreisleitung im Landratsamt',address:'Busdorfwall 42',period:'adressbuch-1933-34',
      fact:'Die Kreisleitung ist unter „Landratsamt“ eingetragen. Das Behördenverzeichnis verortet dieses im Kreishaus, Busdorfwall 42.',interpretation:'Die Adresse ergibt sich aus zwei Einträgen desselben Buchs. Keine Behauptung, dass das gesamte Kreishaus ein Parteigebäude war. Modellzuordnung noch offen.',sources:['adressbuch','kreishaus']},
    {id:'maerz',title:'Beklebte Schaufenster und Boykottaufrufe',address:'Paderborn · einzelne Ladenadressen noch offen',period:'1933-03-11',
      fact:'Die LWL-Überlieferung datiert Aufnahmen beklebter jüdischer Geschäfte auf den 11. März. Naarmann beschreibt für diesen Tag einen Boykottaufruf auf dem Wochenmarkt.',interpretation:'Die frei zugängliche Bilddatei zeigt eine Ladenfront „Friedmann“. Vier Bildsignaturen sind keine vier sicher lokalisierten Fassaden. Deshalb keine willkürliche Verteilung auf vier Häuser.',sources:['lwl','naarmann']},
    {id:'strassen',title:'Umbenannte Straßen und Plätze',address:'Turnplatz · Nordstraße · Bahnhof Nord',period:'ab-mai-1933',
      fact:'1933 wurden unter anderem Turnplatz in Adolf-Hitler-Platz und Nordstraße in Schlageterstraße umbenannt. Das Adressbuch enthält eine Berichtigung zu Änderungen während des Drucks.',interpretation:'Diese Namen gehören nicht pauschal in den März. Die Rosenstraße erhielt zudem zeitweise eine inoffizielle Überklebung; ohne geklärten Tag wird sie nicht als dauerhafte Straßenbezeichnung eingebaut.',sources:['strassen','berichtigung']},
    {id:'hj',title:'Hitlerjugend · Pius-Haus',address:'An der Wasserkunst',period:'datum-offen',
      fact:'Eine historische Bildpublikation zeigt das Pius-Haus als HJ-Heim.',interpretation:'Beginn der Nutzung und Zustand im März 1933 sind hier nicht nachgewiesen. Keine rückdatierte HJ-Beschriftung.',sources:['pius']}
  ];
  function resolve(context,manual){
    context=context||{};
    if(manual&&manual!=='auto'&&periods.some(function(p){return p.key===manual}))return manual;
    if(context.chronicleActive)return /^19\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/.test(context.chronicleDate||'')?context.chronicleDate:'datum-offen';
    if(context.workday)return ['','1933-01-02','1933-01-31','1933-03-01','1933-04-01'][context.workday]||'datum-offen';
    var node=context.node||'';
    if(/^(07[abcd]|08a)$/.test(node))return '1933-04-01';
    if(node==='08b')return '1933-04-20';
    if(/^05[ab]$/.test(node))return '1933-03-11';
    if(/^06/.test(node))return 'nach-1933-03-11';
    if(/^09|^ende$/.test(node))return 'nach-1933-04-20';
    return '1933-03-17';
  }
  root.Stadtbild1933Daten={sources:sources,periods:periods,records:records,resolveDate:resolve};
})(typeof window!=='undefined'?window:globalThis);
