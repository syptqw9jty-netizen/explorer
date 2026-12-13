// node render.mjs jobs.json — rendert jede Aufgabe im Spiel-Licht (headless Chrome, SwiftShader WebGL, three.js r128 aus daemmerungsrand/)
// Aufgabe: {out, licht:'tag'|'abend', w, h, kamera:[x,y,z,zielx,ziely,zielz], modelle:[{f:'/abs/pfad.glb', pos, rot, schnitt:[{x,z,r,b:[x0,x1,z0,z1]}]}], aoview, ohneBoden, schatten, wand}
import { chromium } from 'playwright-core';
import fs from 'fs'; import path from 'path'; import http from 'http';
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const root = '/';
const here = path.dirname(new URL(import.meta.url).pathname);
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]);
  if (p === '/' ) p = '/index.html';
  // three.js r128 und GLTFLoader kommen aus dem Spielordner, damit der Test dieselben Dateien nutzt
  if (p === '/three.min.js' || p === '/GLTFLoader.js') p = '/abs' + path.join(here, '../../../daemmerungsrand', p);
  let f = p.startsWith('/abs/') ? p.slice(4) : path.join(here, p);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return }
    r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html' : f.endsWith('.js') ? 'text/javascript' : 'application/octet-stream' }); r.end(d) });
}).listen(0);
const port = srv.address().port;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await b.newPage();
pg.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()) });
await pg.goto(`http://127.0.0.1:${port}/index.html`);
await pg.waitForFunction('window.ready===true');
for (const j of jobs) {
  j.modelle = j.modelle.map(m => ({ ...m, f: '/abs' + m.f }));
  const t = Date.now();
  const r = await pg.evaluate(async (job) => await window.render(job), j);
  fs.writeFileSync(j.out, Buffer.from(r.url.split(',')[1], 'base64'));
  console.log(j.out, r.tris, 'Dreiecke', r.calls, 'calls', ((Date.now() - t) / 1000).toFixed(1) + 's');
}
await b.close(); srv.close();
