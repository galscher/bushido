#!/usr/bin/env python3
"""2026-12-06 run 6: boss opening breath, incense clock still during the intro, opening bubble waits for the
'Battle N' title, hero HUD plate keeps the known name, dojo warrior in proportion, wider hero sheet on desktop.
usage: patch_run.py <dir with he.html en.html>"""
import sys
D=sys.argv[1]
def rep(t,a,b,n=1):
    c=t.count(a);assert c==n,(a[:80],c);return t.replace(a,b)
for L in ('he','en'):
    p=f'{D}/{L}.html';t=open(p).read()
    # A. 香 the incense clock does not burn during the walk-in (rtStart resets it anyway: it read 99→93 then jumped back to 99)
    t=rep(t,"function clockTick(dt,rt){if(!rt&&RT&&RT.on)return;",
          "function clockTick(dt,rt){if(!rt&&(RT&&RT.on||document.querySelector('#rtPad.pre06')))return;/* 香 06f: not during the intro */")
    # B. 間 a boss takes a breath while its name banner is up (it leapt and hit for ~29% of the hero's HP at 0.96 s)
    a="{const o=rtStart;rtStart=function(mode){const R0=RT;const r=o.apply(this,arguments);try{if(RT&&RT!==R0&&RT.on){const it=FX.intro;fxClear();FX.intro=it;if(mode==='camp'&&fxOn()&&E&&(rtBoss(E)||E.giant))fxBoss()}}catch(e){fxErr(e)}return r}}"
    t=rep(t,a,a+"\n/* 間 2026-12-06f: a campaign boss opens with a breath (approaches, no strike) while its name banner is shown: the AI started with cd 0 and leapt in under 1 s. Same for every boss, with or without effects. */\n{const o=rtStart;rtStart=function(mode){const r=o.apply(this,arguments);try{if(mode==='camp'&&RT&&RT.on&&E&&E.rt&&E.rt.ai&&rtBoss(E))E.rt.ai.cd=Math.max(E.rt.ai.cd||0,RT.auto?1.4:2)}catch(e){}return r}}")
    # C. 吹 the opening line waits while the big 'Battle N' title is up (they were drawn over each other)
    a=" BUBBLES=BUBBLES.filter(b=>b.life>0)};\n"
    t=rep(t,a,a+"/* 吹 2026-12-06f: before real time starts, a bubble waits (keeps its life) while a big title banner is on screen */\n{const o06f=drawBubbles;drawBubbles=function(g,dt){try{if(!(RT&&RT.on)&&banners.some(b=>!b.fin&&(b.size||0)>=80&&b.t<b.dur))return}catch(e){}return o06f.apply(this,arguments)}}\n")
    # D. 名 the hero's plate: a cut name keeps the known given name ("Musashi", not "Miyamoto…")
    a="  b.dataset.sh=b.textContent;b.dataset.key=key;lyp.title=full.replace(/\\s★$/,'');lyp.dataset.full=lyp.title};"
    t=rep(t,a,"  try{if(lyp.classList.contains('me')&&b.textContent!==full&&!/★/.test(full)){const w=full.trim().split(/\\s+/),lw=w[w.length-1];if(w.length>1&&/^(Musashi|Kojiro|Benkei|Masamune|Tadakatsu|Yoshitsune|Yukimura|מוסאשי|קוג׳ירו|בנקאי|מסאמונה|טדקצו|יושיצונה|יוקימורה)$/.test(lw)){const pv=b.textContent;b.textContent=lw;if(b.scrollWidth>b.clientWidth+1)b.textContent=pv}}}catch(e){}/* 名 06f */\n"+a)
    # E. 道場 the warrior in proportion with the sensei (was 94 px against a 65 px sensei standing beside him)
    t=rep(t,"const cut=isCut(ph),sp=hspr(cut?'atk':'idle',tod),hh=94;ell(g,HX,HY+1,24,4.4,ukA('#000000',.34));",
          "const cut=isCut(ph),sp=hspr(cut?'atk':'idle',tod),hh=70/* 06f: was 94 */,hk=hh/94;ell(g,HX,HY+1,24*hk,4.4*hk,ukA('#000000',.34));")
    t=rep(t,"g.lineWidth=3.4;g.lineCap='round';g.beginPath();g.arc(HX+8,HY-58,52,-Math.PI*.78,-Math.PI*.1);g.stroke()}}",
          "g.lineWidth=3.4;g.lineCap='round';g.beginPath();g.arc(HX+8*hk,HY-58*hk,52*hk,-Math.PI*.78,-Math.PI*.1);g.stroke()}}")
    # F. 武者 hero sheet on a desktop: wider dialog, the slots no longer wrap every 2–3 words
    a="@media (min-width:600px){.hshBody{grid-template-columns:1fr 200px 1fr}.hshPort{grid-column:auto;order:0}.hshTwo{grid-template-columns:1fr 1fr}}\n"
    t=rep(t,a,a+"@media (min-width:900px){#ovCard:has(.hshWrap){width:min(880px,94vw)!important;max-width:none!important}.hshBody{grid-template-columns:1fr 224px 1fr}}/* 06f */\n")
    open(p,'w').write(t);print(L,'ok')
