import {NodeIO,Document,Logger} from '@gltf-transform/core';
import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {unpartition,mergeDocuments,prune,dedup,textureCompress} from '@gltf-transform/functions';
import sharp from 'sharp';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
import validator from 'gltf-validator';
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS)
const root=fileURLToPath(new URL('../',import.meta.url));
const scene=new Document();scene.setLogger(new Logger(Logger.Verbosity.ERROR));const primary=scene.createScene('Theodorianum · Kamp · 1933 · 07');scene.getRoot().setDefaultScene(primary)
const map=JSON.parse(fs.readFileSync(path.join(root,'karte.json'),'utf8'));
const ess=[...new Set([...map.ladereihenfolge_aussen,'stuetzmauer.glb','unterbau.glb','gehsteig.glb','kampfahrbahn.glb','kamplicht.glb'])];
for (const file of ess){
 const doc=await io.read(path.join(root,file));
 const lookup=mergeDocuments(scene,doc);
 for(const child of doc.getRoot().listScenes()){
  const copy=lookup.get(child);for(const node of copy.listChildren()){copy.removeChild(node);primary.addChild(node)}copy.dispose()
 }
}
await scene.transform(dedup(),prune(),textureCompress({encoder:sharp,resize:[512,512],quality:87}),dedup(),prune(),unpartition());
for(const m of scene.getRoot().listMaterials()){
 const e=m.getExtras().abend_emissive_linear;
 if (!m.getName().startsWith('K07_')||!e)continue;
 const k=Math.min(2.2,1/Math.max(...e));
 m.setEmissiveFactor(e.map(x=>k*x))
}
const target=path.resolve('Theodorianum_Kamp_07.glb');
await io.write(target,scene)
const stats=await validator.validateBytes(new Uint8Array(fs.readFileSync(target)),{uri:path.basename(target),maxIssues:128});
console.log(target,fs.statSync(target).size,stats.issues.numErrors,stats.issues.numWarnings,stats.info.totalTriangleCount)
fs.writeFileSync(path.join(root,'gesamtmodell_test.json'),JSON.stringify({name:path.basename(target),glbModule:ess,pruefung:stats},null,2))
