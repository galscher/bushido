import asyncio,sys,json
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness';OUT='/home/claude/out/me'
async def main(lang,prog,tag):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=2)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(f'http://localhost:8106/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0]?.click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}")
        await pg.evaluate(f"()=>{{const S=window.__v31.S;S.progress={prog};S.rtTip=1;S.ftue&&(S.ftue.tut=1)}}")
        await pg.evaluate("()=>{window.__art.startFight();return 1}")
        for i in range(60):
            await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}")
            if await pg.evaluate("()=>!!(window.__art.P&&window.__art.P.rt&&document.querySelector('#overlay').hidden)"):break
        await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const E=window.__art.E;E.hp=0}")
        info=[]
        for i in range(16):
            await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{OUT}/{tag}_ko{i:02d}.png',clip={'x':0,'y':0,'width':360,'height':480})
            info.append(await pg.evaluate("()=>{const A=window.__art;return [Math.round(A.E.x),A.E._dx|0,A.CAM.z.toFixed(2),Math.round(A.CAM.x)]}"))
        print(info,errs);await b.close()
asyncio.run(main(*sys.argv[1:]))
