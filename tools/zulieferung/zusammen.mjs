// node zusammen.mjs out.glb in1.glb in2.glb …  — Module mit gemeinsamem Ursprung in eine Datei, gleiche Bilder nur einmal (dedup), sonst unverändert
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { mergeDocuments, dedup, prune } from '@gltf-transform/functions';
import { PropertyType } from '@gltf-transform/core';
const [out, ...ins] = process.argv.slice(2);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
let doc = null;
for (const f of ins) { const d = await io.read(f); if (!doc) doc = d; else mergeDocuments(doc, d); }
const sc = doc.getRoot().listScenes(); for (const s of sc.slice(1)) { for (const n of s.listChildren()) sc[0].addChild(n); s.dispose(); } doc.getRoot().setDefaultScene(sc[0]);
const vor = doc.getRoot().listTextures().length;
// nur Bilder/Texturen/Accessoren zusammenlegen; Materialien und Knoten bleiben (Namen, Extras, Ausblendlisten)
await doc.transform(dedup({ propertyTypes: [PropertyType.TEXTURE, PropertyType.ACCESSOR] }), prune({ keepAttributes: true, keepLeaves: true }));
// ein Buffer
const bufs = doc.getRoot().listBuffers(); for (const b of bufs.slice(1)) { for (const a of doc.getRoot().listAccessors()) if (a.getBuffer() === b) a.setBuffer(bufs[0]); b.dispose(); }
await io.write(out, doc);
console.log(out, 'Texturen', vor, '→', doc.getRoot().listTextures().length);
