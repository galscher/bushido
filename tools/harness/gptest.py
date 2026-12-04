"""2026-12-04e: 元服/裳着 heir coming-of-age scene. usage: gptest.py <port> <he|en> <outdir>
Cases: son/male lord (VN), daughter/male lord (cards), son/Tomoe (reduced motion -> cards), daughter/female heir-lord (VN),
and guards (autopilot, daily/duel XV, tampered save) where the scene must wait, then play once when released.
Checks: plays once, gendered text, S unchanged except gpq/gp/vn.f.gp, no page errors."""
import sys, asyncio, json, os
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
VIS = "(s)=>{const e=document.querySelector(s);return !!(e&&!e.hidden&&e.offsetParent!==null)}"
ONB = open(H + '/run.py').read().split('clicked=await ev("""')[1].split('""")')[0]
SCENE = """()=>{const v=document.querySelector('#stVN');if(v&&v.offsetParent!==null)return 'VN|'+v.innerText;
 const o=document.querySelector('#overlay');if(o&&!o.hidden&&/元服|裳着/.test(o.innerText))return 'CARD|'+o.innerText;return ''}"""
SNAP = """()=>{const S=window.__v31.S;const c=JSON.parse(JSON.stringify(S));delete c.gpq;delete c.gp;delete c._seq;delete c._at;delete c.idle;if(c.vn&&c.vn.f)delete c.vn.f.gp;return JSON.stringify(c)}"""
DIFF = """(a)=>{const S=window.__v31.S;const c=JSON.parse(JSON.stringify(S));delete c.gpq;delete c.gp;delete c._seq;delete c._at;delete c.idle;if(c.vn&&c.vn.f)delete c.vn.f.gp;const b=JSON.parse(a),out=[];
 const walk=(x,y,p)=>{if(JSON.stringify(x)===JSON.stringify(y))return;if(x&&y&&typeof x==='object'&&typeof y==='object'){for(const k of new Set([...Object.keys(x),...Object.keys(y)]))walk(x[k],y[k],p+'.'+k);return}out.push(p+': '+JSON.stringify(x)+' -> '+JSON.stringify(y))};walk(b,c,'S');return out}"""
# expected substrings per case and language
EXP = {
 'son_m':   {'he': ['התקרב.', 'אני קושר לך את האֶבּוֹשִי', 'אדוני', 'רשום בספר הבית כבוגר', 'המילה של האב'], 'en': ['eboshi', 'my lord', 'grown man', 'father’s word']},
 'dau_m':   {'he': ['התקרבי', 'אני קושר לך את המוֹ', 'אדוני', 'רשומה בספר הבית כבוגרת', 'דעי'], 'en': ['the mo on you', 'my lord', 'grown woman', 'short blade']},
 'son_tom': {'he': ['התקרב.', 'אני קושרת לך את האֶבּוֹשִי', 'גבירתי', 'המילה של האם', 'דע '], 'en': ['eboshi', 'my lady', 'mother’s word', 'grown man']},
 'dau_heirF': {'he': ['התקרבי', 'אני קושרת לך את המוֹ', 'גבירתי', 'רשומה בספר הבית כבוגרת'], 'en': ['the mo on you', 'my lady', 'grown woman']},
}
BAD = {'son_m': {'he': ['גבירתי', 'קושרת', 'התקרבי'], 'en': ['my lady']}, 'dau_m': {'he': ['גבירתי', 'קושרת', 'רשום בספר'], 'en': ['my lady', 'grown man']},
       'son_tom': {'he': ['אדוני', 'אני קושר ', 'התקרבי'], 'en': ['my lord', 'father’s word']}, 'dau_heirF': {'he': ['אדוני', 'אני קושר '], 'en': ['my lord']}}
async def run_case(b, port, lang, out, case, hero, female, clips, rm, gen2f, pick, guards, gift, errs):
    c = await b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce' if rm else 'no-preference')
    await c.add_init_script(path=H + '/mock.js')
    await c.add_init_script(f"try{{localStorage.setItem('bushido-lang','{lang}');localStorage.setItem('bushido-clips','0')}}catch(e){{}}")
    pg = await c.new_page(); E0 = len(errs)
    pg.on('pageerror', lambda e: errs.append(f'{case} PE ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append(f'{case} CE ' + m.text[:200]) if m.type == 'error' and 'ERR_TUNNEL' not in m.text and 'Failed to load' not in m.text else (errs.append(f'{case} W ' + m.text[:200]) if '元服' in m.text else None))
    async def ev(js, arg=None):
        try: return await asyncio.wait_for(pg.evaluate(js, arg), 12)
        except Exception as e: errs.append(f'{case} EVERR ' + js[:60] + ' ' + str(e)[:150]); return None
    r = {'case': case}
    await pg.goto(f'http://localhost:{port}/{lang}.html?dbg=1'); await pg.wait_for_timeout(3000)
    await ev("document.getElementById('btnNew').click()"); await pg.wait_for_timeout(1200)
    for i in range(80):
        if await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
        await ev(ONB); await pg.wait_for_timeout(700)
    setup = f"""()=>{{const S=window.__v31.S,ev=window.__km.ev;S.hero={hero};S.name=ev('HEROES')[{hero}].name;S.clan.spouse=null;
      if({1 if gen2f else 0}){{S.clan.gen=2;S.look=Object.assign({{}},S.look||{{}},{{female:true}});S.name={'"Kikuhime"' if lang=='en' else '"קיקוהימה"'};}}
      const st={{}};for(const k in S.stats)st[k]=Math.max(3,Math.round(S.stats[k]*.45+2));const h={{name:{('"Tsubaki"' if female else '"Nobutada"') if lang=='en' else ('"צובקי"' if female else '"נובוטאדה"')},female:{'true' if female else 'false'},age:ev('ADULT')-1,stats:st,look:ev('heirLook({'true' if female else 'false'})')}};
      const gf={json.dumps(gift)};if(gf[0])h.gift=gf[0];if(gf[1])h.giftK=gf[1];
      if(S.vn&&S.vn.seen){{S.vn.seen.heir=1;S.vn.q=(S.vn.q||[]).filter(q=>q[0]!=='heir')}}S.clan.heirs=[h];delete S.gpq;delete S.gp;window.__v31.save&&window.__v31.save();localStorage.setItem('bushido-clips','{clips}');window.__v31.show('hub');return h.name}}"""
    r['heir'] = await ev(setup)
    if guards:
        await ev("()=>{window.__v31.S.autoFight=0;window.__v31.S.auto=1}")
    await ev("()=>window.__kura.dayTick([])")
    r['gpq'] = await ev("()=>window.__v31.S.gpq")
    snap = await ev(SNAP)
    if guards:
        r['guards'] = {}
        for g, on, off in (('autopilot', "()=>{}", "()=>{window.__v31.S.auto=0;window.__v31.S.autoFight=0}"),
                           ('xv', "()=>{window.__km.ev('XV={t0:0,turn:0}')}", "()=>{window.__km.ev('XV=null')}"),
                           ('tampered', "()=>{window.__v31.S._t=1}", "()=>{delete window.__v31.S._t}")):
            await ev(on); seen = False
            for k in range(9):
                await pg.wait_for_timeout(1000)
                if await ev(SCENE): seen = True
            await ev(off); r['guards'][g] = 'FIRED (bad)' if seen else 'waited'
            await ev("()=>{window.__v31.show('hub')}")
        snap = await ev(SNAP)
    lines, shot, count, mode = [], None, 0, None
    for k in range(90):
        await pg.wait_for_timeout(500)
        t = await ev(SCENE) or ''
        if not t:
            if lines and k > 10 and await ev(VIS, '#scr-hub') and not await ev(VIS, '#overlay'): break
            continue
        if not shot:
            shot = f'{out}/gp_{lang}_{case}.png'; await pg.wait_for_timeout(900); await pg.screenshot(path=shot); count += 1
            t = await ev(SCENE) or t
        mode = mode or t.split('|')[0]
        if t.startswith('VN|'):
            await ev("()=>{const v=document.querySelector('#stVN');if(!v)return;const ff=v.querySelector('.stTap');ff&&ff.click()}")  # finish typing
            await pg.wait_for_timeout(150)
            cur = await ev("()=>{const v=document.querySelector('#stVN');return v?(v.querySelector('.stName').textContent+': '+v.querySelector('.stTxt').textContent):''}")
            if cur and (not lines or lines[-1] != cur): lines.append(cur)
            if cur and cur.startswith(r['heir'] + ':') and not r.get('heirshot'):
                r['heirshot'] = f'{out}/gp_{lang}_{case}_heir.png'; await pg.screenshot(path=r['heirshot'])
            chs = await ev("()=>{const c=document.querySelector('#stVN .stChs');return c&&!c.hidden?[...c.querySelectorAll('button')].map(b=>b.textContent):null}")
            if chs:
                r['options'] = chs
                await pg.screenshot(path=f'{out}/gp_{lang}_{case}_choice.png')
                await ev(f"()=>{{document.querySelectorAll('#stVN .stChs button')[{0 if pick=='yu' else 1}].click()}}")
            else:
                await ev("()=>{const v=document.querySelector('#stVN');v&&v.querySelector('.stTap').click()}")
        else:
            body = t[5:]
            if not lines or lines[-1] != body: lines.append(body)
            btns = await ev("()=>[...document.querySelectorAll('#overlay button')].filter(b=>b.offsetParent).map(b=>b.textContent.trim())") or []
            if len(btns) >= 2 and ('勇' in ''.join(btns)):
                r['options'] = btns
                await ev(f"()=>{{const b=[...document.querySelectorAll('#overlay button')].filter(b=>b.offsetParent&&/{'勇' if pick=='yu' else '仁'}/.test(b.textContent))[0];b&&b.click()}}")
            else:
                await ev("()=>{const b=[...document.querySelectorAll('#overlay button')].filter(b=>b.offsetParent)[0];b&&b.click()}")
            await pg.wait_for_timeout(500)
    r['text'] = '\n'.join(lines)
    r['mode'] = mode
    r['shot'] = shot
    r['after'] = await ev("()=>({gpq:window.__v31.S.gpq||null,gp:window.__v31.S.gp||null,vnf:(window.__v31.S.vn&&window.__v31.S.vn.f&&window.__v31.S.vn.f.gp)||null})")
    r['diff'] = await ev(DIFF, snap)
    # it must not play again
    again = False
    for k in range(6):
        await pg.wait_for_timeout(1000)
        if await ev(SCENE): again = True
    r['replayed'] = again
    full = r['text']
    r['missing'] = [s for s in EXP[case][lang] if s not in full]
    r['wrong'] = [s for s in BAD[case][lang] if s in full]
    r['ok'] = bool(full) and not r['missing'] and not r['wrong'] and not again and r['after']['gp'] == {r['heir']: pick} and not r['after']['gpq'] and not r['diff'] \
        and r['gpq'] == [r['heir']] and all(v == 'waited' for v in (r.get('guards') or {}).values()) and len(errs) == E0
    await c.close()
    return r
async def main(port, lang, out):
    os.makedirs(out, exist_ok=True); errs = []; res = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # case, hero, female, clips, reduced motion, female heir-lord, pick, guards, (gift, giftK)
        for a in (('son_m', 0, False, 1, False, False, 'yu', True, [None, None]),
                  ('dau_m', 0, True, 0, False, False, 'jin', False, ['frail', 'agi']),
                  ('son_tom', 2, False, 1, True, False, 'jin', False, ['rare', None]),
                  ('dau_heirF', 0, True, 1, False, True, 'yu', False, ['gifted', 'cha'])):
            r = await run_case(b, port, lang, out, *a, errs); res.append(r)
            print(r['case'], 'OK' if r['ok'] else 'FAIL', r.get('guards', ''), 'missing', r['missing'], 'wrong', r['wrong'], 'diff', r['diff'][:5] if r['diff'] else r['diff'], 'after', r['after'], 'replayed', r['replayed'], flush=True)
        await b.close()
    json.dump({'cases': res, 'errors': errs}, open(out + '/gp_result.json', 'w'), ensure_ascii=False, indent=1)
    print('errors', errs[:20]); print('ALL OK' if all(r['ok'] for r in res) and not [e for e in errs if ' PE ' in e or ' CE ' in e] else 'SOME FAILED')
asyncio.run(main(*sys.argv[1:]))
