import sys,asyncio,os,json
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main(port,lang,out,secs):
    os.makedirs(out,exist_ok=True);errs=[];samples=[]
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]+' | '+(e.stack or '')[:200]))
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const S=window.__v31.S;S.auto=true;S.autoFight=true;S.autoDay=-1;window.__v31.save();window.__v31.renderHub()}")
        t=0
        while t<int(secs):
            await asyncio.sleep(30);t+=30
            try:
                s=await asyncio.wait_for(pg.evaluate("()=>{const S=window.__v31.S;return {p:S.progress,w:S.wins,g:S.gold,scr:[...document.querySelectorAll('[id^=scr-]')].filter(s=>!s.hidden).map(s=>s.id).join(','),ov:!document.querySelector('#overlay').hidden}}"),15)
            except Exception as e: s=str(e)[:80]
            samples.append((t,s))
            if t%120==0:await pg.screenshot(path=f'{out}/auto_{t}.png')
        await b.close()
    json.dump({'errs':errs,'samples':samples},open(out+'/auto.json','w'),ensure_ascii=False,indent=0)
    print(len(errs),'errs');print(samples[0],samples[-1])
asyncio.run(main(*sys.argv[1:]))
