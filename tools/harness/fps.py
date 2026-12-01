import asyncio,sys
from playwright.async_api import async_playwright
async def main(port):
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        await c.add_init_script(path=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/mock.js');await c.add_init_script("localStorage.setItem('bushido-lang','he');localStorage.setItem('bushido-clips','0')")
        pg=await c.new_page();cdp=await c.new_cdp_session(pg);await cdp.send("Emulation.setCPUThrottlingRate",{"rate":4});await pg.goto(f'http://localhost:{port}/he.html?dbg=1');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('obGo')&&document.getElementById('obGo').click()");await pg.wait_for_timeout(800)
        await pg.evaluate("[...document.querySelectorAll('#overlay button.choice')][0].click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const o=document.querySelector('#overlay');if(o&&!o.hidden){[...o.querySelectorAll('button')].filter(e=>e.offsetParent).pop()?.click()}}")
        await pg.evaluate("()=>{window.__v31.S.autoFight=true;window.__art.startFight();return 1}")
        for _ in range(8):
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice')].find(e=>e.offsetParent);b&&b.click()}}");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>new Promise(res=>{let n=0,ts=[];const t0=performance.now();function f(t){n++;ts.push(t);if(t-t0<9000)requestAnimationFrame(f);else{const d=ts.slice(1).map((x,i)=>x-ts[i]).sort((a,b)=>a-b);res({fps:n/9,p50:d[d.length>>1],p95:d[Math.floor(d.length*.95)]})}}requestAnimationFrame(f)})")
        print(port,r);await b.close()
asyncio.run(main(int(sys.argv[1])))
