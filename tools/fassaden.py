"""Fensterprofile aus vorhandenen Scheiben und zugehörigen Wanddreiecken ableiten."""
import json
from pathlib import Path

import numpy as np

from glbread import load

GAME = Path(__file__).resolve().parents[1] / "daemmerungsrand"
# Jeweils ein Punkt auf der straßenseitigen Modellwand (x,z) und ein Punkt davor.
# Nur die identifizierte Wand erhält Profile. Keine zusätzlichen Öffnungen erzeugen.
WESTERNSTRASSE = [
    ((180, -77.4), (181, -85), "schmal"), ((195, -97.8), (196, -92), "falz"),
    ((202, -85.9), (200, -92), "falz"), ((204, -102.3), (205, -96), "schmal"),
    ((211, -90.1), (209, -97), "deckleiste"), ((215, -107.0), (216, -100), "deckleiste"),
]


def stationen(primitives, standorte):
    walls = np.concatenate([p[ix] for name, p, ix in primitives
                            if name.startswith(("Putz", "Werkstein", "Ziegel", "Kalkstein"))])
    panes = []
    for name, points, indices in primitives:
        if name != "Fenster":
            continue
        for first in range(0, len(indices) - 1, 2):
            ids = np.unique(indices[first:first + 2])
            if len(ids) == 4:
                panes.append(points[ids])
    result = []
    for anchor, street, profil in standorte:
        # Fassadenrechtecke im Bestandsmodell bestehen aus zwei Dreiecken.
        lo, hi = walls.min(axis=1), walls.max(axis=1)
        mid = (lo + hi) / 2
        eligible = (lo[:, 1] < .3) & (hi[:, 1] > 4)
        match = np.where(eligible)[0]
        nearest = match[np.argmin(np.linalg.norm(mid[match][:, [0, 2]] - anchor, axis=1))]
        wall = walls[nearest]
        normal = np.cross(wall[1] - wall[0], wall[2] - wall[0])[[0, 2]]
        normal /= np.linalg.norm(normal)
        if np.dot(normal, street - mid[nearest, [0, 2]]) < 0:
            normal *= -1
        tangent = np.array([normal[1], -normal[0]])
        ends = wall[:, [0, 2]] @ tangent
        plane = wall[0, [0, 2]] @ normal
        windows = []
        for quad in panes:
            pos = quad[:, [0, 2]]
            s, depth = pos @ tangent, pos @ normal - plane
            if (depth.min() < .011 or depth.max() > .135 or np.ptp(depth) > .035
                    or s.min() < ends.min() - .02 or s.max() > ends.max() + .02
                    or quad[:, 1].min() < lo[nearest, 1] or quad[:, 1].max() > hi[nearest, 1]+.05):
                continue
            x, y, z = quad.mean(axis=0)
            windows.append([round(v, 3) for v in (x, y, z, np.ptp(s), np.ptp(quad[:, 1]), depth.mean())])
        if not windows:
            raise ValueError(f"Keine passende Fensterfläche an {anchor}")
        result.append(dict(profil=profil, normal=np.round(normal, 5).tolist(), fenster=sorted(windows)))
    return result


if __name__ == "__main__":
    tile = "t012.glb"
    facades = stationen(load(GAME / "w/t" / tile), WESTERNSTRASSE)
    data = dict(kachel=tile, fassaden=facades)
    out = GAME / "w/westernstrasse-profile.json"
    out.write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=False) + "\n")
    print([len(f["fenster"]) for f in facades])
