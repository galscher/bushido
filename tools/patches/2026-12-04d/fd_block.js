/* ===== 2026-12-04d run (tools/patches/2026-12-04d/patch_run.py) ===== */
(function(){try{const st=document.createElement('style');st.textContent=`html body #lyHud .lyst small{flex:0 0 auto}html body #lyHud .lyst i{min-width:12px;flex-basis:12px}.w2face img{image-rendering:auto!important}`;document.head.appendChild(st)}catch(e){}})();
/* 敗 the first defeat: once per journey, the first plain loss (fewer than 15 wins) gets a short scene before the result card:
   the foe speaks, the hero answers, the advisor explains what a loss really costs (4 in a row = the heavy blow, a win resets,
   a redemption fight after 2). Text only: no gold, xp, score or streak change (runs after the original lsLoss).
   Never in the duel/daily (XV, and they don't use endFight), war (warEnd also calls lsLoss: inF tells them apart), plot or
   redemption fights, autopilot, or a tampered save. Short scenes off or reduced motion: one plain card instead. */
{const FD={inF:0,run:0};
 const he=((document.getElementById('app')||{}).dir)==='rtl',T=(h,e)=>he?h:e;
 const G=(m,f)=>fLead04()?f:m,lord=()=>T(G('אדוני','גבירתי'),G('my lord','my lady'));
 const rm=()=>{try{return matchMedia('(prefers-reduced-motion:reduce)').matches}catch(e){return false}};
 {const o=endFight;endFight=async function(){FD.inF++;try{return await o.apply(this,arguments)}finally{FD.inF--}}}
 const ok=()=>{try{if(!S||S._t||S.fd1||!FD.inF||FD.run||!S.clan)return false;if((S.wins|0)>=15){S.fd1=1;return false}
   const c=(typeof CUR!=='undefined'&&CUR)||null;if(!c||c.plot||c.redeem||c.def)return false;
   if(KYB5.xv()||autoOn()||autoDecide()||(S.lossStreak|0)!==1)return false;return !!(E&&E.name&&P)}catch(e){return false}};
 const lines=()=>{const y=!!(E&&E.yokai);return[
  y?['F',`עוד לא. ${G('אתה רך','את רכה')} מדי. ${G('תחזור','תחזרי')} כשהעצמות שלך יתקשו.`,'Not yet. You are too soft. Come back when your bones have hardened.']
   :['F',`${G('תישאר','תישארי')} על הברכיים עוד רגע. ככה נראית הדרך מלמטה.`,'Stay on your knees a moment longer. This is what the road looks like from below.'],
  ['H','אז ככה זה מרגיש.','So this is what it feels like.'],
  ['A',`כל לוחם ששמו נכתב בספרים שכב פעם בעפר, ${lord()}. ההבדל הוא מה עושים בבוקר שאחרי.`,`Every warrior whose name made it into the books has lain in the dust once, ${lord()}. The difference is what they do the morning after.`],
  ['A','הפסד אחד עולה מעט: קצת מצב רוח בכפר וקצת חדות בלהב. ארבעה ברצף עולים בזהב, בחיילים, ואם יש לך יותר ממחוז אחד, גם במחוז. ניצחון אחד מאפס את הספירה.','One loss costs little: a little of the village’s spirit and a little of the blade’s edge. Four in a row cost gold, soldiers and, if you hold more than one province, a province. One win resets the count.'],
  ['A','אחרי שני הפסדים אחכה לך עם יריב קל יותר, ״קרב הצלה״. אין בושה לקחת אותו.','After two losses I will have an easier opponent waiting, a “redemption fight”. There is no shame in taking it.'],
  ['H',G('אני קם.','אני קמה.'),'I’m getting up.']]};
 const TI=['ההפסד הראשון','The first defeat'];
 const nmOf=k=>k==='F'?E.name:k==='H'?S.name:((typeof ADVNAME==='function'&&ADVNAME())||T('אִי נאוטורה','Ii Naotora'));
 async function card(){const L=lines();
  await choice(`<div class="eyebrow">${gi('scroll-unfurled')} ${T('סיפור הדרך','The story of the Way')}</div><div class="kanji" style="font-size:54px;line-height:1;color:var(--gold);text-align:center">敗</div><h2 style="text-align:center">${T(TI[0],TI[1])}</h2><div data-lt="1" style="text-align:start">${L.map(l=>`<p style="margin:6px 0;line-height:1.6"><b>${esc(nmOf(l[0]))}:</b> ${esc(T(l[1],l[2]))}</p>`).join('')}</div>`,
   [{key:'fd1ok',label:T('לקום ולהמשיך','Get up and go on'),cls:'gold'}])}
 async function show(){const bgs=['village','forest','castle','cedar'];
  if(clipsOn()&&!rm()&&LGC_H&&LGC_H.run&&LGC_H.SC){
   LGC_H.SC.fd1={kj:'敗',ti:TI,bg:bgs[Math.floor((S.progress|0)/4)%4],tod:'dusk',sp:['F','H'],L:()=>lines()};
   const w={F:{n:E.name,look:E.look,key:'f-'+E.name}};if(((S.clan.gen)|0)>1&&S.look)w.H={n:S.name,look:S.look,key:'heir-'+S.name};
   await dlgQueue(()=>LGC_H.run('fd1',{who:w}))}
  else await card()}
 {const o=lsLoss;lsLoss=async function(){const r=await o.apply(this,arguments);
   try{if(!r&&ok()){FD.run=1;S.fd1=1;save();await show()}}catch(e){console.warn('敗',e)}finally{FD.run=0}return r}}}
/* ===== end 2026-12-04d ===== */
