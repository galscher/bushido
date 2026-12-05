#!/usr/bin/env python3
"""2026-12-05 run 6.
女 a female rival is no longer "him" (end board, rival-letter clip caption, era card x2, festival spirit act, court guide).
女 Tomoe / a daughter at the head of the house: fate-card flavour lines, Ryuzan's racket ("my lord"), and the Hebrew choice
   labels and sub-texts addressed to the player (masculine imperatives -> feminine) via one outermost choice() wrapper (text only).
xvHelp: a stray non-object 'bushido-xvhelp' no longer throws and leaves a duel half-started.
.ptsfly hidden over the spoils fate-card deck; Hebrew boss HP bar laid out right-to-left.
en: 'honour' -> 'honor'; Ryuzan's opening quote mark."""
import sys,os
FL="(()=>{try{return fLead04()}catch(e){return false}})()"
COMMON=[
 ("if(auto){const sh=LSget('bushido-xvhelp',{});if(sh[XV.mode])return;",
  "if(auto){let sh=LSget('bushido-xvhelp',{});if(!sh||typeof sh!=='object')sh={};if(sh[XV.mode])return;"),
 ("body:has(#overlay:not([hidden]) .rscRoot) .ptsfly{display:none!important}",
  "body:has(#overlay:not([hidden]) .rscRoot) .ptsfly,body:has(#overlay:not([hidden]) .fdeck) .ptsfly{display:none!important}"),
 ("g.font=\"18px 'Suez One',serif\";g.textAlign='left';g.lineWidth=4;g.strokeStyle='#000';g.fillStyle='#f1e3c3';g.strokeText(E.name,x0,y0-6);g.fillText(E.name,x0,y0-6);\n  g.fillStyle='rgba(0,0,0,.75)';g.fillRect(x0-2,y0-2,w+4,12);g.fillStyle='#e6b450';g.fillRect(x0,y0,w*lg,8);g.fillStyle='#8a1410';g.fillRect(x0,y0,w*fr,8);",
  "const rb=!!RTT(1,0),nx=rb?x0+w:x0;g.font=\"18px 'Suez One',serif\";g.textAlign=rb?'right':'left';g.lineWidth=4;g.strokeStyle='#000';g.fillStyle='#f1e3c3';g.strokeText(E.name,nx,y0-6);g.fillText(E.name,nx,y0-6);\n  g.fillStyle='rgba(0,0,0,.75)';g.fillRect(x0-2,y0-2,w+4,12);g.fillStyle='#e6b450';g.fillRect(rb?x0+w-w*lg:x0,y0,w*lg,8);g.fillStyle='#8a1410';g.fillRect(rb?x0+w-w*fr:x0,y0,w*fr,8);"),
 # festival spirit act (T(he,en) in both docs)
 ("T('היריב שלך מהנהן ונעלם בין הפנסים. הכבוד שלו עובר אליך.','Your rival nods and fades between the lanterns. His honor passes to you.')",
  "(rvFem05()?T('היריבה שלך מהנהנת ונעלמת בין הפנסים. הכבוד שלה עובר אליך.','Your rival nods and fades between the lanterns. Her honor passes to you.'):T('היריב שלך מהנהן ונעלם בין הפנסים. הכבוד שלו עובר אליך.','Your rival nods and fades between the lanterns. His honor passes to you.'))"),
 ("w:()=>T('שלושים ושישה אנשים עוקבים אחריך, ומי שמתאכזב ממך עובר אל היריב. כאן רואים גם מה היועץ שלו זומם.','Thirty-six people are watching you. Those you disappoint drift to your rival, and here you read what his strategist is planning.'),",
  "w:()=>{const f=(()=>{try{return rvFem05()}catch(e){return false}})();return f?T('שלושים ושישה אנשים עוקבים אחריך, ומי שמתאכזב ממך עובר אל היריבה. כאן רואים גם מה היועץ שלה זומם.','Thirty-six people are watching you. Those you disappoint drift to your rival, and here you read what her strategist is planning.'):T('שלושים ושישה אנשים עוקבים אחריך, ומי שמתאכזב ממך עובר אל היריב. כאן רואים גם מה היועץ שלו זומם.','Thirty-six people are watching you. Those you disappoint drift to your rival, and here you read what his strategist is planning.')},"),
 ("T(`היריב שלך במסע הזה: <b>${rvName()}</b>","T(`${rvFem05()?'היריבה':'היריב'} שלך במסע הזה: <b>${rvName()}</b>"),
]
HE=[
 ("name:`${rvName()} (היריב שלך)`","name:`${rvName()} (${rvFem05()?'היריבה':'היריב'} שלך)`"),
 ("caption(g,'היריב לנצח','מכתב אתגר הגיע לשער')","caption(g,rvFem05()?'היריבה לנצח':'היריב לנצח','מכתב אתגר הגיע לשער')"),
 ("<p class=\"muted\" style=\"font-size:13px\">היריב שלך במסע הזה: <b>${rvName()}</b>","<p class=\"muted\" style=\"font-size:13px\">${rvFem05()?'היריבה':'היריב'} שלך במסע הזה: <b>${rvName()}</b>"),
 ("say.textContent=c.tone==='bad'?'הגורל אכזר. והקלפים האחרים? אל תסתכל. אוקיי, הסתכלת.':c.tone==='rare'?'הקאמי חייכו אליך הפעם. אל תתרגל.':",
  "say.textContent=c.tone==='bad'?("+FL+"?'הגורל אכזר. והקלפים האחרים? אל תסתכלי. אוקיי, הסתכלת.':'הגורל אכזר. והקלפים האחרים? אל תסתכל. אוקיי, הסתכלת.'):c.tone==='rare'?("+FL+"?'הקאמי חייכו אלייך הפעם. אל תתרגלי.':'הקאמי חייכו אליך הפעם. אל תתרגל.'):"),
 ("<p>״שוק יפה, אדוני. יהיה חבל","<p>״שוק יפה, ${"+FL+"?'גבירתי':'אדוני'}. יהיה חבל"),
 ("sub:'+1 כבוד, +1 אומץ · ״חבל מאוד, אדוני״'}","sub:`+1 כבוד, +1 אומץ · ״חבל מאוד, ${"+FL+"?'גבירתי':'אדוני'}״`}"),
 ("resultCard('ryuzan','״חבל מאוד, אדוני.״ הוא נוקש פעמיים על דוכן העץ ויוצא.',b,n)","resultCard('ryuzan',`״חבל מאוד, ${"+FL+"?'גבירתי':'אדוני'}.״ הוא נוקש פעמיים על דוכן העץ ויוצא.`,b,n)"),
 ("{title:'אש בשוק',sub:'״חבל מאוד, אדוני״'}","{title:'אש בשוק',sub:`״חבל מאוד, ${"+FL+"?'גבירתי':'אדוני'}״`}"),
 ("o.title||'בחר קלף'","o.title||("+FL+"?'בחרי קלף':'בחר קלף')"),
 ("mkBtn(o.okLabel||'קבל את הגורל'","mkBtn(o.okLabel||("+FL+"?'קבלי את הגורל':'קבל את הגורל')"),
 ("${o.say||DEALER_LINES[Math.floor(Math.random()*DEALER_LINES.length)]}","${o.say||(()=>{const L="+FL+"?DEALER_LINES_F:DEALER_LINES;return L[Math.floor(Math.random()*L.length)]})()}"),
 ("const DEALER_LINES=['שלושה קלפים.","const DEALER_LINES_F=['שלושה קלפים. אחד מהם הוא הגורל שלך. השניים האחרים הם מה שהיה יכול להיות.','אל תסתכלי עליי. אני לא יודע מה יש מתחת.','בחרי מהר, לפני שהאלים ישנו את דעתם.','הגורל אוהב את האמיצים. לפעמים.','כל קלף כבר יודע מה הוא. רק את עוד לא.'];\nconst DEALER_LINES=['שלושה קלפים."),
]
EN=[
 ("“The pay is late, and the honour later still.”","“The pay is late, and the honor later still.”"),
 ("<p>”A lovely market, my lord.","<p>“A lovely market, ${"+FL+"?'my lady':'my lord'}."),
 ("sub:'+1 honor, +1 courage · “A great shame, my lord”'}","sub:`+1 honor, +1 courage · “A great shame, ${"+FL+"?'my lady':'my lord'}”`}"),
 ("resultCard('ryuzan','“A great shame, my lord.” He knocks twice on the wooden stall and leaves.',b,n)","resultCard('ryuzan',`“A great shame, ${"+FL+"?'my lady':'my lord'}.” He knocks twice on the wooden stall and leaves.`,b,n)"),
 ("title:'Fire in the market',sub:'“A great shame, my lord”'}","title:'Fire in the market',sub:`“A great shame, ${"+FL+"?'my lady':'my lord'}”`}"),
]
BLOCK=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'femlbl_block.js'),encoding='utf8').read()
ANCHOR="/* ===== end 訪 ===== */\n"
for p in sys.argv[1:]:
    t=open(p,encoding='utf8').read()
    he=os.path.basename(p).startswith('he')
    for a,b in COMMON+(HE if he else EN):
        if a==b: continue
        n=t.count(a)
        if n!=1: print('SKIP',os.path.basename(p),n,a[:70]); continue
        t=t.replace(a,b)
    assert t.count(ANCHOR)==1 and 'femLbl06' not in t
    t=t.replace(ANCHOR,ANCHOR+BLOCK)
    open(p,'w',encoding='utf8').write(t);print('ok',p)
