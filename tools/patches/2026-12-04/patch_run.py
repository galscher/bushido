#!/usr/bin/env python3
"""2026-12-04 run: bug fixes, resolution/proportion fixes, 女 feminine foe address, 助太刀 companion speaks.
Usage: patch_run.py <dir with he.html and en.html>   (applies in place; every replacement must match the expected count)"""
import sys, re
D = sys.argv[1]
ANCHOR = "v31Init();initTitle();show('title');requestAnimationFrame(frame);"

def rep(t, old, new, n=1, name=''):
    c = t.count(old)
    assert c == n, f'{name}: expected {n} of {old[:70]!r}, found {c}'
    return t.replace(old, new)

def rrep(t, pat, new, n, name=''):
    t2, c = re.subn(pat, new, t)
    assert c == n, f'{name}: expected {n} of /{pat}/, found {c}'
    return t2

BLOCK = r"""
/* ===== 2026-12-04 run (tools/patches/2026-12-04/patch_run.py) ===== */
/* 女 foes address a woman as a woman: when the head of the house is a woman (Tomoe, or a daughter who inherited), the Hebrew
   foe lines that speak to the player take the feminine form. Exact-match swaps, text only. */
const fLead04=()=>{try{if(((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)return !!S.look.female;return !!HEROES[S.hero].female}catch(e){return false}};
{const FEM={
 'שלוש מאות שנה חיכיתי למישהו כמוך.':'שלוש מאות שנה חיכיתי למישהי כמוך.',
 'לא תשמע אותי מגיע.':'לא תשמעי אותי מגיע.',
 'הגעת רחוק מדי, זר.':'הגעת רחוק מדי, זרה.',
 'החומות שלי ראו עשרה כמוך.':'החומות שלי ראו עשר כמוך.',
 'עוד סמוראי שחושב שהוא אגדה.':'עוד לוחמת שחושבת שהיא אגדה.',
 'בוא נגמור עם זה לפני ארוחת הערב.':'בואי נגמור עם זה לפני ארוחת הערב.',
 'משתחווים, המים נשפכים. מכיר את הטריק.':'משתחווים, המים נשפכים. מכירה את הטריק?',
 'שוב? הנה מישהו שלא למד מאש.':'שוב? הנה מישהי שלא למדה מאש.',
 'הר אויאמה הוא הבית שלי, והנה אורח.':'הר אויאמה הוא הבית שלי, והנה אורחת.',
 'אורח שחוזר לשתות שוב. מכובד.':'אורחת שחוזרת לשתות שוב. מכובד.',
 'חכה... יש לי עוד ארנק...':'חכי... יש לי עוד ארנק...',
 'תלמיד... טוב ממה שחשבתי...':'תלמידה... טובה ממה שחשבתי...',
 'אל תספר לאדום...':'אל תספרי לאדום...',
 '״אתה מלכלך את הבגדים שלי בבוץ.״':'״את מלכלכת את הבגדים שלי בבוץ.״',
 '״האויב בהונוג׳י, ואתה עומד בדרך.״':'״האויב בהונוג׳י, ואת עומדת בדרך.״',
 '״אתה מריח כמו אפר מנאסו.״':'״את מריחה כמו אפר מנאסו.״',
 '״האל שלי איתי. ואתה?״':'״האל שלי איתי. ואת?״',
 '״שש מאות שנה חיכיתי למישהו כמוך.״':'״שש מאות שנה חיכיתי למישהי כמוך.״',
 '״תתאבק איתי עליה.״':'״תתאבקי איתי עליה.״'};
 const fx=t=>(typeof t==='string'&&FEM[t]&&fLead04())?FEM[t]:t;
 {const o=foeLine;foeLine=function(){return fx(o.apply(this,arguments))}}
 {const o=vcCap;vcCap=function(who,text,mine){return o.call(this,who,mine?text:fx(text),mine)}}}
/* 助太刀 the companion speaks: after the cut-in, the heir or retainer who stepped in says one line over the arena */
{const L04={heir:[['{אבא|אמא}! לא לבד, לא היום!','{Father|Mother}! Not alone, not today!'],['לימדת אותי שאיש מהבית לא נשאר לבד. באתי.','You taught me no one of the house stands alone. I came.'],['הבית שלנו עוד עומד. גם אני.','Our house still stands. So do I.']],
 ret:[['{אדוני|גבירתי}! החרב שלי כאן!','{My lord|My lady}! My sword is here!'],['נשבעתי לבית הזה. זה הזמן לפרוע את השבועה.','I swore an oath to this house. Now I keep it.'],['עוד חרב אחת לבית. לפעמים זה כל מה שצריך.','One more sword for the house. Sometimes that is all it takes.']]};
 const he04=((document.getElementById('app')||{}).dir)==='rtl';
 const o=ksCut;ksCut=function(kanji){const r=o.apply(this,arguments);try{if(kanji==='助太刀'){const al=ksAlly();if(al&&al.n){
  const heir=((S.clan&&S.clan.heirs)||[]).some(h=>h&&h.name===al.n),pool=heir?L04.heir:L04.ret,pk=pool[Math.floor(Math.random()*pool.length)];
  const line=pk[he04?0:1].replace(/\{([^|}]*)\|([^}]*)\}/g,(_,m,f)=>fLead04()?f:m);
  setTimeout(()=>{try{if(P&&P.hp>0&&E&&!E.dead&&!$('#scr-fight').hidden)vcCap(al.n,line,1)}catch(e){}},2400)}}}catch(e){}return r}}
/* 画整 pixel-scale guard: pixel art is only drawn "pixelated" when it lands on a whole number of device pixels per art pixel.
   At 1.5x (phones at 3x with 2x canvases), 1.3x or a downscale, nearest-neighbour doubles every other row and shimmers, so that
   element is drawn smooth instead. Checked on resize and every 2 s while visible; only touches elements whose style is ours. */
(function(){const MK='data-pxg',base=new WeakMap();
 function chk(){try{if(document.hidden)return;const d=window.devicePixelRatio||1,vh=innerHeight;
  for(const el of document.querySelectorAll('canvas,img')){const nw=el.tagName==='CANVAS'?el.width:el.naturalWidth;if(!nw)continue;
   const mine=el.hasAttribute(MK);if(!mine&&el.style.imageRendering)continue;
   const r=el.getBoundingClientRect();if(r.width<12||r.height<12||r.bottom<-50||r.top>vh+200)continue;
   let b=base.get(el);if(b===undefined){b=/pixelated|crisp-edges/.test(getComputedStyle(el).imageRendering);base.set(el,b)}if(!b)continue;
   const k=r.width*d/nw,ok=k>=.97&&Math.abs(k-Math.round(k))<.04;
   if(ok){if(mine){el.style.imageRendering='';el.removeAttribute(MK)}}else if(!mine){el.style.imageRendering='auto';el.setAttribute(MK,'1')}}}catch(e){}}
 let tm=0;const soon=()=>{clearTimeout(tm);tm=setTimeout(chk,250)};addEventListener('resize',soon);setInterval(chk,2000);setTimeout(chk,800)})();
/* 整 layout fixes: the spoils list gets one column on narrow phones and shows whole unit icons; a dialog's footer is opaque
   behind its buttons, so the text it scrolls over never shows through a ghost button */
(function(){try{const st=document.createElement('style');st.id='fix04Css';st.textContent=`
html body:not(#u):not(#v) .rscGrid{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
html body:not(#u):not(#v) .rscIc img{object-fit:contain;image-rendering:auto}
html body:not(#u):not(#v) #ovCard>.ovfoot,html body:not(#u):not(#v) #ovCard>.fd-btns{background:linear-gradient(rgba(26,20,18,0),rgba(26,20,18,.96) 16px,#1a1412 24px)!important}`;document.head.appendChild(st)}catch(e){}})();
/* ===== end 2026-12-04 ===== */
"""

for L in ('he', 'en'):
    p = f'{D}/{L}.html'; t = open(p).read(); he = L == 'he'
    # --- bug: the sword polisher charged for a blade that was not damaged. Now it charges only for the blade actually missing,
    #     at the same rate (never better than the smithy), and nothing when the blade is whole or breaks (a broken blade is replaced).
    t = rep(t, "const fee=Math.min(Math.floor(S.gold||0),Math.round(15+(E.level||1)*3*(1+(S.streak||0)*.05)));if(fee>0){S.gold-=fee;tg=Math.floor(fee/(2*(1+(S.forge||0)*.3)));tS=S;",
            "const kk=2*(1+(S.forge||0)*.3),need=(P&&!P.wbroken&&typeof P.wd==='number')?Math.max(0,100-Math.round(P.wd)):0,fee=Math.min(Math.floor(S.gold||0),Math.round(15+(E.level||1)*3*(1+(S.streak||0)*.05)),Math.ceil(need*kk));tg=Math.min(need,Math.floor(fee/kk));if(fee>0&&tg>0){S.gold-=fee;tS=S;", name='polisher')
    # --- bug: the battle log showed the damage before the real-time multiplier (boss numbers did not match the HP lost)
    t = rep(t, "function rtDeal(a,d,M,proj){const h0=d.hp,ft=floatText,buf=[];floatText=(...x)=>{buf.push(x)};try{resolveHit(a,d,M.k,true)}catch(e){console.warn(e)}finally{floatText=ft}",
            "function rtDeal(a,d,M,proj){const h0=d.hp,ft=floatText,buf=[],lm=logMsg,lb=[];floatText=(...x)=>{buf.push(x)};logMsg=(...x)=>{lb.push(x)};try{resolveHit(a,d,M.k,true)}catch(e){console.warn(e)}finally{floatText=ft;logMsg=lm}", name='rtDeal1')
    t = rep(t, "for(const x of buf){try{if(raw>0&&dmg!==raw&&typeof x[2]==='string'&&x[2].includes(String(raw)))x[2]=x[2].replace(String(raw),String(dmg));ft(...x)}catch(e){}}",
            "const fixN=s=>(raw>0&&dmg!==raw&&typeof s==='string')?s.replace(new RegExp('(^|[^\\\\d])'+raw+'(?!\\\\d)'),(_,q)=>q+dmg):s;for(const x of buf){try{x[2]=fixN(x[2]);ft(...x)}catch(e){}}for(const x of lb){try{x[0]=fixN(x[0]);lm(...x)}catch(e){}}", name='rtDeal2')
    # --- "374 damage with the Bushido strike!." : one stop, not two
    t = rep(t, "${k==='special'?' with the Bushido strike!':''}.`" if not he else "${k==='special'?' במכת הבושידו!':''}.`",
            "${k==='special'?' with the Bushido strike!':'.'}`" if not he else "${k==='special'?' במכת הבושידו!':'.'}`", name='dot')
    # --- plurals with 1
    if he:
        t = rep(t, "${S.wins} ניצחונות${S.clan.gen>1", "${S.wins==1?'ניצחון אחד':S.wins+' ניצחונות'}${S.clan.gen>1", name='meLevel')
        t = rep(t, "wins:w=>`${w} ניצחונות`", "wins:w=>w==1?'ניצחון אחד':`${w} ניצחונות`", name='hs')
        t = rrep(t, r"\$\{S\.coal\.left\} ניצחונות", "${S.coal.left==1?'ניצחון אחד':S.coal.left+' ניצחונות'}", 4, 'coal')
        t = rrep(t, r"\$\{Math\.max\(0,e\.at-S\.wins\)\} ניצחונות", "${((n)=>n==1?'ניצחון אחד':n+' ניצחונות')(Math.max(0,e.at-S.wins))}", 2, 'fly')
        t = rep(t, "best={n:h.name,p,f:!!h.female,kj:'יורש'}", "best={n:h.name,p,f:!!h.female,kj:h.female?'יורשת':'יורש'}", name='heirF')
        t = rep(t, "<b>מזל ${luckScore()}</b>", "<b>מזל <span dir=\"ltr\">${luckScore()}</span></b>", name='luck')
        t = rep(t, "<b>מחיר ההפסד:</b> −${fmtN(fee)} זהב", "<b>מחיר ההפסד:</b> ${fee>0?'−'+fmtN(fee):'0'} זהב", name='c43')
        t = rep(t, "שירותים: −${fmtN(srvUp())} זהב ליום", "שירותים: ${Math.round(srvUp())>0?'−':''}${fmtN(srvUp())} זהב ליום", name='srv')
    else:
        t = rep(t, "${S.wins} victories${S.clan.gen>1", "${S.wins==1?'1 victory':S.wins+' victories'}${S.clan.gen>1", name='meLevel')
        t = rep(t, "wins:w=>`${w} victories`", "wins:w=>w==1?'1 victory':`${w} victories`", name='hs')
        t = rrep(t, r"\$\{S\.coal\.left\} victories", "${S.coal.left==1?'1 victory':S.coal.left+' victories'}", 3, 'coal')
        t = rrep(t, r"\$\{Math\.max\(0,e\.at-S\.wins\)\} victories", "${((n)=>n==1?'1 victory':n+' victories')(Math.max(0,e.at-S.wins))}", 2, 'fly')
        t = rep(t, "<b>Price of the defeat:</b> −${fmtN(fee)} gold", "<b>Price of the defeat:</b> ${fee>0?'−'+fmtN(fee):'0'} gold", name='c43')
        t = rep(t, "services: −${fmtN(srvUp())} gold per day", "services: ${Math.round(srvUp())>0?'−':''}${fmtN(srvUp())} gold per day", name='srv')
    # shared T()/TX() pairs present in both documents
    t = rep(t, "${S.wins|0} ניצחונות`,`Rank ${S.level|0} · Day ${day()} · ${S.wins|0} victories`",
            "${(S.wins|0)==1?'ניצחון אחד':(S.wins|0)+' ניצחונות'}`,`Rank ${S.level|0} · Day ${day()} · ${(S.wins|0)==1?'1 victory':(S.wins|0)+' victories'}`", name='hubcv')
    t = rep(t, "T(`${es.length} רשומות בגיליון. הראשונה היא האחרונה שקרתה.`,`${es.length} entries on the scroll. The first is the latest.`)",
            "T(`${es.length==1?'רשומה אחת':es.length+' רשומות'} בגיליון. הראשונה היא האחרונה שקרתה.`,`${es.length==1?'1 entry':es.length+' entries'} on the scroll. The first is the latest.`)", name='chron')
    t = rep(t, "TX(`${d} ימים ו־${h} שעות`,`${d}d ${h}h`):h?TX(`${h} שעות ו־${m} דקות`",
            "TX(`${d==1?'יום':d+' ימים'} ו־${h==1?'שעה':h+' שעות'}`,`${d}d ${h}h`):h?TX(`${h==1?'שעה':h+' שעות'} ו־${m} דקות`", name='snLeft')
    # --- long toasts stay long enough to be read while they slide
    t = rep(t, "Math.max(2200,Math.min(4200,1500+strip(it.t).length*38))", "Math.max(2200,Math.min(6500,1500+strip(it.t).length*38))", name='toast')
    # --- proportions: body type widens a fighter only slightly (was up to 1.15x, bosses read stretched sideways)
    t = rep(t, "const bulk=clamp(1+((f.look&&f.look.build||1)-1)*.35,.9,1.15)", "const bulk=clamp(1+((f.look&&f.look.build||1)-1)*.12,.96,1.05)", 3, 'bulk')
    # --- the block
    t = rep(t, ANCHOR, BLOCK + ANCHOR, name='anchor')
    assert 'if(true)window.__' not in t or 'if(false)window.__' not in open(p).read()
    open(p, 'w').write(t); print(L, 'ok')
