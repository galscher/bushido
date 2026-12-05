import sys,asyncio,json,os
from playwright.async_api import async_playwright
sys.path.insert(0,'/home/claude/out/res')
H='/home/claude/bushido/tools/harness'
M=open(''+__import__('os').path.dirname(__file__)+'/res/measure.js').read()
exec(open(''+__import__('os').path.dirname(__file__)+'/res/audit.py').read().split('async def main')[0].split("M=open")[1].split('\n',1)[1])
async def main(lang,vw,vh,dsf,tag):
    out=f'/home/claude/out/v/{tag}';os.makedirs(out,exist_ok=True);res={}
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=dsf,is_mobile=vw<500,has_touch=vw<500)
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))}}catch(e){{}}")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        async def ev(js,arg=None):
            try:return await asyncio.wait_for(pg.evaluate(js,arg),15)
            except Exception as e:return 'EVERR '+str(e)[:150]
        async def shot(t):
            print(t,flush=True);await pg.screenshot(path=f'{out}/{t}.png');res[t]=await ev(M)
        await pg.goto(f'http://localhost:8106/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS,'#scr-hub') is True and await ev(VIS,'#overlay') is not True:break
            await ev(ONB);await pg.wait_for_timeout(500)
        for _ in range(5):await ev(CLOSE);await pg.wait_for_timeout(300)
        await ev("()=>{window.__x50.openDuel();return 1}");await pg.wait_for_timeout(1200)
        print(await ev("()=>[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/arena|לזירה/i.test(e.textContent)).map(e=>e.outerHTML.slice(0,200))"))
        await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/arena|לזירה/i.test(e.textContent)).pop();b&&b.click()}");await pg.wait_for_timeout(1500)
        await shot('duel_start');res['duel_pos']=await ev(FPOS)
        await pg.wait_for_timeout(4000);await shot('duel_mid');res['duel_pos2']=await ev(FPOS)
        res['duel_hud']=await ev("()=>[...document.querySelectorAll('#scr-fight *')].filter(e=>e.offsetParent&&e.children.length==0&&e.textContent.trim()).slice(0,60).map(e=>{const r=e.getBoundingClientRect();return e.className+'|'+e.textContent.trim().slice(0,20)+'|'+[r.left|0,r.top|0,r.width|0,r.height|0]})")
        await ev("()=>window.__x50.xvExit&&window.__x50.xvExit()");await pg.wait_for_timeout(1200)
        for _ in range(5):await ev(CLOSE);await pg.wait_for_timeout(300)
        await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/^(Close|סגור)$/.test(e.textContent.trim()));b.forEach(x=>x.click())}");await pg.wait_for_timeout(800)
        await ev("()=>{window.__x50.openDaily();return 1}");await pg.wait_for_timeout(1500)
        await ev("()=>{const b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent).find(e=>/^\\s*(להילחם|Fight)\\s*$/.test(e.textContent));b&&b.click()}");await pg.wait_for_timeout(1200)
        await shot('daily_start');res['daily_pos']=await ev(FPOS)
        for t in (1500,3000):
            await pg.wait_for_timeout(t);await shot(f'daily_{t}');res[f'daily_pos{t}']=await ev(FPOS)
        res['daily_hud']=await ev("()=>[...document.querySelectorAll('#lyHud canvas, .lyp canvas, .lyp img')].map(e=>e.parentElement.className+' '+(e.src||'')+' '+e.width)")
        await b.close()
    res['errs']=errs;json.dump(res,open(out+'/dd.json','w'),ensure_ascii=False,indent=0)
a=sys.argv[1:];asyncio.run(main(a[0],int(a[1]),int(a[2]),float(a[3]),a[4]))
