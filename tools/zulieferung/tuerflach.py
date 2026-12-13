"""Flache Türfassung für Wände ohne Öffnung (Bedarf aus FORTSCHRITT/BEDARF, KRITIK-R3 Nr. 2):
Flügel und Beschlag 6,4 cm nach vorn, damit das Blatt 4 cm hinter der Zargenfront liegt (vorher 10,4 cm).
Alles Unsichtbare hinter dem Blatt wird auf −4,5 cm (Flügel) bzw. −4,8 cm (Zarge, Oberlichtrahmen) gekürzt.
Relief von Füllungen und Profilen bleibt in voller Tiefe, das Spiel muss die Tür nicht mehr auf halbe Tiefe stauchen.
Einbau: Ursprung 4,7 cm vor die Wandebene, Skalierung 1."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from gio import GLB, Acc
VOR, BLATT_HINTEN, ZARGE_HINTEN = 0.064, -0.045, -0.048
inp, out = sys.argv[1], sys.argv[2]
g = GLB(inp); j = g.j
for ni, n in enumerate(j['nodes']):
    if 'mesh' not in n: continue
    nm = n.get('name', '')
    for p in j['meshes'][n['mesh']]['primitives']:
        mn = j['materials'][p.get('material', 0)].get('name', '')
        A = g.acc[p['attributes']['POSITION']]; P = A.f().copy()
        if nm.startswith('Fluegel') or nm.startswith('Flügel'):
            P[:, 2] += VOR
            if 'Beschlag' not in mn: P[:, 2] = np.maximum(P[:, 2], BLATT_HINTEN)
        elif nm.startswith('Oberlicht') and 'glas' in mn.lower():
            P[:, 2] += VOR
        elif nm.startswith('Zarge') or nm.startswith('Oberlicht'):
            P[:, 2] = np.maximum(P[:, 2], ZARGE_HINTEN)
        else:
            continue
        ai = g.add(Acc.from_float(P, A)); g.acc[ai].target = 34962; p['attributes']['POSITION'] = ai
j['asset']['generator'] = j['asset'].get('generator', '') + ' · flache Fassung Claude'
g.save(out)
