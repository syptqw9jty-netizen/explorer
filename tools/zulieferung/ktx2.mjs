// node ktx.mjs in.glb out.glb — alle Texturen nach KTX2 (UASTC, Mipmaps), Farbe sRGB, Normalen/ORM linear
// MODUS=mix: Farbkarten als ETC1S (kleiner, für stark gepackte JPG-Lieferungen), Normalen/ORM weiter UASTC
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, KHRTextureBasisu } from '@gltf-transform/extensions';
import { encodeToKTX2 } from './node_modules/ktx2-encoder/dist/node/index.js';
import sharp from 'sharp';
const [,, inp, out] = process.argv;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const doc = await io.read(inp);
const dec = async (buf) => { const { data, info } = await sharp(Buffer.from(buf)).ensureAlpha().raw().toBuffer({ resolveWithObject: true }); return { width: info.width, height: info.height, data: new Uint8Array(data) }; };
const slots = (t) => doc.getGraph().listParentEdges(t).map(e => e.getName());
let a = 0, b = 0;
for (const t of doc.getRoot().listTextures()) {
  if (t.getMimeType() === 'image/ktx2') continue;
  const s = slots(t); const farbe = s.some(n => /baseColor|emissive/.test(n)); const normal = s.some(n => /normal/.test(n));
  const img = t.getImage(); a += img.byteLength;
  const etc = process.env.MODUS === 'mix' && !normal && farbe;
  const k = await encodeToKTX2(img, etc ? { isUASTC: false, generateMipmap: true, isInputSRGB: true, isSetKTX2SRGBTransferFunc: true, qualityLevel: Number(process.env.Q || 230), compressionLevel: 2, imageDecoder: dec } : { isUASTC: true, generateMipmap: true, isInputSRGB: farbe, isSetKTX2SRGBTransferFunc: farbe, isNormalMap: normal, needSupercompression: true, enableRDO: !normal, rdoQualityLevel: Number(process.env.RDO || 1.0), uastcLDRQualityLevel: 2, imageDecoder: dec });
  t.setImage(k); t.setMimeType('image/ktx2'); b += k.byteLength;
}
doc.createExtension(KHRTextureBasisu).setRequired(true);
await io.write(out, doc);
console.log(out, 'Bilder', (a / 1e6).toFixed(2), 'MB →', (b / 1e6).toFixed(2), 'MB');
