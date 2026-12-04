/* ===== 2026-12-04e 元服 genpuku (tools/patches/2026-12-04e/patch_gp.py) ===== */
/* 元服 genpuku / 裳着 mogi: an heir comes of age. When a child of the house reaches ADULT in dayTick, the name goes into
   S.gpq; at the next quiet moment in camp (hub or map, no dialog, no fight, no autopilot, no daily/duel, honest save) the
   head of the house (the founder, Tomoe, or the heir who inherited: fLead04) ties the eboshi and gives the first armor to
   a son, or ties the mo and gives the short blade to a daughter. The heir answers in character (gift or strongest stat),
   one choice (courage or mercy) only colours the reply. Text only: S.gpq (queue) and S.gp (the virtue stressed) are the
   only writes; no gold, xp, honour, stats or items. 物語絵 player when short scenes are on and motion allowed, cards otherwise. */
{const GP={run:0,ok:0};
 const he=((document.getElementById('app')||{}).dir)==='rtl',T=(h,e)=>he?h:e;
 const GL=(m,f)=>fLead04()?f:m,lord=()=>T(GL('אדוני','גבירתי'),GL('my lord','my lady'));
 const rm=()=>{try{return matchMedia('(prefers-reduced-motion:reduce)').matches}catch(e){return false}};
 /* the queue: children who were under ADULT before the day and are grown after it */
 {const o=dayTick;dayTick=function(notes){let pre=null;try{if(S&&S.clan&&!S._t)pre=(S.clan.heirs||[]).filter(h=>h&&(h.age|0)<ADULT).map(h=>h.name)}catch(e){}
   const r=o.apply(this,arguments);
   try{if(pre&&pre.length&&S&&S.clan&&!S._t)for(const h of S.clan.heirs||[])if(h&&(h.age|0)>=ADULT&&pre.includes(h.name)){S.gpq=Array.isArray(S.gpq)?S.gpq:[];if(!S.gpq.includes(h.name))S.gpq.push(h.name)}}catch(e){console.warn('元服',e)}
   return r}}
 const trait=h=>{if(h.gift==='frail'||h.gift==='rare')return h.gift;if(h.gift==='gifted'&&h.giftK)return h.giftK;
  let b='str',v=-1;for(const k in (h.stats||{}))if((h.stats[k]|0)>v){v=h.stats[k]|0;b=k}return b};
 /* the heir's own first line, by character */
 const TL=(t,GK,pw)=>({
  frail:[`הגוף שלי לא חזק כמו שלך, ${pw[0]}. אז ${GK('אהיה חכם','אהיה חכמה')} יותר מכולם.`,`My body is not as strong as yours, ${pw[1]}. So I will be cleverer than everyone.`],
  rare:['כולם אומרים שנולדתי עם מתנה. אני רק רוצה שיפסיקו להסתכל עליי ככה.','Everyone says I was born with a gift. I only want them to stop staring at me like that.'],
  str:[`שברתי שלוש חרבות אימון השבוע, ${pw[0]}. המורה אומר שזו מחמאה.`,`I broke three practice swords this week, ${pw[1]}. The teacher says that is a compliment.`],
  atk:[`אני ${GK('מוכן','מוכנה')}, ${pw[0]}. רק ${GL('תן','תני')} לי יריב אמיתי, לא עוד בובת קש.`,`I am ready, ${pw[1]}. Just give me a real opponent, not another straw dummy.`],
  def:[`למדתי ממך לחכות, ${pw[0]}. מי שממהר, נופל ראשון.`,`I learned from you to wait, ${pw[1]}. Whoever hurries falls first.`],
  vit:[`רצתי עשר פעמים סביב החומה הבוקר, ${pw[0]}. רק כדי שלא ${GK('אהיה עצבני','אהיה עצבנית')}.`,`I ran around the wall ten times this morning, ${pw[1]}. Only so I would not be nervous.`],
  agi:[`המשרתים לא הצליחו לתפוס אותי כדי להלביש אותי, ${pw[0]}. בסוף ויתרתי להם.`,`The servants could not catch me to dress me, ${pw[1]}. In the end I let them.`],
  end:[`${GK('אני עומד','אני עומדת')} בחצר מהשחר ולא זזתי, ${pw[0]}. אני ${GK('יכול','יכולה')} לעמוד ככה עד הערב.`,`I have stood in the courtyard since dawn without moving, ${pw[1]}. I can stand like this until evening.`],
  cha:[`כבר דיברתי עם כל העדים, ${pw[0]}. שניים מהם הבטיחו לי סוס.`,`I have already talked to all the witnesses, ${pw[1]}. Two of them promised me a horse.`]})[t]||null;
 const pack=h=>{const f=!!h.female,GK=(m,w)=>f?w:m,hn=h.name,pw=[GL('אבי','אמי'),GL('Father','Mother')];
  const tl=TL(trait(h),GK,pw)||TL('str',GK,pw);
  const L=f?[
   ['A',`הכול מוכן, ${lord()}. המוֹ, השובל המקופל, הגיע מקיוטו, והמשרתות מסרקות את שערה של ${hn} מהבוקר.`,`Everything is ready, ${lord()}. The mo, the pleated train, came from Kyoto, and the maids have been combing ${hn}’s hair since morning.`],
   ['H',`${hn}, התקרבי. ${GL('אני קושר','אני קושרת')} לך את המוֹ. מהיום את כבר לא ילדה, ושמך נכתב בספר הבית ליד שמי.`,`Come here, ${hn}. I tie the mo on you. From today you are no longer a child, and your name is written in the house book beside mine.`],
   ['K',tl[0],tl[1]],
   ['H',`וזה הפגיון הקצר. כל אישה בבית הזה נושאת אחד. אני מקווה שלעולם לא תצטרכי אותו.`,'And this is the short blade. Every woman of this house carries one. I hope you never need it.'],
   ['A',`נשארה רק המילה של ${GL('האב','האם')}, ${lord()}. העדים מחכים.`,`Only the ${GL('father','mother')}’s word is left, ${lord()}. The witnesses are waiting.`]]
  :[
   ['A',`הכול מוכן, ${lord()}. הכובע השחור, השריון הראשון, ועדים משלושה בתים. ${hn} מחכה בחצר מאז עלות השחר.`,`Everything is ready, ${lord()}. The black cap, the first armor, and witnesses from three houses. ${hn} has been waiting in the courtyard since dawn.`],
   ['H',`${hn}, התקרב. ${GL('אני קושר','אני קושרת')} לך את האֶבּוֹשִי. מהיום שערך אסוף, ושמך נכתב בספר הבית ליד שמי.`,`Come here, ${hn}. I tie the eboshi on you. From today your hair is bound, and your name is written in the house book beside mine.`],
   ['K',tl[0],tl[1]],
   ['H','השריון הזה היה שלי כשהייתי בגילך. הוא שרט אותי בכל מקום. הוא ישרוט גם אותך.','This armor was mine when I was your age. It chafed everywhere. It will chafe you too.'],
   ['A',`נשארה רק המילה של ${GL('האב','האם')}, ${lord()}. העדים מחכים.`,`Only the ${GL('father','mother')}’s word is left, ${lord()}. The witnesses are waiting.`]];
  const close=['A',f?`${hn} רשומה בספר הבית כבוגרת, ${lord()}. הלילה היא תשתה את כוס הסאקה הראשונה שלה. אחת. אני אספור.`:`${hn} רשום בספר הבית כבוגר, ${lord()}. הלילה הוא ישתה את כוס הסאקה הראשונה שלו. אחת. אני אספור.`,
   `${hn} is in the house book as a grown ${f?'woman':'man'}, ${lord()}. Tonight ${f?'she drinks her':'he drinks his'} first cup of sake. One. I will be counting.`];
  const OPT=[['yu',`勇 לדבר על אומץ`,'勇 Speak of courage'],['jin',`仁 לדבר על רחמים`,'仁 Speak of mercy']];
  const RE={yu:[['H',`${GK('דע','דעי')} לעמוד כשכולם בורחים. אבל רק כשיש בשביל מה.`,'Know how to stand when everyone runs. But only when there is something worth standing for.'],
    ['K','אעמוד. ואם אברח, זה יהיה רק כדי לחזור מהר יותר.','I will stand. And if I run, it will only be to come back faster.'],close],
   jin:[['H',`${GK('דע','דעי')} לעצור את החרב. זה קשה יותר מלהניף אותה.`,'Know how to stop the blade. It is harder than swinging it.'],
    ['K','אז אתאמן בזה כל יום. על בובות הקש קודם.','Then I will practise it every day. On the straw dummies first.'],close]};
  return{f,L,OPT,RE,kj:f?'裳着':'元服',ti:[`${f?'טקס המוֹגִי':'טקס הגֶנְפּוּקוּ'}: ${hn}`,`${f?'Mogi':'Genpuku'}: ${hn} comes of age`]}};
 const nmOf=(k,h)=>k==='K'?h.name:k==='H'?S.name:((typeof ADVNAME==='function'&&ADVNAME())||T('אִי נאוטורה','Ii Naotora'));
 const para=(L,h)=>L.map(l=>`<p style="margin:6px 0;line-height:1.6"><b>${esc(nmOf(l[0],h))}:</b> ${esc(T(l[1],l[2]))}</p>`).join('');
 async function card(h,X){const head=`<div class="eyebrow">${gi('scroll-unfurled')} ${T('סיפור הבית','The story of the house')}</div><div class="kanji" style="font-size:54px;line-height:1;color:var(--gold);text-align:center">${X.kj}</div><h2 style="text-align:center">${esc(T(X.ti[0],X.ti[1]))}</h2>`;
  const k=await choice(`${head}<div data-lt="1" style="text-align:start">${para(X.L,h)}</div>`,X.OPT.map(o=>({key:'gp_'+o[0],label:T(o[1],o[2])})));
  const c=String(k||'').replace(/^gp_/,'');if(!X.RE[c])return null;
  await choice(`${head}<div data-lt="1" style="text-align:start">${para(X.RE[c],h)}</div>`,[{key:'gpOk',label:T('המשך','Continue'),cls:'gold'}]);return c}
 async function go(){if(GP.run)return;GP.run=1;const s0=S;try{
   const q=S.gpq,nm=q[0],i=(S.clan.heirs||[]).findIndex(x=>x&&x.name===nm),h=i>=0?S.clan.heirs[i]:null;
   if(!h||(h.age|0)<ADULT){q.shift();if(!q.length)delete S.gpq;save();return}
   const X=pack(h);let pick=null;try{sfx('gong')}catch(e){}
   if(clipsOn()&&!rm()&&LGC_H&&LGC_H.run&&LGC_H.SC){
    LGC_H.SC.gp={kj:X.kj,ti:X.ti,bg:'castle',tod:'dawn',sp:['H','K'],keep:1,L:()=>X.L,ch:{k:'gp',o:X.OPT,re:X.RE,cb:k=>{pick=k}}};
    await dlgQueue(()=>LGC_H.run('gp',{who:{K:{n:h.name,look:h.look,key:'heir-'+h.name+i}}}))}
   else pick=await card(h,X);
   if(S!==s0)return;
   if(!pick){if(autoDecide())return;pick='yu'}
   S.gp=(S.gp&&typeof S.gp==='object')?S.gp:{};S.gp[h.name]=pick;
   const j=S.gpq.indexOf(nm);if(j>=0)S.gpq.splice(j,1);if(!S.gpq.length)delete S.gpq;save()}catch(e){console.warn('元服',e)}finally{GP.run=0}}
 const quiet=()=>{try{if(document.hidden||KYB5.busy()||DLGN>0||!$('#overlay').hidden||document.querySelector('#stVN,#intro,#march,.x50ov,.v40ov,#lgOv:not([hidden]),#pfOv:not([hidden])'))return false;
  const hb=$('#scr-hub'),m=$('#scr-map');if(!((hb&&!hb.hidden)||(m&&!m.hidden)))return false;if(document.body.classList.contains('ftTut'))return false;
  return true}catch(e){return false}};
 setInterval(()=>{try{if(typeof KYB5==='undefined'||!S||S._t||GP.run||!S.clan||!Array.isArray(S.gpq)||!S.gpq.length)return;
  if(KYB5.xv()||autoOn()||autoDecide()){GP.ok=0;return}
  if(S.vn&&Array.isArray(S.vn.q)&&S.vn.q.some(q=>q&&q[0]==='unify')){GP.ok=0;return}
  if(!quiet()){GP.ok=0;return}
  if(++GP.ok<3)return;GP.ok=0;go()}catch(e){console.warn('元服',e)}},900);
 if(false)window.__gp={pack,trait,go,GP};}
/* ===== end 2026-12-04e 元服 ===== */
