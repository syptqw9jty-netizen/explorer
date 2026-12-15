// node shot.mjs "<query>" out_prefix '[{"n":"name","c":[x,y,z,tx,ty,tz]},...]'  — startet das Spiel im Prüfmodus und macht Bilder aus festen Kameras
import { chromium } from '/home/claude/werk/render/node_modules/playwright-core/index.mjs';
import fs from 'fs';
const [,, q, pre, camsJ] = process.argv; const cams = JSON.parse(camsJ);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
const errs = []; pg.on('pageerror', e => errs.push('pageerror ' + e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 200)) });
const zu = []; pg.on('response', r => { const u = r.url(); if (u.includes('/w/zu/')) zu.push(u.split('/w/zu/')[1] + ' ' + r.status()) });
const t0 = Date.now();
await pg.goto('http://127.0.0.1:8765/daemmerungsrand/' + (process.env.SEITE || 'westerntor.html') + '?' + q, { timeout: 120000 });
await pg.waitForTimeout(3000);
for (let i = 0; i < 90; i++) { const r = await pg.evaluate(() => { const b = [...document.querySelectorAll('button,a,div,span')].find(e => e.children.length === 0 && e.textContent.trim() === 'Betreten'); if (b) { b.click(); return 1 } return (window.__vor && window.__vor.dauer) ? 2 : 0 }).catch(() => 0); if (r) { console.log('Betreten', r); break } await pg.waitForTimeout(2000) }
// warten, bis das Vorladen fertig ist und die Szene läuft
let ok = false;
for (let i = 0; i < 240; i++) { await pg.waitForTimeout(2000); const s = await pg.evaluate(() => { const v = window.__vor; return { d: v && v.dauer, st: typeof started !== 'undefined' ? started : null, hd: window.__hdErr || null, zb: window.__zb || 0, lade: window.__ladeStufe || null } }).catch(() => null); if (i % 15 === 0) console.log('warte', JSON.stringify(s)); if (s && (s.d)) { ok = true; console.log('bereit nach', ((Date.now() - t0) / 1000).toFixed(0), 's', JSON.stringify(s)); break } }
if (!ok) console.log('NICHT bereit');
await pg.waitForTimeout(4000);
for (const c of cams) {
  await pg.evaluate((C) => { window.__cam = C }, c.c);
  if (c.bis) { await pg.evaluate(() => { window.__zbt = 1 }); let ok2 = false; for (let i = 0; i < 150; i++) { ok2 = await pg.evaluate(c.bis).catch(() => false); if (ok2) break; await pg.waitForTimeout(2000) } console.log('bis', c.bis, ok2); }
  if (c.warte) { const re = new RegExp(c.warte); for (let i = 0; i < 150 && zu.filter(u => re.test(u)).length < (c.n2 || 1); i++) await pg.waitForTimeout(2000); console.log('geladen', zu.filter(u => re.test(u)).join(',')); }
  await pg.waitForTimeout(c.w || 6000);
  const cdp = await pg.context().newCDPSession(pg); const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 88 }); fs.writeFileSync(`${pre}-${c.n}.jpg`, Buffer.from(shot.data, 'base64'));
  console.log('Bild', c.n);
}
const info = await pg.evaluate((OP) => ({ err: window.__err || null, hdErr: window.__hdErr || null, ver: window.__ver || null, lb: (typeof LBH !== 'undefined') ? LBH.map(h => [h.f, !!h.o, !!h.aus]) : null, zb: (typeof ZB !== 'undefined') ? ZB.map(h => [h.f, !!h.o, !!h.aus]) : null, sdv: window.__lbv || null, ktx2: window.__ktx2 || null, kaus: window.__kaus || null, kakl: window.__kakl || null, kaklD: (window.__kaklD||[]).filter(x=>x[0]==='t022.glb'), zbtE: window.__zbtE || null, zbd: (window.__ZB||[]).filter(h=>/busdorf|kamp17/.test(h.f)).map(h=>({f:h.f,s:h.s,q:h.q,aus:h.aus,o:!!h.o,vis:h.o&&h.o.visible,pos:h.o&&[h.o.position.x,h.o.position.y,h.o.position.z],kids:h.o&&h.o.children.length,inScene:h.o&&!!h.o.parent})), syby: (typeof SYB!=='undefined')?SYB.y:null, occ: (typeof occAt==='function')?OP.map(p=>occAt(p[0],p[1])):null }), JSON.parse(process.env.OCC || '[]')).catch(e => String(e));
console.log(JSON.stringify(info)); console.log('Fehler:', JSON.stringify(errs.slice(0, 12)));
console.log('zu:', JSON.stringify(zu));
await b.close();
