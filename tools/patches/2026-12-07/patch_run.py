"""2026-12-07 run 1 patch. Usage: python3 patch_run.py WORKDIR  (edits WORKDIR/he.html and WORKDIR/en.html in place)"""
import sys
W=sys.argv[1]
def rep(s,a,b,n=1,tag=''):
    c=s.count(a); assert c==n,(tag,c,a[:80]); return s.replace(a,b)
for L in ('he','en'):
    p=f'{W}/{L}.html'; s=open(p).read(); he=L=='he'
    # 1. desktop title: the painted scene is capped by the viewport height so the logo and "New journey" show without scrolling
    a="html body #scr-title #cvTitle.ttl{aspect-ratio:${LW}/${LH}!important;-webkit-mask-image:linear-gradient(180deg,#000 74%,transparent 100%);mask-image:linear-gradient(180deg,#000 74%,transparent 100%)}\n"
    s=rep(s,a,a+"@media (min-width:700px){html body #scr-title #cvTitle.ttl{max-width:min(calc(100% + 32px),calc(50vh*${LW}/${LH}))!important;margin:-14px auto 0!important;-webkit-mask-image:linear-gradient(180deg,#000 74%,transparent 100%),linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(180deg,#000 74%,transparent 100%),linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent);mask-composite:intersect}}/* 題 07 */\n",tag='title')
    # 2. boss K.O. 斬 drawn below the DOM HUD plates (its top third/two thirds were hidden under #lyHud)
    a="anBrush(g,'斬',w*.5,h*.28,m*.4,'#fff',clamp((t-80)/240,0,1),'#000')"
    s=rep(s,a,"anBrush(g,'斬',w*.5,(()=>{let y=h*.28;try{const hd=document.getElementById('lyHud');if(hd&&hd.getClientRects().length){const cr=cv.getBoundingClientRect(),hr=hd.getBoundingClientRect();if(cr.width&&hr.bottom>cr.top&&hr.top<cr.top+cr.height*.4)y=Math.min(h*.5,Math.max(y,(Math.min(hr.bottom,cr.bottom)-cr.top)*h/cr.height+m*.22))}}catch(e){}return y})()/* 斬 07 */,m*.4,'#fff',clamp((t-80)/240,0,1),'#000')",tag='zan')
    # 3. 'Opponent'/'יריב' turn label and the streak no longer peek between the DOM HUD plates
    a="const tl=(RT&&RT.on)?'':fightOver?"
    s=rep(s,a,"const LYC7=typeof hudCov==='function'&&hudCov();const tl=(RT&&RT.on)||LYC7?'':fightOver?",tag='tl')
    a="g.strokeText(tl,W/2,80);g.fillText(tl,W/2,80);if(S&&S.streak>1){"
    s=rep(s,a,"g.strokeText(tl,W/2,80);g.fillText(tl,W/2,80);if(S&&S.streak>1&&!LYC7){",tag='streak')
    # 4. 間合 every campaign fight (not only bosses) slides the pair off the wall: the hero was pinned half off-screen at RT_X0
    a="P.hp>0&&E.hp>0&&rtBoss(E)&&!E.giant&&P.rt.st!=='roll'"
    s=rep(s,a,"P.hp>0&&E.hp>0&&!E.giant&&P.rt.st!=='roll'",tag='wall')
    # 5. boss/foe name plate: step the font down before cutting words
    a="  b.textContent=full;let s=full;\n  if(b.scrollWidth>b.clientWidth+1){const m=/\\s★$/"
    s=rep(s,a,"  b.textContent=full;let s=full;\n  b.style.fontSize='';if(b.scrollWidth>b.clientWidth+1){for(const fz of[12.5,11.5]){b.style.fontSize=fz+'px';if(b.scrollWidth<=b.clientWidth+1)break}if(b.scrollWidth>b.clientWidth+1)b.style.fontSize=''}/* 名 07 */\n  if(b.scrollWidth>b.clientWidth+1){const m=/\\s★$/",tag='fit')
    # 6. the avenging brother wears the face of the man he avenges (HUD/VS showed a generic profile)
    a="/* ===== end 顔 ===== */\n"
    s=rep(s,a,a+"/* 顔 07: a grudge foe named 'אחיו/אחיה של X' / 'The brother of X' asks for X's painting */\n{const o=portrait;portrait=function(look,key){try{const m=typeof key==='string'&&/^(?:אחיו|אחיה) של (.+)$|^The brother of (.+)$/.exec(key);if(m)return o.call(this,look,(m[1]||m[2]).trim())}catch(e){}return o.apply(this,arguments)}}\n",tag='bro')
    # 7. texts
    if he:
        s=rep(s,"steps:s=>`${s} צעדים לתור`","steps:s=>s===1?'צעד אחד לתור':`${s} צעדים לתור`",tag='steps')
        s=rep(s,"red:x=>`מוריד ${x} מכל מכה שאתה סופג`","red:x=>`מוריד ${x} מכל מכה שנספגת`",tag='red')
        s=rep(s,"<span>米 ${cnt('paddy')} שדות","<span>米 ${cnt('paddy')===1?'שדה אחד':cnt('paddy')+' שדות'}",tag='paddy')
        s=rep(s,"<span>建 ${bl2.length} מבנים</span>","<span>建 ${bl2.length===1?'מבנה אחד':bl2.length+' מבנים'}</span>",tag='bld')
    else:
        s=rep(s,"steps:s=>`${s} steps per turn`","steps:s=>`${s} ${s===1?'step':'steps'} per turn`",tag='steps')
        s=rep(s,"<span>米 ${cnt('paddy')} fields","<span>米 ${cnt('paddy')} ${cnt('paddy')===1?'field':'fields'}",tag='paddy')
        s=rep(s,"<span>建 ${bl2.length} buildings</span>","<span>建 ${bl2.length} ${bl2.length===1?'building':'buildings'}</span>",tag='bld')
    # daily rules (Hebrew strings live in both documents' TX pairs)
    s=rep(s,"נצח בכמה שפחות מכות","מנצחים בכמה שפחות מכות",n=2,tag='daily1')
    s=rep(s,"נצח היום כדי להתחיל רצף","ניצחון היום יתחיל רצף",tag='daily2')
    open(p,'w').write(s); print(L,'ok')
