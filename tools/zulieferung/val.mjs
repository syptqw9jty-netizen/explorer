import fs from 'fs'; import v from 'gltf-validator';
for (const f of process.argv.slice(2)) {
  const r = await v.validateBytes(new Uint8Array(fs.readFileSync(f)));
  const i=r.issues, inf=r.info;
  console.log(`${f}  err ${i.numErrors} warn ${i.numWarnings} info ${i.numInfos} | tris ${inf.totalTriangleCount} verts ${inf.totalVertexCount} mats ${inf.materialCount} uvs ${inf.maxUVs} ext ${JSON.stringify(inf.extensionsUsed||[])}`);
  const codes={}; for (const m of i.messages) if (m.severity<=1) codes[m.code]=(codes[m.code]||0)+1;
  if (Object.keys(codes).length) console.log('   ', JSON.stringify(codes));
}
