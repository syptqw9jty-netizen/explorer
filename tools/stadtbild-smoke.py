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
            # Observe missing upload buffers in this test only; vendor/game files stay unchanged.
            vendor = (ROOT/'daemmerungsrand/three.min.js').read_text()
            needle = 'const r=e.array,s=e.usage,a=t.createBuffer();'
            assert vendor.count(needle) == 1
            diagnostic = """if(e.array===null&&!window.__sbMissing){var users=[];if(window.__g)__g().scene.traverse(function(o){var g=o.geometry;if(!g)return;Object.keys(g.attributes).concat(['index']).forEach(function(k){var a=k==='index'?g.index:g.attributes[k];if(a===e||a&&a.data===e)users.push({object:o.name,geometry:g.id,channel:k,parent:o.parent&&o.parent.name,material:o.material&&o.material.name})})});window.__sbMissing={users:users,count:e.count,stack:new Error().stack}}"""
            async def vendor_route(route):
                await route.fulfill(status=200, content_type='application/javascript', body=vendor.replace(needle, diagnostic+needle))
            await page.route('**/three.min.js', vendor_route)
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
            await page.evaluate('''()=>{var t=__g().THREE,r=__g().renderer||__g().r;window.__sbDisposed=[];var d=t.BufferGeometry.prototype.dispose;t.BufferGeometry.prototype.dispose=function(){var a=this.attributes.position;__sbDisposed.push({id:this.id,name:this.name,count:a&&a.count,stack:new Error().stack});if(__sbDisposed.length>40)__sbDisposed.shift();return d.apply(this,arguments)};window.addEventListener('error',function(e){if(window.__sbFailure)return;var bad=[];__g().scene.traverse(function(o){if(o.geometry&&o.visible){var a=o.geometry.attributes.position;if(a&&!a.array)bad.push({name:o.name,id:o.geometry.id,count:a.count,parent:o.parent&&o.parent.name})}});window.__sbFailure={message:e.message,stack:e.error&&e.error.stack,disposed:__sbDisposed.slice(),nullArrays:bad}})}''')
            await page.locator('#go').click()
            await wait("__ex().started() && __stadtbild1933.inspect().active.includes('rathaus')", timeout=180000)
            before = await page.evaluate("localStorage.getItem('ab32-story')")
            await page.evaluate("document.getElementById('mwet').value='gold';document.getElementById('mwet').dispatchEvent(new Event('change'))")
            async def snapshot(name):
                await page.wait_for_timeout(1200)
                try:
                    await page.screenshot(path=str(OUT/(name+'.png')), timeout=120000)
                finally:
                    report['render_failure'] = await page.evaluate('({missing:window.__sbMissing,first:window.__sbFailure})')
                state = await page.evaluate("({feature:__stadtbild1933.inspect(),position:{x:__me.x,y:__me.y,z:__me.z},render:__w.info(),sign:__SG.obj&&__SG.obj.visible})")
                report['screens'].append({'name': name, **state})
                print(name, json.dumps(state, ensure_ascii=False), flush=True)
                if report['page_errors']:
                    report['render_failure'] = await page.evaluate('({missing:window.__sbMissing,first:window.__sbFailure})')
                    raise AssertionError('Browser render failed; see report.json for stack and disposal history')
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
            await page.evaluate("__stadtbild1933.setPeriod('auto')")
            assert not await page.evaluate("document.body.classList.contains('zeitansicht')")
            report['saved_story_unchanged'] = True
            await page.close()
            # iPhone-sized landscape UI, independent of desktop memory/state.
            context = await browser.new_context(viewport={'width': 844, 'height': 390}, is_mobile=True, has_touch=True, device_scale_factor=1)
            page = await context.new_page()
            page.on('pageerror', lambda e: report['page_errors'].append({'message':str(e),'stack':e.stack}))
            await page.goto(base+'westerntor.html?ausflug=ns-kaufhaus&grafik=leicht', wait_until='domcontentloaded', timeout=120000)
            await wait("window.__stadtbild1933 && document.getElementById('go').style.display==='block'", timeout=120000)
            await page.locator('#go').tap()
            await wait("__stadtbild1933.inspect().active.includes('kaufhaus')", timeout=180000)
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
