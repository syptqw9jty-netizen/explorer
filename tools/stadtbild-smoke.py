"""Real browser integration check; PB_CHROME selects an installed Chromium.
Run from repo root. Screenshots/JSON go to PB_REVIEW_DIR (default /tmp).
The preview does not rewrite the saved story or force game geometry to load.
"""
import asyncio, functools, http.server, json, os, pathlib, shutil, threading
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = pathlib.Path(os.environ.get('PB_REVIEW_DIR', '/tmp/stadtbild-review'))
OUT.mkdir(parents=True, exist_ok=True)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_): pass

async def run():
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{server.server_port}/daemmerungsrand/'
    report = {'screens': [], 'page_errors': [], 'console_errors': []}
    try:
        async with async_playwright() as pw:
            binary = os.environ.get('PB_CHROME') or shutil.which('google-chrome') or shutil.which('chromium')
            browser = await pw.chromium.launch(executable_path=binary, headless=True, args=['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--disable-dev-shm-usage'])
            page = await browser.new_page(viewport={'width': 1280, 'height': 800})
            async def wait(expression, **kwargs):
                try:
                    return await page.wait_for_function(expression, **kwargs)
                except Exception:
                    try:
                        await page.screenshot(path=str(OUT/'failure.png'), timeout=15000)
                        report['failure_state'] = await asyncio.wait_for(page.evaluate("({text:document.body.innerText.slice(-2500),feature:window.__stadtbild1933&&__stadtbild1933.inspect(),position:window.__me,errors:window.__err,sg:window.__SG&&{near:__SG.nah,ok:__SG.ok},gk:window.__gk&&__gk.stat()})"), timeout=10)
                    except Exception as error:
                        report['diagnostic_error'] = str(error)
                    raise
            page.on('pageerror', lambda e: report['page_errors'].append({'message':str(e),'stack':e.stack}))
            page.on('console', lambda m: report['console_errors'].append(m.text) if m.type == 'error' else None)
            await page.goto(base+'westerntor.html?ausflug=ns-rathaus&grafik=leicht', wait_until='domcontentloaded', timeout=120000)
            await wait("window.__stadtbild1933 && document.getElementById('go').style.display==='block'", timeout=120000)
            await page.locator('#go').click()
            await wait("__ex().started() && __stadtbild1933.inspect().active.includes('rathaus')", timeout=180000)
            before = await page.evaluate("localStorage.getItem('ab32-story')")
            await page.evaluate("document.getElementById('mwet').value='gold';document.getElementById('mwet').dispatchEvent(new Event('change'))")
            async def snapshot(name):
                await page.wait_for_timeout(1200)
                state = await page.evaluate("({feature:__stadtbild1933.inspect(),position:{x:__me.x,y:__me.y,z:__me.z},render:__w.info(),sign:__SG.obj&&__SG.obj.visible})")
                report['screens'].append({'name': name, **state})
                print(name, json.dumps(state, ensure_ascii=False), flush=True)
                await page.screenshot(path=str(OUT/(name+'.png')), timeout=120000)
                assert not report['page_errors'], report['page_errors']
            await snapshot('01-rathaus-spiel')
            await page.locator('#stadtbild-badge').click()
            await wait("document.getElementById('stadtbild-panel').open")
            xy = await page.evaluate('({x:__me.x,z:__me.z,yaw:__me.yaw})')
            await page.keyboard.down('w'); await page.wait_for_timeout(700); await page.keyboard.up('w')
            await page.keyboard.press('f'); await page.keyboard.press('Tab')
            after = await page.evaluate('({x:__me.x,z:__me.z,yaw:__me.yaw})')
            assert abs(after['x']-xy['x']) < .04 and abs(after['z']-xy['z']) < .04, (xy, after)
            assert await page.evaluate("document.getElementById('stadtbild-panel').contains(document.activeElement)"), 'dialog focus escaped'
            await snapshot('02-quellen-dialog-desktop')
            await page.keyboard.press('Escape')
            assert not await page.evaluate("document.getElementById('stadtbild-panel').open")
            # March comparison and event switching operate without saved-story mutation.
            await page.evaluate("__stadtbild1933.setPeriod('1933-03-17')")
            await wait('__stadtbild1933.inspect().active.length===0')
            await snapshot('03-maerz-vergleich')
            for record in ['kaufhaus', 'heiersburg', 'nsbo']:
                await page.evaluate('(id)=>__stadtbild1933.visit(id)', record)
                await wait('(id)=>__stadtbild1933.inspect().active.includes(id)', arg=record, timeout=180000)
                await snapshot('04-'+record+'-spiel')
                # Close view of the same mounted geometry, not a separately rebuilt asset.
                camera = await page.evaluate('''id=>{var t=__g().THREE,o=__g().scene.getObjectByName('Stadtbild1933:'+id),mount=o.children[0];o.updateMatrixWorld(true);var p=mount.getWorldPosition(new t.Vector3()),n=new t.Vector3(0,0,1).transformDirection(mount.matrixWorld),c=p.clone().addScaledVector(n,2.1);c.y+=.12;return[c.x,c.y,c.z,p.x,p.y,p.z]}''', record)
                await page.evaluate('(c)=>window.__cam=c', camera)
                await snapshot('05-'+record+'-detail')
                await page.evaluate('delete window.__cam')
            # Both office signs remain confined to the book preview, never March.
            await page.evaluate("__stadtbild1933.setPeriod('1933-03-17')")
            await wait('__stadtbild1933.inspect().active.length===0')
            assert before == await page.evaluate("localStorage.getItem('ab32-story')"), 'preview changed saved narrative'
            # Return to the boycott site; switching away hides the legacy sign too.
            await page.evaluate("__stadtbild1933.visit('kaufhaus')")
            await wait("__SG.obj&&__SG.obj.visible", timeout=90000)
            await page.evaluate("__stadtbild1933.setPeriod('1933-03-17')")
            await wait('!__SG.obj.visible')
            await wait("['sa','kundin_tuer'].every(k=>{var f=__ST.F[k];return !f||!f.p||!f.p.neu||!f.p.neu.o.visible})")
            await page.evaluate("__stadtbild1933.visit('rathaus')")
            await wait("__stadtbild1933.inspect().active.includes('rathaus')", timeout=180000)
            await snapshot('08-rathaus-rueckkehr')
            await page.evaluate("__stadtbild1933.setPeriod('auto')")
            assert not await page.evaluate("document.body.classList.contains('zeitansicht')")
            report['saved_story_unchanged'] = True
            await page.close()
            # iPhone-sized landscape UI, independent of desktop memory/state.
            context = await browser.new_context(viewport={'width': 844, 'height': 390}, is_mobile=True, has_touch=True, device_scale_factor=1, user_agent=pw.devices['iPhone 13 Pro Max']['user_agent'])
            page = await context.new_page()
            mobile_models = []
            page.on('request', lambda request: mobile_models.append(request.url) if '/sg_eg_m.glb' in request.url else None)
            page.on('pageerror', lambda e: report['page_errors'].append({'message':str(e),'stack':e.stack}))
            await page.goto(base+'westerntor.html?ausflug=ns-kaufhaus&grafik=leicht', wait_until='domcontentloaded', timeout=120000)
            await wait("window.__stadtbild1933 && document.getElementById('go').style.display==='block'", timeout=120000)
            await page.locator('#go').tap()
            await wait("__stadtbild1933.inspect().active.includes('kaufhaus')", timeout=180000)
            assert mobile_models, 'phone test must load the actual mobile shop model'
            report['mobile_model_loaded'] = True
            await snapshot('06-telefon-kaufhaus')
            await page.locator('#stadtbild-badge').tap()
            await snapshot('07-telefon-dialog')
            bounds = await page.locator('#stadtbild-panel').bounding_box()
            assert bounds and bounds['x']>=0 and bounds['x']+bounds['width']<=845 and bounds['height']<=390
            await page.locator('#sb-zeit').select_option('1933-03-17')
            await page.locator('#sb-schliessen').tap()
            await wait('__stadtbild1933.inspect().active.length===0')
            report['mobile_controls_passed'] = True
            await browser.close()
            assert not report['page_errors'], report['page_errors']
    finally:
        (OUT/'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
        server.shutdown()

asyncio.run(run())
