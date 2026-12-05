"""Baue die Grasmaske samt Wurzelhöhen aus den gerenderten Stadtflächen.

Die Zeilen sind Lauflängen mit exklusivem Endpixel (12 Bit) und Höhenklasse
(4 Bit). Der Browser kann sie direkt abfragen, ohne ein RGBA-Bild zu dekodieren.
"""
import json
import struct
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from glbread import load

ROOT = Path(__file__).resolve().parents[1] / "daemmerungsrand"
X0, Z0, X1, Z1 = -1260, -1360, 1510, 910
W, H = X1 - X0, Z1 - Z0
SS = 2
# Index 0 ist gesperrt. Die übrigen Stufen sind die horizontalen Höhen der
# vorhandenen Boden-, Wiesen- und Ufer-Meshes in Spielmetern.
HEIGHTS = (-.17, -.14, .00, .13, .14, .17, .29)


def poly(draw, coordinates, value):
    draw.polygon([((x - X0) * SS, (z - Z0) * SS) for x, z in coordinates], fill=value)


def kante(daten, punkte):
    """Kreuzt eine harte Dreieckskante die Weltzelle auch nur knapp?"""
    for (x0, z0), (x1, z1) in zip(punkte, punkte[1:] + punkte[:1]):
        if z0 > z1:
            x0, x1, z0, z1 = x1, x0, z1, z0
        von, bis = max(0, math.floor(z0)), min(H-1, math.floor(z1))
        if von > bis:
            continue
        schritt = (x1-x0)/(z1-z0) if z1 > z0 else 0.
        for j in range(von, bis+1):
            a = x0+schritt*(max(z0, j)-z0) if z1 > z0 else x0
            b = x0+schritt*(min(z1, j+1)-z0) if z1 > z0 else x1
            i = max(0, math.floor(min(a, b)))
            ende = min(W-1, math.floor(max(a, b)))
            if i <= ende:
                daten[j, i:ende+1] = True


def build(root, target):
    size = (W * SS, H * SS)
    land = Image.new("L", size, 1)
    cover = Image.new("1", size)
    grass, solid = ImageDraw.Draw(land), ImageDraw.Draw(cover)
    rand = np.zeros((H, W), dtype=bool)
    def sperren(coords):
        poly(solid, coords, 1)
        kante(rand, [(float(x-X0), float(z-Z0)) for x, z in coords])
    plots = []

    for tile in json.loads((root / "w/t/index.json").read_text()):
        if tile["n"].startswith("T01"):
            continue
        for name, pos, ix in load(root / "w/t" / tile["f"]):
            if name == "Boden" or "laub" in name.lower():
                continue
            tri = pos[ix]
            if name.startswith(("Wiese", "Ufergrün")):
                for t in tri:
                    y = np.mean(t[:, 1])
                    code = 1 + np.argmin(np.abs(np.asarray(HEIGHTS) - y))
                    plots.append((y, t[:, [0, 2]], int(code)))
                continue
            # Wasser, Wege, Gleise, Innenhöfe und Gebäudesockel. Für hohe
            # Gebäude kommen Grundrisse und das Kollisionsraster hinzu.
            normals = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            mask = (np.abs(normals[:, 1]) > .5 * np.linalg.norm(normals, axis=1))
            mask &= tri[:, :, 1].max(axis=1) < 3
            for t in tri[mask]:
                sperren(t[:, [0, 2]])
    for _, coords, code in sorted(plots, key=lambda a: a[0]):
        poly(grass, coords, code)

    nav = json.loads((root / "w/stadt_nav.json").read_text())
    for border in nav["blockers"]:
        if len(border) >= 3:
            # Nav-Paare sind Ost/Nord, die GLBs verwenden Ost/Süd.
            sperren([(east, -north) for east, north in border])
    hbf = json.loads((root / "w/hbf.json").read_text())
    for border in [hbf["fp"], *hbf["cut"], *json.loads((root / "w/bstr.json").read_text())["cut"]]:
        sperren(border)
    # Der Hauptbahnhof und die Bahnhofstraße werden beim Spielen versetzt.
    # Auch nicht begehbare Flächen unter dem Dach und zwischen den Gleisen
    # gehören zum Bahnhof und überdecken dort den durchgehenden grünen Boden.
    for model in ["hbf", "bstr", "rosenstrasse_m"]:
        for name, pos, ix in load(root / "v/m" / (model + ".glb")):
            if "laub" in name.lower():
                continue
            t = pos[ix]
            n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
            keep = (np.abs(n[:, 1]) > .55 * np.linalg.norm(n, axis=1)) & (t[:, :, 1].max(axis=1) < 3.)
            for tri in t[keep]:
                xz = tri[:, [0, 2]]
                if model != "rosenstrasse_m":
                    xz = xz @ np.array([[hbf["c"], -hbf["s"]], [hbf["s"], hbf["c"]]]) + [hbf["x"], hbf["z"]]
                sperren(xz)
    for e in json.loads((root / "w/gk/reg.json").read_text()):
        if e["a"] != "m":
            continue
        b, m = e["b"], e["m"]
        corners = [(b[0], b[1]), (b[0], b[3]), (b[2], b[3]), (b[2], b[1])]
        sperren([(m[0]*x + m[2]*z + m[3], m[8]*x + m[10]*z + m[11]) for x, z in corners])

    data = np.asarray(land)[1::2, 1::2].copy()
    blocked = np.asarray(cover)
    data[blocked.reshape(H, SS, W, SS).any(axis=(1, 3))] = 0
    data[rand] = 0
    for tile in (root / "w/occ").glob("*.png"):
        i, j = map(int, tile.stem.split("_"))
        occ = np.asarray(Image.open(tile).convert("L"))
        if occ.shape != (500, 500):
            raise ValueError(f"Unerwartete Größe der Belegungskachel {tile.name}")
        x, z = -1250 + i * 250 - X0, -1350 + j * 250 - Z0
        data[z:z+250, x:x+250][(occ > 127).reshape(250, 2, 250, 2).any(axis=(1, 3))] = 0

    river = json.loads((root / "w/pader/pader.json").read_text())["maske"]
    water = np.asarray(Image.open(root / "w/pader/maske.png").convert("L"))
    x = np.floor((np.arange(X0, X1) + .5 - river["x0"]) / river["r"]).astype(int)
    z = np.floor((np.arange(Z0, Z1) + .5 - river["z0"]) / river["r"]).astype(int)
    xx = np.where((x >= 0) & (x < water.shape[1]))[0]
    zz = np.where((z >= 0) & (z < water.shape[0]))[0]
    destz, destx = np.where(water[z[zz, None], x[xx]] > 60)
    data[zz[destz], xx[destx]] = 0

    offsets, intervals = [0], []
    for row in data:
        ends = np.r_[np.flatnonzero(row[:-1] != row[1:]) + 1, W]
        intervals.extend((ends.astype("u4") | (row[ends-1].astype("u4") << 12)).tolist())
        offsets.append(len(intervals))
    with target.open("wb") as file:
        file.write(struct.pack("<4sHHhh", b"SGR1", W, H, X0, Z0))
        file.write(np.array(offsets, dtype="<u4").tobytes())
        file.write(np.array(intervals, dtype="<u2").tobytes())
    return data


if __name__ == "__main__":
    build(ROOT, ROOT / "w/natur/stadtwiesen.bin")
