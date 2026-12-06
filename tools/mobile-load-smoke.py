"""Cold mobile launch at the reported Rathaus entrance; no grafik=leicht bypass."""
import asyncio, functools, http.server, json, os, pathlib, threading
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=pathlib.Path('/tmp/mobile-load-review');OUT.mkdir(exist_ok=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
async def run():
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 report={'runs':[]}
 try:
  async with async_playwright() as pw:
   browser=await pw.chromium.launch(executable_path=os.environ.get('PB_CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage'])
   for mobile,place in ([(True,'ns-rathaus')] if os.environ.get('PB_RATHAUS_ONLY') else [(True,'ns-rathaus'),(True,''),(False,'ns-rathaus')]):
    settings={'viewport':{'width':844,'height':390},'is_mobile':True,'has_touch':True,'device_scale_factor':3,'user_agent':pw.devices['iPhone 13 Pro Max']['user_agent']} if mobile else {'viewport':{'width':1280,'height':800}}
    ctx=await browser.new_context(**settings);page=await ctx.new_page();errors=[];lost=[]
    page.on('pageerror',lambda e: errors.append(str(e)));page.on('crash',lambda _:lost.append('page crash'))
    await page.add_init_script("window.addEventListener('webglcontextlost',()=>window.__testLost=true,true)")
    url=f'http://127.0.0.1:{server.server_port}/daemmerungsrand/westerntor.html'+('?ausflug='+place if place else '')
    record={'mobile':mobile,'place':place,'errors':errors,'crashes':lost};report['runs'].append(record)
    await page.goto(url,wait_until='domcontentloaded',timeout=120000)
    await page.wait_for_function("window.__ex && document.getElementById('go').style.display==='block'",timeout=180000)
    assert await page.evaluate("sessionStorage.getItem('derbesucher-spiel-aktiv')==='1'"),'loading unmarked'
    if mobile:
     assert await page.evaluate('__ex().renderer.getPixelRatio()<=1')
     assert await page.evaluate('__ex().renderer.getContext().getContextAttributes().antialias===false')
    await page.locator('#go').click()
    await page.wait_for_function('__ex().started()',timeout=120000)
    if place:
     await page.wait_for_function("__stadtbild1933.inspect().active.includes('rathaus')",timeout=240000)
    await page.wait_for_timeout(45000)
    if place:
     await page.wait_for_function("__ex().scene.getObjectByName('HistorischeFigur:paul')",timeout=120000)
     record['paul_textures']=await page.evaluate("(()=>{var t=new Set();__ex().scene.getObjectByName('HistorischeFigur:paul').traverse(o=>{if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>Object.values(m).forEach(v=>{if(v&&v.isTexture)t.add(v)}))});return t.size})()")
     assert record['paul_textures']==2,record
    record['render']=await page.evaluate('__w.info()')
    record['texture_memory']=await page.evaluate('__texMem()')
    record['queue']=await page.evaluate('window.__modellLadebudget?__modellLadebudget():null')
    if mobile: assert record['queue']['peak']==1,record
    assert not await page.evaluate('!!window.__testLost')
    assert not errors and not lost,record
    await page.screenshot(path=str(OUT/f'{len(report["runs"])}-start.png'),timeout=120000)
    # Normal navigation clears the crash marker, and reload receives the new script.
    await page.goto(f'http://127.0.0.1:{server.server_port}/daemmerungsrand/',wait_until='domcontentloaded')
    assert await page.evaluate("sessionStorage.getItem('derbesucher-spiel-aktiv')===null")
    print(json.dumps(record),flush=True);await ctx.close()
   await browser.close()
 finally:
  (OUT/'report.json').write_text(json.dumps(report,indent=2));server.shutdown()
asyncio.run(run())
