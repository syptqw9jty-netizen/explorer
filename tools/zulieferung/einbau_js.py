import json, glob, re
E_ = json.load(open('/home/claude/out/lage/einbau.json'))
Z = '/home/claude/zl'
zeilen, weg, zbk, tab = [], [], [], []
f6 = lambda v: float(f'{v:.6f}')
for h in E_:
    d = h['id']; c = json.load(open(f'{Z}/{d}/karte.json'))
    try: ab = json.load(open(f'{Z}/{d}/pruefbericht.json')).get('abstand_m', {})
    except Exception: ab = c.get('register_abstand_xz_m', {})
    G = [[round(p[0], 3), round(p[1], 3)] for p in h['G']]
    kl = [dict(k=e['k'], m=e['m'], n=e['n'], c=e['c']) for e in h['kl']]
    kls = (',kl:' + json.dumps(kl, ensure_ascii=False).replace('"k"', 'k').replace('"m"', 'm').replace('"n"', 'n').replace('"c"', 'c').replace('"', "'")) if kl else ''
    nm = c.get('zweck', '').split('·')[1].strip() if '·' in c.get('zweck', '') else c.get('zweck', '')
    file = 'w/zu/kamp/' + h['n'] + '.glb'
    zeilen.append(f"/* {c['einsatzort'].split(',')[0] if 'HOF' not in d else 'Kamp 21 Hof'}, {nm} ({d}){'; ersetzt Registerhaus ' + h['reg'] if h['reg_steht'] else ''} */\n{{f:'{file}',x:{h['x']},y:{h['y']},z:{h['z']},r:{h['r']},weit:150,hy:10,G:{json.dumps(G)}{kls}}},")
    if h['reg_steht']: weg.append(h['reg'])
    zbk.append(G)
    tab.append(dict(n=h['n'], id=d, register=h['reg'] or '–', steht=h['reg_steht'], kl=[e['tiefe'] for e in h['kl']], nur_schnitt=h['quer'], abstand=min(ab.values()) if ab else None,
                    offen=c.get('offen', '')))
open('/home/claude/out/lage/einbau_kamp.js', 'w').write('/* Einbausatz Kamp 1933 (Aufbereitung 16.12.): Einträge für ZB, Registerhäuser für GKWEG, Sperrflächen für ZBK.\n   kl = Stauchung nach kaKlemm (wie Kamp 17), aus Grundriss und Kachel t022/t023 berechnet, im Spiel ungeprüft. */\n'
    + '\n'.join(zeilen) + '\n/* GKWEG ergänzen: */ ' + json.dumps(weg) + '\n/* an ZBK anhängen: */ ' + json.dumps(zbk) + '\n')
json.dump(tab, open('/home/claude/out/lage/tabelle.json', 'w'), ensure_ascii=False, indent=1)
for t in tab: print(t['n'], t['register'], 'steht' if t['steht'] else '–', t['kl'], t['nur_schnitt'], t['abstand'])
