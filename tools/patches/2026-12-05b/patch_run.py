"""2026-12-05 run 2: autopilot watchdog respects duel/daily/boards and the player's own input, duel score line,
KO letterbox and boss posture bar below the HUD, toasts held at fight start / achievements held until the fight ends,
pixel-scale guard reacts on screen change, plurals with 1 (days/times), no "−0" losses. Usage: patch_run.py work/"""
import sys,re
D=sys.argv[1]
def rep(t,a,b,n=1,f=''):
    c=t.count(a)
    if c!=n: raise SystemExit(f'{f}: expected {n} of {a[:70]!r}, found {c}')
    return t.replace(a,b)
HUDY="""/* 画 the HUD plates cover the top of the arena canvas on phones: things drawn at the top start below them (logical units) */
window.bsdHudY=window.bsdHudY||(function(){let t0=0,v=0;return function(c,W){try{const n=performance.now();if(n-t0<400)return v;t0=n;v=0;const h=document.getElementById('lyHud');if(!h||!c||!h.getClientRects().length)return v;const cr=c.getBoundingClientRect(),hr=h.getBoundingClientRect();if(!cr.width||hr.bottom<=cr.top||hr.top>cr.top+cr.height*.4)return v;v=Math.max(0,(Math.min(hr.bottom,cr.bottom)-cr.top)*W/cr.width);return v}catch(e){return 0}}})();
"""
for L in ('he','en'):
    p=f'{D}/{L}.html';t=open(p,encoding='utf-8').read()
    # 1. autopilot watchdog: never closes a duel/daily/board the player opened, never fires while the player is touching the game
    t=rep(t,"let AW={sig:'',t:Date.now(),n:0,lock:null};","let AW={sig:'',t:Date.now(),n:0,lock:null,u:0};\nfor(const ev of['pointerdown','keydown','wheel','touchstart'])document.addEventListener(ev,e=>{if(e.isTrusted)AW.u=Date.now()},{capture:true,passive:true});",f=L)
    t=rep(t,"S.bossAuto=1;\n const s=awSig();","S.bossAuto=1;\n {const x=document.getElementById('x50exit'),on=id=>{const e=document.getElementById(id);return !!e&&!e.hidden};if(document.querySelector('.x50ov')||(x&&!x.hidden)||on('lgOv')||on('pfOv')||Date.now()-AW.u<60000){AW.t=Date.now();return}}\n const s=awSig();",f=L)
    t=rep(t,"#autoStop{position:fixed;top:calc(64px","body:has(.x50ov) #autoStop{display:none!important}\n#autoStop{position:fixed;top:calc(64px",f=L)
    # 2. duel score: each name stays with its own number, and the stale "the loser starts" sentence is gone (duels are real time)
    t=rep(t,'<div class="x50big">${esc(XV.names[0])} ${XV.score[0]} : ${XV.score[1]} ${esc(XV.names[1])}</div>',
      '<div class="x50big"><span style="white-space:nowrap"><small style="font-size:.42em;color:${XCOL[0]};vertical-align:middle">${esc(XV.names[0])}</small> ${XV.score[0]}</span> : <span style="white-space:nowrap">${XV.score[1]} <small style="font-size:.42em;color:${XCOL[1]};vertical-align:middle">${esc(XV.names[1])}</small></span></div>',f=L)
    t=rep(t,' בסיבוב הבא מתחיל מי שהפסיד.`','`',f=L)
    t=rep(t,' The loser starts the next round.`','`',f=L)
    # 3. KO letterbox: the top bar starts under the HUD (it was hidden there, so only the bottom bar showed, as a black band)
    t=rep(t,"/* letterbox bars for the cinematic moments,",HUDY+"/* letterbox bars for the cinematic moments,",f=L)
    t=rep(t,"const hh=Math.round(VH*.085*RTC.lb);g.fillStyle='#000';g.fillRect(0,0,W,hh);g.fillRect(0,VH-hh,W,hh)}",
      "const hh=Math.round(VH*.085*RTC.lb),hy=Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0);g.fillStyle='#000';g.fillRect(0,0,W,hy+hh);g.fillRect(0,VH-hh,W,hh)}",f=L)
    # 4. boss posture bar under the HUD plates on phones: it moves below them
    t=rep(t,"for(const[f,rtl]of[[P,false],[E,true]]){const r=f.rt;if(!r||!r.pmax)continue;const bx=rtl?W-62-12-300:74,w=300,fr=clamp(r.post/r.pmax,0,1);g.fillStyle='#000';g.fillRect(bx-1,108,w+2,8);g.fillStyle='#3a2a10';g.fillRect(bx,109,w,6);const gw=w*fr;g.fillStyle=r.st==='broken'?'#fff3c0':'#e6b450';if(rtl)g.fillRect(bx+w-gw,109,gw,6);else g.fillRect(bx,109,gw,6);",
      "const pby=Math.max(108,Math.round((window.bsdHudY?window.bsdHudY(g.canvas,W):0)+8));for(const[f,rtl]of[[P,false],[E,true]]){const r=f.rt;if(!r||!r.pmax)continue;const bx=rtl?W-62-12-300:74,w=300,fr=clamp(r.post/r.pmax,0,1);g.fillStyle='#000';g.fillRect(bx-1,pby,w+2,8);g.fillStyle='#3a2a10';g.fillRect(bx,pby+1,w,6);const gw=w*fr;g.fillStyle=r.st==='broken'?'#fff3c0':'#e6b450';if(rtl)g.fillRect(bx+w-gw,pby+1,gw,6);else g.fillRect(bx,pby+1,gw,6);",f=L)
    t=rep(t,"const lt=RTT('עמידה 体勢','Posture 体勢');g.strokeText(lt,rtl?bx+w:bx,128);g.fillText(lt,rtl?bx+w:bx,128)}",
      "const lt=RTT('עמידה 体勢','Posture 体勢');g.strokeText(lt,rtl?bx+w:bx,pby+20);g.fillText(lt,rtl?bx+w:bx,pby+20)}",f=L)
    # 5. toasts: held for the first 2.6 s of a fight (they covered the "Battle N" title); achievements wait for the fight to end
    t=rep(t,"const blocked=()=>{try{return[...document.querySelectorAll(BLK)].some(vis)}catch(e){return false}};",
      "let fs0=0;try{const fsc=document.getElementById('scr-fight');if(fsc)new MutationObserver(()=>{fs0=fsc.hidden?0:performance.now()}).observe(fsc,{attributes:true,attributeFilter:['hidden']})}catch(e){}\nconst blocked=()=>{try{if(fs0&&performance.now()-fs0<2600)return true;return[...document.querySelectorAll(BLK)].some(vis)}catch(e){return false}};",f=L)
    t=rep(t,"const next=()=>{try{if((typeof FX!=='undefined'&&FX.boss",
      "const next=()=>{try{if(!$('#scr-fight').hidden||(typeof FX!=='undefined'&&FX.boss",f=L)
    # 6. pixel-scale guard: checks right after a screen or a dialog opens, not up to 2 s later
    t=rep(t,"let tm=0;const soon=()=>{clearTimeout(tm);tm=setTimeout(chk,250)};addEventListener('resize',soon);",
      "let tm=0,tm2=0;const soon=()=>{clearTimeout(tm);tm=setTimeout(chk,250)};addEventListener('resize',soon);try{const late=()=>{soon();clearTimeout(tm2);tm2=setTimeout(chk,900)};const mo=new MutationObserver(late);document.querySelectorAll('[id^=scr-]').forEach(s=>mo.observe(s,{attributes:true,attributeFilter:['hidden']}));mo.observe(document.body,{childList:true})}catch(e){}",f=L)
    # 7. plurals with 1: "1 days" / "1 times" (both languages' strings live in both documents)
    t=re.sub(r'\$\{([^{}`]+)\} days\b',lambda m:"${((q)=>q==1?'1 day':q+' days')("+m.group(1)+")}",t)
    t=re.sub(r'\$\{([^{}`]+)\} times\b',lambda m:"${((q)=>q==1?'once':q+' times')("+m.group(1)+")}",t)
    t=re.sub(r'\$\{([^{}`]+)\} ימים',lambda m:"${((q)=>q==1?'יום אחד':q+' ימים')("+m.group(1)+")}",t)
    t=re.sub(r'\$\{([^{}`]+)\} פעמים',lambda m:"${((q)=>q==1?'פעם אחת':q+' פעמים')("+m.group(1)+")}",t)
    t=t.replace("· before ${((q)=>q==1?'1 day':q+' days')(Math.max(1,S.clan.day-e.day))}`","· ${((q)=>q==1?'1 day':q+' days')(Math.max(1,S.clan.day-e.day))} ago`")
    # 8. no "−0" losses
    if L=='he':
        t=rep(t,"nt.push(`−${l} אורז · השדות נשארו בלי ידיים בעונה`)","nt.push(l>0?`−${l} אורז · השדות נשארו בלי ידיים בעונה`:'השדות נשארו בלי ידיים בעונה')")
        t=rep(t,"<div class=\"muted\">−${g1} זהב · −${bk} מאוצר האחוזה · −${sd} חיילים · −6 רמת חיים</div>","<div class=\"muted\">${[g1?`−${g1} זהב`:'',bk?`−${bk} מאוצר האחוזה`:'',sd?`−${sd} חיילים`:'','−6 רמת חיים'].filter(Boolean).join(' · ')}</div>")
        t=rep(t,"dn.push(`${E.name} רוקן לך את הארנק: −${l} זהב. הכרזת המבוקש שלך עדיין תלויה`)","dn.push(l>0?`${E.name} רוקן לך את הארנק: −${l} זהב. הכרזת המבוקש שלך עדיין תלויה`:`${E.name} מצא ארנק ריק. הכרזת המבוקש שלך עדיין תלויה`)")
        t=rep(t,"const l=Math.round(tradeIncome()*.8);S.est.bank=Math.max(0,S.est.bank-l);notes.push(`שודדי ים בזזו שיירת סחר: −${l} זהב. צי מלחמה היה מגן עליה`)",
          "const l=Math.min(Math.max(0,S.est.bank||0),Math.round(tradeIncome()*.8));S.est.bank=Math.max(0,S.est.bank-l);notes.push(l>0?`שודדי ים בזזו שיירת סחר: −${l} זהב. צי מלחמה היה מגן עליה`:'שודדי ים תקפו שיירת סחר, אבל האוצר היה ריק. צי מלחמה היה מגן עליה')")
    else:
        t=rep(t,"nt.push(`−${l} rice · the fields were left without hands in the season`)","nt.push(l>0?`−${l} rice · the fields were left without hands in the season`:'The fields were left without hands in the season')")
        t=rep(t,"<div class=\"muted\">−${g1} gold · −${bk} from the estate treasury · −${sd} soldiers · −6 standard of living</div>","<div class=\"muted\">${[g1?`−${g1} gold`:'',bk?`−${bk} from the estate treasury`:'',sd?`−${sd} soldiers`:'','−6 standard of living'].filter(Boolean).join(' · ')}</div>")
        t=rep(t,"dn.push(`${E.name} emptied your purse: −${l} gold. Your poster is still up`)","dn.push(l>0?`${E.name} emptied your purse: −${l} gold. Your poster is still up`:`${E.name} found your purse empty. Your poster is still up`)")
        t=rep(t,"const l=Math.round(tradeIncome()*.8);S.est.bank=Math.max(0,S.est.bank-l);notes.push(`Pirates looted a trade convoy: −${l} gold. A war fleet would have protected it`)",
          "const l=Math.min(Math.max(0,S.est.bank||0),Math.round(tradeIncome()*.8));S.est.bank=Math.max(0,S.est.bank-l);notes.push(l>0?`Pirates looted a trade convoy: −${l} gold. A war fleet would have protected it`:'Pirates raided a trade convoy, but the treasury was empty. A war fleet would have protected it')")
    open(p,'w',encoding='utf-8').write(t);print(L,'ok')
