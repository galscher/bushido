"""2026-12-05 run 3: boss fights keep the pair off the arena walls (hero no longer pinned off-screen under the oni),
K.O. caption moves above the fallen body, a toast already showing is held back when a fight starts, duel round damage
counts only HP really lost, new-player hub bar without the empty autopilot slot, armory general's head in the banner,
no "+0 per hour". Usage: patch_run.py work/"""
import sys
D=sys.argv[1]
def rep(t,a,b,n=1,f=''):
    c=t.count(a)
    if c!=n: raise SystemExit(f'{f}: expected {n} of {a[:70]!r}, found {c}')
    return t.replace(a,b)
SLIDE="""
/* 間合 2026-12-05c: in a campaign boss fight the pair never fights against the arena's wall. When a fighter is pushed within 90 of
   a wall, both slide together toward the middle: their distance (so every reach, hit and AI choice) is unchanged, the hero stays
   in frame, and the draw-only push-apart can move both bodies (pinned at the wall, only the oni could step, and it was drawn over
   him). Not during a boss technique (RT.sg) or the hit-stop, and never in the duel or the daily (x50 mode). */
{const o=rtStep;rtStep=function(dt){const r=o.apply(this,arguments);try{if(RT&&RT.on&&!RT.done&&RT.mode==='camp'&&!RT.sg&&!(RTC.hs>0)&&P&&E&&P.rt&&E.rt&&P.hp>0&&E.hp>0&&rtBoss(E)&&!E.giant&&P.rt.st!=='roll'&&E.rt.st!=='roll'){
 const m=Math.min(P.x,E.x),M=Math.max(P.x,E.x),lo=RT_X0+90,hi=RT_X1-90;let d=0;if(m<lo)d=Math.min(lo-m,RT_X1-M);else if(M>hi)d=-Math.min(M-hi,m-RT_X0);
 if(d){const s=Math.abs(d)<1?d:d*Math.min(1,(dt||0)*8);P.x=clamp(P.x+s,RT_X0,RT_X1);E.x=clamp(E.x+s,RT_X0,RT_X1)}}}catch(e){}return r}}
"""
ANCH="/* the button under the pad, one per human player */"
for L in ('he','en'):
    p=f'{D}/{L}.html';t=open(p,encoding='utf-8').read()
    # 1. boss fights: the pair slides off the walls together
    t=rep(t,ANCH,SLIDE.strip('\n')+'\n'+ANCH,f=L)
    # 2. the K.O. caption (last words, the winner's line) sits at the top of the arena, under the HUD, not on the fallen body
    t=rep(t,"d.className='vcCap';d.innerHTML=",
      "d.className='vcCap';try{if((E&&(E.dead||E.hp<=0))||(P&&(P.dead||P.hp<=0))){d.classList.add('ko');const h=document.getElementById('lyHud'),ar=a.getBoundingClientRect(),hr=h&&h.getClientRects().length?h.getBoundingClientRect():null;d.style.setProperty('--vcT',Math.round(Math.max(8,hr&&hr.bottom>ar.top&&hr.bottom<ar.top+ar.height*.45?hr.bottom-ar.top+6:8))+'px')}}catch(e){}d.innerHTML=",f=L)
    t=rep(t,".vcCap.out{transition:opacity .4s;opacity:0}@keyframes vcIn",".vcCap.out{transition:opacity .4s;opacity:0}.vcCap.ko{bottom:auto;top:var(--vcT,8px);left:40px;right:40px;padding:5px 10px;font-size:15px}@keyframes vcIn",f=L)
    # 3. a toast already showing when a fight starts is taken down and shown again after the fight's title
    t=rep(t,"new MutationObserver(()=>{fs0=fsc.hidden?0:performance.now()}).observe(fsc,",
      "new MutationObserver(()=>{fs0=fsc.hidden?0:performance.now();try{if(fs0&&cur&&cur.kind==='t'&&!cur.first){const it=cur;clearTimeout(endT);const el=document.getElementById('toast');if(el)el.classList.remove('on','djOv');cur=null;it.t0=performance.now();Q.unshift(it);if(!pumpT)pumpT=setTimeout(()=>{pumpT=0;pump()},350)}}catch(e){}}).observe(fsc,",f=L)
    # 4. duel round card: damage dealt counts only the HP really lost (159 against 154 max HP)
    t=rep(t,"XV_REF.dmg[i]=(XV_REF.dmg[i]||0)+dmg}}","XV_REF.dmg[i]=(XV_REF.dmg[i]||0)+Math.max(0,Math.min(dmg,h0-d.hp))}}",f=L)
    # 5. new player's hub bar: the autopilot pill is hidden by CSS (display:none), so keep no empty 98-px slot for it
    t=rep(t,"body:has(#quickBar:not([hidden])):has(#autoStop.resume:not([hidden])) #quickBar{padding-left",
      "body:not(.ftOn):not(.ftTut):has(#quickBar:not([hidden])):has(#autoStop.resume:not([hidden])) #quickBar{padding-left",f=L)
    # 6. armory banner: the general was 176 high in a 150 banner (head cut off)
    t=rep(t,"['i_u_taisho',176,0,20]","['i_u_taisho',128,64,14]",f=L)
    # 7. no "+0 per hour" / "+0 gold per hour"
    if L=='he':
        t=rep(t,"${Math.floor(R.sat)} · +${bl('mine')*6} לשעה","${Math.floor(R.sat)}${bl('mine')?` · +${bl('mine')*6} לשעה`:''}",f=L)
        t=rep(t,"${Math.floor(R.sumi)} · +${bl('kiln')*6} לשעה","${Math.floor(R.sumi)}${bl('kiln')?` · +${bl('kiln')*6} לשעה`:''}",f=L)
        t=rep(t,"מס מהעסקים: +${fmtN(bizInc())}","מס מהעסקים: ${bizInc()>0?'+':''}${fmtN(bizInc())}",f=L)
    else:
        t=rep(t,"${Math.floor(R.sat)} · +${bl('mine')*6} per hour","${Math.floor(R.sat)}${bl('mine')?` · +${bl('mine')*6} per hour`:''}",f=L)
        t=rep(t,"${Math.floor(R.sumi)} · +${bl('kiln')*6} per hour","${Math.floor(R.sumi)}${bl('kiln')?` · +${bl('kiln')*6} per hour`:''}",f=L)
        t=rep(t,"Tax from businesses: +${fmtN(bizInc())}","Tax from businesses: ${bizInc()>0?'+':''}${fmtN(bizInc())}",f=L)
    open(p,'w',encoding='utf-8').write(t);print(L,'ok')
