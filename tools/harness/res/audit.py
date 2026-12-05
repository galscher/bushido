import sys,asyncio,json,os
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
M=open('/home/claude/out/res/measure.js').read()
VIS="(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB="""()=>{const vis=e=>e&&!e.disabled&&e.offsetParent!==null&&e.getBoundingClientRect().width>0;
 const ov=document.querySelector('#overlay');let pool=[];
 if(ov&&!ov.hidden)pool=[...ov.querySelectorAll('button.choice,button')];
 if(!pool.filter(vis).length){const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);pool=sc?[...sc.querySelectorAll('button')]:[]}
 const cand=pool.filter(vis).filter(b=>b.textContent.trim().length>=2&&!/tcArr|topMore|langBtn/.test(b.id+' '+b.className)&&!/back|חזרה|⋯|English|עברית|דלג|Skip/.test(b.textContent));const area=e=>{const r=e.getBoundingClientRect();return r.width*r.height};const b=cand.sort((a,c)=>area(c)-area(a))[0]||pool.filter(vis)[0];if(!b)return null;b.click();return 1}"""
CLOSE="()=>{let n=0;const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button')].filter(e=>e.offsetParent);const x=b.find(e=>/סגור|Close|הבנתי|Got it|המשך|Continue|OK/.test(e.textContent))||b.pop();if(x){x.click();n++}}const xs=[...document.querySelectorAll('.shX')].filter(e=>e.offsetParent!==null);if(xs.length){xs.pop().click();n++}return n}"
FPOS="""()=>{const A=window.__art;const c=document.querySelector('#cvArena');if(!c||!A||!A.P)return null;const r=c.getBoundingClientRect();return {P:A.P&&{x:A.P.x,y:A.P.y},E:A.E&&{x:A.E.x,y:A.E.y,id:A.E.id||A.E.name},CAM:A.CAM&&JSON.parse(JSON.stringify(A.CAM,(k,v)=>typeof v=='object'&&v&&k?undefined:v)),cv:A.cvs(),rect:[r.left,r.top,r.width,r.height]}}"""
async def main(lang,vw,vh,dsf,tag,only=''):
    out=f'/home/claude/out/res/{tag}';os.makedirs(out,exist_ok=True);res={}
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=dsf,is_mobile=vw<500,has_touch=vw<500)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))}}catch(e){{}}")
        pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),15)
            except Exception as e:return 'EVERR '+str(e)[:150]
        async def shot(t,meas=True):
            print(t,flush=True)
            try:await asyncio.wait_for(pg.screenshot(path=f'{out}/{t}.png'),25)
            except Exception as e:print('shoterr',e)
            if meas:res[t]=await ev(M)
        async def closeall():
            for _ in range(6):
                k=await ev(CLOSE)
                if not k or k=='EVERR':break
                await pg.wait_for_timeout(500)
        await pg.goto(f'http://localhost:8106/{lang}.html?dbg=1');await pg.wait_for_timeout(3500)
        await shot('title')
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') is True and await ev(VIS,'#overlay') is not True:break
            await ev(ONB);await pg.wait_for_timeout(600)
            if i==3:await shot('onb3')
        await closeall();await pg.wait_for_timeout(800);await shot('hub')
        tiles=await ev("()=>[...document.querySelectorAll('#scr-hub [id^=to]')].filter(e=>e.offsetParent).map(e=>e.id)") or []
        if only!='fights':
          for t in tiles:
            await ev(f"document.getElementById('{t}').click()");await pg.wait_for_timeout(1500)
            await shot('t_'+t)
            await closeall();await ev("()=>window.__v31.show('hub')");await ev("()=>window.__v31.renderHub()");await pg.wait_for_timeout(400)
        await closeall()
        for idx,setup in enumerate(["","S.progress=7"]):
            await ev(f"()=>{{const S=window.__v31.S;{setup};window.__v31.show('hub')}}")
            await ev("()=>{window.__art.startFight();return 1}")
            await pg.wait_for_timeout(1200);await shot(f'f{idx}_start');res[f'f{idx}_start_pos']=await ev(FPOS)
            await pg.wait_for_timeout(2500);await shot(f'f{idx}_start2');res[f'f{idx}_start2_pos']=await ev(FPOS)
            for _ in range(6):
                await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(700)
            await pg.wait_for_timeout(2000);await shot(f'f{idx}_mid');res[f'f{idx}_mid_pos']=await ev(FPOS)
            await ev("()=>{const E=window.__art.E;if(E){E.hp=0}}");await pg.wait_for_timeout(3000);await shot(f'f{idx}_res')
            for k in range(8):
                if await ev(VIS,'#scr-hub') is True and await ev(VIS,'#overlay') is not True:break
                await ev("()=>{const v=e=>e.offsetParent&&!e.disabled;const b=[...document.querySelectorAll('button')].filter(v).find(e=>/^\\s*(המשך|Continue)/.test(e.textContent));if(b){b.click();return}const o=document.querySelector('#overlay');if(o&&!o.hidden){const x=[...o.querySelectorAll('button')].filter(v);(x.find(e=>e.classList.contains('choice'))||x[0])?.click()}}")
                await pg.wait_for_timeout(900)
                if k==0:await shot(f'f{idx}_res2')
        await closeall()
        await ev("()=>{window.__x50.openDuel();return 1}");await pg.wait_for_timeout(1500);await shot('duel_open')
        await ev("()=>{const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const o=document.querySelector('#overlay');const pool=[...((o&&!o.hidden)?o:sc).querySelectorAll('button')].filter(e=>e.offsetParent);(pool.find(b=>/לזירה|To the arena/.test(b.textContent)))?.click()}");await pg.wait_for_timeout(2500);await shot('duel_start');await pg.wait_for_timeout(3000);await shot('duel_mid')
        await ev("()=>window.__x50.xvExit&&window.__x50.xvExit()");await pg.wait_for_timeout(1000);await closeall()
        await ev("()=>{window.__x50.openDaily();return 1}");await pg.wait_for_timeout(1500);await shot('daily_open')
        await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent).find(e=>/^\\s*(להילחם|Fight)\\s*$/.test(e.textContent));b&&b.click();return !!b}");await pg.wait_for_timeout(2000);await shot('daily_start');res['daily_pos']=await ev(FPOS);await pg.wait_for_timeout(3000);await shot('daily_start2');res['daily_pos2']=await ev(FPOS)
        await b.close()
    res['errs']=errs
    json.dump(res,open(out+'/m.json','w'),ensure_ascii=False,indent=0)
a=sys.argv[1:];asyncio.run(main(a[0],int(a[1]),int(a[2]),float(a[3]),a[4],a[5] if len(a)>5 else ''))
