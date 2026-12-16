"""Aufbereitung 16.12.: klein (≤1024) → Eckenschatten (fein, wo grob) → Prüfung → Fernstufe. KTX2 separat (ktx_batch.sh)."""
import json, os, subprocess, sys, glob, re
sys.path.insert(0, '/home/claude/werk')
Z = '/home/claude/zl'; O = '/home/claude/out'; W = '/home/claude/werk'
A = json.load(open(O + '/analyse.json'))
def name(k):
    d, f = k.split('/')[0], k.split('/')[-1][:-4]
    if d.startswith('MOD-KAMP21-HOF'): return 'kamp/kamp21_backhaus'
    m = re.match(r'MOD-KAMP(\d+)-02', d)
    if m: return f'kamp/kamp{m.group(1)}'
    if 'KIRCHE-12' in d: return 'bd12/' + f.lower().replace('-', '_')
    if 'KELLERHALS' in d: return 'bd/haus11_kellerhals'
    if 'REMISE' in d: return 'bd/haus11_remise'
    if 'RATHAUSPLATZ-SUED-10' in d: return 'rp/' + f
    return d + '/' + f
sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True, cwd=W)
nur = os.environ.get('NUR', '.')
LG = O + '/batch' + os.environ.get('TAG', '') + '.json'
log = {}
if os.path.exists(LG): log = json.load(open(LG))
for k, a in A.items():
    if not re.search(nur, k): continue
    if k in log and os.path.exists(f"{O}/bereit/{name(k)}.glb"): continue
    n = name(k); src = f'{Z}/{k}'
    for sub in ('klein', 'bereit', 'fern'): os.makedirs(os.path.dirname(f'{O}/{sub}/{n}'), exist_ok=True)
    e = {'quelle': k, 'name': n}
    kl = f'{O}/klein/{n}.glb'
    if a['maxpx'] > 1024: e['klein'] = sh(f'node klein.mjs "{src}" "{kl}" 1024').stdout.strip()[-120:]
    else: sh(f'cp "{src}" "{kl}"')
    ziel = f'{O}/bereit/{n}.glb'
    grob = (a['ao_px'] != '-' and int(a['ao_px'].split('-')[1]) <= 256) or (0 < a['ao_texel_m'] < 30)
    if 'Sued_Fern' in k: grob = False
    if os.environ.get('FORCE') and re.search(os.environ['FORCE'], k): grob = True
    if grob:
        zus = ''
        if 'KIRCHE-12' in k: zus = '--zusatz ' + ' '.join(f'"{x}"' for x in sorted(glob.glob(f'{Z}/MOD-BUSDORF-KIRCHE-12/*.glb')) if not x.endswith(k.split('/')[-1]))
        r = sh(f'python3 aobake.py "{kl}" "{ziel}" --neu --max {os.environ.get("MAXPX","2048")} --dichte {os.environ.get("DICHTE","40")} --skip "Schatten$" {zus} --json "{ziel[:-4]}.ao.json"')
        e['ao'] = 'neu gebacken' if r.returncode == 0 else 'FEHLER ' + r.stderr[-300:]
        if r.returncode: sh(f'cp "{kl}" "{ziel}"')
        else: e['ao_mat'] = json.load(open(ziel[:-4] + '.ao.json'))['materialien']
    else:
        sh(f'cp "{kl}" "{ziel}"'); e['ao'] = 'wie geliefert'
    e['val'] = sh(f'node val.mjs "{ziel}"').stdout.strip().split('\n')[0].split('  ', 1)[-1]
    e['vergleich'] = sh(f'python3 vergleich.py "{src}" "{ziel}"').stdout.strip()
    if a['dreiecke'] >= 8000 and 'KIRCHE-12' not in k and 'KAMP' not in k and 'Fern' not in k:
        tgt = max(1500, int(a['dreiecke'] * 0.1))
        e['fern'] = sh(f'node fern.mjs "{O}/fern/{n}_fern.glb" {tgt} 256 "{ziel}"').stdout.strip().split('Dreiecke', 1)[-1]
    log[k] = e; json.dump(log, open(LG, 'w'), ensure_ascii=False, indent=1)
    print(n, e['ao'], '|', e['val'][:70], '|', e['vergleich'][:30], '|', e.get('fern', ''), flush=True)
