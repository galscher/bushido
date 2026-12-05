"""scout: rival voice test. usage: rvtest.py <port> <he|en> <hero idx> <won> <lost> <outdir>"""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=open(H+'/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
async def main(port,lang,hero,won,lost,out):
    os.makedirs(out,exist_ok=True);errs=[];res={}
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=2)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))}}catch(e){{}}")
        pg=await c.new_page();pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),12)
            except Exception as e:errs.append('EV '+js[:50]+str(e)[:120]);return None
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') and not await ev(VIS,'#overlay'):break
            await ev(ONB);await pg.wait_for_timeout(700)
        await ev(f"()=>{{const S=window.__v31.S;S.hero={hero};S.rival=null;window.__v31.RV();S.rival.won={won};S.rival.lost={lost};S.ftue&&(S.ftue.tut=1);S.rtTip=1;window.__v31.save()}}")
        res['rival']=await ev("()=>window.__v31.S.rival")
        await ev("()=>{window.__v31.rivalDuelPlot();return 1}");await pg.wait_for_timeout(1200)
        await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].find(e=>e.offsetParent);b&&b.click()}")
        res['fl']=[];
        for k in range(20):
            await pg.wait_for_timeout(500)
            if k==12:await pg.screenshot(path=f'{out}/intro.png')
            await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('#ovCard button')].find(e=>e.offsetParent);b&&b.click()}}")
        res['vis']=await ev("()=>({fight:!document.getElementById('scr-fight').hidden,ov:!document.getElementById('overlay').hidden})")
        res['cur']=await ev("()=>{const c=window.__rvCUR();return c&&c.plot}")
        res['fl']=[await ev("()=>window.__rvFL()") for _ in range(3)]
        await ev("()=>{const E=window.__art.E;E.hp=Math.round(E.maxHp*.3)}");await pg.wait_for_timeout(400)
        res['pressed']=await ev("()=>{const e=document.querySelector('.vcCap');return e&&e.innerText}")
        await pg.screenshot(path=f'{out}/pressed.png');await pg.wait_for_timeout(3000)
        await ev("()=>{const E=window.__art.E;E.hp=0}")
        res['ko']=[]
        for t in range(12):
            await pg.wait_for_timeout(300)
            x=await ev("()=>{const e=document.querySelector('.vcCap');return e&&(e.className+'|'+e.innerText)}")
            if x and (not res['ko'] or res['ko'][-1][1]!=x):res['ko'].append([t*300,x])
            if t==2:await pg.screenshot(path=f'{out}/ko.png')
        await b.close()
    res['errors']=errs;json.dump(res,open(out+'/result.json','w'),ensure_ascii=False,indent=1);print(json.dumps(res,ensure_ascii=False))
asyncio.run(main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]))
