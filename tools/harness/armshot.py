import asyncio,sys
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
async def main(port,lang,out):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=3)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0]?.click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("window.__art.armory()");await pg.wait_for_timeout(1500)
        await pg.screenshot(path=out,clip={'x':0,'y':180,'width':360,'height':200})
        print(await pg.evaluate("()=>[...document.querySelectorAll('#scr-armory .adArt img')].map(i=>{const r=i.getBoundingClientRect(),b=i.closest('.banner').getBoundingClientRect();return [i.src.split('/').pop(),r.top-b.top|0,r.height|0,b.height|0]})"),errs)
        await b.close()
asyncio.run(main(*sys.argv[1:]))
