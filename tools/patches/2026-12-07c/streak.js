/* ===== 2026-12-07 scout 篝火 the camp talks about your winning streak =====
   At 5, 10 and 20 wins in a row (S.streak), the next quiet moment in camp (same gate as 元服) plays a short fireside card: the
   advisor, the old ashigaru Gonbei and the head of the house (fLead04 for Tomoe / a daughter heir). Text only: S.fs07 (the last
   milestone shown) is the only write; no gold, xp, honour or items. Insert right after "/* ===== end 2026-12-04e 元服 ===== *\/". */
{const FS={run:0,ok:0},M=[5,10,20];
 const he=((document.getElementById('app')||{}).dir)==='rtl',T=(h,e)=>he?h:e,GL=(m,f)=>fLead04()?f:m,lord=()=>T(GL('אדוני','גבירתי'),GL('my lord','my lady'));
 const nm=k=>k==='H'?S.name:k==='G'?T('גונבֵּיי, אשיגרו זקן','Gonbei, an old ashigaru'):((typeof ADVNAME==='function'&&ADVNAME())||T('אִי נאוטורה','Ii Naotora'));
 const L=m=>m===5?[['A',`חמישה ניצחונות ברצף, ${lord()}. האשיגרו כבר מתערבים על השישי.`,`Five victories in a row, ${lord()}. The ashigaru are already betting on the sixth.`],
   ['G',`אני הימרתי ${GL('עליך','עלייך')}, ${lord()}. ${GL('אל תעשה','אל תעשי')} ממני עני.`,`I bet on you, ${lord()}. Don’t make a poor man of me.`],
   ['H','אז תבזבז את המטבע על סאקה עוד הלילה, גונביי. אם אפסיד מחר, הוא לא יקנה כלום.','Then spend your coin on sake tonight, Gonbei. If I lose tomorrow, it won’t buy a thing.']]
  :m===10?[['A',`עשרה. בכפרים כבר שרים ${GL('עליך','עלייך')} שיר. החרוזים גרועים.`,'Ten. The villages already sing a song about you. The rhymes are terrible.'],
   ['G',`אני כתבתי אותו, ${lord()}.`,`I wrote it, ${lord()}.`],
   ['H',`${GL('אני מוחל','אני מוחלת')} לך, גונביי. על השיר, לא על החרוזים.`,'I forgive you, Gonbei. For the song, not for the rhymes.']]
  :[['A','עשרים ניצחונות בלי נפילה אחת. זה הרגע שבו לוחמים מתחילים להאמין שאי אפשר להביס אותם.','Twenty victories without a single fall. This is the moment warriors start to believe they cannot be beaten.'],
   ['H','ומה דעתך?','And what do you think?'],
   ['A','כדאי לישון טוב הלילה, ולקום מחר כאילו לא ניצחנו אף פעם.','Sleep well tonight, and rise tomorrow as if we had never won at all.']];
 async function go(m){if(FS.run)return;FS.run=1;try{S.fs07=m;save();try{sfx('gong')}catch(e){}
   const head=`<div class="eyebrow">${gi('fire')} ${T('ליד המדורה','By the fire')}</div><div class="kanji" style="font-size:54px;line-height:1;color:var(--gold);text-align:center">篝火</div><h2 style="text-align:center">${esc(T(`רצף של ${m} ניצחונות`,`${m} wins in a row`))}</h2>`;
   const p=L(m).map(l=>`<p style="margin:6px 0;line-height:1.6"><b>${esc(nm(l[0]))}:</b> ${esc(T(l[1],l[2]))}</p>`).join('');
   await choice(`${head}<div data-lt="1" style="text-align:start">${p}</div>`,[{key:'fsOk',label:T('המשך','Continue'),cls:'gold'}])}catch(e){console.warn('篝火',e)}finally{FS.run=0}}
 const quiet=()=>{try{if(document.hidden||KYB5.busy()||DLGN>0||!$('#overlay').hidden||document.querySelector('#stVN,#intro,#march,.x50ov,.v40ov,#lgOv:not([hidden]),#pfOv:not([hidden])'))return false;
  const hb=$('#scr-hub');return !!(hb&&!hb.hidden)&&!document.body.classList.contains('ftTut')}catch(e){return false}};
 setInterval(()=>{try{if(typeof KYB5==='undefined'||!S||S._t||FS.run)return;const m=M.filter(x=>(S.streak|0)>=x&&(S.fs07|0)<x).pop();if(!m)return;
  if(KYB5.xv()||autoOn()||autoDecide()||(Array.isArray(S.gpq)&&S.gpq.length)||!quiet()){FS.ok=0;return}
  if(++FS.ok<3)return;FS.ok=0;go(m)}catch(e){console.warn('篝火',e)}},900)}
/* ===== end 2026-12-07 篝火 ===== */
