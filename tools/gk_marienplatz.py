#!/usr/bin/env python3
"""Marienplatz Westseite als geschlossene Haeuserreihe (Maerz 1933).

Die Reihe folgt der Bauflucht von Marienplatz 16 (P03a, Drehung 83,4 Grad): zwischen dem Gaesschen
am Kaufhaus Herzheim (Sueden) und der Einmuendung der Westernstrasse (Norden) stehen drei Haeuser
Wand an Wand mit Nr. 16. Fuer die Nachbarn gibt es kein Paketmodell; sie werden als Bausteine aus
geprueften Paket-Haeusern gleicher Groesse gesetzt (ohne Ladenschriften). Die alte, schraeg
stehende Fuellbebauung dazwischen wird ausgeschnitten (Eintrag a='x', nur Schnitt und Laufflaeche).

Haengt die Eintraege an w/gk/reg.json an (vorherige 'MP/'-Eintraege werden ersetzt).
Danach tools/gk_fern.py laufen lassen.
"""
import json, os, sys

G = os.path.join(sys.argv[1], 'w', 'gk')
reg = [e for e in json.load(open(os.path.join(G, 'reg.json'))) if not e['k'].startswith('MP/')]
by = {e['k']: e for e in reg}
m16 = by['P03a/M16']['m']
ax = (m16[0], m16[8]); fz = (m16[2], m16[10]); o = (m16[3], m16[11])


def W(s, d):
    return (o[0] + ax[0] * s + fz[0] * d, o[1] + ax[1] * s + fz[1] * d)


neu = []
# (Schluessel, Quelle, Name, Anfang der Front entlang s)
REIHE = [('MP/15', 'P04/KOE26', 'Marienplatz 15', -18.1),
         ('MP/17', 'P04/GRU12', 'Marienplatz 17 · Ecke Westernstraße', 7.6),
         ('MP/18', 'P04/KOE14', 'Westernstraße · Eckhaus am Marienplatz', 19.8)]
for k, q, name, s0 in REIHE:
    src = by[q]; b = src['b']
    s_ursprung = s0 - b[0]                       # lokale x-Grenze b[0] liegt bei s0
    tx, tz = W(s_ursprung, 0)
    m = [ax[0], 0, fz[0], round(tx, 4), 0, 1, 0, 0, ax[1], 0, fz[1], round(tz, 4)]
    P = [(m[0] * px + m[2] * pz + m[3], m[8] * px + m[10] * pz + m[11]) for px, pz in [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])]]
    g = [round(min(p[0] for p in P), 2), round(min(p[1] for p in P), 2), round(max(p[0] for p in P), 2), round(max(p[1] for p in P), 2)]
    neu.append({'k': k, 'n': name + ' (Baustein aus ' + src['n'].split(' · ')[0] + ')', 'a': 'm', 'e': src['e'], 'm': m, 'g': g, 'b': b})
# Schnitt: alte Fuellbebauung zwischen Gaesschen und Westernstrasse, vom Platz bis 17 m hinter die Flucht
Z = [W(-21.5, 12), W(31, 12), W(31, -17), W(-21.5, -17)]
neu.append({'k': 'MP/schnitt', 'n': 'Marienplatz Westseite · alte Fuellbebauung', 'a': 'x', 'e': [],
            'w': [[round(x, 2), round(z, 2)] for x, z in Z],
            'g': [round(min(p[0] for p in Z), 2), round(min(p[1] for p in Z), 2), round(max(p[0] for p in Z), 2), round(max(p[1] for p in Z), 2)],
            'm': [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0], 'b': [0, 0, 0, 0, 0]})
json.dump(reg + neu, open(os.path.join(G, 'reg.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
for e in neu:
    print(e['k'], e['g'])
