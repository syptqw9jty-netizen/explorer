"""Erzeugt Fahrbahnrand und Bewuchsnähe aus den Stadtmeshes und der Grasmaske.

Aufruf im Repository: python tools/stadtrand.py
Ein Pixel umfasst zwei Spielmeter. Der erste Bildstreifen enthält das Rasterformat
und die Lage; beim Erweitern der Stadt bestimmt die Geometrie die neue Bildgröße.
"""
from pathlib import Path
import json
import struct
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

from glbread import load


def vegetation(path):
    raw = path.read_bytes()
    magic, width, height, x0, z0 = struct.unpack_from("<4sHHhh", raw)
    if magic != b"SGR1":
        raise ValueError(f"Unbekannte Grasmaske in {path}")
    rows = np.frombuffer(raw, "<u4", height + 1, 12)
    runs = np.frombuffer(raw, "<u2", offset=12 + rows.nbytes)
    field = np.zeros((height, width), dtype=bool)
    for y in range(height):
        start = 0
        for word in runs[rows[y]:rows[y + 1]]:
            end = word & 4095
            field[y, start:end] = (word >> 12) != 0
            start = end
    return field, x0, z0


def build(root, destination):
    paths = []
    for tile in json.loads((root / "w/t/index.json").read_text()):
        if tile["n"].startswith("T01"):
            continue
        for name, pos, ix in load(root / "w/t" / tile["f"]):
            if name.split(" ·")[0] in ("Fahrbahn", "Fahrweg"):
                paths.append(pos[ix][:, :, [0, 2]])
    roads = np.concatenate(paths)
    step = 2
    supersampling = 4
    x0, z0 = np.floor((roads.min(axis=(0, 1)) - 24) / 32).astype(int) * 32
    width, height = (np.ceil((roads.max(axis=(0, 1)) + 24 - [x0, z0]) / (32 * step)).astype(int) * 32)
    bitmap = Image.new("1", (width * supersampling, height * supersampling))
    draw = ImageDraw.Draw(bitmap)
    for tri in roads:
        pix = (tri - [x0, z0]) * (supersampling / step) - .5
        draw.polygon([tuple(pt) for pt in np.rint(pix).astype(int)], fill=1)
    mask = np.array(bitmap)
    inside = ndimage.distance_transform_edt(mask).astype(np.float32)
    outside = ndimage.distance_transform_edt(~mask).astype(np.float32)
    signed = np.where(mask, inside - .5, .5 - outside) * step / supersampling
    signed = signed.reshape(height, supersampling, width, supersampling).mean(axis=(1, 3))
    vegetation_mask, gx, gz = vegetation(root / "w/natur/stadtwiesen.bin")
    distance = ndimage.distance_transform_edt(~vegetation_mask).astype(np.float32)
    zi, xi = np.mgrid[:height, :width]
    vx = x0 + (xi + .5) * step - gx - .5
    vz = z0 + (zi + .5) * step - gz - .5
    green = ndimage.map_coordinates(distance, (vz, vx), order=1, cval=10.)
    data = np.zeros((height + 1, width, 3), dtype=np.uint8)
    data[1:, :, 0] = np.clip(np.rint(signed * 12 + 128), 0, 255)
    near_green = np.clip(np.rint(8 * (1 - green / 6)), 0, 8)
    data[1:, :, 1] = np.where(np.abs(signed) < 4., np.rint(near_green * 255 / 8), 0)
    # Aktuelles Format als opakes RGB, damit der Canvas keine Messwerte vormultipliziert.
    data[0, 0] = [83, 82, 2]
    data[0, 1, :2] = [x0 & 255, (x0 >> 8) & 255]
    data[0, 2, :2] = [z0 & 255, (z0 >> 8) & 255]
    data[0, 3, 0] = step
    Image.fromarray(data).save(destination, optimize=True)
    print(f"{len(roads)} Dreiecke, {width} × {height}, Ursprung ({x0}, {z0})")


if __name__ == "__main__":
    game = Path(__file__).resolve().parents[1] / "daemmerungsrand"
    build(game, game / "w/natur/stadtfahrbahn-abstand.png")
