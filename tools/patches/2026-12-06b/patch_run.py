#!/usr/bin/env python3
"""2026-12-06 run 2: saga Acts II-IV + endings feminine (sgFem07 table), lady/woman in the spoils and join decks,
Kyoto 仇 epilogue line in the saga ending, neutral 大凶 omikuji, plurals/zeros in estate and war texts,
activities/armory banner art clear of Back, stance badge at 360, view-only board name wraps.
usage: patch_run.py <work dir with he.html en.html> <saga_fem_pairs.json>"""
import sys, json
W = sys.argv[1]
he = open(W + '/he.html').read(); en = open(W + '/en.html').read()
def rep(d, a, b, n=1):
    c = d.count(a); assert c == n, (a[:70], c, n); return d.replace(a, b)
FL = "(()=>{try{return fLead04()}catch(e){return false}})()"

# ---- 1. saga Acts II-IV and endings feminine (he only): extend T07, open the gate for the final choice
P = json.load(open(sys.argv[2]))['pairs']
for a, b in P: assert he.count(a) >= 1, a
END = '[">מה תעשה?<", ">מה תעשי?<"]];'
he = rep(he, END, END[:-2] + ',\n ' + ','.join(json.dumps([a, b], ensure_ascii=False) for a, b in P) + '];')
he = rep(he, "const saga07=h=>typeof h==='string'&&h.includes('物語 · ');",
              "const saga07=h=>typeof h==='string'&&(h.includes('物語 · ')||h.includes('הרגע האחרון</h2>'));")

# ---- 2. spoils / join decks: my lady, this woman
he = rep(he, "say:dealer==='gonbei'?'גונביי גורר שלוש תיבות סגורות. ״אחת לאדוני, שתיים לצבא. איזו אדוני רוצה?״':",
 f"say:dealer==='gonbei'?({FL}?'גונביי גורר שלוש תיבות סגורות. ״אחת לגבירתי, שתיים לצבא. איזו גבירתי רוצה?״':'גונביי גורר שלוש תיבות סגורות. ״אחת לאדוני, שתיים לצבא. איזו אדוני רוצה?״'):")
en = rep(en, "say:dealer==='gonbei'?'Gonbei drags in three closed chests. “One for my lord, two for the army. Which does my lord want?”':",
 f"say:dealer==='gonbei'?({FL}?'Gonbei drags in three closed chests. “One for my lady, two for the army. Which does my lady want?”':'Gonbei drags in three closed chests. “One for my lord, two for the army. Which does my lord want?”'):")
FF = "(E&&E.look&&E.look.female)"
he = rep(he, "const i=await fateDeal({eyebrow:`${jc}% שיצטרף`,title:`מה יבחר ${E.name}?`,dealer:'kanbei',backKj:'忠',say:'״שלושה גורלות אפשריים לאיש הזה, אדוני. בחר אחד, ואני אכבד אותו.״',\n  cards:outs.map(ok=>ok?{kj:'忠',n:'נשבע אמונים',d:`${E.name} מצטרף לשבט`,tone:'good'}:{kj:'死',n:'בוחר למות בכבוד',d:'כדרך הבושידו',tone:'bad'})});",
 "const ff=!!" + FF + ",fl=" + FL + ";const i=await fateDeal({eyebrow:`${jc}% ${ff?'שתצטרף':'שיצטרף'}`,title:`מה ${ff?'תבחר':'יבחר'} ${E.name}?`,dealer:'kanbei',backKj:'忠',say:`״שלושה גורלות אפשריים ל${ff?'אישה הזאת':'איש הזה'}, ${fl?'גבירתי. בחרי':'אדוני. בחר'} אחד, ואני אכבד אותו.״`,\n  cards:outs.map(ok=>ok?{kj:'忠',n:ff?'נשבעת אמונים':'נשבע אמונים',d:`${E.name} ${ff?'מצטרפת':'מצטרף'} לשבט`,tone:'good'}:{kj:'死',n:ff?'בוחרת למות בכבוד':'בוחר למות בכבוד',d:'כדרך הבושידו',tone:'bad'})});")
en = rep(en, "const i=await fateDeal({eyebrow:`${jc}% he’ll join`,title:`What will he choose: ${E.name}?`,dealer:'kanbei',backKj:'忠',say:'“Three possible fates for this man, my lord. Choose one, and I’ll honor it.”',",
 "const ff=!!" + FF + ",fl=" + FL + ";const i=await fateDeal({eyebrow:`${jc}% ${ff?'she’ll':'he’ll'} join`,title:`What will ${ff?'she':'he'} choose: ${E.name}?`,dealer:'kanbei',backKj:'忠',say:`“Three possible fates for this ${ff?'woman':'man'}, my ${fl?'lady':'lord'}. Choose one, and I’ll honor it.”`,")

# ---- 3. Kyoto vow epilogue in the saga ending's "what became of them"
K = "const fates=SGFATE.filter(f=>{try{return f[0](F)}catch(e){return false}}).map(f=>sgT([f[1],f[2]]));"
for nm in ('he', 'en'):
    d = he if nm == 'he' else en
    d = rep(d, K, K + "try{const k5=window.kyoEnd5&&String(window.kyoEnd5('')).replace(/<[^>]*>/g,'').trim();if(k5)fates.push('仇 '+k5)}catch(e){}")
    if nm == 'he': he = d
    else: en = d

# ---- 4. omikuji 大凶 no longer speaks to a man (he)
he = rep(he, "d:'אתה מתחיל עם 80% חיים, והיריב מכה חזק יותר ב־15%'", "d:'מתחילים את הקרב עם 80% חיים, והיריב מכה חזק יותר ב־15%'")

# ---- 5. plurals and zeros
he = rep(he, "fx.push('מחסני האורז ריקים',`${p2} משפחות איכרים עזבו`,'−8 מורל')",
             "fx.push('מחסני האורז ריקים',...(p2?[p2==1?'משפחת איכרים אחת עזבה':`${p2} משפחות איכרים עזבו`]:[]),'−8 מורל')")
en = rep(en, "fx.push('The rice stores are empty',`${p2} peasant families left`,'−8 morale')",
             "fx.push('The rice stores are empty',...(p2?[p2==1?'One peasant family left':`${p2} peasant families left`]:[]),'−8 morale')")
he = rep(he, "fx.push(`${p2} משפחות איכרים ו־${s2} חיילים חלו ומתו`)",
 "fx.push(p2&&s2?`${p2==1?'משפחת איכרים אחת':p2+' משפחות איכרים'} ו־${s2==1?'חייל אחד':s2+' חיילים'} חלו ומתו`:p2?(p2==1?'משפחת איכרים אחת חלתה ומתה':`${p2} משפחות איכרים חלו ומתו`):s2?(s2==1?'חייל אחד חלה ומת':`${s2} חיילים חלו ומתו`):'המגפה חלפה בלי קורבנות')")
en = rep(en, "fx.push(`${p2} peasant families and ${s2} soldiers fell sick and died`)",
 "fx.push(p2||s2?[p2?(p2==1?'One peasant family':p2+' peasant families'):'',s2?(s2==1?'one soldier':s2+' soldiers'):''].filter(x=>x).join(' and ').replace(/^o/,'O')+' fell sick and died':'The plague passed without victims')")
# the later (prepared-for) disaster definitions
he = rep(he, "fx.push('המחסנים התרוקנו',`${p2} משפחות עזבו`)", "fx.push('המחסנים התרוקנו',...(p2?[p2==1?'משפחה אחת עזבה':`${p2} משפחות עזבו`]:[]))")
en = rep(en, "fx.push('The stores emptied',`${p2} families left`)", "fx.push('The stores emptied',...(p2?[p2==1?'One family left':`${p2} families left`]:[]))")
he = rep(he, "fx.push(`${p2} משפחות ו־${s2} חיילים מתו`)", "fx.push(p2&&s2?`${p2==1?'משפחה אחת':p2+' משפחות'} ו־${s2==1?'חייל אחד':s2+' חיילים'} מתו`:p2?(p2==1?'משפחה אחת מתה':`${p2} משפחות מתו`):s2?(s2==1?'חייל אחד מת':`${s2} חיילים מתו`):'המגפה חלפה בלי קורבנות')")
en = rep(en, "fx.push(`${p2} families and ${s2} soldiers died`)", "fx.push(p2||s2?[p2?(p2==1?'One family':p2+' families'):'',s2?(s2==1?'one soldier':s2+' soldiers'):''].filter(x=>x).join(' and ').replace(/^o/,'O')+' died':'The plague passed without victims')")
for nm in ('he', 'en'):
    d = he if nm == 'he' else en
    d = rep(d, "add('侍',`${ret.length} שומרי ראש ברמה ${Math.round(lv)}", "add('侍',`${ret.length==1?'שומר ראש אחד':ret.length+' שומרי ראש'} ברמה ${Math.round(lv)}")
    d = rep(d, "`${ret.length} retainers at level ${Math.round(lv)}", "`${ret.length==1?'1 retainer':ret.length+' retainers'} at level ${Math.round(lv)}")
    if nm == 'he': he = d
    else: en = d
he = rep(he, "S.gold-=l;notes.push(`${gi('paper-lantern')} גנבים פרצו לבית המכס", "S.gold-=l;if(l>0)notes.push(`${gi('paper-lantern')} גנבים פרצו לבית המכס")
en = rep(en, "S.gold-=l;notes.push(`${gi('paper-lantern')} Thieves broke into the customs house", "S.gold-=l;if(l>0)notes.push(`${gi('paper-lantern')} Thieves broke into the customs house")
he = rep(he, "fx.push(`${b.n} נשרף`)}fx.push(`−${g} זהב`);break}", "fx.push(`${b.n} נשרף`)}if(g>0)fx.push(`−${g} זהב`);break}", 2)
en = rep(en, "fx.push(`${b.n} burned`)}fx.push(`−${g} gold`);break}", "fx.push(`${b.n} burned`)}if(g>0)fx.push(`−${g} gold`);break}", 2)
he = rep(he, "fx.push(`${n?'ספינת מלחמה אחת ':''}${b?'וסירת דיג אחת ':''}טבעו`)",
             "fx.push(n&&b?'ספינת מלחמה אחת וסירת דיג אחת טבעו':n?'ספינת מלחמה אחת טבעה':b?'סירת דיג אחת טבעה':'הסופה חלפה, ואף ספינה לא טבעה')")
en = rep(en, "fx.push(`${n?'One warship ':''}${b?'and one fishing boat ':''} sank`)",
             "fx.push(n&&b?'One warship and one fishing boat sank':n?'One warship sank':b?'One fishing boat sank':'The storm passed and no ship sank')")
he = rep(he, "jus:n=>`${n} פושעים הובאו לדין`", "jus:n=>n==1?'פושע אחד הובא לדין':`${n} פושעים הובאו לדין`")
he = rep(he, "gru:n=>`${n} נשבעו לנקום`,plu:n=>`${n} ביזות`", "gru:n=>n==1?'אחד נשבע לנקום':`${n} נשבעו לנקום`,plu:n=>n==1?'ביזה אחת':`${n} ביזות`")
he = rep(he, "blood:n=>`${n} הרוגים`", "blood:n=>n==1?'הרוג אחד':`${n} הרוגים`")
en = rep(en, "jus:n=>`${n} criminals brought to trial`", "jus:n=>`${n==1?'1 criminal':n+' criminals'} brought to trial`")
en = rep(en, "plu:n=>`${n} plunders`", "plu:n=>n==1?'1 plunder':`${n} plunders`")
he = rep(he, "${res.kills} אויבים הובסו ·", "${res.kills==1?'אויב אחד הובס':res.kills+' אויבים הובסו'} ·")
en = rep(en, "${res.kills} enemies defeated ·", "${res.kills==1?'1 enemy':res.kills+' enemies'} defeated ·")
he = rep(he, "${G.lostMe} חיילים אבדו`", "${G.lostMe==1?'חייל אחד אבד':G.lostMe?G.lostMe+' חיילים אבדו':'אף חייל לא אבד'}`")
en = rep(en, "${G.lostMe} men lost`", "${G.lostMe==1?'1 man lost':G.lostMe?G.lostMe+' men lost':'no men lost'}`")

# ---- 6. resolution / layout
for nm in ('he', 'en'):
    d = he if nm == 'he' else en
    # activities banner: the koi/cavalry/drum/tanuki/cat no longer cover Back and stay inside the banner (128 px = whole cells)
    d = rep(d, "return I('ac'+k,[[k,k==='i_w_fan'?100:162,0,k==='i_w_fan'?76:30]])", "return I('ac'+k,[[k,k==='i_w_fan'?100:128,80,k==='i_w_fan'?40:14]])")
    d = rep(d, "['i_u_taisho',128,64,14]", "['i_u_taisho',128,80,14]")
    k = d.index('</style>')
    d = d[:k] + "\n/* 2026-12-06b stance badge clear of the first action at 360; my own row's name wraps on the board */ @media(max-width:374px){#rtPad .kmaeK{right:-12px}} .hs-table tr.me td:nth-child(2){white-space:normal;overflow-wrap:anywhere;min-width:64px}\n" + d[k:]
    if nm == 'he': he = d
    else: en = d

open(W + '/he.html', 'w').write(he); open(W + '/en.html', 'w').write(en); print('ok')
