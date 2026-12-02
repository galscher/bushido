import asyncio,os,sys
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main(port,lang,out):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js');await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{window.__art.startFight();return 1}");await pg.wait_for_timeout(1500)
        txt=await pg.evaluate("document.body.innerText")
        print('first fight trait shown:', any(k in txt for k in ['厚','Hard to kill','קשוח']))
        await pg.screenshot(path=f'{out}_f1.png')
        for i in range(8):
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{out}_b{i}.png',clip={'x':0,'y':40,'width':390,'height':440})
        await pg.evaluate("()=>{const P=window.__art.P;P.hp=Math.round(P.maxHp*.3)}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{out}_low.png',clip={'x':0,'y':40,'width':390,'height':440})
        await pg.evaluate("()=>{const E=window.__art.E;E.hp=0}");await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{out}_dead.png',clip={'x':0,'y':40,'width':390,'height':440})
        await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{out}_win.png',clip={'x':0,'y':40,'width':390,'height':440})
        for _ in range(8):
            await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].filter(e=>e.offsetParent);(b.find(x=>x.classList.contains('choice'))||b[0])?.click()}}");await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{const S=window.__v31.S;S.progress=7;S.champs=1;S.forge=0;S.lossStreak=0;window.__v31.show('hub');window.__v31.renderHub()}");await pg.wait_for_timeout(1200)
        g=await pg.evaluate("()=>{const t=document.body.innerText;return [/שער|gate/i.test(t), (t.match(/.{0,40}(שער|gate).{0,60}/i)||[""])[0]]}")
        print('gNext:',g);print('errs',errs);await b.close()
asyncio.run(main(*sys.argv[1:]))
