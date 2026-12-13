"""Wiesenraster für das Traufpflaster der Rechner-Fassung.

Liest die Bodenflächen aller Stadtkacheln und schreibt daemmerungsrand/w/zu/wiese.png:
ein Bildpunkt je Spielmeter, weiß = Wiese ohne befestigten Belag darüber.
Aufruf im Repository: python tools/hausboden.py
"""
import json, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from glbread import load

GAME = Path(__file__).resolve().parents[1] / "daemmerungsrand"
X0, Z0, W, H, S = -460, -400, 1160, 800, 2  # S: Unterteilung je Meter beim Zeichnen
GRAS = re.compile(r"^Wiese|^Ufergrün|Rasen")
FEST = re.compile(r"^Fahr|^Geh|^Klein|^Höfe|^Kies|^Fein|^Bordstein|^Kalkstein|Pflaster|Platten|Asphalt")

def main():
    gras = Image.new("L", (W * S, H * S), 0); fest = Image.new("L", (W * S, H * S), 0)
    dg, df = ImageDraw.Draw(gras), ImageDraw.Draw(fest)
    for t in json.loads((GAME / "w/t/index.json").read_text()):
        for name, pts, idx in load(GAME / "w/t" / t["f"]):
            ziel = dg if GRAS.search(name) else df if FEST.search(name) else None
            if ziel is None: continue
            tri = pts[idx]
            flach = (tri[:, :, 1].max(axis=1) < 0.6) & (np.ptp(tri[:, :, 1], axis=1) < 0.25)
            for a in tri[flach]:
                ziel.polygon([((p[0] - X0) * S, (p[2] - Z0) * S) for p in a], fill=255)
    g = np.asarray(gras) > 0; f = np.asarray(fest) > 0
    m = (g & ~f).reshape(H, S, W, S).mean(axis=(1, 3)) > 0.5
    out = GAME / "w/zu/wiese.png"
    Image.fromarray((m * 255).astype("u1")).convert("1").save(out, optimize=True)
    print(out, m.mean(), out.stat().st_size)
    for z in range(-64, -24, 2):
        print("%4d " % z + "".join("#" if m[z - Z0, x - X0] else "." for x in range(-12, 44)))

if __name__ == "__main__":
    main()
