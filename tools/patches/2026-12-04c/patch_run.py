#!/usr/bin/env python3
"""2026-12-04 run 3: save bugs (guts / near-death save), heir gender, portraits, pixel guard, layout, boss camera,
and 仇 the man who burned the house (story payoff when Kyoto falls).
Usage: python3 patch_run.py work/he.html work/en.html   (each anchor must occur exactly once)"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))

def rep(t, old, new, n=1, tag=''):
    c = t.count(old)
    assert c == n, f'{tag}: expected {n}, found {c}: {old[:90]!r}'
    return t.replace(old, new)

def patch(t, lang):
    he = lang == 'he'
    # 1. guts / near-death save: the weapon layer (c43) must not kill through a save that left 1 HP
    t = rep(t, "const pl=a.isPlayer,dpl=d.isPlayer,before=d.hp,w=c43eq('w');let extraCrit=false;\n const r=o(a,d,k,sure);",
            "const pl=a.isPlayer,dpl=d.isPlayer,before=d.hp,w=c43eq('w');let extraCrit=false;const sv43=(typeof FF!=='undefined'&&FF)?[FF.guts,FF.miracle]:null;\n const r=o(a,d,k,sure);", tag='c43a')
    t = rep(t, "if(pl&&d.hp<=0&&before>0&&nd<delta&&FF&&FF.guts){}",
            "/* 04c: a guts/near-death save left 1 HP: the extra weapon damage must not take it */if(sv43&&d.hp<1&&before>1&&delta<before&&((!sv43[0]&&FF.guts)||(!sv43[1]&&FF.miracle)))d.hp=1;", tag='c43b')
    # 2. the same in real time: a damage multiplier (boss move, broken posture, ki) must not kill through the save
    t = rep(t, "function rtDeal(a,d,M,proj){const h0=d.hp,ft=floatText,",
            "function rtDeal(a,d,M,proj){const sv5=(typeof FF!=='undefined'&&FF)?[FF.guts,FF.miracle]:null,h0=d.hp,ft=floatText,", tag='rt1')
    t = rep(t, "const fixN=s=>(raw>0&&dmg!==raw",
            "if(sv5&&raw>0&&h0>1&&raw<h0&&d.hp<1&&((!sv5[0]&&FF.guts)||(!sv5[1]&&FF.miracle))){dmg=h0-1;d.hp=1}const fixN=s=>(raw>0&&dmg!==raw", tag='rt2')
    # 3. heirs: a daughter is not "the eldest son"; the parent who hands over may be a mother
    t = rep(t, "{k:'chakunan',kj:'嫡男',n:TX('הבן הבכור','The eldest son'),d:TX('הדם של האב: +2 לתכונה החזקה שלו, ועוד +2','His father’s blood: +2 to his strongest trait, and +2 more')}",
            "{k:'chakunan',kj:'嫡男',n:TX('הבן הבכור','The eldest son'),d:TX('הדם של האב: +2 לתכונה החזקה שלו, ועוד +2','His father’s blood: +2 to his strongest trait, and +2 more'),f:{kj:'長女',n:TX('הבת הבכורה','The eldest daughter'),d:TX('הדם של האב: +2 לתכונה החזקה שלה, ועוד +2','Her father’s blood: +2 to her strongest trait, and +2 more')}}", tag='kd1')
    t = rep(t, "d:TX('נישואי ברית עם בית אחר: מביא איתו 300 חיילים','A marriage alliance with another house: he brings 300 soldiers')}",
            "d:TX('נישואי ברית עם בית אחר: מביא איתו 300 חיילים','A marriage alliance with another house: he brings 300 soldiers'),f:{kj:'嫁',n:TX('הכלה מבית הברית','The bride from an allied house'),d:TX('נישואי ברית עם בית אחר: מביאה איתה 300 חיילים','A marriage alliance with another house: she brings 300 soldiers')}}", tag='kd2')
    t = rep(t, "d:TX('נאמן מוכשר שאומץ לבית: מתחיל 5 דרגות גבוה יותר','A gifted retainer adopted into the house: starts 5 levels higher')}];",
            "d:TX('נאמן מוכשר שאומץ לבית: מתחיל 5 דרגות גבוה יותר','A gifted retainer adopted into the house: starts 5 levels higher'),f:{kj:'養女',n:TX('הבת המאומצת','The adopted daughter'),d:TX('נאמנה מוכשרת שאומצה לבית: מתחילה 5 דרגות גבוה יותר','A gifted retainer adopted into the house: starts 5 levels higher')}}];\n"
            "/* 04c: the head of the house now (a daughter after succession, or Tomoe) */const kdLordF=()=>{try{if(((S.clan&&S.clan.gen)|0)>1&&S.look&&S.look.female!=null)return !!S.look.female;return !!HEROES[S.hero].female}catch(e){return false}};\n"
            "const kdKind=(j,fem)=>{const K=KD_KIND[j],o=fem&&K.f?Object.assign({},K,K.f):Object.assign({},K);delete o.f;if(kdLordF())o.d=o.d.replace('הדם של האב','הדם של האם').replace('father’s blood','mother’s blood');return o};", tag='kd3')
    t = rep(t, "out.push({h,kind:KD_KIND[j],given:TX(nm[0],nm[1])})", "out.push({h,fem,kind:kdKind(j,fem),given:TX(nm[0],nm[1])})", tag='kd4')
    t = rep(t, "sp:(S.clan&&S.clan.spouse&&S.clan.spouse.name)||''}}",
            "sp:(S.clan&&S.clan.spouse&&S.clan.spouse.name)||'',fem:kdLordF()}}", tag='kd5')
    t = rep(t, "function kdSucceed(c){const H=HEROES[c.h];if(!H)return;let before=0;",
            "function kdSucceed(c){const H=HEROES[c.h];if(!H)return;const oF=kdLordF(),hF=c.fem!=null?!!c.fem:kdFem(c.h);let before=0;", tag='kd6')
    t = rep(t, "const soc=kdSociety(c.kind.k,{name:S.name,sold:kdSold});", "const soc=kdSociety(c.kind.k,{name:S.name,sold:kdSold,fem:hF});", tag='kd7')
    t = rep(t, "${TX(`${esc(old.name)} מוסר את החרב, את הקאמון ואת הבית. ${c.kind.n} כורע ומקבל אותם, מאומן בדרך של ${H.name}. האב יעמוד לצידו כנאמן, והרוחות של כל האבות ישמרו על השושלת.`,`${esc(old.name)} hands over the sword, the crest and the house. ${c.kind.n} kneels and receives them, trained in the way of ${H.name}. The father will stand beside him as a retainer, and the spirits of every ancestor will guard the line.`)}",
            "${TX(`${esc(old.name)} ${oF?'מוסרת':'מוסר'} את החרב, את הקאמון ואת הבית. ${c.kind.n} ${hF?'כורעת ומקבלת':'כורע ומקבל'} אותם, ${hF?'מאומנת':'מאומן'} בדרך של ${H.name}. ${oF?'האם תעמוד':'האב יעמוד'} ${hF?'לצידה':'לצידו'} ${oF?'כנאמנה':'כנאמן'}, והרוחות של כל האבות ישמרו על השושלת.`,`${esc(old.name)} hands over the sword, the crest and the house. ${c.kind.n} kneels and receives them, trained in the way of ${H.name}. The ${oF?'mother':'father'} will stand beside ${hF?'her':'him'} as a retainer, and the spirits of every ancestor will guard the line.`)}", tag='kd8')
    t = rep(t, "אתה נשאר לצידו כנאמן, וכל אב מוסיף ברכה לשושלת.`,`The world goes on: the provinces, the treasury, the army and the story. The heir starts younger (about a third of your level), with every heirloom of the house: weapons, armour, the crest, the tea treasures. You stay beside him as a retainer, and every ancestor adds a blessing to the line.`",
            "${kdLordF()?'את נשארת לצד היורש כנאמנה':'אתה נשאר לצד היורש כנאמן'}, וכל אב מוסיף ברכה לשושלת.`,`The world goes on: the provinces, the treasury, the army and the story. The heir starts younger (about a third of your level), with every heirloom of the house: weapons, armour, the crest, the tea treasures. You stay beside the heir as a retainer, and every ancestor adds a blessing to the line.`", tag='kd9')
    # kdSociety: the realm speaks of a daughter (chakunan/muko/yoshi texts and the chronicle line)
    t = rep(t, " const k=KD(),lab={chakunan:TX('הבכור','the eldest'),jitsu:TX('ילד הבית','a child of the house'),daughter:TX('בת הבית','a daughter of the house'),muko:TX('בן חורג־חתן','a son-in-law'),yoshi:TX('בן מאומץ','an adopted son'),marriage:TX('נישואים','marriage')}[kind]||'';",
            " const FM5=kind==='daughter'||!!(o&&o.fem);if(FM5){const SW5=[['הבן של האדון.','הבת של האדון.'],['The lord’s own son.','The lord’s own daughter.'],['הבית של אשתו שולח','הבית של בעלה שולח'],['His wife’s house sends','Her husband’s house sends'],['הזקנים חושדים בזר שנכנס בנישואים.','הזקנים חושדים בזרה שנכנסה בנישואים.'],['קנאה: למה הוא ולא בנו של אחד מאיתנו?','קנאה: למה היא ולא בתו של אחד מאיתנו?'],['Jealousy: why him, and not the son of one of us?','Jealousy: why her, and not the daughter of one of us?']];for(let i=0;i<R.length;i++)if(typeof R[i]==='string')for(const p of SW5)R[i]=R[i].split(p[0]).join(p[1])}\n"
            " const k=KD(),lab={chakunan:FM5?TX('הבכורה','the eldest daughter'):TX('הבכור','the eldest'),jitsu:TX('ילד הבית','a child of the house'),daughter:TX('בת הבית','a daughter of the house'),muko:FM5?TX('כלה מבית הברית','a bride from an allied house'):TX('בן חורג־חתן','a son-in-law'),yoshi:FM5?TX('בת מאומצת','an adopted daughter'):TX('בן מאומץ','an adopted son'),marriage:TX('נישואים','marriage')}[kind]||'';", tag='kd10')
    t = rep(t, "TX(`${o&&o.name||''} ירש את הבית (${lab})`,", "TX(`${o&&o.name||''} ${FM5?'ירשה':'ירש'} את הבית (${lab})`,", tag='kd11')
    # 4. the heir's victory line names the real parent (the last record in the line), with that parent's gender
    t = rep(t, "who=S.name;text=pk[he05?0:1].replace(/\\{F\\}/g,H0.name).replace(/\\{([^|}]*)\\|([^}]*)\\}/g,(_,m,f)=>H0.female?f:m)}",
            "who=S.name;let pn5=H0.name,pf5=!!H0.female;try{const L5=S.lineage||[],r5=L5[L5.length-1];if(r5&&r5.name){pn5=r5.name;pf5=r5.fem!=null?!!r5.fem:!!(HEROES[r5.hero]||{}).female}}catch(e){}text=pk[he05?0:1].replace(/\\{F\\}/g,pn5).replace(/\\{([^|}]*)\\|([^}]*)\\}/g,(_,m,f)=>pf5?f:m)}", tag='vh')
    # 5. daily / duel / board portraits: redraw at the size they are shown (no 6x blocky upscale of a 48px buffer)
    t = rep(t, "function heroCanvas(i,size){const h=HEROES[i],c=mkCanvas(48,48),g=c.getContext('2d');g.imageSmoothingEnabled=true;g.drawImage(portrait({...h.look,hero:1},'x50h'+i),0,0,48,48);",
            "function hcUp5(c,src,n){try{if(!src||!src.width)return;requestAnimationFrame(()=>{try{if(!c.isConnected){if((n|0)<6)setTimeout(()=>hcUp5(c,src,(n|0)+1),120);return}const w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;const d=window.devicePixelRatio||1,N=Math.min(512,Math.round(w*d)),M=Math.min(512,Math.round(h*d));if(N<=c.width)return;c.style.width=w+'px';c.style.height=h+'px';c.width=N;c.height=M;const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(src,0,0,N,M)}catch(e){}})}catch(e){}}\n"
            "function heroCanvas(i,size){const h=HEROES[i],c=mkCanvas(48,48),g=c.getContext('2d');g.imageSmoothingEnabled=true;const src5=portrait({...h.look,hero:1},'x50h'+i);g.drawImage(src5,0,0,48,48);hcUp5(c,src5);", tag='hc')
    t = rep(t, "function lookCanvas(look,key){const c=mkCanvas(48,48),g=c.getContext('2d');g.imageSmoothingEnabled=true;g.drawImage(portrait(look,key),0,0,48,48);return c}",
            "function lookCanvas(look,key){const c=mkCanvas(48,48),g=c.getContext('2d');g.imageSmoothingEnabled=true;const src5=portrait(look,key);g.drawImage(src5,0,0,48,48);hcUp5(c,src5);return c}", tag='lc')
    # 6. pixel-scale guard: whole scales only (0.964 dropped every 28th column) and object-fit:cover measured right
    t = rep(t, "const k=r.width*d/nw,ok=k>=.97&&Math.abs(k-Math.round(k))<.04;",
            "const nh=el.tagName==='CANVAS'?el.height:el.naturalHeight,cv=el.tagName==='IMG'&&nh&&getComputedStyle(el).objectFit==='cover',k=(cv?Math.max(r.width/nw,r.height/nh):r.width/nw)*d,ok=k>=.995&&Math.abs(k-Math.round(k))<.012;", tag='pxg')
    # 7. map banner subtitle fits a phone (it was cut by a third in English)
    if he:
        t = rep(t, "$('#mapArmy').innerHTML=`כוח הצבא שלך: <bdi dir=\"ltr\">${ap.total}</bdi> · <bdi dir=\"ltr\">${S.clan.cities.length}/100</bdi> מחוזות בשליטתך · תואר: ${lordTitle()}`;",
                "$('#mapArmy').innerHTML=`צבא <bdi dir=\"ltr\">${ap.total}</bdi> · <bdi dir=\"ltr\">${S.clan.cities.length}/100</bdi> מחוזות · ${lordTitle()}`;", tag='ma')
    else:
        t = rep(t, "$('#mapArmy').innerHTML=`Your army strength: <bdi>${ap.total}</bdi> · <bdi>${S.clan.cities.length}/100</bdi> provinces under your rule · title: ${lordTitle()}`;",
                "$('#mapArmy').innerHTML=`Army <bdi>${ap.total}</bdi> · <bdi>${S.clan.cities.length}/100</bdi> provinces · ${lordTitle()}`;", tag='ma')
    # 8. VN choice buttons to the advisor: infinitives (the advisor may be a man)
    t = rep(t, "['fair','אמרי להם שהמס נשאר כשהיה',", "['fair','לומר להם שהמס נשאר כשהיה',", tag='vn1')
    t = rep(t, "['stern','אל תגידי להם דבר. שינחשו',", "['stern','לא לומר להם דבר. שינחשו',", tag='vn2')
    # 9. boss reveal: the first close-up keeps both fighters and the boss's head in frame
    t = rep(t, " if(t<1700)return[1.9,P.x+70*(P.facing||1),Math.min(1,dt*.008)];",
            " if(t<1700){const bg5=E.giant||E.tier==='boss'||E.tier==='mini'||((E.look&&E.look.scale)||1)>1.15;return bg5?[1.3,(P.x+E.x)/2,Math.min(1,dt*.008)]:[1.9,P.x+70*(P.facing||1),Math.min(1,dt*.008)]}", tag='cam')
    # bridge for the 仇 block: names declared inside the duel/story block
    t = rep(t, "/* ================= the score of the Way: one number", "/* 04c bridge for the 仇 block (end of file) */var KYB5={sty:()=>STY(),busy:()=>STBUSY,xv:()=>XV,head:id=>{try{return sgHead(id)}catch(e){return ''}}};\n/* ================= the score of the Way: one number", tag='bridge')
    # epilogue hook
    t = rep(t, "STEND[stL()](S.name)", "(window.kyoEnd5||(s=>s))(STEND[stL()](S.name))", tag='end')
    # 10. CSS: dialog footer covers the card's bottom padding; duel/daily bar aligned with its body on desktop
    css = ("html body:not(#u):not(#v) :is(.x50ov,.v40ov)>.bar{padding-inline:max(16px,calc(50% - 310px))!important}"
           "html body:not(#u):not(#v) #ovCard>.ovfoot,html body:not(#u):not(#v) #ovCard>.fd-btns{bottom:-21px;margin-bottom:-20px}")
    # 11. 仇 block before the start line
    blk = open(H + '/kyo_block.js').read()
    t = rep(t, "/* ===== end 2026-12-04b ===== */\nv31Init();initTitle();show('title');requestAnimationFrame(frame);",
            "/* ===== end 2026-12-04b ===== */\n" + blk.replace('/*CSS04C*/', css) + "\nv31Init();initTitle();show('title');requestAnimationFrame(frame);", tag='blk')
    return t

for p in sys.argv[1:]:
    lang = 'he' if p.endswith('he.html') else 'en'
    t = open(p).read(); t = patch(t, lang); open(p, 'w').write(t); print('patched', p)
