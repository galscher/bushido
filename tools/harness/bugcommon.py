import asyncio,os,json,sys
from playwright.async_api import async_playwright
H='/home/claude/bushido/tools/harness'
exec(open(H+'/res/audit.py').read().split('async def main')[0].split("M=open")[1].split('\n',1)[1])
async def setup(p,lang,port=8105,vw=390,vh=844,help_skip=True):
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':vw,'height':vh})
    await c.add_init_script(path=H+'/mock.js')
    hs="localStorage.setItem('bushido-xvhelp',JSON.stringify({duel:1,daily:1,tourney:1}));" if help_skip else ""
    await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');{hs}}}catch(e){{}}")
    pg=await c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append('PE '+str(e)[:200]+' '+(e.stack or '')[:200]))
    pg.on('console',lambda m:errs.append('CE '+m.text[:200]) if m.type=='error' and 'ERR_TUNNEL' not in m.text else None)
    await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1');await pg.wait_for_timeout(3000)
    await pg.evaluate("document.getElementById('btnNew').click()");await pg.wait_for_timeout(1200)
    for i in range(80):
        if await pg.evaluate(VIS,'#scr-hub') and not await pg.evaluate(VIS,'#overlay'):break
        await pg.evaluate(ONB);await pg.wait_for_timeout(500)
    for _ in range(5):
        await pg.evaluate(CLOSE);await pg.wait_for_timeout(300)
    return b,pg,errs
async def ev(pg,js,arg=None):
    try:return await asyncio.wait_for(pg.evaluate(js,arg),15)
    except Exception as e:return 'EVERR '+str(e)[:200]
OVTXT="()=>{const o=document.querySelector('#overlay');return o&&!o.hidden?o.innerText.replace(/\\s+/g,' ').slice(0,400):null}"
OVBTN="()=>{const o=document.querySelector('#overlay');return o&&!o.hidden?[...o.querySelectorAll('button')].filter(e=>e.offsetParent).map(b=>b.textContent.trim()):null}"
def clickov(rx): return "()=>{const o=document.querySelector('#overlay');const b=[...o.querySelectorAll('button')].filter(e=>e.offsetParent).find(b=>/"+rx+"/.test(b.textContent));if(b){b.click();return b.textContent.trim()}return null}"
STATE="()=>{const X=window.__x50;const S=window.__v31.S;return {XV:X.XV?{mode:X.XV.mode,score:X.XV.score,names:X.XV.names}:null,fo:X.fightOver,P:X.P&&[X.P.name,X.P.hp,X.P.maxHp],E:X.E&&[X.E.name,X.E.hp,X.E.maxHp],scr:[...document.querySelectorAll('[id^=scr-]')].filter(s=>!s.hidden).map(s=>s.id).join(','),x50ov:[...document.querySelectorAll('.x50ov')].filter(e=>e.offsetParent||getComputedStyle(e).display!='none').length,auto:[S.auto,S.autoFight],exit:!document.getElementById('x50exit').hidden,wins:S.wins,prog:S.progress}}"
