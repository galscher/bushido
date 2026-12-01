import asyncio,os,sys
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main(lang):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]+(e.stack or '')[:300]))
        await pg.goto(f'http://localhost:{sys.argv[2] if len(sys.argv)>2 else 8106}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}")
        # companion: give an adult heir, start camp fight, drop hp
        await pg.evaluate("()=>{for(let i=0;i<6;i++){const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}}");await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{const S=window.__v31.S;S.clan.heirs.push({name:'Ichiro',female:false,age:12,stats:{str:9,atk:9,def:8,vit:8,agi:8,end:8,cha:6},look:S.clan.heirs[0]?S.clan.heirs[0].look:{}});window.__v31.show('hub');window.__art.startFight();return 1}")
        for _ in range(10):
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(3000)
        await pg.evaluate("()=>{const P=window.__art.P;P.hp=Math.round(P.maxHp*.3)}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'aid_{lang}.png')
        print('dbg',await pg.evaluate("()=>{const P=window.__art.P,E=window.__art.E;return {prt:!!P.rt,xv:!!(window.TGX&&window.TGX.XV),fight:!document.querySelector('#scr-fight').hidden,php:P.hp,pmax:P.maxHp,ehp:E.hp,dead:E.dead,ov:!document.querySelector('#overlay').hidden,heirs:window.__v31.S.clan.heirs.length}}"));print('aid',await pg.evaluate("()=>{const P=window.__art.P,E=window.__art.E;return [P._ksAid,E.hp,E.maxHp,!!document.querySelector('.ksCut')]}"))
        print('errs',errs);await b.close()
asyncio.run(main(sys.argv[1]))
