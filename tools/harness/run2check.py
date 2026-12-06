"""2026-12-06b checks. usage: run2check.py PORT LANG OUT [W H DSF] [ro]
Tomoe vs Musashi: spoils/join fate decks (lady/woman), Kyoto epilogue line in the saga ending,
activities (all tabs) and armory banners, the board (view-only when ro=1)."""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=open(H+'/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
OVT="()=>{const o=document.querySelector('#overlay');return o&&!o.hidden?o.innerText.replace(/\\s+/g,' '):null}"
async def main(port,lang,out,w='390',h='844',dsf='2',ro='0'):
    os.makedirs(out,exist_ok=True);errs=[];res={}
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':int(w),'height':int(h)},device_scale_factor=float(dsf))
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))")
        pg=await c.new_page();pg.on('pageerror',lambda e:errs.append('PE '+str(e)+' | '+(e.stack or '')[:200]))
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),12)
            except Exception as e:errs.append('EV '+js[:50]+str(e)[:120]);return None
        async def closeov():
            for _ in range(4):
                await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].filter(e=>e.offsetParent);(b.find(x=>x.closest('.fcard'))||b[0])?.click()}");await pg.wait_for_timeout(700)
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1{"&ro=1" if ro=="1" else ""}');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') and not await ev(VIS,'#overlay'):break
            await ev(ONB);await pg.wait_for_timeout(700)
        for hero in (2,0):
            await ev(f"()=>{{const S=window.__v31.S;S.hero={hero};window.__v31.save()}}")
            await ev("()=>{window.__jf(50,{name:'X',look:{female:true}})}");await pg.wait_for_timeout(1500)
            res[f'join_f_{hero}']=await ev(OVT);await pg.screenshot(path=f'{out}/join_f_{hero}.png');await closeov()
            await ev("()=>{window.__jf(50,{name:'Y',look:{}})}");await pg.wait_for_timeout(1500)
            res[f'join_m_{hero}']=await ev(OVT);await closeov()
            await ev("()=>{window.__lf({name:'Z',look:{}},{},[])}");await pg.wait_for_timeout(1500)
            res[f'loot_{hero}']=await ev(OVT);await closeov()
        await ev("()=>{try{window.__v31.show('hub')}catch(e){}}")
        await ev("()=>{const S=window.__v31.S;S.story=S.story||{};S.story.kyo='spare';const G=window.__t.SG();G.end='cut';window.__t.sgEnding()}")
        await pg.wait_for_timeout(2000)
        res['ending']=await ev(OVT);await pg.screenshot(path=f'{out}/ending.png')
        await closeov();await closeov()
        await ev("()=>{const o=document.querySelector('#overlay');if(o)o.hidden=true;window.__v31.show('hub')}");await pg.wait_for_timeout(800)
        for t in ('toAct','toArmory'):
            await ev(f"()=>{{const e=document.getElementById('{t}');e&&e.click()}}");await pg.wait_for_timeout(1500)
            n=await ev("()=>{const s=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);return s?s.querySelectorAll('.tabs>.chip').length:0}") or 0
            for k in range(max(1,n if t=='toAct' else 1)):
                if t=='toAct': await ev(f"()=>{{const s=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const ch=s.querySelectorAll('.tabs>.chip');ch[{k}]&&ch[{k}].click()}}");await pg.wait_for_timeout(900)
                m=await ev("""()=>{const s=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const ban=s.querySelector('.banner');const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
                  const back=[...s.querySelectorAll('button')].find(b=>/חזרה|Back/.test(b.textContent)&&b.offsetParent);return {ban:ban&&R(ban),back:back&&R(back),art:[...s.querySelectorAll('.adArt img')].map(i=>({src:i.src.split('/').pop(),r:R(i),cell:i.getBoundingClientRect().height*devicePixelRatio/i.naturalHeight}))}}""")
                res[f'{t}_{k}']=m;await pg.screenshot(path=f'{out}/{t}_{k}.png')
            await ev("()=>{window.__v31.show('hub')}");await pg.wait_for_timeout(600)
        await ev("()=>{window.__x50.openBoard();return 1}");await pg.wait_for_timeout(2500);await pg.screenshot(path=f'{out}/board.png')
        res['board_overflow']=await ev("()=>[...document.querySelectorAll('.hs-table')].filter(t=>t.offsetParent).map(t=>[t.scrollWidth,t.parentElement.clientWidth])")
        await b.close()
    json.dump({'errs':errs,'res':res},open(out+'/r2.json','w'),ensure_ascii=False,indent=1)
    print(len(errs),'errs')
asyncio.run(main(*sys.argv[1:]))
