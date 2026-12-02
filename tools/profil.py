"""Profil: Ladezeit bis spielbar, geladene Bytes, Laufroute mit Bildzeiten und Ursachen langer Bilder."""
import asyncio, json, os, time
from playwright.async_api import async_playwright

URL = 'http://127.0.0.1:8811/daemmerungsrand/westerntor.html'
ROUTE = [(0, 8), (120, -40), (210, -100), (300, -160), (375, -205), (450, -230), (540, -260), (612, -285), (680, -250)]
HOOK = r"""(()=>{var g=__g(),r=g.renderer,P=window.__PF={fr:[],sh:0,shT:0,tx:0,txT:0,gl:0,glT:0};
var gl=r.getContext(),oc=gl.compileShader.bind(gl),ol=gl.linkProgram.bind(gl),ot=gl.texImage2D.bind(gl),ost=gl.texSubImage2D.bind(gl);
gl.linkProgram=function(p){var t=performance.now();ol(p);gl.getProgramParameter(p,gl.LINK_STATUS);P.sh++;P.shT+=performance.now()-t};
gl.texImage2D=function(){var t=performance.now();var x=ot.apply(null,arguments);P.tx++;P.txT+=performance.now()-t;return x};
var last=performance.now();(function f(){var n=performance.now();P.fr.push([n-last,P.sh,P.tx]);last=n;requestAnimationFrame(f)})();return 1})()"""


async def main():
    mob = os.environ.get('MOBIL')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'])
        ctx = await (b.new_context(viewport=({'width': 240, 'height': 110} if os.environ.get('KLEIN') else {'width': 844, 'height': 390}), user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1', has_touch=True, is_mobile=True, device_scale_factor=(1 if os.environ.get('KLEIN') else 2)) if mob else b.new_context(viewport={'width': 1280, 'height': 640}))
        pg = await ctx.new_page()
        await pg.goto(URL)
        await pg.evaluate("localStorage.setItem('ab32-muetze','1');localStorage.setItem('ab32-gk','%s')" % os.environ.get('GK', '1'))
        t0 = time.time()
        await pg.goto(URL)
        for _ in range(200):
            await asyncio.sleep(0.5)
            if await pg.evaluate("(()=>{var g=document.getElementById('go');return g&&g.offsetParent?1:0})()"):
                break
        t_go = time.time() - t0
        res = await pg.evaluate("(()=>{var L=performance.getEntriesByType('resource');var s=0,by={};L.forEach(function(r){var b=r.encodedBodySize||r.transferSize||0;s+=b;var k=r.name.replace(/^.*daemmerungsrand\//,'').replace(/\?.*$/,'');var d=k.split('/').slice(0,2).join('/');by[d]=(by[d]||0)+b});return {n:L.length,mb:Math.round(s/1e5)/10,top:Object.entries(by).sort((a,b)=>b[1]-a[1]).slice(0,14).map(x=>[x[0],Math.round(x[1]/1e5)/10])}})()")
        print('BIS STARTKNOPF s', round(t_go, 1), json.dumps(res, ensure_ascii=False))
        await pg.evaluate("document.getElementById('go').click()")
        await asyncio.sleep(8)
        await pg.evaluate(HOOK)
        # Route ablaufen: Spieler in Schritten versetzen (je 1 s ~ 12 m)
        for (x0, z0), (x1, z1) in zip(ROUTE, ROUTE[1:]):
            n = 8
            for k in range(n):
                x = x0 + (x1 - x0) * k / n; z = z0 + (z1 - z0) * k / n
                await pg.evaluate("__me.x=%f;__me.z=%f" % (x, z))
                await asyncio.sleep(1.0)
        await asyncio.sleep(3)
        pf = await pg.evaluate("window.__PF")
        fr = [f[0] for f in pf['fr']]
        fr.sort()
        lang = [f for f in pf['fr'] if f[0] > 100]
        lf=sorted([f for f in pf['fr']],key=lambda f:-f[0])[:8]
        print('LAENGSTE', [round(f[0]) for f in lf])
        print('BILDER', len(fr), 'median ms', round(fr[len(fr) // 2], 1), 'p95', round(fr[int(len(fr) * .95)], 1),
              'ueber100ms', len(lang), 'ueber250ms', len([f for f in fr if f > 250]))
        print('SHADER gelinkt', pf['sh'], 'ms', round(pf['shT']), '| TEXTUR-UPLOADS', pf['tx'], 'ms', round(pf['txT']))
        # lange Bilder mit Shaderzahl/Texturzahl-Zuwachs
        prev = None; mit_sh = 0; mit_tx = 0
        F = pf['fr']
        for i in range(1, len(F)):
            if F[i][0] > 100:
                if F[i][1] > F[i - 1][1]: mit_sh += 1
                if F[i][2] > F[i - 1][2]: mit_tx += 1
        print('lange Bilder mit Shader-Kompilierung', mit_sh, 'mit Textur-Upload', mit_tx)
        info = await pg.evaluate("(()=>{var i=__g().renderer.info;return {prog:i.programs?i.programs.length:-1,tex:i.memory.textures,geo:i.memory.geometries,vorq:window.__vor?__vor.q.length:-1,vorn:window.__vor?__vor.n:-1,vorms:window.__vor?Math.round(__vor.ms):-1,vordir:window.__vor?__vor.dir:-1}})()")
        print('ENDE', json.dumps(info))
        if os.environ.get('GROW'):
            await pg.evaluate(open(os.environ.get('GROWJS','/tmp/grow.js')).read()); [print(x) for x in await pg.evaluate('window.__dbg')]
        await b.close()

asyncio.run(main())
