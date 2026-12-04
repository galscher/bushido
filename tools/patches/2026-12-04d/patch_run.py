#!/usr/bin/env python3
"""2026-12-04d run: bugs (kyo parent gender, heir VN face, autopilot after summit, lineage plurals), gender pass
(aftercare, Naotora's admiration, VN fem/who, heir birth), resolution (crit caption, true-size caption, boss camera cap,
pixel guard on the 2-px art grid, HUD gear line, kneel portrait), 敗 the first defeat. Usage: patch_run.py <dir with he.html en.html>"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
def rep(t, old, new, n=1, tag=''):
    c = t.count(old)
    assert c == n, f'{tag}: expected {n}, found {c}: {old[:70]!r}'
    return t.replace(old, new)
def patch(t, lang):
    he = lang == 'he'
    # 1 kyo scene: the parent who handed over the house is the last lineage record, not HEROES[S.hero]
    t = rep(t, "const G0=(m,f)=>{try{return HEROES[S.hero].female?f:m}catch(e){return m}};",
            "const G0=(m,f)=>{try{const r=(S.lineage||[]).slice(-1)[0];if(r&&r.fem!=null)return r.fem?f:m;return HEROES[S.hero].female?f:m}catch(e){return m}};", tag='G0')
    # 2 kmWho: after a succession S.look is the heir's; never resolve it to the founder's painting
    t = rep(t, "if(!id&&S&&S.look&&look===S.look&&HEROES[S.hero]&&ART[HEROES[S.hero].id])id=HEROES[S.hero].id",
            "if(!id&&S&&S.look&&look===S.look&&!(((S.clan&&S.clan.gen)|0)>1)&&HEROES[S.hero]&&ART[HEROES[S.hero].id])id=HEROES[S.hero].id", tag='kmWho')
    # 3 autopilot: the rank-100 summit modal cleared the countdown and never re-armed it
    t = rep(t, "S.endless=1;S.overseas=S.overseas||'rule';save();return}if(S.level>=MAXLV)return;",
            "S.endless=1;S.overseas=S.overseas||'rule';save();try{if(S.autoFight&&!(AUTOCD>0))autoNext()}catch(e){}return}if(S.level>=MAXLV)return;", tag='summit')
    # 4 lineage plurals
    t = rep(t, "`השושלת שלך: ${L.length+1} דורות.", "`השושלת שלך: ${L.length?(L.length+1)+' דורות':'דור אחד'}.", tag='gen he')
    t = rep(t, "`Your line: ${L.length+1} generations.", "`Your line: ${L.length+1} generation${L.length?'s':''}.", tag='gen en')
    t = rep(t, "${x.wins} ${TX('ניצחונות','wins')} · ${x.prov} ${TX('מחוזות','provinces')}",
            "${x.wins==1?TX('ניצחון אחד','1 win'):x.wins+' '+TX('ניצחונות','wins')} · ${x.prov==1?TX('מחוז אחד','1 province'):x.prov+' '+TX('מחוזות','provinces')}", tag='row')
    # 5 aftercare + admiration: Tomoe / a daughter who inherited is "my lady"
    FL = "const G=(m,f)=>{try{return((((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)?!!S.look.female:!!HEROES[S.hero].female)?f:m}catch(e){return m}};"
    t = rep(t, "async function aftercare(won){if(!(won?P.hp<P.maxHp*.35:true))return;", "async function aftercare(won){if(!(won?P.hp<P.maxHp*.35:true))return;" + FL, tag='ac')
    if he:
        t = rep(t, "${won?'זה היה קרב קשה, אדוני':'גם הגדולים נופלים, אדוני'}", "${won?'זה היה קרב קשה, ':'גם הגדולים נופלים, '}${G('אדוני','גבירתי')}", tag='ac1')
        t = rep(t, "label:'קום רענן'}", "label:G('קום רענן','קומי רעננה')}", tag='ac2')
        t = rep(t, "'היריב התחמק יותר מדי. חזק את ההתקפה.'", "'היריב התחמק יותר מדי. '+G('חזק','חזקי')+' את ההתקפה.'", tag='ac3')
        t = rep(t, "'היית טוב. תתחיל בקידה, הקי שתקבל יכריע.'", "G('היית טוב. תתחיל בקידה, הקי שתקבל יכריע.','היית טובה. תתחילי בקידה, הקי שתקבלי יכריע.')", tag='ac4')
        t = rep(t, "label:'הודה לה'}", "label:G('הודה לה','הודי לה')}", tag='ac5')
        t = rep(t, "['אני כאן בשבילך, אדוני.'", "['אני כאן בשבילך, {אדוני|גבירתי}.'", tag='adm1')
        t = rep(t, "'לא ראיתי לוחם כמוך מאז ימי אבי.'", "'לא ראיתי {לוחם|לוחמת} כמוך מאז ימי אבי.'", tag='adm2')
        t = rep(t, "'אדוני, השם שלך כבר נלחש בכל טירה ביפן.'", "'{אדוני|גבירתי}, השם שלך כבר נלחש בכל טירה ביפן.'", tag='adm3')
    else:
        t = rep(t, "${won?'That was a hard fight, my lord':'Even the great fall, my lord'}", "${won?'That was a hard fight, ':'Even the great fall, '}${G('my lord','my lady')}", tag='ac1')
        t = rep(t, "'I’m here for you, my lord.'", "'I’m here for you, {my lord|my lady}.'", tag='adm1')
        t = rep(t, "'My lord, your name is already whispered in every castle in Japan.'", "'{My lord|My lady}, your name is already whispered in every castle in Japan.'", tag='adm3')
    t = rep(t, "return{lvl:t[1],line:t[2][Math.floor(Math.random()*t[2].length)]}}",
            "let f=false;try{f=(((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)?!!S.look.female:!!HEROES[S.hero].female}catch(e){}return{lvl:t[1],line:t[2][Math.floor(Math.random()*t[2].length)].replace(/\\{([^|}]*)\\|([^}]*)\\}/g,(_,m,w)=>f?w:m)}}", tag='admL')
    # 6 VN (物語絵): the head of the house after a succession: gender and face
    t = rep(t, "const fem=()=>{const h=hero();return !!(h&&h.female)};",
            "const fem=()=>{try{if(typeof fLead04==='function')return fLead04()}catch(e){}const h=hero();return !!(h&&h.female)};", tag='vnfem')
    t = rep(t, "if(k==='H'){const h=hero();return{n:nm(),art:h&&h.id}}",
            "if(k==='H'){if(((S&&S.clan&&S.clan.gen)|0)>1&&S.look)return{n:nm(),look:S.look,key:'heir-'+S.name};const h=hero();return{n:nm(),art:h&&h.id}}", tag='vnwho')
    t = rep(t, "want('heir',{hn:h&&h.name||''})", "want('heir',{hn:h&&h.name||'',hf:!!(h&&h.female)})", tag='hf')
    t = rep(t, "${lord()}. בריא, רועש, וכבר לא מתרשם מאף אחד.`", "${lord()}. ${x.hf?'בריאה, רועשת, וכבר לא מתרשמת מאף אחד.':'בריא, רועש, וכבר לא מתרשם מאף אחד.'}`", tag='heirb')
    t = rep(t, "['H','אם כך, יצא דומה לי.','Takes after me, then.']", "['H',x.hf?'אם כך, יצאה דומה לי.':'אם כך, יצא דומה לי.','Takes after me, then.']", tag='heirb2')
    # 7 resolution: the crit caption ran ~700px wide across the HUD; the full sentence stays in the log
    if he:
        t = rep(t, "floatText(d.x,GROUND-330,'מכה קריטית: מד המחץ ירד, הלוחם נחלש','#c79bff',20)", "floatText(d.x,GROUND-330,'קריטית! נחלש','#c79bff',20)", tag='crit')
    else:
        t = rep(t, "floatText(d.x,GROUND-330,'Critical hit: the strike gauge drops, the warrior weakens','#c79bff',20)", "floatText(d.x,GROUND-330,'Critical! Weakened','#c79bff',20)", tag='crit')
    # 8 the "True size" caption sat on the boss's face: put it over the hero
    t = rep(t, "floatText(E.x,GROUND-(E.giant?470:330),TX(gi('measure-tape')+' גודל אמיתי'", "floatText(P.x,GROUND-250,TX(gi('measure-tape')+' גודל אמיתי'", tag='tsize')
    # 9 boss camera: big foes' heads went under the HUD (zoom 1.3 reveal, 1.5 close, 1.2 K.O.); cap the zoom for them
    t = rep(t, "CAM.z+=(tz-CAM.z)*ck;CAM.x+=(tcx-CAM.x)*ck;\n let vh=H/CAM.z",
            "try{if(E&&(E.giant||E.tier==='boss'||E.tier==='mini'||((E.look&&E.look.scale)||1)>1.15))tz=Math.min(tz,E.giant?1:1.12)}catch(_){}\n CAM.z+=(tz-CAM.z)*ck;CAM.x+=(tcx-CAM.x)*ck;\n let vh=H/CAM.z", tag='cam')
    # 10 pixel-scale guard: art/*.webp is on a 2-px grid, so 1.5x (3 device px per art pixel) is whole; keep it crisp
    t = rep(t, "k=(cv?Math.max(r.width/nw,r.height/nh):r.width/nw)*d,ok=k>=.995&&Math.abs(k-Math.round(k))<.012;",
            "k=(cv?Math.max(r.width/nw,r.height/nh):r.width/nw)*d,gq=(el.tagName==='IMG'&&/\\/art\\/[^/]+\\.webp/.test(el.src))?2:1,ok=k*gq>=.995&&Math.abs(k*gq-Math.round(k*gq))<.012*gq;", tag='pxg')
    # 11 敗 the first defeat (end of file)
    blk = open(H + '/fd_block.js').read()
    t = rep(t, "/* ===== end 2026-12-04c ===== */\n", "/* ===== end 2026-12-04c ===== */\n" + blk, tag='blk')
    return t
if __name__ == '__main__':
    d = sys.argv[1]
    for lang in ('he', 'en'):
        p = f'{d}/{lang}.html'; t = open(p).read(); t = patch(t, lang); open(p, 'w').write(t); print('patched', p)
