#!/usr/bin/env python3
"""2026-12-06 run 5. Usage: patch_run.py DIR  (patches DIR/he.html and DIR/en.html in place; every anchor must occur once)."""
import sys
D=sys.argv[1]
def rep(t,a,b,f):
    assert t.count(a)==1,(f,a[:70],t.count(a));return t.replace(a,b)
# --- 序 campaign intro: dimmed inert pad from the first frame; 倒 K.O. hold camera; log keeps 2 lines ---
ENDF="{const o=endFight;endFight=async function(win){if(RT&&RT.on){RT.done=true;rtStop()}return o.apply(this,arguments)}}\n"
PRE=r"""/* 序 2026-12-06e campaign fight intro: the real-time pad is laid out (dimmed, inert: #rtPad.pre06) from the first frame of the walk-in,
   so the lower half is not empty for ~5 s and the arena does not shrink when the fight begins. Same conditions as the rtStart hook above,
   minus !busy. rtStart's rtPadShow(true) rebuilds the pad and its className drops pre06. RT is restored. Layout only. */
function rtPreOff07(){try{const rp=$('#rtPad');if(rp&&rp.classList.contains('pre06')&&!(RT&&RT.on)&&!(FF&&FF.x50)){rtPadShow(false);rp.classList.remove('pre06')}}catch(e){}}
function rtPre07(){try{if(RT&&RT.on)return;const fs=$('#scr-fight'),rp0=$('#rtPad');
 const ok=P&&E&&busy&&!fightOver&&fs&&!fs.hidden&&!(FF&&(FF.x50||FF.war))&&P.hp>0&&E.hp>0;
 if(!ok){rtPreOff07();return}
 if(rp0&&!rp0.hidden)return;
 const o07=RT;RT={on:false,mode:'camp',ctl:['h','ai']};try{rtPadShow(true)}finally{RT=o07}
 const rp=$('#rtPad');if(rp)rp.classList.add('pre06');sizeArena()}catch(e){console.warn('rt pre07',e)}}
{const o=refreshPad;refreshPad=function(){const r=o.apply(this,arguments);rtPre07();return r}}
{const o=endFight;endFight=async function(win){rtPreOff07();return o.apply(this,arguments)}}
"""
KOA='/* every bout opens with the camera pushing in on 勝負 */'
KO=r"""/* 倒 2026-12-06e K.O. hold: once a fighter lies dead the camera keeps the whole fallen body in frame (anchor L.x, not the drawn L._dx that follows the camera, plus its length L._koExt), with as much of the winner as still fits; a cut instead of a pan under reduced motion. Camera only. */
{const o=window.__camOv;window.__camOv=function(dt){let r=null;try{r=o?o(dt):null}catch(e){r=null}
 try{if(!fightOver||!P||!E||cutin||superOn)return r;const L=(E.dead||E.hp<=0)&&P.hp>0?E:(P.dead||P.hp<=0)&&E.hp>0?P:null;if(!L||!(L._koExt>40))return r;
  const Wn=L===P?E:P,end=L.x-(L.facing||1)*L._koExt,b0=Math.min(L.x,end)-40,b1=Math.max(L.x,end)+40,w0=Math.min(b0,Wn.x-70),w1=Math.max(b1,Wn.x+70),asp=cv.width/cv.height,fit=s=>Math.max(1,H*asp/Math.max(120,s)),vwAt=z=>Math.min(W,H/z*asp);
  let z=Math.min(r?r[0]:1.2,fit(w1-w0)),x=(w0+w1)/2;
  if(w1-w0>vwAt(z)){z=Math.min(z,fit(b1-b0));const bc=(b0+b1)/2;x=bc+Math.sign(Wn.x-bc)*Math.max(0,(vwAt(z)-(b1-b0))/2)}
  const rm=!!(FXB.anmRM&&FXB.anmRM()),k=rm?1:Math.max(r?r[2]:0,Math.min(1,dt*.004));return[z,x,k]}catch(e){return r}}}
"""
COMMON=[
 (ENDF,ENDF+PRE),
 (KOA,KO+KOA),
 ('sh=(r-l>mx-mn)?((mn+mx)/2-(l+r)/2):mx-r',"sh=(r-l>mx-mn)?(kq[1]>-1e8?mx-r:kq[0]<1e8?mn-l:((mn+mx)/2-(l+r)/2))/* 倒 a fallen body longer than the frame keeps its head end in view */:mx-r"),
 ("try{if(ART_Q.length<2||(f!==P&&f!==E))return sh;","try{if(ART_Q.length<2||(f!==P&&f!==E))return sh;if(fightOver&&(P.dead||E.dead||P.hp<=0||E.hp<=0))return sh;/* 倒 the victor may stand over the body */"),
 # log keeps room for its two lines, so the arena does not jump 17 px each time the log wraps
 ('html body #scr-fight:not([hidden]) #log{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;min-height:0;','html body #scr-fight:not([hidden]) #log{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;min-height:LOGMIN;'),
 # no camp toasts over a duel/daily/tourney (they were replayed over 勝負 and dropped after 7 s anyway)
 ('if(fs0&&performance.now()-fs0<2600)return true;',"if(fs0&&performance.now()-fs0<2600)return true;if(vis(document.getElementById('x50exit')))return true;"),
 # HUD name cut at a word boundary: drop trailing filler words and show an ellipsis
 ("while(base.length>1){base.pop();s=base.join(' ')+star;","while(base.length>1){base.pop();while(base.length>1&&/^(the|of|in|a|an|no|on|at|and|from)$/i.test(base[base.length-1]))base.pop();s=base.join(' ')+'…'+star;"),
 # neutral Hebrew duel exit buttons
 ("label:TX('כן, צא','Yes, leave')","label:TX('כן, לצאת','Yes, leave')"),
 ("label:TX('המשך לשחק','Keep playing')","label:TX('להמשיך לשחק','Keep playing')"),
 ("label:T('כן, צא','Yes, leave')},{key:'n',label:T('המשך לשחק','Keep playing')","label:T('כן, לצאת','Yes, leave')},{key:'n',label:T('להמשיך לשחק','Keep playing')"),
]
HE=[
 ('<dt>מזל</dt><dd style="color:${luckScore()>=0?\'#9fd08a\':\'#ff8a7a\'}">${luckScore()} ·','<dt>מזל</dt><dd style="color:${luckScore()>=0?\'#9fd08a\':\'#ff8a7a\'}"><bdi dir="ltr">${(v=>v<0?\'−\'+(-v):v)(luckScore())}</bdi> ·'),
 ('אל תחזור על אותה מכה שלוש פעמים. יריב שראה','לא לחזור על אותה מכה שלוש פעמים. יריב שראה'),
 ('כשהקי של היריב מתמלא, חסום. כך','כשהקי של היריב מתמלא, לחסום. כך'),
 ('נסיגה כשאתה בריא נותנת ליריב את הקצב. עמוד, חסום, והכה כשהוא מתרוקן','נסיגה בזמן שהגוף בריא נותנת ליריב את הקצב. לעמוד, לחסום, ולהכות כשהוא מתרוקן'),
 ('חזק ציוד או קח קרב הצלה, וחזור כשהמעבר רדוד','לחזק ציוד או לקחת קרב הצלה, ולחזור כשהמעבר רדוד'),
 ('\'"שחרר את הניצב": הרצף','\'"לשחרר את הניצב": הרצף'),
 ('הנח את החרב לרגע: אחוזה','להניח את החרב לרגע: אחוזה'),
 ('<p class="muted">איבדת ${lost} חיילים. ${extra}</p>','<p class="muted">${lost>0?(lost===1?\'איבדת חייל אחד. \':`איבדת ${lost} חיילים. `):\'\'}${extra}</p>'),
 ('<p class="muted">איבדת ${loss} חיילים. המורדים מתחזקים.</p>','<p class="muted">${loss>0?(loss===1?\'איבדת חייל אחד. \':`איבדת ${loss} חיילים. `):\'\'}המורדים מתחזקים.</p>'),
]
EN=[
 ('<dt>Luck</dt><dd style="color:${luckScore()>=0?\'#9fd08a\':\'#ff8a7a\'}">${luckScore()} ·','<dt>Luck</dt><dd style="color:${luckScore()>=0?\'#9fd08a\':\'#ff8a7a\'}">${(v=>v<0?\'−\'+(-v):v)(luckScore())} ·'),
 ('<p class="muted">You lost ${lost} soldiers. ${extra}</p>','<p class="muted">${lost>0?(lost===1?\'You lost one soldier. \':`You lost ${lost} soldiers. `):\'\'}${extra}</p>'),
 ('<p class="muted">You lost ${loss} soldiers. The rebels grow stronger.</p>','<p class="muted">${loss>0?(loss===1?\'You lost one soldier. \':`You lost ${loss} soldiers. `):\'\'}The rebels grow stronger.</p>'),
]
import os
LOGMIN=os.environ.get('LOGMIN','calc(2.72em + 0px)')
for lang,extra in (('he',HE),('en',EN)):
    f=f'{D}/{lang}.html';t=open(f,encoding='utf8').read()
    for a,b in COMMON+extra:t=rep(t,a,b.replace('LOGMIN',LOGMIN),f)
    open(f,'w',encoding='utf8').write(t);print('ok',f)
