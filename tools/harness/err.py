import asyncio,sys,os
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__))
async def main(port,lang):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844})
        await c.add_init_script(path=H+'/mock.js');await c.add_init_script(f"localStorage.setItem('bushido-lang','{lang}')")
        pg=await c.new_page();e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]+' @ '+(x.stack or '')[:300]))
        pg.on('console',lambda m:e.append('C:'+m.text[:200]) if m.type in ('error','warning') else None)
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(3000);print('\n'.join(e))
        print(await pg.evaluate("[!!window.__v31,!!window.__art,typeof window.pupDrawCv]"))
        await b.close()
asyncio.run(main(*sys.argv[1:]))
