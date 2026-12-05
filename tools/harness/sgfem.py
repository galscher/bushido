"""2026-12-06: saga Act I + femLbl06 for a woman leading (Tomoe). usage: sgfem.py PORT OUT [hero=2]
Checks: overlay text of saga ch.1 (onin) is feminine for Tomoe and unchanged for a man; lb06 on prefixed labels."""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB=open(H+'/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
OV="()=>{const o=document.querySelector('#overlay');if(!o||o.hidden)return null;return {t:o.innerText,b:[...o.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\\s+/g,' ').trim())}}"
async def main(port,out,hero='2'):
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
        res['lb06']=await ev("()=>{const f=window.__fl06;if(!f)return 'nohook';return ['奪還 התכונן לכבוש מחדש','和睦 שלם כופר','割譲 ותר על המחוז','弔問 בקר בהלוויה בעצמך','首実検 הצג את ראשו בטקס','כבה את המדריך','סיים את המסע ורשום את הניקוד','מצור: אני מוביל את הצבא','נינג׳ות: חסל את המנהיג','זו מלכודת. המשך במצור','המשך לשלוט','המשך','המשך בדרך','籠城 · שמור על השערים','שאל מי ״היא״','רכב עם נובונאגה אל הערוץ','אמור לו את השם שאתה זוכר'].map(x=>[x,f.lb06(x)]).concat([['sub',f.sb06('נשבעת להם אמונים. שמור על אִי נאומורי')],['sub2',f.sb06('צריך לחסל את המנהיג')]])}")
        await ev("()=>{window.__t.sgPlay()}")
        seen=[]
        for k in range(14):
            await pg.wait_for_timeout(1300)
            r=await ev(OV)
            if r and (not seen or seen[-1]!=r): seen.append(r);await pg.screenshot(path=f'{out}/sg_{len(seen):02d}.png')
            if r and any('לדו' in x for x in r['b']): break
            if r: await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].filter(e=>e.offsetParent);b[0]?.click()}")
        res['saga']=seen
        await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].filter(e=>e.offsetParent);b[0]?.click()}");await pg.wait_for_timeout(1500)
        await ev("()=>{try{window.__v31.show('hub')}catch(e){}}");await pg.wait_for_timeout(800)
        await ev("()=>{const G=window.__t.SG();G.st=2;G.c=0;window.__t.sgPost()}")
        post=[]
        for k in range(8):
            await pg.wait_for_timeout(1300)
            r=await ev(OV)
            if r and (not post or post[-1]!=r): post.append(r);await pg.screenshot(path=f'{out}/post_{len(post):02d}.png')
            if r: await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].filter(e=>e.offsetParent);(b.length>2?b[1]:b[0])?.click()}")
        res['post']=post
        res['omi']=await ev("()=>[...document.querySelectorAll('.pfOm')].map(e=>e.outerHTML)")
        await b.close()
    json.dump({'errs':errs,'res':res},open(out+'/sgfem.json','w'),ensure_ascii=False,indent=1)
    print(len(errs),'errs')
asyncio.run(main(*sys.argv[1:]))
