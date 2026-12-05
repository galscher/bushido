import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bugcommon import *
T="()=>[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return s.position=='fixed'&&s.display!='none'&&s.visibility!='hidden'&&+s.opacity>0.05&&e.textContent.trim()&&e.children.length<4&&e.getBoundingClientRect().height>0&&e.getBoundingClientRect().height<120})" + ".map(e=>{const r=e.getBoundingClientRect();return (e.id||'')+'.'+String(e.className).slice(0,30)+'|'+e.textContent.trim().slice(0,50)+'|'+[r.top|0,r.bottom|0,getComputedStyle(e).opacity]})"
async def main(lang):
    out=f'/home/claude/out/me/toast_{lang}';os.makedirs(out,exist_ok=True);L=[]
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(f'http://localhost:8106/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1000)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(700)
        L.append(('hub',await ev(pg,T)));await pg.screenshot(path=f'{out}/hub.png')
        r=await ev(pg,"()=>{const b=[...document.querySelectorAll('#scr-hub button')].filter(e=>e.offsetParent).find(e=>/^\\s*(לקרב|To battle)\\s*$/.test(e.textContent));b&&b.click();return b&&b.textContent}")
        L.append(('click',r))
        for ms in (400,1000,1800,2600,3600):
            await pg.wait_for_timeout(ms-[0,400,1000,1800,2600][[400,1000,1800,2600,3600].index(ms)])
            await pg.screenshot(path=f'{out}/f{ms}.png');L.append((ms,await ev(pg,T)))
        await b.close()
    json.dump({'errs':errs,'log':L},open(out+'/t.json','w'),ensure_ascii=False,indent=0);print(len(errs),'errs')
asyncio.run(main(sys.argv[1]))
