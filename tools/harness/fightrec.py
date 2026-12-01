import asyncio,sys,os,io
from playwright.async_api import async_playwright
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
async def main(port,out,setup=''):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js')
        await c.add_init_script("localStorage.setItem('bushido-lang','he');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.on('console',lambda m:errs.append('C '+m.text[:150]) if m.type in('warning','error') and 'TUNNEL' not in m.text else None)
        await pg.goto(f'http://localhost:{port}/he.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}")
        await pg.evaluate("()=>{const S=window.__v31.S;S.autoFight=true;"+setup+"}")
        await pg.evaluate("()=>{window.__art.startFight();return 1}")
        fr=[]
        for i in range(60):
            await pg.wait_for_timeout(180)
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice')].find(e=>e.offsetParent);b&&b.click()}}")
            im=Image.open(io.BytesIO(await pg.screenshot(clip={'x':0,'y':40,'width':390,'height':440}))).convert('RGB');fr.append(im)
        fr[0].save(out+'.gif',save_all=True,append_images=fr[1:],duration=180,loop=0)
        sh=Image.new('RGB',(390*6,440*3))
        for k,i in enumerate(range(6,60,3)):
            if k>=18:break
            sh.paste(fr[i],((k%6)*390,(k//6)*440))
        sh.resize((1170,660)).save(out+'_sheet.png');print('errs',errs);await b.close()
asyncio.run(main(*sys.argv[1:]))
