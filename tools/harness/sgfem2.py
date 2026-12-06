"""2026-12-06b: saga Acts II-IV + ending for a woman leading (Tomoe, hero 2) or a man. usage: sgfem2.py PORT OUT [hero=2] [endonly=0]
Plays every chapter's intro (sgPlay) and post-fight scene (sgPost) and the final choice + ending (sgEnding),
records all overlay text/buttons, counts masculine second-person markers."""
import sys, asyncio, json, os, re
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=open(H+'/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
OV="()=>{const o=document.querySelector('#overlay');if(!o||o.hidden)return null;return {t:o.innerText,b:[...o.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\\s+/g,' ').trim())}}"
CLICK="()=>{const b=[...document.querySelectorAll('#overlay button')].filter(e=>e.offsetParent);b[0]?.click()}"
MASC=re.compile(r'(^|[\s״"(])(אתה|תגיד|זוכר\?|בוא[ ,.״])')
async def main(port,out,hero='2',endonly='0'):
    os.makedirs(out,exist_ok=True);errs=[];res={}
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script("localStorage.setItem('bushido-lang','he');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({duel:1,daily:1,tourney:1}))")
        pg=await c.new_page();pg.on('pageerror',lambda e:errs.append('PE '+str(e)+' | '+(e.stack or '')[:200]))
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),12)
            except Exception as e:errs.append('EV '+js[:50]+str(e)[:120]);return None
        await pg.goto(f'http://localhost:{port}/he.html?dbg=1');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') and not await ev(VIS,'#overlay'):break
            await ev(ONB);await pg.wait_for_timeout(700)
        await ev(f"()=>{{const S=window.__v31.S;S.hero={hero};S.level=30;S.clan.day=400;window.__v31.save()}}")
        n=await ev("()=>window.__t.SGC.length")
        seen=[]
        async def drain(tag,maxn=6):
            last=None
            for k in range(maxn):
                await pg.wait_for_timeout(1100)
                r=await ev(OV)
                if not r: break
                if r!=last:
                    seen.append({'tag':tag,**r});last=r
                    if len(seen)%7==0: await pg.screenshot(path=f'{out}/s_{len(seen):03d}.png')
                await ev(CLICK)
            await ev("()=>{try{const o=document.querySelector('#overlay');if(o)o.hidden=true;window.__v31.show('hub')}catch(e){}}")
        for ch in (range(4,n) if endonly=='0' else []):
            await ev(f"()=>{{const G=window.__t.SG();G.st=0;G.c={ch};window.__t.sgPlay()}}")
            await drain(f'play{ch}',4)
            await ev("()=>{try{if(window.__v31.S)window.__v31.show('hub')}catch(e){}}");await pg.wait_for_timeout(600)
            await ev(f"()=>{{const G=window.__t.SG();G.st=2;G.c={ch};window.__t.sgPost()}}")
            await drain(f'post{ch}',6)
        await ev("()=>{const G=window.__t.SG();G.end=null;window.__t.sgEnding()}")
        await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{out}/ending_choice.png')
        await drain('end',5)
        res['seen']=seen
        hits=[]
        for s in seen:
            for line in [s['t']]+s['b']:
                for m in MASC.finditer(line): hits.append((s['tag'],line[max(0,m.start()-30):m.end()+30]))
        res['masc']=hits
        await b.close()
    json.dump({'errs':errs,'res':res},open(out+'/sgfem2.json','w'),ensure_ascii=False,indent=1)
    print(len(errs),'errs',len(seen),'screens',len(hits),'masc hits')
asyncio.run(main(*sys.argv[1:]))
