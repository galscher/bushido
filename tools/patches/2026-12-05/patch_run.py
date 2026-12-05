# 2026-12-05 run: speech bubble beside the speed pill (not on the hero's face), combo shout below the duel/daily HUD,
# daily/duel HUD shows the warrior actually fought with, English title tagline unclamped, plurals with 1.
import sys
W=sys.argv[1] if len(sys.argv)>1 else 'work'
def rep(s,old,new,n=1,tag=''):
    c=s.count(old)
    if c!=n: raise SystemExit(f'{tag}: expected {n} got {c}: {old[:90]}')
    return s.replace(old,new)
COMMON=[
 # 1. bubble: slide sideways past the #fspd pill first; push-down stays as the fallback
 ("hi=V.x0+V.vw-half;let x=clamp(fx0,lo,hi),y=Math.max(GROUND-205,V.y0+bh+6,window.bubPill05?bubPill05(V,x,bw,bh):-1e9);",
  "hi=V.x0+V.vw-half;let x=clamp(fx0,lo,hi);x=window.bubPillX06?bubPillX06(V,x,bw,hi):x;let y=Math.max(GROUND-205,V.y0+bh+6,window.bubPill05?bubPill05(V,x,bw,bh):-1e9);"),
 ("/* ===== end 2026-12-04b ===== */",
  "/* 2026-12-05: a bubble under the speed pill slides beside it instead of down onto the speaker's face */\n"
  "window.bubPillX06=function(V,x,bw,hi){try{const p=document.getElementById('fspd'),c=document.getElementById('cvArena');if(!p||!c||p.hidden||getComputedStyle(p).display==='none'||getComputedStyle(p).visibility==='hidden')return x;const pr=p.getBoundingClientRect(),cr=c.getBoundingClientRect();if(!pr.width||!cr.width)return x;const k=cr.width/V.vw,l=V.x0+(pr.left-cr.left)/k-4,r=V.x0+(pr.right-cr.left)/k+4;if(x+bw/2<l||x-bw/2>r)return x;const nx=r+bw/2+2,px=l-bw/2-2,lo=V.x0+bw/2+6;if(nx<=hi)return nx;if(px>=lo)return px;return x}catch(e){return x}};\n"
  "/* ===== end 2026-12-04b ===== */"),
 # 2. combo finisher shout stays below the HUD plates in duel/daily (the HUD overlays the arena top there)
 ("floatText(f.x,GROUND-330,RTT('連撃 סיומת!','連撃 Finisher!'),'#ffcf5a',24)",
  "floatText(f.x,(()=>{let y=GROUND-330;try{if(typeof w2View==='function'&&typeof hudTp==='function'){const v=w2View(),t=hudTp(v);if(t>0)y=Math.max(y,v.y0+t+30)}}catch(e){}return y})(),RTT('連撃 סיומת!','連撃 Finisher!'),'#ffcf5a',24)"),
 # 3. the title screen's one-line pitch is never folded
 ("if(el.closest('button,.fcard,.bfbox,.seatro,.v41leg,.lgb,#lgOv,#pfOv,.hs-table'))continue;",
  "if(el.closest('button,.fcard,.bfbox,.seatro,.v41leg,.lgb,#lgOv,#pfOv,.hs-table,#scr-title'))continue;"),
 # 4. daily: the fighter is today's warrior; HUD avatar of duel/daily fighters follows their hero art, not the save's name
 ("function startDaily(){const td=today(),D=dailyOf(td);const me=playerName()||TX('אתה','You');",
  "function startDaily(){const td=today(),D=dailyOf(td);let me=playerName()||TX('אתה','You');try{if(S&&D.h!==S.hero&&(me===S.name||me===HEROES[S.hero].name))me=HEROES[D.h].name}catch(e){}"),
 ("  return kmLookCv(look,key,128,false)}catch(e){return o.apply(this,arguments)}}}\n",
  "  return kmLookCv(look,key,128,false)}catch(e){return o.apply(this,arguments)}}}\n"
  "/* 2026-12-05: in the duel and the daily a fighter is drawn as the warrior actually fought with (not the save's hero, whose name it may share) */\n"
  "{const o=portrait;portrait=function(look,key){try{if(look&&key&&typeof P!=='undefined'&&P&&((typeof FF!=='undefined'&&FF&&FF.x50)||(typeof RT!=='undefined'&&RT&&RT.mode==='x50'))){for(const f of[P,typeof E!=='undefined'?E:null])if(f&&f.look===look&&f.name===key&&f.artId&&f.artId!==key&&HEROES.some(H=>H.id===f.artId))return o.call(this,look,f.artId)}}catch(e){}return o.apply(this,arguments)}}\n"),
 # 5. plurals with 1
 ("`${gi('onigori')} הצבא אכל ${fed.length} סוגי מזון · ${fmtN(paid)} זהב`,`${gi('onigori')} The army ate ${fed.length} kinds of food · ${fmtN(paid)} gold`",
  "fed.length===1?`${gi('onigori')} הצבא אכל סוג מזון אחד · ${fmtN(paid)} זהב`:`${gi('onigori')} הצבא אכל ${fed.length} סוגי מזון · ${fmtN(paid)} זהב`,fed.length===1?`${gi('onigori')} The army ate 1 kind of food · ${fmtN(paid)} gold`:`${gi('onigori')} The army ate ${fed.length} kinds of food · ${fmtN(paid)} gold`"),
 ("${K.fed.length} סוגים נאכלו היום`,`Daily cost: ${fmtN(tot)} gold · ${K.fed.length} kinds eaten today`",
  "${K.fed.length===1?'סוג אחד נאכל היום':K.fed.length+' סוגים נאכלו היום'}`,`Daily cost: ${fmtN(tot)} gold · ${K.fed.length===1?'1 kind':K.fed.length+' kinds'} eaten today`"),
 ("sub:n?T(`${n} הפסדים ברצף`,`${n} losses in a row`):l[1]",
  "sub:n?(n===1?T('הפסד אחד','1 loss'):T(`${n} הפסדים ברצף`,`${n} losses in a row`)):l[1]"),
 ("TX(`修羅 · עוד ${P.shura} מכות · +35% נזק · בלי הגנה`,`修羅 · ${P.shura} more blows · +35% damage · no guard`)",
  "(P.shura===1?TX('修羅 · מכה אחרונה · +35% נזק · בלי הגנה','修羅 · last blow · +35% damage · no guard'):TX(`修羅 · עוד ${P.shura} מכות · +35% נזק · בלי הגנה`,`修羅 · ${P.shura} more blows · +35% damage · no guard`))"),
 ("RTT(`修羅 · עוד ${f.shura} מכות · +35% נזק · בלי הגנה`,`修羅 · ${f.shura} more blows · +35% damage · no guard`)",
  "(f.shura===1?RTT('修羅 · מכה אחרונה · +35% נזק · בלי הגנה','修羅 · last blow · +35% damage · no guard'):RTT(`修羅 · עוד ${f.shura} מכות · +35% נזק · בלי הגנה`,`修羅 · ${f.shura} more blows · +35% damage · no guard`))"),
 ("T(`דוג ${n} דגים`,`Catch ${n} fish`)", "T(n===1?'דוג דג אחד':`דוג ${n} דגים`,`Catch ${n} fish`)"),
]
HE=[
 ("${S.kills||0} אויבים</dd>", "${(S.kills||0)===1?'אויב אחד':(S.kills||0)+' אויבים'}</dd>"),
 ("${sc?` · ${sc} צלקות${sc>=2", "${sc?` · ${sc===1?'צלקת אחת':sc+' צלקות'}${sc>=2"),
 ("out.push([k,`${a} משפחות איכרים`,'עוברות לעבד את האדמות שלך'])", "out.push([k,a===1?'משפחת איכרים אחת':`${a} משפחות איכרים`,a===1?'עוברת לעבד את האדמות שלך':'עוברות לעבד את האדמות שלך'])"),
 ("notes.push(`${g} משפחות איכרים חדשות התיישבו בכפר`)", "notes.push(g===1?'משפחת איכרים חדשה התיישבה בכפר':`${g} משפחות איכרים חדשות התיישבו בכפר`)"),
]
EN=[
 ("${S.kills||0} enemies</dd>", "${(S.kills||0)===1?'1 enemy':(S.kills||0)+' enemies'}</dd>"),
 ("${sc?` · ${sc} scars${sc>=2", "${sc?` · ${sc} scar${sc===1?'':'s'}${sc>=2"),
 ("out.push([k,`${a} peasant families`,'move to farm your lands'])", "out.push([k,a===1?'1 peasant family':`${a} peasant families`,a===1?'moves to farm your lands':'move to farm your lands'])"),
 ("notes.push(`${g} new peasant families settled in the village`)", "notes.push(g===1?'A new peasant family settled in the village':`${g} new peasant families settled in the village`)"),
]
for lang,extra in (('he',HE),('en',EN)):
    p=f'{W}/{lang}.html';s=open(p,encoding='utf-8').read()
    if 'bubPillX06' in s: print(lang,'already patched');continue
    for o,n in COMMON+extra: s=rep(s,o,n,tag=lang)
    open(p,'w',encoding='utf-8').write(s);print(lang,'ok')
