import asyncio,sys,json
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
OUT='/home/claude/out/me'
async def main(lang,prog,tag,port):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=2)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0]?.click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}")
        await pg.evaluate(f"()=>{{const S=window.__v31.S;S.progress={prog};S.ftue&&(S.ftue.tut=1);S.rtTip=1}}")
        await pg.evaluate("()=>{window.__art.startFight();return 1}")
        rows=[]
        for i in range(70):
            await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice')].find(e=>e.offsetParent);b&&b.click()}}")
            r=await pg.evaluate("()=>{const A=window.__art,P=A.P,E=A.E;const C=A.CAM,cv=document.querySelector('#scr-fight canvas');let cx0=null,vw=null,cw=cv?cv.clientWidth:0;try{const W=800,H=500,asp=cv.width/cv.height;let vh=H/C.z;vw=vh*asp;if(vw>W){vw=W;vh=W/asp}cx0=Math.min(Math.max(C.x-vw/2,0),W-vw)}catch(e){}return {psx:P&&P._dx!=null&&vw?Math.round((P._dx-cx0)/vw*cw):null,esx:E&&E._dx!=null&&vw?Math.round((E._dx-cx0)/vw*cw):null,t:performance.now()|0,px:P&&Math.round(P.x),ex:E&&Math.round(E.x),pdx:P&&P._dx!=null?Math.round(P._dx):null,edx:E&&E._dx!=null?Math.round(E._dx):null,en:E&&E.name,est:E&&E.rt&&E.rt.st,emv:E&&E.rt&&E.rt.mv,pst:P&&P.rt&&P.rt.st,ehp:E&&E.hp}}")
            rows.append(r)
            if i in (10,20,30,40,50,60):await pg.screenshot(path=f'{OUT}/{tag}_{i:02d}.png')
        print([(r['px'],r['ex'],r['psx'],r['esx'],r['pst'],r['est']) for r in rows[8::3]]);ps=[r['psx'] for r in rows[8:] if r.get('psx') is not None and r['ehp'] and r['pst']!='dead'];print('heroScreenX min/median',min(ps) if ps else None,sorted(ps)[len(ps)//2] if ps else None,'n<20:',sum(1 for x in ps if x<20),'/',len(ps));print('minPx',min(r['px'] for r in rows if r['px']),'minPdx',min(r['pdx'] for r in rows if r['pdx'] is not None),'gaps',[(r['px'],r['ex'],r['pdx'],r['edx']) for r in rows[::6]],'ehp',rows[-1]['ehp']);print('errs',errs);await b.close()
asyncio.run(main(*sys.argv[1:]))
