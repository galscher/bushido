"""2026-12-03: targeted test of 命乞い (kneeling foe speaks), 研ぎ (polisher repairs) and 評定 (disabled council options).
usage: kneeltest.py <port> <he|en> <outdir>"""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
VIS = "(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB = open(H + '/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
OVTXT = "()=>{const o=document.querySelector('#overlay');return o&&!o.hidden?o.innerText:''}"

async def main(port, lang, out):
    os.makedirs(out, exist_ok=True); errs = []; res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(); c = await b.new_context(viewport={'width': 390, 'height': 844})
        await c.add_init_script(path=H + '/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
        pg = await c.new_page()
        pg.on('pageerror', lambda e: errs.append('PE ' + str(e) + ' | ' + (e.stack or '')[:300]))
        pg.on('console', lambda m: errs.append('CE ' + m.text[:200]) if m.type == 'error' and 'ERR_TUNNEL' not in m.text and 'Failed to load resource' not in m.text else None)
        async def ev(js, arg=None):
            try: return await asyncio.wait_for(pg.evaluate(js, arg), 12)
            except Exception as e: errs.append('EVERR ' + js[:60] + ' ' + str(e)[:150]); return None
        async def shot(t): await pg.screenshot(path=f'{out}/{t}.png')
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1'); await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()"); await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
            await ev(ONB); await pg.wait_for_timeout(700)
        async def win_to_kneel(fem, tag):
            await ev("()=>{const S=window.__v31.S;S.gold=600;S.gear.w=100;S.progress=2;window.__v31.show('hub')}")
            await ev("()=>{window.__art.startFight();return 1}"); await pg.wait_for_timeout(800)
            for _ in range(5):
                await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}")
                await pg.wait_for_timeout(700)
            await pg.wait_for_timeout(1500)
            await ev(f"()=>{{const E=window.__art.E;if(E){{E.look=Object.assign({{}},E.look||{{}},{{female:{1 if fem else 0}}});E.yokai=0;window.__gw0=window.__v31.S.gear.w}}}}")
            await ev("()=>{const P=window.__art.P;if(P&&typeof P.wd==='number')P.wd=50;window.__gw1=P&&P.wd}")
            await ev("()=>{const E=window.__art.E;if(E)E.hp=0}")
            for _ in range(30):
                t = await ev(OVTXT) or ''
                if any(k in t for k in ('להציע', 'Invite', 'לחוס', 'Spare')): break
                await pg.wait_for_timeout(500)
            t = await ev(OVTXT) or ''; await shot(f'{tag}_kneel'); res[tag + '_kneel'] = t
            return t
        async def pick(rx, tag):
            await ev(f"()=>{{const o=document.querySelector('#overlay');const b=[...o.querySelectorAll('button')].find(e=>/{rx}/.test(e.textContent));b&&b.click();return !!b}}")
            for _ in range(20):
                await pg.wait_for_timeout(600)
                t = await ev(OVTXT) or ''
                if t and not any(k in t for k in ('להציע', 'Invite')): break
            await pg.wait_for_timeout(800); await shot(f'{tag}_after'); res[tag + '_after'] = await ev(OVTXT)
            res[tag + '_gear'] = await ev("()=>({before:window.__gw0,gold:window.__v31.S.gold,now:window.__v31.S.gear.w,forge:window.__v31.S.forge})")
            for _ in range(10):
                if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
                await ev("()=>{const o=document.querySelector('#overlay');const sc=[...document.querySelectorAll('[id^=scr-]')].find(s=>!s.hidden);const pool=[...(o&&!o.hidden?o.querySelectorAll('button'):(sc?sc.querySelectorAll('button'):[]))].filter(e=>e.offsetParent&&!e.disabled);(pool.find(b=>/המשך|Continue|למחנה|camp|OK|הבנתי/.test(b.textContent))||pool[0])&&(pool.find(b=>/המשך|Continue|למחנה|camp|OK|הבנתי/.test(b.textContent))||pool[0]).click()}")
                await pg.wait_for_timeout(800)
            res[tag + '_gear_hub'] = await ev("()=>window.__v31.S.gear.w")
        await win_to_kneel(True, 'fem'); await pick('לחוס|Spare', 'fem')
        await win_to_kneel(False, 'male'); await pick('לקחת|Take all', 'male')
        await win_to_kneel(True, 'fem2'); await pick('להציע|Invite', 'fem2')
        # loss with no gold: the war council
        await ev("()=>{const S=window.__v31.S;S.gold=0;S.progress=2;window.__v31.show('hub')}")
        await ev("()=>{window.__art.startFight();return 1}"); await pg.wait_for_timeout(800)
        for _ in range(5):
            await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}")
            await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(1500); await ev("()=>{const P=window.__art.P;if(P)P.hp=0}")
        found = False
        for _ in range(30):
            await pg.wait_for_timeout(600)
            d = await ev("()=>{const o=document.querySelector('#overlay');if(!o||o.hidden)return null;const bs=[...o.querySelectorAll('button.choice')];if(!bs.some(b=>/190|זהב|gold/.test(b.textContent)&&/אימון|training/i.test(b.textContent)))return {n:bs.length,txt:o.innerText.slice(0,120)};return bs.map(b=>[b.textContent.slice(0,40),b.disabled])}")
            if isinstance(d, list): res['council'] = d; found = True; break
            # click through non-council notices
            if d: res.setdefault('council_path',[]).append(d.get('txt','')[:60]); await ev("()=>{const o=document.querySelector('#overlay');const bs=[...o.querySelectorAll('button.choice')].filter(e=>e.offsetParent&&!e.disabled);const b=bs.pop()||[...o.querySelectorAll('button')].find(e=>e.offsetParent&&!e.disabled);b&&b.click()}")
        await shot('council')
        if found:
            await ev("()=>{const o=document.querySelector('#overlay');const b=[...o.querySelectorAll('button.choice')].find(b=>/אימון|training/i.test(b.textContent));b&&b.click()}")
            await pg.wait_for_timeout(1500); res['council_still_open'] = await ev("()=>{const o=document.querySelector('#overlay');return !!(o&&!o.hidden&&/אימון|training/i.test(o.innerText))}")
        await b.close()
    res['errors'] = errs
    json.dump(res, open(out + '/result.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1)[:6000])

asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3]))
