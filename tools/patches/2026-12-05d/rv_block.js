/* ===== 声 the rival speaks (scout 2026-12-05) =====
   The rival duel (ctx.plot==='rival') used the generic champion line and stayed silent at the end. The rival now opens with a
   line for the state of the feud (first duel / the rival trails / the rival leads or it is even, from S.rival won/lost before
   the fight), speaks once when pressed below 40%, and says last words at the K.O. Lines are per rival hero ([he,en]); Tomoe's
   own lines are feminine, {m|f} addresses the player (fLead04: Tomoe or a daughter who inherited). Text only. */
{const RV_V={
 musashi:{i:[['שתי חרבות, {יריב אחד|יריבה אחת}. נראה כמה מהן אצטרך.','Two swords, one rival. Let us see how many I need.'],['כבר ניצחת אותי. מאז התאמנתי בדבר היחיד שחסר לי: סבלנות.','You have beaten me before. Since then I trained the one thing I lacked: patience.'],['כבר ראיתי איך {אתה זז|את זזה}. היום אין מה ללמוד, רק מה לסיים.','I have seen how you move. Today there is nothing to learn, only something to finish.']],
  p:['החרב השנייה יוצאת מהנדן. זה לא קורה הרבה.','The second sword leaves its sheath. That does not happen often.'],d:['הריק... גם הוא טבעת...','The void... is a ring too...']},
 kojiro:{i:[['מוט הכביסה ארוך מהחרב שלך. {תמדוד|תמדדי} בעצמך.','The Drying Pole is longer than your sword. Measure it yourself.'],['הסנונית למדה לחזור מכיוון חדש. גם אני.','The swallow learned to come back from a new angle. So did I.'],['הפעם לא אחכה על שום אי. {עמוד|עמדי} במקום.','No waiting on any island this time. Stand still.']],
  p:['את הנדן כבר זרקתי. אין לאן לחזור.','I threw the scabbard away already. There is nowhere to go back to.'],d:['הסנונית... נוחתת...','The swallow... lands...']},
 tomoe:{i:[['ירדתי מהסוס בשבילך. אל {תגרום|תגרמי} לי להצטער.','I got off my horse for you. Do not make me regret it.'],['כבר הפלת אותי מהאוכף. היום אני עומדת על הקרקע.','You have thrown me from the saddle before. Today I stand on the ground.'],['אלף לוחמים לא עצרו אותי. {לוחם אחד לא יעצור|לוחמת אחת לא תעצור}.','A thousand warriors did not stop me. One will not.']],
  p:['יושינאקה אמר לי לברוח. גם אז לא שמעתי בקולו.','Yoshinaka told me to flee. I did not listen then either.'],d:['{שחרר|שחררי} את הסוס שלי...','Let my horse go free...']},
 benkei:{i:[['חרב מספר אלף. {הושט|הושיטי} אותה בנימוס.','Sword number one thousand. Hand it over politely.'],['התפללתי כל הלילה. האלים אמרו: נסה שוב.','I prayed all night. The gods said: try again.'],['שבעה כלי נשק, ועוד לא שלפתי את השני.','Seven weapons, and I have not yet drawn the second.']],
  p:['נזיר לא נופל. אם כבר, הוא מת עומד.','A monk does not fall. If he must, he dies standing.'],d:['עומד... עדיין... עומד...','Standing... still... standing...']},
 masamune:{i:[['עין אחת, חרב אחת, {יריב אחד|יריבה אחת}. חשבון פשוט.','One eye, one sword, one rival. Simple arithmetic.'],['ראיתי את המכה שלך פעם. העין שלי לא שוכחת.','I saw your blow once. My eye does not forget.'],['הסהר עולה, והצל שלך קטן מתחתיו.','The crescent rises, and your shadow is small beneath it.']],
  p:['הדרקון לא נסוג. הוא מתפתל.','The dragon does not retreat. It coils.'],d:['הגלימה הלבנה... הייתי צריך להביא אותה...','The white robe... I should have brought it...']},
 tadakatsu:{i:[['{הראה|הראי} לי פצע, אם יש לך אחד לתת.','Show me a wound, if you have one to give.'],['השריטה הראשונה עוד מגרדת. היום אחזיר אותה.','The first scratch still itches. Today I pay it back.'],['הלהב שלך יחליק על השריון גם הפעם. החנית שלי לא תחליק.','Your blade will slide off my armour again. My spear will not.']],
  p:['דם. שלי. סוף סוף קרב.','Blood. Mine. At last, a fight.'],d:['הצבי... כורע...','The stag... kneels...']},
 yoshitsune:{i:[['הטנגו לימד אותי לא להילחם בהגינות. {סלח|סלחי} לי מראש.','The tengu taught me not to fight fair. Forgive me in advance.'],['ניצחת אותי. אז למדתי לקפוץ גבוה יותר.','You beat me. So I learned to leap higher.'],['הצוק היה תלול יותר מהקרב הזה.','The cliff was steeper than this fight.']],
  p:['עוד צוק לרדת בו. רק לא להסתכל למטה.','One more cliff to ride down. Just do not look down.'],d:['אחי... לא יבכה עליי...','My brother... will not weep for me...']},
 yukimura:{i:[['שישה מטבעות בכיס. אחד מהם יכול להיות שלך.','Six coins in my purse. One of them could be yours.'],['באוסקה הפסדתי מבצר ונשארתי לעמוד. הפסד אחד לא יגמור אותי.','At Osaka I lost a fort and kept standing. One loss will not end me.'],['השריון האדום מבריק היום. הוא אוהב קהל.','The red armour shines today. It likes a crowd.']],
  p:['עוד צעד אחד לאוהל של המצביא. רק אחד.','One more step to the general\'s tent. Only one.'],d:['המעבורת... כבר כאן...','The ferry... is here...']}};
 const he=((document.getElementById('app')||{}).dir)==='rtl';
 const isRv=c=>!!(c&&c.plot==='rival');
 const pack=()=>{try{const r=RV();return RV_V[HEROES[r.h].id]||null}catch(e){return null}};
 const say=p=>String(p[he?0:1]).replace(/\{([^|{}]*)\|([^{}]*)\}/g,(m,a,b)=>fLead04()?b:a);
 {const o=foeLine;foeLine=function(ctx){try{if(isRv(ctx)&&E&&!E.isPlayer){const v=pack();if(v){const r=RV(),w=r.won|0,l=r.lost|0;return say(v.i[(w+l)===0?0:l>w?1:2])}}}catch(e){}return o.apply(this,arguments)}}
 {const o=hud;hud=function(g){let k=0;try{if(isRv(typeof CUR!=='undefined'&&CUR)&&E&&!E.isPlayer&&E.dead&&!E._vcDone&&P&&P.hp>0){E._vcDone=1;k=1}}catch(e){}/* our K.O. caption replaces the generic pair */
  const r=o.apply(this,arguments);try{if(isRv(typeof CUR!=='undefined'&&CUR)&&P&&E&&!E.isPlayer&&!$('#scr-fight').hidden&&!(window.TGX&&window.TGX.XV)){const v=pack();if(v){
   if(k){vcCap(E.name,say(v.d),0);const hv=VC_HERO[HEROES[S.hero].id];if(hv)setTimeout(()=>{try{if(P&&P.hp>0&&!$('#scr-fight').hidden)vcCap(HEROES[S.hero].name,vcPick(hv.w),1)}catch(e){}},2400)}
   else if(!E._rvLow&&!E.dead&&E.hp>0&&E.hp<E.maxHp*.4&&P.hp>0){E._rvLow=1;vcCap(E.name,say(v.p),0)}}}}catch(e){}return r}}}
/* ===== end 声 rival ===== */
/* 整 #helpFab in portrait fights: out of the arena (it sat on the foe's feet at top:46%, right edge, both languages) into the
   free strip under the 血気 bar, bottom-right corner, 36px round. Landscape keeps its own rule. */
try{const st=document.createElement('style');st.id='fabFt05';st.textContent='@media (orientation:portrait){body:has(#scr-fight:not([hidden])) #helpFab#helpFab:not([hidden]){top:auto;bottom:calc(14px + env(safe-area-inset-bottom,0px));left:auto;right:calc(10px + env(safe-area-inset-right,0px));width:36px;height:36px;border:1px solid rgba(230,180,80,.55);border-radius:50%;opacity:.75}body:has(#scr-fight:not([hidden])) #helpFab::before{inset:-6px}}';document.head.appendChild(st)}catch(e){}
