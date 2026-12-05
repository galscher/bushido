import sys,asyncio
from playwright.async_api import async_playwright
src=open(''+__import__('os').path.dirname(__file__)+'/res/audit.py').read();exec(src.split('async def main')[0].split("M=open")[1].split('\n',1)[1])
async def main(lang,vw,vh,dsf,tag):
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=dsf,is_mobile=True,has_touch=True)
    await c.add_init_script(path='/home/claude/bushido/tools/harness/mock.js')
    await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')")
    pg=await c.new_page();ev=pg.evaluate
    await pg.goto(f'http://localhost:8106/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
    await ev("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
    for i in range(80):
      if await ev(VIS,'#scr-hub') is True and await ev(VIS,'#overlay') is not True:break
      await ev(ONB);await pg.wait_for_timeout(500)
    for _ in range(4):await ev(CLOSE);await pg.wait_for_timeout(300)
    await ev("()=>{window.__art.startFight();return 1}")
    for t in range(6):
      await pg.wait_for_timeout(400);await pg.screenshot(path=f'/home/claude/out/v/{tag}_a{t}.png')
    print(await ev("()=>{const p=document.getElementById('fspd').getBoundingClientRect();return [p.left,p.top,p.right,p.bottom]}"))
    await b.close()
a=sys.argv[1:];asyncio.run(main(a[0],int(a[1]),int(a[2]),float(a[3]),a[4]))
