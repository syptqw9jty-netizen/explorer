"""Einbau Am Busdorf (zweite/dritte Lieferung) + Theodorianum-Fernstufe in westerntor.html.
python3 einbau_bd.py ein.html aus.html [test]"""
import sys, json, math
from shapely.geometry import Polygon
from shapely.ops import unary_union
src, dst = sys.argv[1], sys.argv[2]; TEST = len(sys.argv) > 3
Z = '/home/claude/zl/'
reg = {e['k']: e for e in json.load(open('/home/claude/explorer/daemmerungsrand/w/gk/reg.json'))}
for e in reg.values(): g = e['g']; e['cx'] = (g[0] + g[2]) / 2; e['cz'] = (g[1] + g[3]) / 2
s = open(src).read()
def karte(d): return json.load(open(Z + d + '/karte.json'))
def r6(v): return round(v, 3)
def regfp(k, zug):
    e = reg[k]; m = e['m']; b = e['b']
    P = [[b[0] - zug, b[1] - zug], [b[2] + zug, b[1] - zug], [b[2] + zug, b[3] + zug], [b[0] - zug, b[3] + zug]]
    return [[r6(m[0] * p[0] + m[2] * p[1] + m[3]), r6(m[8] * p[0] + m[10] * p[1] + m[11])] for p in P]
def puffer(P, d):
    g = Polygon(P).buffer(d, join_style=2)
    return [[r6(x), r6(z)] for x, z in list(g.exterior.coords)[:-1]]
def js(o): return json.dumps(o, separators=(',', ':'))
eintraege, sperre, weg = [], [], []
# Häuser mit neuer Lage (ersetzen Registerhäuser an anderer Stelle)
for d, n, rk in [('MOD-BUSDORF-02-MUTTERHAUS-01', 'haus02', 'P05b/BU2'), ('MOD-BUSDORF-03-WOHNHAUS-01', 'haus03', 'P05b/BU3'),
                 ('MOD-BUSDORF-04-DIENSTTRAKT-01', 'haus04', 'P05b/BU4'), ('MOD-BUSDORF-04A-01', 'haus04a', 'P05b/BU4a'),
                 ('MOD-BUSDORF-07-09-GESELLENHAUS-01', 'haus0709', 'P05b/BU7_9')]:
    k = karte(d); p = k['pivot']; r = k['ausrichtung']['rotation_y_rad']; S = k['sperre_welt_xz']
    KK = [puffer(P, .8) for P in S if len(P) > 2]
    c = unary_union([Polygon(P) for P in S]).centroid
    eintraege.append("{f:'w/zu/bd/%s.glb',fn:'w/zu/bd/%s_fern.glb',fw:700,x:%s,y:0,z:%s,r:%s,yh:2,cx:%s,cz:%s,weit:150,hy:15,KK:%s}" % (n, n, p[0], p[2], r, r6(c.x), r6(c.y), js(KK)))
    sperre += [[[r6(a), r6(b)] for a, b in P] for P in S if len(P) > 2]; weg.append(rk)
# Gleicher Anker wie das Registerhaus: Schnitt = Registerkasten
for d, n, rk in [('MOD-BUSDORF-08-KUESTEREI-01', 'haus08', 'P05b/BU8'), ('MOD-BUSDORF-10-PFARRHAUS-01', 'haus10', 'P05b/BU10'),
                 ('MOD-BUSDORF-11-HARDEHAUSER-01', 'haus11', 'P05b/BU11')]:
    k = karte(d); p = k['pivot']; r = k['ausrichtung']['rotation_y_rad']; e = reg[rk]
    eintraege.append("{f:'w/zu/bd/%s.glb',fn:'w/zu/bd/%s_fern.glb',fw:700,x:%s,y:0,z:%s,r:%s,yh:2,cx:%s,cz:%s,weit:150,hy:15,KK:[%s]}" % (n, n, p[0], p[2], r, r6(e['cx']), r6(e['cz']), js(regfp(rk, .8))))
    sperre.append(regfp(rk, 0)); weg.append(rk)
# Busdorfkirche: fünf Teile am Kirchenanker als eine Gruppe, Kreuzgang eigener Eintrag
e = reg['P05a/Busdorf']
eintraege.append("{f:'w/zu/bd/kirche',fb:'w/zu/bd/',F:['kirche_halle','kirche_chor','kirche_portal','kirche_turm','kirche_vorhalle'],fn:'w/zu/bd/kirche_fern.glb',fw:900,x:963.6971,y:0,z:-375.2194,r:-1.48365,yh:2,cx:%s,cz:%s,weit:160,hy:20,vor:30,KK:[%s]}" % (r6(e['cx']), r6(e['cz']), js(regfp('P05a/Busdorf', .8))))
sperre.append(regfp('P05a/Busdorf', 0)); weg.append('P05a/Busdorf')
e = reg['P05b/Busdorf_Kreuzgang']
eintraege.append("{f:'w/zu/bd/kreuzgang.glb',fn:'w/zu/bd/kreuzgang_fern.glb',fw:700,x:963.6971,y:0,z:-375.2194,r:-1.48365,yh:2,cx:%s,cz:%s,weit:150,hy:15,KK:[%s]}" % (r6(e['cx']), r6(e['cz']), js(regfp('P05b/Busdorf_Kreuzgang', .8))))
sperre.append(regfp('P05b/Busdorf_Kreuzgang', 0)); weg.append('P05b/Busdorf_Kreuzgang')
# Nordmauer
k = karte('MOD-BUSDORF-NORDMAUER-01'); p = k['pivot']; S = [P for P in k['sperre_welt_xz'] if len(P) > 2]
c = unary_union([Polygon(P) for P in S]).centroid
eintraege.append("{f:'w/zu/bd/nordmauer.glb',x:%s,y:0,z:%s,r:%s,yh:2,cx:%s,cz:%s,weit:120,hy:10,KK:%s}" % (p[0], p[2], k['ausrichtung']['rotation_y_rad'], r6(c.x), r6(c.y), js([puffer(P, .3) for P in S])))
sperre += [[[r6(a), r6(b)] for a, b in P] for P in S]
# Synagoge: Dachring (Kupferdach) mit Nahdetails; St. Vincenz Nahdetails
k = karte('MOD-SYNAGOGE-DACHRING-01'); p = k['pivot']; r = k['ausrichtung']['rotation_y_rad']
eintraege.append("{f:'w/zu/bd/dachring.glb',x:%s,y:0,z:%s,r:%s,yh:3,cx:%s,cz:%s,weit:440,hy:20}" % (p[0], p[2], r, p[0], p[2]))
eintraege.append("{f:'w/zu/bd/dachring_02.glb',x:%s,y:0,z:%s,r:%s,yh:3,cx:%s,cz:%s,weit:70,hy:10,dep:'bd/dachring.glb'}" % (p[0], p[2], r, p[0], p[2]))
eintraege.append("{f:'w/zu/bd/vincenz_02.glb',x:882.56386,y:.12,z:-379.49977,r:3.31548898,yh:1,cx:882.56,cz:-379.5,weit:60,hy:10,dep:'bd/vincenz.glb'}")

a = "{f:'w/zu/bd/mauer_02.glb',x:847.9334,y:0,z:-385.90456,r:.173896327,yh:1,weit:60,hy:10,cx:852,cz:-387,dep:'bd/mauer.glb'}"
assert s.count(a) == 1, 'Anker mauer_02 fehlt'
s = s.replace(a, a + ",\n        /* Am Busdorf, zweite und dritte Lieferung (v13-146): Häuser 2–11, Busdorfkirche, Kreuzgang, Nordmauer, Dachring der Synagoge, Nahdetails St. Vincenz.\n           Häuser 2, 3, 4, 4a, 7/9 an ChatGPTs Lage (Registerhäuser entfallen, GKWEG), 8, 10, 11, Kirche und Kreuzgang am Registeranker. yh:2 = Boden an der Hausmitte, yh:3 = Höhe der Synagoge */\n        " + ",\n        ".join(eintraege), 1)
# Höhe
a = "o.position.set(h.x,h.y+(h.yh?hAt(857.3,-398.4):0),h.z)"
assert s.count(a) == 1, 'zbFertig-Höhe nicht gefunden'
s = s.replace(a, "o.position.set(h.x,h.y+(h.yh===3?(SYB.y!=null?SYB.y:hAt(SYB.cx,SYB.cz)):h.yh===2?hAt(h.cx,h.cz):h.yh?hAt(857.3,-398.4):0),h.z)")
# Registerhäuser weg (nur Rechner mit Zubauten)
a = "GK.reg=a.filter(function(e){return !gkGeschuetzt(e.cx,e.cz)||(ZBan&&(e.k==='P04/KAM13'))});"
assert s.count(a) == 1, 'GK.reg-Filter nicht gefunden'
s = s.replace(a, "var GKWEG=%s;/* ersetzt durch Zubauten am Busdorf (v13-146) */\n    GK.reg=a.filter(function(e){return (!gkGeschuetzt(e.cx,e.cz)||(ZBan&&(e.k==='P04/KAM13')))&&!(ZBan&&GKWEG.indexOf(e.k)>=0)});" % js(weg).replace('"', "'"))
# Sperrflächen
a = "var ZBK=[[[596.434991,-120.199897]"
i = s.index(a); j = s.index(';', i)
s = s[:j] + ".concat(%s)" % js(sperre) + s[j:]
# Theodorianum-Fernstufe
a = "ZB.push({f:'w/zu/theo/theodorianum',fb:'w/zu/theo/',"
assert s.count(a) == 1, 'Theodorianum nicht gefunden'
s = s.replace(a, "ZB.push({f:'w/zu/theo/theodorianum',fn:'w/zu/theo/fern.glb',fw:900,fb:'w/zu/theo/',")
# Kachelecke t046 an St. Vincenz: Block an die Schnittkante K stauchen (klemm.py, Tiefe 0,64 m)
a = "{f:'w/zu/bd/vincenz.glb',"
assert s.count(a) == 1, 'Vincenz nicht gefunden'
s = s.replace(a, a + "kl:[{k:'t046.glb',m:{'Werkstein':[[0,11]],'Ziegel':[[0,3]]},n:[0.991581,-0.12949],c:940.51}],")
# Kamp 11: drei Hinterhausblöcke von t022 an die Hauswand stauchen (klemm.py, vorbereitet in der Nacht)
a = "{f:'w/zu/kamp11.glb?v=2',"
assert s.count(a) == 1, 'Kamp 11 nicht gefunden'
s = s.replace(a, a + "kl:[{k: 't022.glb', m: {'Putz hell': [[198, 209]], 'Schiefer': [[135, 138]]}, n: [0.155969, -0.987762], c: 221.2289}, {k: 't022.glb', m: {'Putz sand': [[60, 71]]}, n: [0.987762, 0.155969], c: 559.2756}, {k: 't022.glb', m: {'Werkstein': [[60, 77]], 'Fenster': [[1550, 1562], [1564, 1564], [1566, 1566], [1600, 1600], [1604, 1604], [1608, 1608]]}, n: [-0.987762, -0.155969], c: -547.3756}],")
# KTX2-Tausch (v13-146): Einzeldateien mit ?v=2, damit kein alter Stand aus dem Zwischenspeicher kommt
for n in ['pz3/MP01.glb', 'pz3/MP0305.glb', 'bd/fachwerk.glb', 'bd/fachwerk_02.glb', 'bd/kasseler5.glb', 'bd/kasseler5_02.glb', 'bd/mauer.glb', 'bd/mauer_02.glb', 'bd/vincenz.glb']:
    a = "{f:'w/zu/" + n + "'"
    assert s.count(a) == 1, n
    s = s.replace(a, "{f:'w/zu/" + n + "?v=2'")
if TEST:
    a2 = "if(window.__cam){var C=window.__cam;camera.position.set(C[0],C[1],C[2]);camera.lookAt(C[3],C[4],C[5])"
    s = s.replace(a2, a2 + ";if(window.__zbt)try{zbTick()}catch(e){window.__zbtE=String(e)}", 1).replace("var ZBan=false;try{", "window.__ZB=ZB;var ZBan=false;try{", 1)
open(dst, 'w').write(s)
print(len(eintraege), 'Einträge,', len(sperre), 'Sperrflächen, Register weg:', weg)
