"""2026-12-05 run 4: the rival speaks (opening line by the state of the feud, pressed line, last words at the K.O.), the rival is
"she" when the rival is Tomoe (letter dialog, result cards, ledger, size tip), #helpFab out of the arena in portrait fights,
no "+0/h · −0/day" on the treasury, "1 duel", riding "1 hit"/no "+0 gold", tsunami "1 boat"/no "0 boats"/no "−0",
Hebrew minus sign on the right side of spoils notes, chronicle picture at 2x on desktop, codex subtitles on 2 lines,
painted list headers taller on desktop. Usage: patch_run.py work/"""
import sys,os
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
def rep(t,a,b,n=1,f=''):
    c=t.count(a)
    if c!=n: raise SystemExit(f'{f}: expected {n} of {a[:70]!r}, found {c}')
    return t.replace(a,b)
RVB=open(H+'/rv_block.js',encoding='utf-8').read().rstrip('\n')
CSS="""
/* 画 2026-12-05d: chronicle picture at a whole 2x on wide screens (was 3.27x smoothed, face cut); codex chapter subtitles on two
   lines instead of an ellipsis; painted list headers taller on wide screens (roofs were sliced at 64px). */
try{const st=document.createElement('style');st.id='res05d';st.textContent='@media (min-width:700px){html body .chPic{width:100%;max-width:512px;margin-inline:auto}html body .p34Hd.p34Hd{height:96px}}html body .bkTn small{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}';document.head.appendChild(st)}catch(e){}
"""
ANCH="v31Init();initTitle();show('title');requestAnimationFrame(frame);"
RVF="function rvFem05(){try{return !!HEROES[RV().h].female}catch(e){return false}}\nasync function rivalDuelPlot(){"
for L in ('he','en'):
    p=f'{D}/{L}.html';t=open(p,encoding='utf-8').read()
    # 1. the rival's voice + help button out of the arena + resolution CSS
    t=rep(t,ANCH,RVB+'\n'+CSS.strip('\n')+'\n'+ANCH,f=L)
    t=rep(t,"async function rivalDuelPlot(){",RVF,f=L)
    # 2. treasury caption and ledger tip: no "+0/h", no "−0/day"
    t=rep(t,"+' · '+T('הכנסה +','income +')+FN(A.inc)+T('/שעה','/h')+' · '+T('הוצאות −','costs −')+FN(A.cost)+T('/יום','/day')+",
      "+(FN(A.inc)!==FN(0)?' · '+T('הכנסה +','income +')+FN(A.inc)+T('/שעה','/h'):'')+(FN(A.cost)!==FN(0)?' · '+T('הוצאות −','costs −')+FN(A.cost)+T('/יום','/day'):'')+",f=L)
    t=rep(t,"tip:tipOf(T('פנקס: ','Ledger: ')+T('הכנסה ','income ')+'+'+FN(A.inc)+T('/שעה','/h'),T('הוצאות ','costs ')+'−'+FN(A.cost)+T('/יום','/day'))",
      "tip:tipOf(T('פנקס','Ledger')+(FN(A.inc)!==FN(0)?': '+T('הכנסה ','income ')+'+'+FN(A.inc)+T('/שעה','/h'):''),FN(A.cost)!==FN(0)?T('הוצאות ','costs ')+'−'+FN(A.cost)+T('/יום','/day'):T('אין הוצאות קבועות','No fixed costs'))",f=L)
    # 3. "1 duels"
    t=rep(t,"TX(`שוחקו במכשיר הזה ${ds.n} דו־קרבות`,`${ds.n} duels played on this device`)",
      "TX(ds.n==1?'שוחק במכשיר הזה דו־קרב אחד':`שוחקו במכשיר הזה ${ds.n} דו־קרבות`,ds.n==1?'1 duel played on this device':`${ds.n} duels played on this device`)",f=L)
    if L=='he':
        t=rep(t,"let msg=`${hits} פגיעות, ${perfs} מושלמות. +${gold} זהב.`;",
          "let msg=`${hits==1?'פגיעה אחת':hits+' פגיעות'}, ${perfs==1?'מושלמת אחת':perfs+' מושלמות'}.${gold>0?` +${gold} זהב.`:''}`;",f=L)
        t=rep(t,"fx.push(`${b} סירות נסחפו`,'מחסני הדגים והמלח הוצפו',`−${g} מאוצר האחוזה`)",
          "fx.push(...(b?[b==1?'סירה אחת נסחפה':`${b} סירות נסחפו`]:[]),'מחסני הדגים והמלח הוצפו',...(g>0?[`−${g} מאוצר האחוזה`]:[]))",f=L)
        # Hebrew: the minus sign of a spoils note sits before the number ("‎-3 מזל", was "3- מזל")
        t=rep(t,"if(notes)notes.push(`${a>0?'+':''}${a} ${GN[k]||k}","if(notes)notes.push(`${a<0?'\\u200e':''}${a>0?'+':''}${a} ${GN[k]||k}",f=L)
        # the rival as a woman (Tomoe)
        t=rep(t,'<div class="eyebrow">היריב לנצח</div><h2>${rvName()} ${(()=>','<div class="eyebrow">${rvFem05()?\'היריבה לנצח\':\'היריב לנצח\'}</div><h2>${rvName()} ${(()=>',f=L)
        t=rep(t,"join(', ')} יעמדו לצידו.`","join(', ')} יעמדו ${rvFem05()?'לצידה':'לצידו'}.`",f=L)
        t=rep(t,"· ניצחון מוריד אותו בטבלה ומוסיף כבוד","· ניצחון מוריד ${rvFem05()?'אותה':'אותו'} בטבלה ומוסיף כבוד",f=L)
        t=rep(t,"· +1 נימוס · הוא ייקח את זה כחולשה`","· +1 נימוס · ${rvFem05()?'היא תיקח':'הוא ייקח'} את זה כחולשה`",f=L)
        t=rep(t,"sub:'−2 כבוד · הוא יספר לכולם שברחת'","sub:`−2 כבוד · ${rvFem05()?'היא תספר':'הוא יספר'} לכולם שברחת`",f=L)
        t=rep(t,"place:'השער שלך, עם שחר',banner:'היריב!'","place:'השער שלך, עם שחר',banner:rvFem05()?'היריבה!':'היריב!'",f=L)
        t=rep(t,"`${rvName()} שולח בחזרה מגילה ריקה. גם זו תשובה.`","`${rvName()} ${rvFem05()?'שולחת':'שולח'} בחזרה מגילה ריקה. גם זו תשובה.`",f=L)
        t=rep(t,"`״${rvName()} מספר בכל מחוז שהסתתרת מאחורי החומה.״ קנביי מחייך. ״הוא מספר את זה טוב.״`",
          "`״${rvName()} ${rvFem05()?'מספרת':'מספר'} בכל מחוז שהסתתרת מאחורי החומה.״ קנביי מחייך. ״${rvFem05()?'היא מספרת':'הוא מספר'} את זה טוב.״`",f=L)
        t=rep(t,"ledger('kanbei',`${rvName()} הביס אותך`)","ledger('kanbei',`${rvName()} ${rvFem05()?'הביסה':'הביס'} אותך`)",f=L)
        # size tip: Tomoe is "גדולה", a champion "אלופה"
        t=rep(t,"`${gi('measure-tape')} ${E.name} גדול ממך בהרבה. זה לא באג, זה ${E.tier==='boss'?'בוס ענק':E.tier==='mini'?'מיני־בוס':'אלוף'}.`",
          "`${gi('measure-tape')} ${E.name} ${E.look&&E.look.female?'גדולה':'גדול'} ממך בהרבה. זה לא באג, ${E.tier==='boss'?'זה בוס ענק':E.tier==='mini'?'זה מיני־בוס':E.look&&E.look.female?'זו אלופה':'זה אלוף'}.`",f=L)
    else:
        t=rep(t,"let msg=`${hits} hits, ${perfs} perfect. +${gold} gold.`;",
          "let msg=`${hits==1?'1 hit':hits+' hits'}, ${perfs} perfect.${gold>0?` +${gold} gold.`:''}`;",f=L)
        t=rep(t,"fx.push(`${b} boats were swept away`,'The fish and salt stores flooded',`−${g} from the estate treasury`)",
          "fx.push(...(b?[b==1?'1 boat was swept away':`${b} boats were swept away`]:[]),'The fish and salt stores flooded',...(g>0?[`−${g} from the estate treasury`]:[]))",f=L)
        t=rep(t,"join(', ')} will stand by him.`","join(', ')} will stand by ${rvFem05()?'her':'him'}.`",f=L)
        t=rep(t,"· victory drops him on the leaderboard","· victory drops ${rvFem05()?'her':'him'} on the leaderboard",f=L)
        t=rep(t,"· +1 courtesy · he’ll take it as weakness`","· +1 courtesy · ${rvFem05()?'she':'he'}’ll take it as weakness`",f=L)
        t=rep(t,"sub:'−2 honor · he’ll tell everyone you ran'","sub:`−2 honor · ${rvFem05()?'she':'he'}’ll tell everyone you ran`",f=L)
        t=rep(t,"Kanbei smiles. ”He tells it well.”`","Kanbei smiles. ”${rvFem05()?'She':'He'} tells it well.”`",f=L)
    open(p,'w',encoding='utf-8').write(t);print(L,'ok')
