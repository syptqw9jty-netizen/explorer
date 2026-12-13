'use strict';
/* Der Besucher · Desktop (Windows)
   Das Spiel läuft vollständig offline: ein kleiner Server im Programm liefert die
   Spieldateien aus dem Installationsordner. Fester Port, damit Spielstände
   (localStorage) bei jedem Start erhalten bleiben. */
const { app, BrowserWindow, Menu, shell, globalShortcut } = require('electron');
const http = require('http');
const fs = require('fs');
const path = require('path');

// Höchste Leistung: dedizierte Grafikkarte, keine Drosselung im Hintergrund.
app.commandLine.appendSwitch('force_high_performance_gpu');
app.commandLine.appendSwitch('ignore-gpu-blocklist');
app.commandLine.appendSwitch('enable-gpu-rasterization');
app.commandLine.appendSwitch('enable-zero-copy');
app.commandLine.appendSwitch('disable-background-timer-throttling');
app.commandLine.appendSwitch('disable-renderer-backgrounding');
app.commandLine.appendSwitch('disable-backgrounding-occluded-windows');
app.commandLine.appendSwitch('js-flags', '--max-old-space-size=8192');

const SPIEL = app.isPackaged
  ? path.join(process.resourcesPath, 'spiel')
  : path.join(__dirname, '..', 'daemmerungsrand');
const PORTS = [47933, 47934, 47935, 0];

const TYPEN = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',
  '.cjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json',
  '.bin': 'application/octet-stream', '.wasm': 'application/wasm', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.ktx2': 'image/ktx2', '.svg': 'image/svg+xml', '.gif': 'image/gif',
  '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav', '.m4a': 'audio/mp4', '.mp4': 'video/mp4',
  '.webm': 'video/webm', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.txt': 'text/plain; charset=utf-8',
  '.md': 'text/plain; charset=utf-8', '.pdf': 'application/pdf'
};

function antwort(req, res) {
  let pfad;
  try { pfad = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch (e) { res.writeHead(400); return res.end(); }
  if (pfad === '/') pfad = '/index.html';
  // Kein Service Worker: offline ist hier ohnehin alles da, ein zweiter Cache kostet nur Platz.
  if (pfad === '/sw.js') { res.writeHead(404); return res.end(); }
  const datei = path.normalize(path.join(SPIEL, pfad));
  if (!datei.startsWith(SPIEL)) { res.writeHead(403); return res.end(); }
  fs.stat(datei, (fehler, info) => {
    if (fehler || !info.isFile()) { res.writeHead(404); return res.end(); }
    const kopf = { 'Content-Type': TYPEN[path.extname(datei).toLowerCase()] || 'application/octet-stream',
      'Accept-Ranges': 'bytes', 'Cache-Control': 'no-cache' };
    const range = req.headers.range && /bytes=(\d*)-(\d*)/.exec(req.headers.range);
    if (range) {
      let a = range[1] ? +range[1] : info.size - +range[2], b = range[1] && range[2] ? +range[2] : info.size - 1;
      if (a < 0 || a >= info.size || b >= info.size || a > b) { res.writeHead(416, { 'Content-Range': 'bytes */' + info.size }); return res.end(); }
      res.writeHead(206, Object.assign(kopf, { 'Content-Range': `bytes ${a}-${b}/${info.size}`, 'Content-Length': b - a + 1 }));
      if (req.method === 'HEAD') return res.end();
      return fs.createReadStream(datei, { start: a, end: b }).pipe(res);
    }
    res.writeHead(200, Object.assign(kopf, { 'Content-Length': info.size }));
    if (req.method === 'HEAD') return res.end();
    fs.createReadStream(datei).pipe(res);
  });
}

function starteServer(i = 0) {
  return new Promise((ok, nein) => {
    const s = http.createServer(antwort);
    s.once('error', (e) => (i + 1 < PORTS.length ? starteServer(i + 1).then(ok, nein) : nein(e)));
    s.listen(PORTS[i], '127.0.0.1', () => ok(s.address().port));
  });
}

let fenster;
async function start() {
  const port = await starteServer();
  const basis = `http://127.0.0.1:${port}/`;
  Menu.setApplicationMenu(null);
  fenster = new BrowserWindow({
    width: 1600, height: 900, show: false, backgroundColor: '#201B18', title: 'Der Besucher',
    icon: path.join(__dirname, 'build', 'icon.png'),
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false,
      backgroundThrottling: false, spellcheck: false }
  });
  // Vollbild ab Start (F11 oder Alt+Enter wechselt); mit --fenster bleibt es ein normales Fenster.
  const VOLL = !process.argv.includes('--fenster');
  fenster.once('ready-to-show', () => { fenster.maximize(); if (VOLL) fenster.setFullScreen(true); fenster.show(); });
  // Quellenlinks öffnen im normalen Browser, das Spiel bleibt im Fenster.
  fenster.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith(basis)) return { action: 'allow' };
    shell.openExternal(url); return { action: 'deny' };
  });
  fenster.webContents.on('will-navigate', (e, url) => { if (!url.startsWith(basis)) { e.preventDefault(); shell.openExternal(url); } });
  fenster.webContents.on('before-input-event', (e, inp) => {
    if (inp.type !== 'keyDown') return;
    if (inp.key === 'F11' || (inp.alt && inp.key === 'Enter')) { fenster.setFullScreen(!fenster.isFullScreen()); e.preventDefault(); }
    else if (inp.key === 'F5' || (inp.control && inp.key.toLowerCase() === 'r')) { fenster.webContents.reload(); e.preventDefault(); }
    else if (inp.key === 'F12') { fenster.webContents.toggleDevTools(); e.preventDefault(); }
  });
  // --direkt überspringt das Hauptmenü (für Streaming-Vorführungen): gleich ins Spiel.
  fenster.loadURL(basis + (process.argv.includes('--direkt') ? 'westerntor.html' : 'index.html'));
}

if (!app.requestSingleInstanceLock()) app.quit();
else {
  app.on('second-instance', () => { if (fenster) { if (fenster.isMinimized()) fenster.restore(); fenster.focus(); } });
  app.whenReady().then(start);
  app.on('window-all-closed', () => app.quit());
}
