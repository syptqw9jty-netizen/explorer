import * as esbuild from 'esbuild';
await esbuild.build({ entryPoints: ['entry.js'], bundle: true, format: 'iife', outfile: 'KTX2Loader.js', minify: false, legalComments: 'inline',
  plugins: [{ name: 'three-global', setup(b) { b.onResolve({ filter: /three\.module\.js$|^three$/ }, () => ({ path: '/home/claude/werk/ktxtest/shim.js' })) } }],
  banner: { js: '/* three.js r128 KTX2Loader (MIT, examples/jsm) als klassisches Skript: setzt THREE.KTX2Loader. Gebaut für westerntor.html, nutzt das globale THREE aus three.min.js. */' } });
