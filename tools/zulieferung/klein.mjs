// node klein.mjs in.glb out.glb [maxpx]  — Texturen auf höchstens maxpx (Standard 1024), Format bleibt, sonst nichts geändert
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import sharp from 'sharp';
const [inp, out, mxS] = process.argv.slice(2); const mx = +(mxS || 1024);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const doc = await io.read(inp);
let vor = 0, nach = 0, mem = 0;
for (const t of doc.getRoot().listTextures()) {
  const img = t.getImage(); if (!img) continue; vor += img.byteLength;
  const s = sharp(Buffer.from(img)); const m = await s.metadata();
  let w = m.width, h = m.height, b = img;
  if (Math.max(w, h) > mx) {
    const k = mx / Math.max(w, h); w = Math.round(w * k); h = Math.round(h * k);
    const r = sharp(Buffer.from(img)).resize(w, h);
    b = t.getMimeType() === 'image/png' ? await r.png({ compressionLevel: 9 }).toBuffer() : await r.jpeg({ quality: 90 }).toBuffer();
    t.setImage(new Uint8Array(b));
  }
  nach += b.byteLength; mem += w * h * 4 * 4 / 3;
}
await io.write(out, doc);
console.log(out, 'Bilder', (vor / 1e6).toFixed(2), '→', (nach / 1e6).toFixed(2), 'MB, Grafikspeicher ca.', (mem / 1e6).toFixed(0), 'MB');
