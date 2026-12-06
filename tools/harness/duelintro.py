# Probe: duel intro HUD HP/arena height/pads every ~0.4 s. Usage: duelintro.py LANG OUTDIR (TEST copy on port 8107; edit the port)
"""duel intro probe: python3 duelprobe.py LANG OUT -- screenshots + HP/XV.rt/arena size every 400ms"""
import sys,asyncio,json,os
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=open(H+'/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
async def main(lang,out):
    os.makedirs(out,exist_ok=True);errs=[];rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=2,is_mobile=True,has_touch=True)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))")
        pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        async def ev(js,a=None):
            try:return await asyncio.wait_for(pg.evaluate(js,a),12)
            except Exception as e:return 'EVERR '+str(e)[:120]
        await pg.goto(f'http://localhost:8107/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') is True and await ev(VIS,'#overlay') is not True:break
            await ev(ONB);await pg.wait_for_timeout(600)
        await ev("()=>{window.__x50.openDuel()}");await pg.wait_for_timeout(1200)
        await pg.screenshot(path=f'{out}/setup.png')
        await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/arena|לזירה/i.test(e.textContent)).pop();b&&b.click()}")
        for k in range(22):
            await pg.wait_for_timeout(350)
            r=await ev("""()=>{const X=window.__x50.XV,P=window.__x50.P,E=window.__x50.E;const cv=document.querySelector('#scr-fight canvas');const r=cv&&cv.getBoundingClientRect();
              const pads=[...document.querySelectorAll('#scr-fight [id*=pad],#scr-fight [class*=pad]')].filter(e=>e.offsetParent).map(e=>e.id||e.className).slice(0,4);
              return {t:(performance.now()-(X?X.t0:0))|0,rt:X&&X.rt,hp:P&&[P.hp,P.maxHp,E.hp,E.maxHp],cv:r&&[r.width|0,r.height|0,r.top|0],pads}}""")
            rows.append(r);await pg.screenshot(path=f'{out}/i{k:02d}.png')
        await b.close()
    json.dump({'rows':rows,'errs':errs},open(out+'/duel.json','w'),indent=0);print(json.dumps(rows),errs)
asyncio.run(main(*sys.argv[1:]))
