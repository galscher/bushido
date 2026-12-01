import sys,asyncio,json,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
async def main(port,lang,out,ro='0'):
    os.makedirs(out,exist_ok=True);log=[];errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
        pg=await c.new_page()
        pg.on('pageerror',lambda e:errs.append('PE '+str(e)+' | '+(e.stack or '')[:300]))
        pg.on('console',lambda m:errs.append('CE '+m.text[:200]) if m.type=='error' else None)
        n=[0]
        async def shot(tag):
            n[0]+=1;print(tag,flush=True);await asyncio.wait_for(pg.screenshot(path=f'{out}/{n[0]:03d}_{tag}.png'),20)
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),12)
            except Exception as e:log.append('EVERR '+js[:60]+' '+str(e)[:150]);return None
        async def closeall():
            for _ in range(6):
                k=await ev("()=>{let n=0;const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].filter(e=>e.offsetParent);const x=b.find(e=>/סגור|Close|הבנתי|Got it|המשך|Continue|OK/.test(e.textContent))||b.pop();if(x){x.click();n++}}const xs=[...document.querySelectorAll('.shX')].filter(e=>e.offsetParent!==null);if(xs.length){xs.pop().click();n++}return n}")
                if not k:break
                await pg.wait_for_timeout(500)
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1{"&ro=1" if ro=="1" else ""}');await pg.wait_for_timeout(3000)
        await shot('title')
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        # onboarding: click through until hub
        for i in range(80):
            if await ev(VIS,'#scr-hub') and not await ev(VIS,'#overlay'):break
            clicked=await ev("""()=>{const vis=e=>e&&!e.disabled&&e.offsetParent!==null&&e.getBoundingClientRect().width>0;
              const ov=document.querySelector('#overlay');let pool=[];
              if(ov&&!ov.hidden)pool=[...ov.querySelectorAll('button.choice,button')];
              if(!pool.filter(vis).length){const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);pool=sc?[...sc.querySelectorAll('button')]:[]}
              const cand=pool.filter(vis).filter(b=>b.textContent.trim().length>=2&&!/tcArr|topMore|langBtn/.test(b.id+' '+b.className)&&!/back|חזרה|⋯|English|עברית|דלג|Skip/.test(b.textContent));const area=e=>{const r=e.getBoundingClientRect();return r.width*r.height};const b=cand.sort((a,c)=>area(c)-area(a))[0]||pool.filter(vis)[0];if(!b)return null;b.click();return (b.id||b.className)+':'+b.textContent.trim().slice(0,30)}""")
            log.append(f'onb {i}: {clicked}');await pg.wait_for_timeout(700)
            if i in (2,6,12):await shot(f'onb{i}')
        await shot('hub')
        # camp screens
        tiles=await ev("()=>[...document.querySelectorAll('#scr-hub [id^=to]')].filter(e=>e.offsetParent).map(e=>e.id)") or []
        log.append('tiles '+str(tiles))
        for t in tiles:
            await ev(f"document.getElementById('{t}').click()");await pg.wait_for_timeout(1200)
            # close overlays if any? screenshot first
            await shot('scr_'+t)
            tabs=await ev("()=>{const TOP=()=>{const ov=[...document.querySelectorAll('.x50ov')].filter(e=>getComputedStyle(e).display!='none'&&e.offsetParent!==null||getComputedStyle(e).position=='fixed'&&getComputedStyle(e).display!='none');return ov.pop()||[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden)};const sc=TOP();return sc?[...sc.querySelectorAll('[class*=tab]:not([class*=tabs]),[role=tab]')].filter(e=>e.offsetParent).length:0}") or 0
            for k in range(min(tabs,10)):
                await ev(f"()=>{{const TOP=()=>{{const ov=[...document.querySelectorAll('.x50ov')].filter(e=>getComputedStyle(e).display!='none'&&e.offsetParent!==null||getComputedStyle(e).position=='fixed'&&getComputedStyle(e).display!='none');return ov.pop()||[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden)}};const sc=TOP();const t=[...sc.querySelectorAll('[class*=tab]:not([class*=tabs]),[role=tab]')].filter(e=>e.offsetParent)[{k}];t&&t.click()}}");await pg.wait_for_timeout(500)
                if k<4:await shot(f'tab_{t}_{k}')
            await closeall()
            await ev("()=>window.__v31.show('hub')");await ev("()=>window.__v31.renderHub()");await pg.wait_for_timeout(400)
        await closeall();await shot('hub_clean')
        # fights: normal x3, boss
        for idx,setup in enumerate(["","S.progress=3","S.progress=7"]):
            await ev(f"()=>{{const S=window.__v31.S;{setup};window.__v31.show('hub')}}")
            await ev("()=>{window.__art.startFight();return 1}");await pg.wait_for_timeout(600);await shot(f'f{idx}_pre')
            for _ in range(6):
                await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(700)
            await pg.wait_for_timeout(3000);await shot(f'f{idx}_mid')
            await ev("()=>{const E=window.__art.E;if(E){E.hp=0}}");await pg.wait_for_timeout(2500);await shot(f'f{idx}_res')
            for _ in range(8):
                if await ev(VIS,'#scr-hub') and not await ev(VIS,'#overlay'):break
                await ev("()=>{const o=document.querySelector('#overlay');const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const pool=[...(o&&!o.hidden?o.querySelectorAll('button'):(sc?sc.querySelectorAll('button'):[]))].filter(e=>e.offsetParent&&!e.disabled);(pool.find(b=>b.classList.contains('choice'))||pool[0])?.click()}")
                await pg.wait_for_timeout(900)
            await shot(f'f{idx}_after')
        await closeall()
        # duel
        await ev("()=>{window.__x50.openDuel();return 1}");await pg.wait_for_timeout(1500);await shot('duel_open')
        await ev("()=>{const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const o=document.querySelector('#overlay');const pool=[...((o&&!o.hidden)?o:sc).querySelectorAll('button')].filter(e=>e.offsetParent);(pool.find(b=>/התחל|Start|קרב|Fight|⚔/.test(b.textContent))||pool[0])?.click()}");await pg.wait_for_timeout(3000);await shot('duel_mid')
        await ev("()=>window.__x50.xvExit&&window.__x50.xvExit()");await pg.wait_for_timeout(1000);await shot('duel_exit')
        await ev("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(800)
        # daily
        await ev("()=>{window.__x50.openDaily();return 1}");await pg.wait_for_timeout(1500);await shot('daily_open')
        await ev("()=>{window.__x50.startDaily();return 1}");await pg.wait_for_timeout(3500);await shot('daily_mid')
        await ev("()=>{const E=window.__x50.E;if(E)E.hp=0}");await pg.wait_for_timeout(2500);await shot('daily_res')
        await ev("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(800)
        await ev("()=>{window.__x50.openBoard();return 1}");await pg.wait_for_timeout(1500);await shot('board')
        await ev("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].pop();b&&b.click()}}")
        await ev("()=>{window.__x50.openAch();return 1}");await pg.wait_for_timeout(1200);await shot('ach')
        # art load check: every art img/Image that failed
        bad=await ev("()=>[...document.images].filter(i=>i.src.includes('/art/')&&i.complete&&!i.naturalWidth).map(i=>i.src)")
        log.append('broken art imgs '+str(bad))
        await b.close()
    json.dump({'errs':errs,'log':log},open(out+'/result.json','w'),ensure_ascii=False,indent=1)
    print(len(errs),'errors;',len(log),'log lines')
asyncio.run(main(*sys.argv[1:]))
