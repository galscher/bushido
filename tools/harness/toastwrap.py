import asyncio,sys,json
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
async def main(port,lang,out):
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},device_scale_factor=2)
    await c.add_init_script(path=H+'/mock.js')
    await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
    pg=await c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(3500)
    await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1500)
    msg='武田 בית טקדה: ביתך נכתב בכרוניקה של הממלכה, וכל הנסיכים בגבולות שמעו עליו היום' if lang=='he' else '武田 House Takeda: your house is written in the chronicle of the realm, and every lord on the border heard of it today'
    await pg.evaluate("m=>{let t=document.getElementById('toast');if(!t){t=document.createElement('div');t.id='toast';document.body.append(t)}t.textContent=m;t.classList.add('on');t.style.opacity=1}",msg);await pg.wait_for_timeout(700)
    r=await pg.evaluate("()=>{let t=document.getElementById('toast');if(!t){t=document.createElement('div');t.id='toast';document.body.append(t)}const b=t.getBoundingClientRect();return {sw:t.scrollWidth,cw:t.clientWidth,sh:t.scrollHeight,ch:t.clientHeight,l:b.left,r:b.right,h:b.height,ws:getComputedStyle(t).whiteSpace}}")
    await pg.screenshot(path=f'{out}/toast_{lang}.png')
    # chip bidi: render chip html sample
    ch=await pg.evaluate("()=>{const eh=s=>s;const t='+1 צדק';return t.replace(/^([+\\-−]\\s?[\\d.,]+%?)/,'<bdi dir=\"ltr\">$1</bdi>')}")
    print(lang,json.dumps(r),ch,'errs',errs)
    await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],sys.argv[3]))
