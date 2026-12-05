#!/usr/bin/env python3
"""2026-12-05 run 5: usage  patch_run.py <dir with he.html en.html>
Bugs: #helpFab over the result card's Continue and over P2's 血気 bar in the duel; duel K.O. letterbox cut the canvas HUD in
half; Hebrew duel result masculine for every winner (duel_fem.py); rival as a woman in the rival card / end score / plots;
plurals with 1 (share text, chronicle, boats, provinces, soldiers, vegetables) and "0 gold for doctors"; rival HUD portrait.
Resolution: HUD avatars 128-px buffer (was 48 then blown up), sumo rank kanji not clipped, furyu drawings at device scale.
New: 訪 visitors greet by relationship, retainers speak (vis_block.js)."""
import sys, os, subprocess
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
he = open(D + '/he.html', encoding='utf8').read(); en = open(D + '/en.html', encoding='utf8').read()
F = {'he': he, 'en': en}

def rep(a, b, langs=('he', 'en'), n=1):
    for l in langs:
        c = F[l].count(a)
        assert c == n, (l, a[:70], c)
        F[l] = F[l].replace(a, b)

# --- 女 duel result (scout's duel_fem.py list, same strings in both files) ---
exec(open(H + '/duel_fem.py', encoding='utf8').read().split('for p in sys.argv')[0])
for a, b in R: rep(a, b)
for l in ('he', 'en'): assert "wF?'מנצחת'" in F[l] and 'מנצחת?!' in F[l], l

# --- duel K.O. letterbox: with the canvas HUD (duel/daily, #lyHud hidden) the top band starts below it ---
rep("hy=Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0);g.fillStyle='#000';g.fillRect(0,0,W,hy+hh)",
    "hy=Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0)||(typeof hudCov==='function'&&!hudCov()?104:0);g.fillStyle='#000';g.fillRect(0,0,W,hy+hh)")

# --- HUD avatars: paint the 128-px portrait 1:1 (was squeezed into 48 and blown up again) ---
rep('<div class="lyp ${s}"><canvas width="48" height="48"></canvas>', '<div class="lyp ${s}"><canvas width="128" height="128"></canvas>')
rep("g.clearRect(0,0,48,48);g.imageSmoothingEnabled=false;g.drawImage(portrait(f.look,f.name),0,0,48,48)}catch(e){}o.p.classList",
    "g.clearRect(0,0,128,128);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(portrait(f.look,f.name),0,0,128,128)}catch(e){}o.p.classList")

# --- sumo rank kanji: vertical column 1.05em wide clipped 4-5 px ---
rep('.suRk{writing-mode:vertical-rl;font:400 21px/1.05 ${KJ};', '.suRk{writing-mode:vertical-rl;font:400 21px/1.3 ${KJ};')

# --- furyu drawings at the device's scale (128 buffer shown at 64 css = 1.5x on 3x phones) ---
rep("function s25Drawing(kind,w,h){const c=mkCanvas(w*2,h*2),g=c.getContext('2d');g.scale(2,2);",
    "function s25Drawing(kind,w,h){const _q=Math.min(3,Math.max(2,Math.ceil(window.devicePixelRatio||1))),c=mkCanvas(w*_q,h*_q),g=c.getContext('2d');g.scale(_q,_q);")
rep("d=mkCanvas(128,128);toriiDraw(d.getContext('2d'),k,128,128,'#d8402c');",
    "_q=Math.min(3,Math.max(2,Math.ceil(window.devicePixelRatio||1))),d=mkCanvas(64*_q,64*_q);toriiDraw(d.getContext('2d'),k,64*_q,64*_q,'#d8402c');")

# --- plurals with 1, and no "0 gold for doctors" ---
PL = lambda one, many, x: "${((q)=>q==1?'%s':q+' %s')(%s)}" % (one, many, x)
rep('${r.wins} wins · ${r.prov} provinces ·', PL('1 win', 'wins', 'r.wins') + ' · ' + PL('1 province', 'provinces', 'r.prov') + ' ·', n=2)
rep('${r.wins} ניצחונות · ${r.prov} מחוזות ·', PL('ניצחון אחד', 'ניצחונות', 'r.wins') + ' · ' + PL('מחוז אחד', 'מחוזות', 'r.prov') + ' ·', n=2)
rep('${e.b|0} victories, ${e.c|0} provinces.', PL('1 victory', 'victories', 'e.b|0') + ', ' + PL('1 province', 'provinces', 'e.c|0') + '.')
rep('${e.b|0} ניצחונות, ${e.c|0} מחוזות.', PL('ניצחון אחד', 'ניצחונות', 'e.b|0') + ', ' + PL('מחוז אחד', 'מחוזות', 'e.c|0') + '.')
rep('sent a fishing expedition with ${S.boats} boats', 'sent a fishing expedition with ' + PL('1 boat', 'boats', 'S.boats'), ('en',))
rep('שלח משלחת דיג עם ${S.boats} סירות', 'שלח משלחת דיג עם ' + PL('סירה אחת', 'סירות', 'S.boats'), ('he',))
rep('fx.push(b?`${b} boats were swept away`', "fx.push(b?(b==1?'1 boat was swept away':`${b} boats were swept away`)", ('en',))
rep('fx.push(b?`${b} סירות נסחפו`', "fx.push(b?(b==1?'סירה אחת נסחפה':`${b} סירות נסחפו`)", ('he',))
rep('`Needs ${Math.min(3,i+1)} provinces$', "`Needs ${i?Math.min(3,i+1)+' provinces':'1 province'}$", ('en',))
rep('`דורש ${Math.min(3,i+1)} מחוזות$', "`דורש ${i?Math.min(3,i+1)+' מחוזות':'מחוז אחד'}$", ('he',))
rep('${c.cities.length} provinces · ${prodRate()}', PL('1 province', 'provinces', 'c.cities.length') + ' · ${prodRate()}', ('en',))
rep('${c.cities.length} מחוזות · ${prodRate()}', PL('מחוז אחד', 'מחוזות', 'c.cities.length') + ' · ${prodRate()}', ('he',))
for l in ('he', 'en'):
    for a, b in [('Running ${S.clan.cities.length} provinces:', 'Running ' + PL('1 province', 'provinces', 'S.clan.cities.length') + ':'),
                 ('ניהול ${S.clan.cities.length} מחוזות:', 'ניהול ' + PL('מחוז אחד', 'מחוזות', 'S.clan.cities.length') + ':'),
                 ('set duties in ${nt} provinces', 'set duties in ' + PL('1 province', 'provinces', 'nt')),
                 ('קבעה מס ב־${nt} מחוזות', "קבעה מס ${nt==1?'במחוז אחד':'ב־'+nt+' מחוזות'}")]:
        if a in F[l]: assert F[l].count(a) == 1; F[l] = F[l].replace(a, b)
    assert '${S.clan.cities.length} provinces:' not in F[l] and '${nt} provinces' not in F[l] and 'ב־${nt} מחוזות`' not in F[l], l
rep('${lost} provinces lost', "${lost==1?'1 province':lost+' provinces'} lost", ('en',))
rep('${lost} מחוזות אבדו', "${lost==1?'מחוז אחד אבד':lost+' מחוזות אבדו'}", ('he',))
rep('${S.vegWins||0} victories</div>', PL('1 victory', 'victories', 'S.vegWins||0') + '</div>', ('en',))
rep('${S.vegWins||0} ניצחונות</div>', PL('ניצחון אחד', 'ניצחונות', 'S.vegWins||0') + '</div>', ('he',))
for l in ('he', 'en'):
    for a, b in [('${d} soldiers slipped away home.', "${d==1?'1 soldier':d+' soldiers'} slipped away home."),
                 ('${d} חיילים ערקו הביתה.', "${d==1?'חייל אחד ערק':d+' חיילים ערקו'} הביתה.")]:
        if a in F[l]: assert F[l].count(a) == 1; F[l] = F[l].replace(a, b)
rep('${d} soldiers deserted to ${rvName()}. They left a thank-you note', "${d==1?'1 soldier':d+' soldiers'} deserted to ${rvName()}. ${d==1?'He':'They'} left a thank-you note", ('en',))
rep('${d} חיילים ערקו אל ${rvName()}. הם השאירו מכתב תודה', "${d==1?'חייל אחד ערק':d+' חיילים ערקו'} אל ${rvName()}. ${d==1?'הוא השאיר':'הם השאירו'} מכתב תודה", ('he',))
rep('and ${d} soldiers deserted`', "and ${d==1?'1 soldier':d+' soldiers'} deserted`", ('en',))
rep(' ו־${d} חיילים ערקו`', " ו־${d==1?'חייל אחד ערק':d+' חיילים ערקו'}`", ('he',))
rep("${fee>0?'−'+fmtN(fee):'0'} gold for doctors and ransom · ", "${fee>0?'−'+fmtN(fee)+' gold for doctors and ransom · ':''}", ('en',))
rep("${fee>0?'−'+fmtN(fee):'0'} זהב לרופאים ולכופר · ", "${fee>0?'−'+fmtN(fee)+' זהב לרופאים ולכופר · ':''}", ('he',))

# --- 女 the rival as a woman (Tomoe is Yoshitsune's rival): rival card, end score, plots ---
rep('<div class="eyebrow">היריב לנצח</div><h2>${rvName()}</h2><div class="muted" style="font-size:13px">דרגה ${r.lv} · ${r.prov} מחוזות בצד שלו · ניצחת אותו ${((q)=>q==1?\'פעם אחת\':q+\' פעמים\')(r.lost)}, הוא ניצח ${r.won}</div></div></div>\n <p class="muted" style="font-size:13px">הוא מתחרה בך על יפן ועל מקום בטבלת השיאים. כל מי שמאוכזב ממך מוצא אצלו בית:',
    '<div class="eyebrow">${rvFem05()?\'היריבה לנצח\':\'היריב לנצח\'}</div><h2>${rvName()}</h2><div class="muted" style="font-size:13px">דרגה ${r.lv} · ${r.prov==1?\'מחוז אחד\':r.prov+\' מחוזות\'} בצד ${rvFem05()?\'שלה\':\'שלו\'} · ניצחת ${rvFem05()?\'אותה\':\'אותו\'} ${((q)=>q==1?\'פעם אחת\':q+\' פעמים\')(r.lost)}, ${rvFem05()?\'היא ניצחה\':\'הוא ניצח\'} ${((q)=>q==1?\'פעם אחת\':q+\' פעמים\')(r.won)}</div></div></div>\n <p class="muted" style="font-size:13px">${rvFem05()?\'היא מתחרה\':\'הוא מתחרה\'} בך על יפן ועל מקום בטבלת השיאים. כל מי שמאוכזב ממך מוצא ${rvFem05()?\'אצלה\':\'אצלו\'} בית:', ('he',))
rep("${me>rivalScore()?'נאוטורה חושבת שאתה מקדים אותו. היא לא בטוחה, ולא תגיד בכמה.'",
    "${me>rivalScore()?`נאוטורה חושבת ש${(()=>{try{return fLead04()}catch(e){return false}})()?'את מקדימה':'אתה מקדים'} ${rvFem05()?'אותה':'אותו'}. היא לא בטוחה, ולא תגיד בכמה.`", ('he',))
rep('<div class="eyebrow">The eternal rival</div><h2>${rvName()}</h2><div class="muted" style="font-size:13px">Rank ${r.lv} · ${r.prov} provinces on his side · you beat him ${((q)=>q==1?\'once\':q+\' times\')(r.lost)}, he beat you ${r.won}</div></div></div>\n <p class="muted" style="font-size:13px">He competes with you for Japan and for a place on the leaderboard. Everyone disappointed in you finds a home with him:',
    '<div class="eyebrow">The eternal rival</div><h2>${rvName()}</h2><div class="muted" style="font-size:13px">Rank ${r.lv} · ${r.prov==1?\'1 province\':r.prov+\' provinces\'} on ${rvFem05()?\'her\':\'his\'} side · you beat ${rvFem05()?\'her\':\'him\'} ${((q)=>q==1?\'once\':q+\' times\')(r.lost)}, ${rvFem05()?\'she\':\'he\'} beat you ${((q)=>q==1?\'once\':q+\' times\')(r.won)}</div></div></div>\n <p class="muted" style="font-size:13px">${rvFem05()?\'She\':\'He\'} competes with you for Japan and for a place on the leaderboard. Everyone disappointed in you finds a home with ${rvFem05()?\'her\':\'him\'}:', ('en',))
rep("${me>rivalScore()?'Naotora thinks you’re ahead of him. She isn’t sure, and won’t say by how much.'",
    "${me>rivalScore()?`Naotora thinks you’re ahead of ${rvFem05()?'her':'him'}. She isn’t sure, and won’t say by how much.`", ('en',))
rep("`${rvName()} עקף אותך`", "`${rvName()} ${rvFem05()?'עקפה':'עקף'} אותך`", ('he',))
rep("${sc.total>=rs?'הוא כבר כותב מכתב תלונה.':'הוא לא יכתוב לך. הוא לא צריך.'}",
    "${sc.total>=rs?(rvFem05()?'היא כבר כותבת מכתב תלונה.':'הוא כבר כותב מכתב תלונה.'):(rvFem05()?'היא לא תכתוב לך. היא לא צריכה.':'הוא לא יכתוב לך. הוא לא צריך.')}", ('he',))
rep("נקודות · אתה: ${sc.total.toLocaleString('he-IL')}", "נקודות · ${(()=>{try{return fLead04()}catch(e){return false}})()?'את':'אתה'}: ${sc.total.toLocaleString('he-IL')}", ('he',))
rep("${sc.total>=rs?'He’s already writing a letter of complaint.':'He won’t write to you. He doesn’t need to.'}",
    "${sc.total>=rs?(rvFem05()?'She’s already writing a letter of complaint.':'He’s already writing a letter of complaint.'):(rvFem05()?'She won’t write to you. She doesn’t need to.':'He won’t write to you. He doesn’t need to.')}", ('en',))
rep('פיתה שניים מהאומנים שלך. הסדנאות שלו עובדות', "${rvFem05()?'פיתתה':'פיתה'} שניים מהאומנים שלך. הסדנאות ${rvFem05()?'שלה':'שלו'} עובדות", ('he',))
rep('lured away two of your craftsmen. His workshops', "lured away two of your craftsmen. ${rvFem05()?'Her':'His'} workshops", ('en',))
rep("${rvName()} מתכוון ל${P0.n}", "${rvName()} ${rvFem05()?'מתכוונת':'מתכוון'} ל${P0.n}", ('he',))
rep("הוא בוחר תמיד את מה שאתה הכי נשען עליו. ${pl.s?'הפעם הוא רציני.':'הפעם זה רק ניסיון.'}",
    "${rvFem05()?'היא בוחרת':'הוא בוחר'} תמיד את מה ש${(()=>{try{return fLead04()}catch(e){return false}})()?'את הכי נשענת':'אתה הכי נשען'} עליו. ${pl.s?(rvFem05()?'הפעם היא רצינית.':'הפעם הוא רציני.'):'הפעם זה רק ניסיון.'}", ('he',))
rep("He always picks what you lean on most. ${pl.s?'This time he’s serious.'",
    "${rvFem05()?'She':'He'} always picks what you lean on most. ${pl.s?(rvFem05()?'This time she’s serious.':'This time he’s serious.')", ('en',))
rep("`${rvName()} נאלץ להתחיל מחדש`", "`${rvName()} ${rvFem05()?'נאלצה':'נאלץ'} להתחיל מחדש`", ('he',))
rep("`${rvName()} נפצע קשה בלילה. הוא ישכב חודש`", "`${rvName()} ${rvFem05()?'נפצעה קשה בלילה. היא תשכב':'נפצע קשה בלילה. הוא ישכב'} חודש`", ('he',))
rep("He’ll be bedridden for a month`", "${rvFem05()?'She':'He'}’ll be bedridden for a month`", ('en',))
rep('נשרפו. מחוז אחד מרד בו`', "נשרפו. מחוז אחד מרד ${rvFem05()?'בה':'בו'}`", ('he',))
rep('One province revolted against him`', "One province revolted against ${rvFem05()?'her':'him'}`", ('en',))

# --- appended blocks (before the init call, main scope) ---
CSS = r"""/* 整 2026-12-05e: #helpFab never sits on the fight result panel's Continue (#clStub), and stays out of the duel/daily on
   portrait phones (it covered P2's 血気 bar at 360x740; those modes have their own help) */
try{const st=document.createElement('style');st.id='fabFt05e';st.textContent='body:has(#scr-fight:not([hidden]) #clStub:not([hidden])) #helpFab,body:has(#scr-fight:not([hidden])):has(#x50exit:not([hidden])) #helpFab{display:none!important}@media (orientation:portrait){body:has(#scr-fight:not([hidden])):has(#overlay:not([hidden])) #helpFab{display:none!important}}';document.head.appendChild(st)}catch(e){}
"""
blocks = CSS + open(H + '/rvface_block.js', encoding='utf8').read().rstrip() + '\n' + open(H + '/vis_block.js', encoding='utf8').read().rstrip() + '\n'
for l in ('he', 'en'):
    a = 'v31Init();initTitle();'
    assert F[l].count(a) == 1, (l, 'anchor')
    F[l] = F[l].replace(a, blocks + a)
for l in ('he', 'en'):
    open(D + f'/{l}.html', 'w', encoding='utf8').write(F[l])
print('patched', D)
