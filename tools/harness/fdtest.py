"""2026-12-04d: 敗 first-defeat scene + aftercare gender. usage: fdtest.py <port> <he|en> <outdir> <clips 0|1> <hero idx>"""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
VIS = "(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB = open(H + '/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
async def main(port, lang, out, clips, hero):
    os.makedirs(out, exist_ok=True); errs = []; res = {'seen': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(); c = await b.new_context(viewport={'width': 390, 'height': 844})
        await c.add_init_script(path=H + '/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
        pg = await c.new_page()
        pg.on('pageerror', lambda e: errs.append('PE ' + str(e) + ' | ' + (e.stack or '')[:300]))
        pg.on('console', lambda m: errs.append('CE ' + m.text[:200]) if m.type in ('error','warning') and 'ERR_TUNNEL' not in m.text and 'Failed to load' not in m.text and 'willReadFrequently' not in m.text else None)
        async def ev(js, arg=None):
            try: return await asyncio.wait_for(pg.evaluate(js, arg), 12)
            except Exception as e: errs.append('EVERR ' + js[:60] + ' ' + str(e)[:150]); return None
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1'); await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()"); await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
            await ev(ONB); await pg.wait_for_timeout(700)
        await ev(f"()=>{{const S=window.__v31.S;S.hero={hero};S.wins=2;S.gold=500;S.progress=2;S.lossStreak=0;delete S.fd1;window.__v31.save&&window.__v31.save();localStorage.setItem('bushido-clips','{clips}');window.__v31.show('hub')}}")
        for n in range(2):
            await pg.wait_for_timeout(1500); await ev("()=>{window.__art.startFight();return 1}"); await pg.wait_for_timeout(1500)
            for _ in range(6):
                await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click();const o=document.querySelector('#overlay');if(o&&!o.hidden){const b=[...o.querySelectorAll('button.choice,button')].find(e=>e.offsetParent);b&&b.click()}}")
                await pg.wait_for_timeout(700)
            await pg.wait_for_timeout(1500); await ev("()=>{const P=window.__art.P;if(P)P.hp=0}")
            got = None
            for k in range(60):
                await pg.wait_for_timeout(500)
                t = await ev("()=>{const v=document.querySelector('#stVN');if(v&&v.offsetParent!==null)return 'VN:'+v.innerText;const o=document.querySelector('#overlay');return o&&!o.hidden?o.innerText:''}") or ''
                if 'ההפסד הראשון' in t or 'first defeat' in t.lower():
                    got = t; await pg.screenshot(path=f'{out}/fd{n}_{k}.png')
                    # tap through VN or click button
                    await ev("()=>{const v=document.querySelector('#stVN');if(v&&v.offsetParent!==null){v.click();const b=[...v.querySelectorAll('button')].find(e=>e.offsetParent);b&&b.click();return}const o=document.querySelector('#overlay');const b=[...o.querySelectorAll('button')].find(e=>e.offsetParent&&/להמשיך|go on/.test(e.textContent));b&&b.click()}")
                    continue
                if t and not t.startswith('VN'):
                    if 'נאוטורה' in t or 'Naotora' in t: res.setdefault('aftercare', t[:300]); await pg.screenshot(path=f'{out}/ac{n}.png')
                    await ev("()=>{const o=document.querySelector('#overlay');const bs=[...o.querySelectorAll('button')].filter(e=>e.offsetParent&&!e.disabled);const b=bs.find(e=>/אין זמן|No time|המשך|Continue|למחנה|camp/.test(e.textContent))||bs[0];b&&b.click()}")
                if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay') and k > 6: break
            res['seen'].append(got and got[:900])
            res[f'state{n}'] = await ev("()=>({fd1:window.__v31.S.fd1,ls:window.__v31.S.lossStreak,gold:window.__v31.S.gold})")
        await pg.screenshot(path=f'{out}/end.png'); await b.close()
    res['errors'] = errs
    json.dump(res, open(out + '/result.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])
asyncio.run(main(*sys.argv[1:]))
