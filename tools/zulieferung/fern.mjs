// node fern.mjs ausgabe.glb ziel_dreiecke tex_px modul1.glb[:anteil] modul2.glb ...
// Fernstufe: Module zusammenführen, entquantisieren, vereinfachen, nach Material zusammenlegen,
// nur Farbkarten behalten (verkleinert), keine Kompressions-Erweiterung (lädt in three r128 ohne Decoder).
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { mergeDocuments, dequantize, weld, unweld, normals, simplify, join, flatten, prune, dedup, unpartition } from '@gltf-transform/functions';
import { MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
const [out, zielS, pxS, ...mods] = process.argv.slice(2);
const ziel = +zielS, px = +pxS;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
let doc = null;
for (const m of mods) {
  const d = await io.read(m);
  if (!doc) doc = d; else mergeDocuments(doc, d);
}
{ const sc = doc.getRoot().listScenes(); for (const s of sc.slice(1)) { for (const n of s.listChildren()) sc[0].addChild(n); s.dispose(); } doc.getRoot().setDefaultScene(sc[0]); }
await MeshoptSimplifier.ready;
const zaehl = () => doc.getRoot().listMeshes().reduce((s, me) => s + me.listPrimitives().reduce((t, p) => t + (p.getIndices() ? p.getIndices().getCount() : p.getAttribute('POSITION').getCount()) / 3, 0), 0);
await doc.transform(dequantize(), flatten());
for (const me of doc.getRoot().listMeshes()) for (const p of me.listPrimitives()) { for (const k of ['NORMAL', 'TANGENT', 'TEXCOORD_1', 'COLOR_0']) if (p.getAttribute(k)) p.setAttribute(k, null); }
await doc.transform(weld());
const minG = +(process.env.MIN || 0);
if (minG) for (const me of doc.getRoot().listMeshes()) for (const p of me.listPrimitives()) {
  const a = p.getAttribute('POSITION'); const lo = a.getMin([]), hi = a.getMax([]);
  if (Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) < minG) p.dispose();
}
const drop = process.env.DROP ? new RegExp(process.env.DROP) : null;
if (drop) for (const me of doc.getRoot().listMeshes()) for (const p of me.listPrimitives()) { const m = p.getMaterial(); if (m && drop.test(m.getName())) p.dispose(); }
const vor = zaehl();
// Normalen-, ORM-, Emissionskarten weg (Fernstufe)
for (const mat of doc.getRoot().listMaterials()) {
  mat.setNormalTexture(null); mat.setOcclusionTexture(null); mat.setMetallicRoughnessTexture(null); mat.setEmissiveTexture(null);
  if (/scheibe|glas|glass|fenster_?glas/i.test(mat.getName())) { mat.setBaseColorTexture(null); mat.setBaseColorFactor([0.07, 0.08, 0.09, 1]); mat.setAlphaMode('OPAQUE'); mat.setRoughnessFactor(0.25); mat.setMetallicFactor(0); for (const e of mat.listExtensions()) e.dispose(); }
}
let n = vor;
if (process.env.SLOPPY) {
  const f = ziel / vor;
  for (const me of doc.getRoot().listMeshes()) for (const p of me.listPrimitives()) {
    const ix = p.getIndices(); if (!ix) continue; const cnt = ix.getCount() / 3; if (cnt < 300) continue;
    const pos = p.getAttribute('POSITION').getArray(); const I = new Uint32Array(ix.getArray());
    const tgt = Math.max(300, Math.floor(cnt * f)) * 3;
    const out = MeshoptSimplifier.simplifySloppy(I, pos, 3, null, tgt, 0.05);
    ix.setArray(out[0] instanceof Uint32Array ? out[0] : new Uint32Array(out[0] || out));
  }
  n = zaehl();
} else {
  let ratio = Math.min(1, ziel / vor);
  for (let i = 0; i < 6 && n > ziel * 1.1; i++) {
    await doc.transform(simplify({ simplifier: MeshoptSimplifier, ratio, error: 0.02 * (i + 1), lockBorder: false }));
    n = zaehl(); ratio = Math.max(0.05, ratio * ziel / n);
  }
}
await doc.transform(unweld(), normals({ overwrite: true }), join(), dedup(), prune(), unpartition());
for (const t of doc.getRoot().listTextures()) {
  const img = t.getImage(); if (!img) continue;
  const b = await sharp(Buffer.from(img)).resize(px, px, { fit: 'inside', withoutEnlargement: true }).jpeg({ quality: 82 }).toBuffer();
  t.setImage(new Uint8Array(b)); t.setMimeType('image/jpeg'); t.setURI('');
}
await doc.transform(prune());
doc.getRoot().listExtensionsUsed().forEach(e => { if (/quantization|meshopt|draco/i.test(e.extensionName)) e.dispose(); });
doc.getRoot().getAsset().generator = 'Aufbereitung fern.mjs';
await io.write(out, doc);
console.log(out, 'Dreiecke', vor, '→', zaehl(), 'Texturen', doc.getRoot().listTextures().length);
