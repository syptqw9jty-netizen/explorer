"""Prüftafeln: Raster aus Bildern mit Spalten- und Zeilenbeschriftung."""
from PIL import Image, ImageDraw, ImageFont
import glob
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def tafel(titel, zeilen, spalten, bilder, out, breite=1800):
    # bilder: list of rows, each list of paths
    ims = [[Image.open(p).convert('RGB') for p in r] for r in bilder]
    nc = len(ims[0]); cw = breite // nc
    rows = []
    for r in ims:
        h = max(int(i.height * cw / i.width) for i in r); rows.append(h)
    top = 70; lab = 26
    H = top + sum(h + lab for h in rows) + 10
    o = Image.new('RGB', (breite, H), (243, 239, 232)); d = ImageDraw.Draw(o)
    f1 = ImageFont.truetype(F, 30); f2 = ImageFont.truetype(F, 18)
    d.text((16, 18), titel, fill=(32, 27, 24), font=f1)
    y = top
    for ri, r in enumerate(ims):
        for ci, im in enumerate(r):
            t = im.resize((cw, int(im.height * cw / im.width)))
            d.text((ci * cw + 8, y + 3), (zeilen[ri] + ' · ' if zeilen[ri] else '') + spalten[ci], fill=(90, 60, 40), font=f2)
            o.paste(t, (ci * cw, y + lab))
        y += rows[ri] + lab
    o.save(out, quality=84, optimize=True)
    return out
