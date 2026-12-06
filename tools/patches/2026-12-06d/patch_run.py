#!/usr/bin/env python3
"""2026-12-06 run 4. Usage: patch_run.py WORKDIR  (edits WORKDIR/he.html and en.html in place)
1 公 companion/voices stay out of duel/daily/tourney (window.TGX is deleted by the tourney block, the old guard never blocked)
2 序 duel/daily intro: no turn-based label, HUD shows the real-time HP (x1.6, rtInit) from the first frame, pad height reserved
3 女 loss council 敗戦評定 + first real-time tip feminine for Tomoe/a daughter (he text)
4 deckHint luck uses a real minus; '+N 🏆' float hidden over the duel/daily result modal"""
import sys
D=sys.argv[1]
FEM="(()=>{try{return fLead04()}catch(e){return false}})()"
X50="(()=>{const x=document.getElementById('x50exit');return !!(x&&!x.hidden)})()"
INTRO=r"""/* ===== 序 duel/daily intro (2026-12-06d): before real time starts, draw the HP the fight will really have (rtInit x1.6 for x50), so the bars don't jump 96->154; draw-only, fighters untouched ===== */
{const o=hud;hud=function(g){if(!XV||XV.rt||typeof rtXV!=='function'||!P||!E||P.rt||E.rt)return o(g);const keep=[P,E].map(f=>[f,f.maxHp,f.hp,f.hpLag]);try{for(const f of[P,E]){const m0=Math.max(1,f.maxHp),fr=f.hp/m0,fl=(f.hpLag==null?f.hp:f.hpLag)/m0;f.maxHp=Math.round(f.maxHp*1.6);f.hp=f.hp>0?Math.max(1,Math.round(f.maxHp*fr)):f.hp;f.hpLag=Math.round(f.maxHp*fl)}return o(g)}finally{for(const[f,m,h,l]of keep){f.maxHp=m;f.hp=h;f.hpLag=l}}}}
"""
PRE="try{if(typeof rtPadShow==='function'&&typeof rtXV==='function'&&!(RT&&RT.on)){const o06=RT;RT={on:false,mode:'x50',ctl:cfg.ctl.map(c=>c==='ai'?'ai':'h')};try{rtPadShow(true)}finally{RT=o06}const rp=document.getElementById('rtPad');if(rp)rp.classList.add('pre06');sizeArena()}}catch(e){console.warn(e)}"
def common(t,lang):
    R=[]
    R.append(("(window.TGX&&window.TGX.XV)", "(window.TGX&&window.TGX.XV||"+X50+")", 3))
    R.append(("{const o=hud;hud=function(g){o(g);if(!XV||!P||XV.rt)return;", "{const o=hud;hud=function(g){o(g);if(!XV||!P||XV.rt||typeof rtXV==='function')return;",1))
    i=t.index("{const o=hud;hud=function(g){o(g);if(!XV||!P||!E||XV.mode!=='duel')return;")
    j=t.index('{const o=gTi',i); t=t[:j]+INTRO+t[j:]
    R.append(("show('fight');$('#overlay').hidden=true;$('#x50exit').hidden=false;sizeArena();xvPad();", "show('fight');$('#overlay').hidden=true;$('#x50exit').hidden=false;sizeArena();xvPad();"+PRE,1))
    R.append(("NOAUTO=false;$('#x50exit').hidden=true;" if False else "busy=false;$('#x50exit').hidden=true;$('#overlay').hidden=true;NOAUTO=false;", "busy=false;$('#x50exit').hidden=true;$('#overlay').hidden=true;NOAUTO=false;try{const rp=document.getElementById('rtPad');if(rp&&rp.classList.contains('pre06')&&!(RT&&RT.on)&&typeof rtPadShow==='function'){rtPadShow(false);rp.classList.remove('pre06')}}catch(e){}",1))
    R.append(("body:has(#overlay:not([hidden]) .fdeck) .ptsfly{display:none!important}", "body:has(#overlay:not([hidden]) .fdeck) .ptsfly,body:has(#x50exit:not([hidden])):has(#overlay:not([hidden])) .ptsfly{display:none!important}#rtPad.pre06{pointer-events:none;opacity:.6}",1))
    R.append(("弱 מכה קלה (לחץ שוב לקומבו)", "弱 מכה קלה ('+("+FEM+"?'לחצי':'לחץ')+' שוב לקומבו)",1))
    if lang=='he':
        R.append(('<span dir="ltr">${luckScore()}</span>','<span dir="ltr">${(v=>v<0?\'−\'+(-v):v)(luckScore())}</span>',1))
        R.append(("async function c43council(I){","async function c43council(I){const c43F="+FEM+";",1))
        for a,b in [("'קנה להב טוב יותר אצל הנפח'","(c43F?'קני להב טוב יותר אצל הנפח':'קנה להב טוב יותר אצל הנפח')"),
                    ("'חשל נשק ברמה '+G","(c43F?'חשלי נשק ברמה ':'חשל נשק ברמה ')+G"),
                    ("'קנה שריון טוב יותר אצל הנפח'","(c43F?'קני שריון טוב יותר אצל הנפח':'קנה שריון טוב יותר אצל הנפח')"),
                    ("'שדרג שריון וקסדה'","(c43F?'שדרגי שריון וקסדה':'שדרג שריון וקסדה')"),
                    ("'אל תתקוף בלי הפסקה: עצור לרגע והמד מתמלא מעצמו'","(c43F?'אל תתקפי בלי הפסקה: עצרי לרגע והמד מתמלא מעצמו':'אל תתקוף בלי הפסקה: עצור לרגע והמד מתמלא מעצמו')"),
                    ("'התגלגל או הדוף כשהוא מתנופף למכה כבדה'","(c43F?'התגלגלי או הדפי כשהוא מתנופף למכה כבדה':'התגלגל או הדוף כשהוא מתנופף למכה כבדה')"),
                    ('<th></th><th>אתה</th><th>${f.name}</th>',"<th></th><th>${c43F?'את':'אתה'}</th><th>${f.name}</th>"),
                    ("'שנה נשק, שנה חיתוך, שנה שעה, ואז חזור · ספר חמש הטבעות'","'להחליף נשק, להחליף חיתוך, להחליף שעה, ואז לחזור · ספר חמש הטבעות'"),
                    ('margin:0">בחר את הדרך חזרה:</p>',"margin:0\">${c43F?'בחרי':'בחר'} את הדרך חזרה:</p>")]:
            R.append((a,b,1))
    else:
        R.append(('<b>Luck ${luckScore()}</b>','<b>Luck ${(v=>v<0?\'−\'+(-v):v)(luckScore())}</b>',1))
    for a,b,n in R:
        c=t.count(a); assert c==n,(lang,a[:60],c)
        t=t.replace(a,b)
    return t
for lang in ('he','en'):
    p=f'{D}/{lang}.html'; t=open(p).read(); t=common(t,lang); open(p,'w').write(t); print(lang,'ok')
