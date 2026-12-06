# Probe: companion/voice must not fire in duel/daily. Usage: aidx50.py LANG duel|daily (expects a TEST copy on port 8107; edit the port)
import sys,asyncio,json
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
src=open(H+'/res/audit.py').read()
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=src.split('ONB="""')[1].split('"""')[0];CLOSE=src.split('CLOSE="')[1].split('"\nFPOS')[0]
async def main(lang,mode):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        ev=lambda js:pg.evaluate(js)
        await pg.goto(f'http://localhost:8107/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev("()=>{const e=document.querySelector('#scr-hub');return !!(e&&!e.hidden&&e.offsetParent)}") and not await ev("()=>{const o=document.querySelector('#overlay');return !!(o&&!o.hidden)}"):break
            await ev(ONB);await pg.wait_for_timeout(500)
        for _ in range(5):await ev(CLOSE);await pg.wait_for_timeout(300)
        await ev("()=>{const S=window.__v31.S;S.clan=S.clan||{};S.clan.ret=[{name:'Kenji',level:5}];window.__v31.save()}")
        if mode=='daily':
            await ev("()=>{window.__x50.openDaily();return 1}");await pg.wait_for_timeout(1500)
            await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent).find(e=>/^\\s*(להילחם|Fight)\\s*$/.test(e.textContent));b&&b.click()}")
        else:
            await ev("()=>{window.__x50.openDuel();return 1}");await pg.wait_for_timeout(1200)
            await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/arena|לזירה/i.test(e.textContent)).pop();b&&b.click()}")
        await pg.wait_for_timeout(6000)
        st=await ev("()=>{const A=window.__art;return {tgx:typeof window.TGX,xv:window.TGX&&window.TGX.XV,cur:(typeof CUR!=='undefined'&&CUR)?CUR.kind:'?',ff:(typeof FF!=='undefined'&&FF)?FF.x50:'?',P:A.P&&[A.P.name,A.P.hp,A.P.maxHp,!!A.P.rt],E:A.E&&[A.E.name,A.E.hp,A.E.maxHp]}}")
        print('before',st)
        await ev("()=>{const P=window.__art.P;P.hp=Math.round(P.maxHp*.3)}")
        txt=[]
        for k in range(12):
            await pg.wait_for_timeout(250)
            t=await ev("()=>[...document.querySelectorAll('.vcCap')].map(e=>e.innerText.replace(/\\s+/g,' '))")
            if t:txt.append(t)
        await pg.screenshot(path=f'/home/claude/out/v/aid_{mode}_{lang}.png')
        st2=await ev("()=>{const A=window.__art;return {P:[A.P.hp,A.P._ksAid,A.P._vcLow],E:[A.E.hp,A.E.maxHp]}}")
        print('after',st2,txt[:3],errs)
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2]))
