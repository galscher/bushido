/* ===== 2026-12-04c run (tools/patches/2026-12-04c/patch_run.py) ===== */
(function(){try{const st=document.createElement('style');st.textContent=`/*CSS04C*/`;document.head.appendChild(st)}catch(e){}})();
/* 仇 the man who burned the house: STC ch.4 and ch.7 promise that the one who burned the lord's house "sits close to the
   throne". Once the player is shogun, the first quiet moment in camp brings him in: a short scene (the 物語絵 player when
   short scenes are on, two plain cards otherwise) and one choice (spare / exile / a samurai's death). Text only:
   S.story.kyo remembers the choice for the epilogue; no gold, honour, items or score. Waits out the autopilot, the
   daily/duel (XV), a tampered save, the chapter modal and any open dialog. */
{const KY={s:null,run:0,ok:0};
 const he=((document.getElementById('app')||{}).dir)==='rtl',T=(h,e)=>he?h:e,TT=a=>T(a[0],a[1]);
 const G=(m,f)=>fLead04()?f:m;
 const G0=(m,f)=>{try{return HEROES[S.hero].female?f:m}catch(e){return m}};
 const heirOn=()=>((S&&S.clan&&S.clan.gen)|0)>1;
 const lord=()=>T(G('אדוני','גבירתי'),G('my lord','my lady'));
 CAST.kyoUkon={n:T('סוגאווה אוקון','Sugawa Ukon'),jp:'須川右近',role:T('שר החצר','Chamberlain of the court'),bio:'',likes:{},
  L:{s:'#e8c4a0',h:'#9a958c',hs:'chon',hat:'eboshi',c1:'#3a2a4a',c2:'#e8e0cc',ov:'kataginu',oc:'#2a1e36',bd:'goatee',br:'sly',mk:'scar',age:2,prop:'shaku',bg:'palace'}};
 const lines=late=>[
  late?['A','מאז שקיוטו נפלה הוא הסתתר במקדש בהרים. הבוקר הנזירים מסרו אותו. נראה שגם להם נמאס ממנו.','Since Kyoto fell he has been hiding in a mountain temple. This morning the monks handed him over. It seems they had had enough of him too.']
      :['A','השומרים מצאו אותו במחסן של הארמון, מתחת לשקי אורז. בגדי חצר, מניפה, ופנים של מי שלא ישן שבוע.','The guards found him in a palace storehouse, under the rice sacks. Court robes, a fan, and the face of a man who has not slept in a week.'],
  ['A',`שמו סוגאווה אוקון, שר החצר. ${G('אתה מכיר','את מכירה')} את הפנים האלה, ${lord()}?`,`His name is Sugawa Ukon, chamberlain of the court. Do you know that face, ${lord()}?`],
  heirOn()?['H',G0('אבי סיפר לי על הלילה ההוא. על עשן של עץ ארז ושמן מנורות.','אמי סיפרה לי על הלילה ההוא. על עשן של עץ ארז ושמן מנורות.'),`My ${G0('father','mother')} told me about that night. Cedar smoke and lamp oil.`]
          :['H','לא את הפנים. את הריח: עשן של עץ ארז ושמן מנורות.','Not the face. The smell: cedar smoke and lamp oil.'],
  ['V','אז הבית ההוא לא נגמר באש. חשבתי שהאש לקחה את כולם.','So that house did not end in the fire. I thought the fire took everyone.'],
  ['V','לא אני הדלקתי את האש. אני רק חתמתי על המכתב שאמר שהבית ההוא בוגד, ושילמתי לאיש במסכת השועל. הוא הביא את הלפידים.','I did not light the fire. I only signed the letter that called that house traitors, and paid the man in the fox mask. He brought the torches.'],
  ['H','וכמה שילמו לך על החתימה?','And what were you paid for the signature?'],
  ['V','אחוזה אחת, וכיסא קרוב לכס. ישבתי עליו עשרים שנה. כיסא נוח מאוד.','One estate, and a seat close to the throne. I sat on it for twenty years. A very comfortable seat.'],
  ['V',`עכשיו ${G('אתה יושב','את יושבת')} על הכס עצמו. ${G('תגיד','תגידי')} לי, שוגון: כמה מכתבים כאלה ${G('תחתום','תחתמי')}?`,'Now you sit on the throne itself. Tell me, shogun: how many letters like that will you sign?'],
  ['A',`החוק מוסר את חייו לידיים שלך, ${lord()}. כל קיוטו מחכה לשמוע מה ${G('תחליט','תחליטי')}.`,`The law puts his life in your hands, ${lord()}. All of Kyoto is waiting to hear what you decide.`]];
 const OPT=[['spare','לחוס עליו: שישרת את הבית שהוא שרף','Spare him: let him serve the house he burned'],
            ['exile','להגלות אותו לאי סאדו','Exile him to Sado island'],
            ['blade','לתת לו מוות של סמוראי','Grant him a samurai’s death']];
 const vow=()=>heirOn()
  ?['A',`הנדר ש${G0('אביך נשבע','אמך נשבעה')} על האפר נפרע, ${lord()}. ${G0('הוא היה גאה','היא הייתה גאה')}.`,`The vow your ${G0('father','mother')} swore on the ashes is kept, ${lord()}. ${G0('He','She')} would have been proud.`]
  :['A',`הנדר ש${G('נשבעת','נשבעת')} על האפר נפרע, ${lord()}. הבית של אדונך קיבל בחזרה את שמו.`,`The vow you swore on the ashes is kept, ${lord()}. Your lord’s house has its name back.`];
 const RE=()=>({
  spare:[['V','לשרת? אחרי כל מה שעשיתי?','Serve? After everything I did?'],
   ['H','בגלל כל מה שעשית. אתה יודע איך בתים נופלים. מעכשיו תלמד אותי איך הם לא נופלים.','Because of everything you did. You know how houses fall. From now on you will teach me how they don’t.'],
   ['A','רחמים, וגם חשבון טוב. הוא מכיר כל סוד בחצר. אשים עליו שני שומרים, ליתר ביטחון.','Mercy, and good arithmetic too. He knows every secret at court. I will put two guards on him, all the same.'],vow()],
  exile:[['V','סאדו. קר שם, ואין שם אף אחד שאפשר לשקר לו.','Sado. It is cold there, and there is no one to lie to.'],
   ['H','יהיה לך הרבה זמן לכתוב מכתבים. אף אחד לא יקרא אותם.','You will have plenty of time to write letters. No one will read them.'],
   ['A','הספינה יוצאת עם הגאות. אדאג שלא ייקח איתו דיו.','The ship leaves on the tide. I will see that he takes no ink.'],vow()],
  blade:[['V','סוף של סמוראי. יותר ממה שנתתי לבית שלך.','A samurai’s end. More than I gave your house.'],
   ['H','זה לא בשבילך. זה כדי שהבית שלי לא יהיה כמוך.','It is not for you. It is so my house never becomes like you.'],
   ['A','עם שחר זה ייגמר, בשקט, בגן של המקדש. אחר כך נשרוף את המכתבים שלו. רק את המכתבים.','At dawn it will be over, quietly, in the temple garden. Then we will burn his letters. Only the letters.'],vow()]});
 const TI=['האיש ששרף את הבית','The man who burned the house'];
 const scene=late=>({kj:'仇',ti:TI,bg:'castle',tod:'night',sp:['H','V'],keep:1,L:()=>lines(late),ch:{k:'kyo',o:OPT,re:RE()}});
 const who=()=>{const w={V:{n:CAST.kyoUkon.n,cast:'kyoUkon'}};if(heirOn()&&S.look)w.H={n:S.name,look:S.look,key:'heir-'+S.name};return w};
 const nmOf=k=>k==='V'?CAST.kyoUkon.n:k==='H'?S.name:((typeof ADVNAME==='function'&&ADVNAME())||T('אִי נאוטורה','Ii Naotora'));
 const para=L=>L.map(l=>`<p style="margin:6px 0;line-height:1.6"><b>${esc(nmOf(l[0]))}:</b> ${esc(T(l[1],l[2]))}</p>`).join('');
 async function card(late){const head=`<div class="eyebrow">${gi('scroll-unfurled')} ${T('סיפור הדרך','The story of the Way')}</div><div class="kanji" style="font-size:54px;line-height:1;color:var(--gold);text-align:center">仇</div><h2 style="text-align:center">${TT(TI)}</h2>`;
  const k=await choice(`${head}${KYB5.head('kyoUkon')}<div data-lt="1" style="text-align:start">${para(lines(late))}</div>`,OPT.map(o=>({key:'kyo_'+o[0],label:T(o[1],o[2])})));
  const c=String(k||'').replace(/^kyo_/,'');if(!RE()[c])return null;
  await choice(`${head}<div data-lt="1" style="text-align:start">${para(RE()[c])}</div>`,[{key:'kyoOk',label:T('המשך','Continue'),cls:'gold'}]);return c}
 async function go(){if(KY.run)return;KY.run=1;try{const late=KY.s!==S;let pick=null;sfx('gong');
   if(clipsOn()&&LGC_H&&LGC_H.run&&LGC_H.SC){const D=scene(late);D.ch.cb=k=>{pick=k};LGC_H.SC.kyo=D;await dlgQueue(()=>LGC_H.run('kyo',{who:who()}));if(!pick&&S.vn&&S.vn.f&&S.vn.f.kyo)pick=S.vn.f.kyo}
   else pick=await card(late);
   if(!pick){if(autoDecide())return;pick='spare'}
   KYB5.sty().kyo=pick;
   feed(T(`仇 סוגאווה אוקון, האיש ששרף את הבית: ${pick==='spare'?'ניצל וישרת את הבית':pick==='exile'?'הוגלה לסאדו':'מת מות סמוראי'}`,
          `仇 Sugawa Ukon, the man who burned the house: ${pick==='spare'?'spared to serve the house':pick==='exile'?'exiled to Sado':'given a samurai’s death'}`));
   save()}catch(e){console.warn('仇',e)}finally{KY.run=0}}
 const quiet=()=>{try{if(document.hidden||KYB5.busy()||DLGN>0||!$('#overlay').hidden||document.querySelector('#stVN,#intro,#march,.x50ov,.v40ov,#lgOv:not([hidden]),#pfOv:not([hidden])'))return false;
  const h=$('#scr-hub'),m=$('#scr-map');if(!((h&&!h.hidden)||(m&&!m.hidden)))return false;if(document.body.classList.contains('ftTut'))return false;
  return true}catch(e){return false}};
 setInterval(()=>{try{if(typeof KYB5==='undefined'||!S||S._t||KY.run||!S.clan)return;
  if(!S.clan.shogun){KY.s=S;KY.ok=0;return}
  if(KYB5.sty().kyo||KYB5.xv()||autoDecide()){KY.ok=0;return}
  if(S.vn&&Array.isArray(S.vn.q)&&S.vn.q.some(q=>q&&q[0]==='unify')){KY.ok=0;return}
  if(!quiet()){KY.ok=0;return}
  if(++KY.ok<3)return;KY.ok=0;go()}catch(e){console.warn('仇',e)}},900);
 const ex={spare:['סוגאווה אוקון, זקן ושקט, עדיין מעתיק את רשימות המס של החצר.','Sugawa Ukon, old and quiet, still copies out the court’s tax rolls.'],
   exile:['מסאדו לא הגיע אף מכתב.','No letter ever came from Sado.'],
   blade:['בגן של מקדש בקיוטו יש אבן קטנה בלי שם. אף אחד לא שואל עליה.','In a temple garden in Kyoto there is a small stone with no name. No one asks about it.']};
 /* the epilogue remembers (stRead calls this on the epilogue text) */
 window.kyoEnd5=s=>{try{const c=S&&S.story&&ex[S.story.kyo];return c?`${s}\n\n${T(c[0],c[1])}`:s}catch(e){return s}}}
/* ===== end 2026-12-04c ===== */