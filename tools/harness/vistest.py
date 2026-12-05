"""訪 test (2026-12-05e): visitors greet by relationship, retainers speak, rival card gendered, #helpFab hidden on result.
usage: vistest.py <port> <he|en> <hero idx> <outdir>
Needs a TEST copy with this line before v31Init();initTitle(); (never in the published build):
window.__vt={runEnc:id=>runEnc(id),ENC:()=>ENC,CAST:()=>CAST,renderCourt:()=>renderCourt(),renderClan:()=>renderClan(),show:s=>show(s),rivalBlock:()=>rivalBlock(),myWk:()=>myWk(),RK:()=>RK(),relOf:i=>relOf(i)};"""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H = '/home/claude/bushido/tools/harness'
VIS = "(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB = open(H + '/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
async def main(port, lang, hero, out):
    os.makedirs(out, exist_ok=True); errs = []; res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(); c = await b.new_context(viewport={'width': 360, 'height': 740}, device_scale_factor=2)
        await c.add_init_script(path=H + '/mock.js')
        await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0');localStorage.setItem('bushido-xvhelp',JSON.stringify({{duel:1,daily:1,tourney:1}}))}}catch(e){{}}")
        pg = await c.new_page(); pg.on('pageerror', lambda e: errs.append('PE ' + str(e)))
        async def ev(js, arg=None):
            try: return await asyncio.wait_for(pg.evaluate(js, arg), 12)
            except Exception as e: errs.append('EV ' + js[:50] + str(e)[:160]); return None
        await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1'); await pg.wait_for_timeout(3000)
        await ev("document.getElementById('btnNew').click()"); await pg.wait_for_timeout(1200)
        for i in range(80):
            if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
            await ev(ONB); await pg.wait_for_timeout(700)
        await ev(f"()=>{{const S=window.__v31.S;S.hero={hero};S.auto=false;S.autoFight=false;S.rival=null;const r=window.__v31.RV();r.h={hero}===6?2:6;r.prov=1;r.won=1;r.lost=1;window.__v31.save()}}")
        # visitors: one female, one male cast member, first meeting then again
        cast = await ev("()=>{const C=window.__vt.CAST(),E=window.__vt.ENC();const f=E.find(e=>C[e.who]&&C[e.who].L&&C[e.who].L.fem),m=E.find(e=>C[e.who]&&!(C[e.who].L&&C[e.who].L.fem));return [f&&f.id,m&&m.id,f&&f.who,m&&m.who]}")
        res['cast'] = cast; res['enc'] = []
        for k, eid in enumerate([cast[0], cast[1], cast[0]]):
            if not eid: continue
            await ev(f"()=>{{window.__vt.runEnc('{eid}');return 1}}")
            txt = None
            for t in range(30):
                await pg.wait_for_timeout(300)
                txt = await ev("()=>{const o=document.querySelector('#overlay');const h=document.querySelector('#ovCard .visHi');return o&&!o.hidden&&h?document.querySelector('#ovCard').innerText:null}")
                if txt: break
            await pg.screenshot(path=f'{out}/enc{k}.png'); res['enc'].append(txt and txt[:400])
            for t in range(25):
                if not await ev("()=>!document.querySelector('#overlay').hidden"): break
                await ev(ONB); await ev("()=>{const c=[...document.querySelectorAll('.fcard')].find(e=>e.offsetParent);c&&c.click()}"); await pg.wait_for_timeout(700)
        # court: rival card + labels
        await ev("()=>{window.__vt.show('court');window.__vt.renderCourt();return 1}"); await pg.wait_for_timeout(800)
        res['rivalcard'] = await ev("()=>{const e=document.querySelector('.rivalcard');return e&&e.innerText}")
        res['labels'] = await ev("()=>[...document.querySelectorAll('#coBody .cmember')].slice(0,12).map(b=>{const cv=b.querySelector('canvas[data-cast]'),l=b.querySelector('.rel-lbl');return (cv&&cv.dataset.cast)+':'+(l&&l.textContent)})")
        await pg.screenshot(path=f'{out}/court.png')
        # clan hall retainers
        await ev("()=>{const S=window.__v31.S,H=window.__v31.HEROES||[];const wk=window.__vt.myWk();S.clan.ret.push({name:'Kato Kiyoshi',level:4,look:S.look||{},wk,loyal:88,kills:12},{name:'Ochiyo',level:3,look:Object.assign({},S.look||{},{female:1}),wk,loyal:20});window.__vt.show('clan');window.__vt.renderClan();return 1}")
        await pg.wait_for_timeout(800)
        res['ret'] = await ev("()=>[...document.querySelectorAll('.retSay')].map(e=>e.textContent)")
        await ev("()=>{const e=document.querySelector('.retSay');e&&e.scrollIntoView({block:'center'})}"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{out}/clan.png')
        await b.close()
    res['errors'] = errs; json.dump(res, open(out + '/result.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False, indent=1))
asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]))
