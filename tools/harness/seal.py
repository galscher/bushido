import asyncio,os,json
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def run(port,lang,tamper):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mockw.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        r={}
        r['copy_isolated']=await pg.evaluate("()=>{const g=window.BSD_API.info().gold;const c=window.BSD_API.state();c.gold=999999;return window.BSD_API.info().gold===g&&!!c._sg}")
        await pg.evaluate("()=>window.__v31.save()")
        keys=await pg.evaluate("Object.keys(localStorage)")
        if tamper:
            await pg.evaluate("""()=>{for(const k of Object.keys(localStorage)){const v=localStorage.getItem(k);if(v&&v.startsWith('{')&&v.includes('"gold"')){const o=JSON.parse(v);o.gold=(o.gold||0)+50000;localStorage.setItem(k,JSON.stringify(o))}}}""")
        await pg.reload();await pg.wait_for_timeout(3000)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/המשך|Continue/.test(b.textContent));b&&b.click()}");await pg.wait_for_timeout(2000)
        await pg.evaluate("()=>{window.__W=[]}")
        r['t']=await pg.evaluate("()=>{const S=window.__v31.S;return S?[S._t||0,S.gold]:null}")
        await pg.evaluate("()=>{try{window.__art.startFight()}catch(e){}}");await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{const E=window.__art.E;if(E)E.hp=0}");await pg.wait_for_timeout(6000)
        r['writes']=await pg.evaluate("()=>[...new Set((window.__W||[]).map(p=>p.split('/')[0]))]")
        r['errs']=errs;await b.close();return r
PORTS=[int(x) for x in __import__("sys").argv[1:]] or [8101,8102]
async def main():
    for port in PORTS:
        for tamper in (False,True):
            print(port,'tampered' if tamper else 'honest',await run(port,'he',tamper))
asyncio.run(main())
