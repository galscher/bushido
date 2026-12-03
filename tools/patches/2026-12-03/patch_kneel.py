#!/usr/bin/env python3
"""2026-12-03 daily run.
  命乞い  the kneeling foe speaks: a plea on the kneel card (by kind of foe) and a reply to the player's decision
          at the top of the result scroll; the kneel card, buttons and notes follow the foe's gender; Hebrew buttons are
          infinitives, so they read right for a female hero (Tomoe) too. Text only: odds, gold, honour, grudges unchanged.
  研ぎ    the sword polisher's fee now really restores the blade, at exactly the smithy's repair price (it only took gold).
  評定    war council options you can't afford are disabled (they closed the council silently); choice() learns `dis`,
          and the autopilot never picks a disabled option.
usage: patch_kneel.py work/   (edits work/he.html and work/en.html in place)"""
import sys

def rep(t, a, b, n=1):
    c = t.count(a)
    if c != n:
        raise SystemExit(f'expected {n} got {c}: {a[:90]!r}')
    return t.replace(a, b)

ANCHOR = "v31Init();initTitle();show('title');requestAnimationFrame(frame);"

# plea pools: [he, en]; {masc|fem} follows the FOE's gender. No line addresses the player by gender.
PLEA = {
 'road': [
  ['רק לא בפנים. אמא שלי בכפר עוד חושבת {שאני ילד טוב|שאני ילדה טובה}.', 'Not the face. My mother back in the village still thinks I’m a good {boy|girl}.'],
  ['את הקערה האחרונה שלי אכלתי לפני שלושה ימים. אם זה נגמר כאן, לפחות זה ייגמר מהר.', 'My last bowl of rice was three days ago. If it ends here, at least it ends quickly.'],
  ['גם לי היה פעם אדון. הוא מת, והחרב נשארה רעבה.', 'I had a lord once too. He died, and the sword stayed hungry.'],
  ['שמעתי על החרב הזאת בכל פונדק בדרך. השמועות היו צנועות מדי.', 'I heard of that sword in every inn on this road. The rumours were too modest.'],
  ['אני לא {מבקש|מבקשת} רחמים. רק שמישהו יספר בבית איפה נפלתי.', 'I don’t ask for mercy. Only that someone tells my family where I fell.']],
 'out': [
  ['הכסף בשק, השק מתחת לעץ, והעץ... טוב, יש הרבה עצים.', 'The money’s in a sack, the sack’s under a tree, and the tree… well, there are a lot of trees.'],
  ['אף פעם לא שדדתי מי שלא היה לו מה לתת. זה נחשב משהו?', 'I never robbed anyone who had nothing to give. Does that count for something?'],
  ['החוק? בדרכים האלה החוק הוא מי שעומד אחרון. היום זה לא אני.', 'The law? On these roads the law is whoever’s left standing. Today that isn’t me.'],
  ['גבייה זה עוד לא שוד, נכון?', 'Taking tolls isn’t robbery, is it?']],
 'lord': [
  ['הטירה שלך. המחסנים ריקים, אבל שמות האיכרים רשומים בספר. הם לא אשמים בדבר.', 'The castle is yours. The storehouses are empty, but the farmers’ names are in the ledger. They are guilty of nothing.'],
  ['אבי החזיק בחומות האלה שלושים שנה. אני החזקתי בהן עד הצהריים.', 'My father held these walls for thirty years. I held them until noon.'],
  ['הדגל שלי כבר למטה. מה שיקרה לי עכשיו, שלא יקרה לאנשים שלי.', 'My banner is already down. Whatever happens to me now, let it not happen to my people.'],
  ['{הייתי צריך|הייתי צריכה} לשלוח שליח עם תה, לא עם חיצים.', 'I should have sent an envoy with tea, not with arrows.']],
 'champ': [
  ['כל השנים חיכיתי למי שיוריד אותי על הברכיים. לא חשבתי שזה ירגיש כמו הקלה.', 'All these years I waited for someone to bring me to my knees. I never thought it would feel like relief.'],
  ['״האלוף של המחוז לא כורע,״ כך אמרתי. והנה הברכיים שלי באבק.', '“The province’s champion does not kneel,” I said. And here are my knees in the dust.'],
  ['תלמידים יבואו לשאול איך נפלתי. מה אגיד להם?', 'Students will come to ask how I fell. What shall I tell them?'],
  ['לא חשבתי שאראה את הזירה מלמטה.', 'I never thought I’d see the ring from below.']],
 'foreign': [
  ['אמרו לנו שהאיים האלה חלשים ומפולגים. מישהו שיקר לנו.', 'They told us these islands were weak and divided. Someone lied to us.'],
  ['הספינות עוד מחכות בנמל. אם יש כבוד בארץ הזאת, שיחזרו הביתה ריקות, אבל שלמות.', 'Our ships still wait in the harbour. If there is honour in this land, let them sail home empty, but whole.'],
  ['בארץ שלי {הייתי מצביא|הייתי מצביאה}. כאן אני רק {עוד זר|עוד זרה} בבוץ.', 'In my land I was a general. Here I am only another stranger in the mud.']]}
RE = {
 'joinY': [
  ['מהיום החרב שלי שייכת לבית שלך. היא לא תבייש אותו.', 'From today my sword belongs to your house. It will not shame it.'],
  ['נלחמתי נגדך בכל הכוח. מעכשיו אלחם לצדך באותו כוח.', 'I fought against you with all my strength. Now I fight beside you with the same.'],
  ['בית חדש. הלוואי שיעמוד יותר זמן מהקודם.', 'A new house. May it stand longer than the last.']],
 'joinN': [
  ['תודה על ההצעה. אבל לחרב אחת יש אדון אחד.', 'Thank you for the offer. But one sword has one lord.'],
  ['נשבעתי לבית שנפל היום. אני {הולך|הולכת} איתו.', 'I swore to the house that fell today. I go with it.'],
  ['המורה שלי אמר שמוות טוב שווה יותר מחיים ארוכים. עכשיו נדע אם צדק.', 'My teacher said a good death is worth more than a long life. Now we will see if he was right.']],
 'mercy': [
  ['חיים במתנה. לא ידעתי שעוד נותנים מתנות כאלה בדרכים האלה.', 'A life, as a gift. I didn’t know such gifts were still given on these roads.'],
  ['אזכור את הפנים האלה. בתפילות, לא בנקמה.', 'I will remember that face. In my prayers, not in revenge.'],
  ['אני {הולך|הולכת} הביתה. מזמן לא יכולתי להגיד את המילים האלה.', 'I’m going home. It has been a long time since I could say that.']],
 'mercyG': [
  ['חיים במתנה. יום אחד אחזיר את החוב. בדרך שלי.', 'A life, as a gift. One day I’ll repay the debt. My own way.'],
  ['רחמים? כך מרחמים על כלב. לא אשכח את זה.', 'Mercy? That’s how you pity a dog. I won’t forget it.']],
 'loot': [
  ['גם את הסנדלים? אז אלך הביתה {יחף|יחפה}, ואזכור כל אבן.', 'The sandals too? Then I walk home barefoot, and I’ll remember every stone.'],
  ['קחו הכול. את השם שלי לא תצליחו להעמיס על סוס.', 'Take it all. My name won’t fit on your packhorse.'],
  ['הארנק הזה החליף שלושה בעלים השנה. אני רק {הייתי האחרון|הייתי האחרונה}.', 'That purse has had three owners this year. I was only the latest.']],
 'mine': [
  ['בית משפט? חשבתי שבדרכים האלה כבר אין חוק.', 'A court? I thought these roads had no law left.'],
  ['לפחות שופט. בדרך היו תולים אותי על העץ הקרוב.', 'A judge, at least. On the road they’d have hung me from the nearest tree.']]}

def js_pools(d, i):
    import json
    return '{' + ','.join(f'{k}:' + json.dumps([p[i] for p in v], ensure_ascii=False) for k, v in d.items()) + '}'

def block(i):
    q0, q1 = ('״', '״') if i == 0 else ('“', '”')
    return ("/* ================= 命乞い the kneeling foe speaks (2026-12-03) =================\n"
     "   a plea on the kneel card by kind of foe, and the foe's answer to the decision at the top of the result scroll.\n"
     "   {masc|fem} follows the foe's gender. Text only: odds, gold, honour and grudges are decided by endFight as before. */\n"
     f"var KN_PLEA={js_pools(PLEA, i)},KN_RE={js_pools(RE, i)};\n"
     "function knFem(e){try{return !!(e&&e.look&&e.look.female)}catch(x){return false}}\n"
     "function knG(t,f){return String(t).replace(/\\{([^|{}]*)\\|([^{}]*)\\}/g,(m,a,b)=>f?b:a)}\n"
     "function knKind(e,c){c=c||{};if(c.kind==='foreign'||c.kind==='empire')return'foreign';if(e&&e.champ)return'champ';"
     "if(c.kind==='trade'||(FF&&FF.foeDirty)||/שודד|Bandit/.test((e&&e.name)||''))return'out';if(c.kind==='city')return'lord';return'road'}\n"
     f"function knPlea(e,c){{try{{const a=KN_PLEA[knKind(e,c)];return `<span class=\"knPlea\">{q0}${{knG(a[Math.floor(Math.random()*a.length)],knFem(e))}}{q1}</span>`}}catch(x){{return''}}}}\n"
     f"function knReply(e,c,f,ok,gr,notes){{try{{const k=c==='join'?(ok?'joinY':'joinN'):c==='mercy'?(gr?'mercyG':'mercy'):c==='loot'?'loot':c==='mine'?'mine':'';"
     f"const a=KN_RE[k];if(!a||!Array.isArray(notes))return;notes.unshift(`${{e.name}}: {q0}${{knG(a[Math.floor(Math.random()*a.length)],f)}}{q1}`)}}catch(x){{console.warn('命乞い',x)}}}}\n"
     "try{const st=document.createElement('style');st.id='knCss';st.textContent='.knPlea{display:block;margin-top:7px;color:#ead6ad;font-size:.95em;line-height:1.45}';document.head.appendChild(st)}catch(e){}\n")

def patch(t, lang):
    he = lang == 'he'
    i = 0 if he else 1
    # ---------- 命乞い: the kneel card ----------
    if he:
        t = rep(t, "const c=await choice(`<h2 class=\"win\">ניצחון</h2><p>${E.name} כורע על ברכיו. גורלו בידיך.</p>`,",
                "const kf=knFem(E),kr0=(S.clan.ret||[]).length,kn0=FF.notes.length,c=await choice(`<h2 class=\"win\">ניצחון</h2><p>${E.name} ${kf?'כורעת על ברכיה. גורלה':'כורע על ברכיו. גורלו'} בידיך.${knPlea(E,ctx)}</p>`,")
        t = rep(t, "[{key:'join',label:'הצע לו להצטרף לשבט',sub:`הוא יבחר: להצטרף אליך או למות בכבוד · ${jc}% שיצטרף${jc<20?' · לוחם גאה וחזק, קשה מאוד לגייס':''}`}",
                "[{key:'join',label:`להציע ${kf?'לה':'לו'} להצטרף לשבט`,sub:`${kf?'היא תבחר':'הוא יבחר'}: להצטרף אליך או למות בכבוד · ${jc}% ${kf?'שתצטרף':'שיצטרף'}${jc<20?(kf?' · לוחמת גאה וחזקה, קשה מאוד לגייס':' · לוחם גאה וחזק, קשה מאוד לגייס'):''}`}")
        t = rep(t, "[{key:'mine',label:'העמד אותו לדין',sub:'עבר על חוקי המחוז · חצר המשפט תגזור את דינו'}]",
                "[{key:'mine',label:`להעמיד ${kf?'אותה':'אותו'} לדין`,sub:kf?'עברה על חוקי המחוז · חצר המשפט תגזור את דינה':'עבר על חוקי המחוז · חצר המשפט תגזור את דינו'}]")
        t = rep(t, "{key:'mercy',label:'חוס על חייו ושחרר אותו',cls:'ghost',", "{key:'mercy',label:kf?'לחוס על חייה ולשחרר אותה':'לחוס על חייו ולשחרר אותו',cls:'ghost',")
        t = rep(t, "{key:'loot',label:'קח את כל השלל',cls:'ghost',sub:`${Math.round(gold*1.3)} זהב, −כבוד`}]);",
                "{key:'loot',label:'לקחת את כל השלל',cls:'ghost',sub:`${Math.round(gold*1.3)} זהב, −כבוד`}]);")
        t = rep(t, "FF.notes.push(`${E.name} נשבע לך אמונים והצטרף לשבט! (+${8+E.level*2} לכוח הצבא)`)",
                "FF.notes.push(`${E.name} ${kf?'נשבעה לך אמונים והצטרפה':'נשבע לך אמונים והצטרף'} לשבט! (+${8+E.level*2} לכוח הצבא)`)")
        t = rep(t, "FF.notes.push(`${E.name} מסרב לשרת אדון אחר. הוא בוחר למות בכבוד, כדרך הבושידו.`);honor('gi',1);if(Math.random()<.35){addGrudge({...E,name:`אחיו של ${E.name}`,level:E.level+1},2,'נשבע לנקום את מות אחיו');FF.notes.push(`אחיו של ${E.name} נשבע לנקום בך`)}",
                "FF.notes.push(`${E.name} ${kf?'מסרבת לשרת אדון אחר. היא בוחרת':'מסרב לשרת אדון אחר. הוא בוחר'} למות בכבוד, כדרך הבושידו.`);honor('gi',1);if(Math.random()<.35){addGrudge({...E,name:`${kf?'אחיה':'אחיו'} של ${E.name}`,level:E.level+1},2,kf?'נשבע לנקום את מות אחותו':'נשבע לנקום את מות אחיו');FF.notes.push(`${kf?'אחיה':'אחיו'} של ${E.name} נשבע לנקום בך`)}")
        t = rep(t, "FF.notes.push(`${E.name} נשפט בחצר המשפט`)", "FF.notes.push(`${E.name} ${kf?'נשפטה':'נשפט'} בחצר המשפט`)")
        t = rep(t, "addGrudge(E,1,'לא שוכח את ההשפלה');FF.notes.push(`${E.name} עוזב בשקט, אבל במבט שלו יש טינה`)}}else{gold=Math.round(gold*1.3);honor('meiyo',-2,'בזזת יריב מובס');if(Math.random()<.65){addGrudge(E,3,'בזזת את כל רכושו');FF.notes.push(`${E.name} נשבע שיחזיר לך על הביזה`)}}",
                "addGrudge(E,1,kf?'לא שוכחת את ההשפלה':'לא שוכח את ההשפלה');FF.notes.push(`${E.name} ${kf?'עוזבת בשקט, אבל במבט שלה':'עוזב בשקט, אבל במבט שלו'} יש טינה`)}}else{gold=Math.round(gold*1.3);honor('meiyo',-2,'בזזת יריב מובס');if(Math.random()<.65){addGrudge(E,3,kf?'בזזת את כל רכושה':'בזזת את כל רכושו');FF.notes.push(`${E.name} ${kf?'נשבעה שתחזיר':'נשבע שיחזיר'} לך על הביזה`)}}"
                "\n  knReply(E,c,kf,(S.clan.ret||[]).length>kr0,c==='mercy'&&FF.notes.slice(kn0).some(n=>typeof n==='string'&&n.indexOf(E.name)===0&&/טינה|grudge/.test(n)),FF.notes);")
    else:
        t = rep(t, "const c=await choice(`<h2 class=\"win\">Victory</h2><p>${E.name} kneels. His fate is in your hands.</p>`,",
                "const kf=knFem(E),kr0=(S.clan.ret||[]).length,kn0=FF.notes.length,c=await choice(`<h2 class=\"win\">Victory</h2><p>${E.name} kneels. ${kf?'Her':'His'} fate is in your hands.${knPlea(E,ctx)}</p>`,")
        t = rep(t, "[{key:'join',label:'Invite him to join the clan',sub:`He will choose: join you or die with honor · ${jc}% he’ll join",
                "[{key:'join',label:`Invite ${kf?'her':'him'} to join the clan`,sub:`${kf?'She':'He'} will choose: join you or die with honor · ${jc}% ${kf?'she’ll':'he’ll'} join")
        t = rep(t, "[{key:'mine',label:'Put him on trial',sub:'He broke the laws of the province · the court will decide his fate'}]",
                "[{key:'mine',label:`Put ${kf?'her':'him'} on trial`,sub:kf?'She broke the laws of the province · the court will decide her fate':'He broke the laws of the province · the court will decide his fate'}]")
        t = rep(t, "{key:'mercy',label:'Spare his life and set him free',", "{key:'mercy',label:kf?'Spare her life and set her free':'Spare his life and set him free',")
        t = rep(t, "FF.notes.push(`${E.name} refuses to serve another lord. He chooses to die with honor, the way of bushido.`)",
                "FF.notes.push(`${E.name} refuses to serve another lord. ${kf?'She':'He'} chooses to die with honor, the way of bushido.`)")
        t = rep(t, "addGrudge({...E,name:`The brother of ${E.name}`,level:E.level+1},2,'swore to avenge his brother’s death')",
                "addGrudge({...E,name:`The brother of ${E.name}`,level:E.level+1},2,kf?'swore to avenge his sister’s death':'swore to avenge his brother’s death')")
        # en mercy/loot notes: find and gender them
        import re
        m = re.search(r"FF\.notes\.push\(`\$\{E\.name\} leaves[^`]*`\)", t)
        if not m: raise SystemExit('en mercy note not found')
        old = m.group(0)
        new = old.replace('his eyes', "${kf?'her':'his'} eyes").replace(' his ', " ${kf?'her':'his'} ")
        t = rep(t, old, new)
        m = re.search(r"FF\.notes\.push\(`\$\{E\.name\} swore[^`]*`\)\}\}", t)
        if not m: raise SystemExit('en loot note not found')
        t = rep(t, "addGrudge(E,3,'You looted all his property')", "addGrudge(E,3,kf?'You looted all her property':'You looted all his property')")
        m = re.search(r"FF\.notes\.push\(`\$\{E\.name\} swore[^`]*`\)\}\}", t)
        old = m.group(0)
        new = old.replace(' he ', " ${kf?'she':'he'} ").replace(' his ', " ${kf?'her':'his'} ") + "\n  knReply(E,c,kf,(S.clan.ret||[]).length>kr0,c==='mercy'&&FF.notes.slice(kn0).some(n=>typeof n==='string'&&n.indexOf(E.name)===0&&/טינה|grudge/.test(n)),FF.notes);"
        t = rep(t, old, new)
    t = rep(t, "toast(ok?TX(`忠 ${E2.name} נשבע לך אמונים`,`忠 ${E2.name} swears loyalty to you`):TX(`${E2.name} בוחר למות בכבוד`,`${E2.name} chooses an honorable death`))",
            "toast(ok?TX(`忠 ${E2.name} ${knFem(E2)?'נשבעה':'נשבע'} לך אמונים`,`忠 ${E2.name} swears loyalty to you`):TX(`${E2.name} ${knFem(E2)?'בוחרת':'בוחר'} למות בכבוד`,`${E2.name} chooses an honorable death`))")
    # ---------- 研ぎ: the fee restores the blade at the smithy's price ----------
    if he:
        a = "FF.notes.push(TX(`研ぎ מלטש החרבות לקח ${fee} זהב לתקן את הלהב אחרי הקרב`,`研ぎ The sword polisher took ${fee} gold to restore the blade after the fight`))}}}catch(e){}return o.apply(this,arguments)}}"
    else:
        a = None
    old_pol = ("{const o=endFight;endFight=async function(win){try{if(win&&S&&FF&&E&&!FF.surrender&&!FF.war&&FF.notes&&!XV){const fee=Math.min(Math.floor(S.gold||0),Math.round(15+(E.level||1)*3*(1+(S.streak||0)*.05)));if(fee>0){S.gold-=fee;"
               "FF.notes.push(TX(`研ぎ מלטש החרבות לקח ${fee} זהב לתקן את הלהב אחרי הקרב`,`研ぎ The sword polisher took ${fee} gold to restore the blade after the fight`))}}}catch(e){}return o.apply(this,arguments)}}")
    new_pol = ("{const o=endFight;endFight=async function(win){let tg=0,tS=null;try{if(win&&S&&FF&&E&&!FF.surrender&&!FF.war&&FF.notes&&!XV){const fee=Math.min(Math.floor(S.gold||0),Math.round(15+(E.level||1)*3*(1+(S.streak||0)*.05)));if(fee>0){S.gold-=fee;"
               "tg=Math.floor(fee/(2*(1+(S.forge||0)*.3)));tS=S;"  # 研ぎ 2026-12-03: the fee buys repair at the smithy's own rate (repairCost)
               "FF.notes.push(TX(`研ぎ מלטש החרבות לקח ${fee} זהב לתקן את הלהב אחרי הקרב${tg>0?` (עד ${tg}% ללהב)`:''}`,`研ぎ The sword polisher took ${fee} gold to restore the blade after the fight${tg>0?` (up to +${tg}% blade)`:''}`))}}}catch(e){}"
               "const r=await o.apply(this,arguments);try{if(tg>0&&S&&S===tS&&S.gear&&typeof S.gear.w==='number'){S.gear.w=Math.min(100,S.gear.w+tg);save();try{if(!$('#scr-hub').hidden)renderHub()}catch(e){}}}catch(e){}return r}}")
    t = rep(t, old_pol, new_pol)
    # ---------- 評定: disabled options ----------
    t = rep(t, "b.innerHTML=`${o.label}${o.sub?`<small>${o.sub}</small>`:''}`;b.onclick=()=>{$('#overlay').hidden=true;res(o.key)};card.appendChild(b)}",
            "b.innerHTML=`${o.label}${o.sub?`<small>${o.sub}</small>`:''}`;if(o.dis){b.disabled=true;b.classList.add('chDis');b.setAttribute('aria-disabled','true')}b.onclick=()=>{if(o.dis)return;$('#overlay').hidden=true;res(o.key)};card.appendChild(b)}")
    t = rep(t, "if(autoDecide()){const i=pickAuto(opts),o=opts[i];",
            "if(autoDecide()){let i=pickAuto(opts);if(opts[i]&&opts[i].dis){const j=opts.findIndex(z=>z&&!z.dis);if(j>=0)i=j}const o=opts[i];")
    # the "what's missing" helper re-enables disabled buttons and opens its own card: leave choice() options alone
    t = rep(t, "if(b.closest('#pad,#warPad,.fcard,#lgOv,#pfOv'))continue;const miss=needMiss(btnTxt(b))", "if(b.closest('#pad,#warPad,.fcard,#lgOv,#pfOv,.chDis'))continue;const miss=needMiss(btnTxt(b))")
    t = rep(t, "cls:S.gold>=ct?'':'ghost'}", "cls:S.gold>=ct?'':'ghost',dis:S.gold<ct}")
    t = rep(t, "cls:S.gold>=cs?'':'ghost'}", "cls:S.gold>=cs?'':'ghost',dis:S.gold<cs}")
    if '.choice:disabled' not in t:
        t = rep(t, ANCHOR, "try{const st=document.createElement('style');st.textContent='#ovCard .btn.choice:disabled{opacity:.45;filter:grayscale(.6);cursor:not-allowed}';document.head.appendChild(st)}catch(e){}\n" + ANCHOR)
    # ---------- the 命乞い data block ----------
    t = rep(t, ANCHOR, block(i) + ANCHOR)
    return t

if __name__ == '__main__':
    d = sys.argv[1].rstrip('/')
    for L in ('he', 'en'):
        p = f'{d}/{L}.html'
        t = open(p).read()
        open(p, 'w').write(patch(t, L))
        print('patched', p)
