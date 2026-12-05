/* ===== 訪 visitors and retainers speak by relationship (scout 2026-12-05) =====
   A court visitor (ENC, runEnc -> castSay) now greets by how they feel about you: a first-meeting line, then one of five
   relationship bands (relOf: >=60 / >=25 / >=-10 / >=-45 / below), or, if they went over to the rival (rvAlly), they say so;
   under it a muted line recalls the last thing you did with them (RK().log, the ledger). The court card of anyone you have met
   gets the same greeting above the bio. Female cast (CAST[id].L.fem) get feminine relationship labels in Hebrew; with Tomoe or a
   daughter heir leading (fLead04) the ENC dilemmas and replies address her (exact-match table; English: my lord -> my lady).
   Retainers in the clan hall (retRow) say one line by loyalty, office, kills, or thanks after a gift; the old lord who stepped
   aside has his own line. Text only: no writes to S, no economy, nothing in duel/daily (ENC and the clan hall are campaign only). */
{const he=((document.getElementById('app')||{}).dir)==='rtl',T=(h,e)=>he?h:e;
 const fx=(s,sf)=>String(s).replace(/\{([^|{}]*)\|([^{}]*)\}/g,(m,a,b)=>fLead04()?b:a).replace(/\[([^|\[\]]*)\|([^\[\]]*)\]/g,(m,a,b)=>sf?b:a);
 const hs=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))|0;return Math.abs(h)};
 const pk=(a,seed)=>a[seed%a.length];
 const day=()=>{try{return (S.clan&&S.clan.day)|0}catch(e){return 0}};
 const band=v=>v>=60?4:v>=25?3:v>=-10?2:v>=-45?1:0;
 /* {lord m|lord f}  [speaker m|speaker f] */
 const VG={
  first:[['״שמעתי עליך הרבה, {אדוני|גבירתי}. חלק מזה אפילו טוב.״','“I have heard a lot about you, {my lord|my lady}. Some of it was even good.”'],
   ['״באתי מרחוק כדי לראות את הבית הזה במו עיניי.״','“I came a long way to see this house with my own eyes.”']],
  4:[['״השער שלך תמיד פתוח בשבילי, ואני תמיד [בא|באה] עם משהו טוב.״','“Your gate is always open to me, and I always come with something good.”'],
   ['״[חבר ותיק לא צריך|חברה ותיקה לא צריכה] הזמנה. הבאתי תה.״','“An old friend needs no invitation. I brought tea.”'],
   ['״כשאמרו לי {שאתה מחפש|שאת מחפשת} עצה, רצתי כל הדרך.״','“When they told me you were looking for advice, I ran all the way.”']],
  3:[['״טוב לראות אותך שוב, {אדוני|גבירתי}. הפעם יש לי משהו בשבילך.״','“Good to see you again, {my lord|my lady}. This time I have something for you.”'],
   ['״שמעתי על הניצחונות שלך. כל הדרך לכאן דיברו רק עליהם.״','“I heard about your victories. All the way here they talked of nothing else.”'],
   ['״יש מעט בתים ביפן שאני [סומך|סומכת] עליהם. הבית שלך אחד מהם.״','“There are few houses in Japan I trust. Yours is one of them.”']],
  2:[['״{אדוני|גבירתי}.״ קידה קצרה, לא יותר ולא פחות.','“{My lord|My lady}.” A short bow, no more and no less.'],
   ['״אני [בא|באה] לעסקים, לא לחברות. נראה אם שנינו נצא מזה מרוצים.״','“I come for business, not friendship. Let us see if we both leave happy.”'],
   ['״עוד לא החלטתי מה אני [חושב|חושבת] עליך. אולי היום.״','“I have not decided yet what I think of you. Perhaps today.”']],
  1:[['״אני [זוכר|זוכרת] את הפעם הקודמת. {בוא|בואי} נקווה שהפעם תהיה שונה.״','“I remember last time. Let us hope this time is different.”'],
   ['[הוא לא מוריד|היא לא מורידה] את העיניים מהשומרים שלך. ״נדבר מהר.״','[He does|She does] not take [his|her] eyes off your guards. “Let us talk quickly.”'],
   ['״באתי כי אין לי ברירה, לא כי רציתי.״','“I came because I had no choice, not because I wanted to.”']],
  0:[['[הוא לא קד|היא לא קדה]. ״אומרים עליי דברים בבית הזה. גם עליך אומרים.״','[He does|She does] not bow. “They say things about me in this house. They say things about you too.”'],
   ['״אילו הייתה לי ברירה, הייתי [דופק|דופקת] בשער אחר.״','“If I had a choice, I would be knocking at another gate.”'],
   ['״{אל תטרח|אל תטרחי} להציע לי תה. אני לא [נשאר|נשארת].״','“Do not bother offering me tea. I am not staying.”']]};
 const greet=(id,court)=>{const C=CAST[id];if(!C||!S)return'';const sf=!!(C.L&&C.L.fem),r=RK(),n=(r.met&&r.met['n_'+id])|0,seed=hs(id)+day();
  let line;
  if(rvAlly(id))line=T(`״כן, אני [מדבר|מדברת] גם עם ${rvName()}. ${rvFem05()?'היא משלמת':'הוא משלם'} טוב.״`,`“Yes, I talk to ${rvName()} too. ${rvFem05()?'She':'He'} pays well.”`);
  else{const p=pk(!court&&n<=1?VG.first:VG[band(relOf(id))],seed);line=T(p[0],p[1])}
  const m=(r.log||[]).find(x=>x&&x.who===id);
  const mem=m?`<div class="muted" style="font-size:12px;margin-top:-2px">${fx(T(`${C.n} [זוכר|זוכרת]:`,`${C.n} remembers:`),sf)} ${esc(String(m.t))} · ${T('יום','day')} ${m.d|0}</div>`:'';
  return `<p class="visHi" style="font-style:italic;margin:4px 0 2px">${fx(line,sf)}</p>${mem}`};
 let ENC5=null;
 {const o=runEnc;runEnc=async function(id){ENC5={id,hi:0};try{return await o.apply(this,arguments)}finally{ENC5=null}}}
 {const o=castSay;castSay=function(who,html,opts){try{if(ENC5&&!ENC5.hi&&who===ENC5.id){ENC5.hi=1;html=greet(who,false)+html}}catch(e){}return o.call(this,who,html,opts)}}
 const LBLF={'נאמן לך':'נאמנה לך','מעריך אותך':'מעריכה אותך','ניטרלי':'ניטרלית','חשדן':'חשדנית','עוין':'עוינת'};
 const FEM_ENC=[['אדוני, היריב הבא בונה על כך שתתקוף ישר. תן לי','גבירתי, היריב הבא בונה על כך שתתקפי ישר. תני לי'],
  ['״ספינה יוצאת למקאו עם משי וגופרית. השקע ','״ספינה יוצאת למקאו עם משי וגופרית. השקיעי '],['זהב, ותקבל פי שלושה','זהב, ותקבלי פי שלושה'],
  ['כדי שתשים לב','כדי שתשימי לב'],['תן לנו קרקע','תני לנו קרקע'],['כולם נכנסים בו כפופים. גם אתה.','כולם נכנסים בו כפופים. גם את.'],
  ['תן לי במה בשוק','תני לי במה בשוק'],['הפצועים שלך שוכבים על קש. תן לי','הפצועים שלך שוכבים על קש. תני לי'],
  ['השיטפון לקח את השדות, אדוני.','השיטפון לקח את השדות, גבירתי.'],['רק תגיד כן.','רק תגידי כן.'],
  ['אתה נראה כמו מי שיכול להרשות לעצמו.','את נראית כמו מי שיכולה להרשות לעצמה.'],['שלח לי חיילים.','שלחי לי חיילים.'],
  ['מה מעניין את האדון?','מה מעניין את הגבירה?'],['אתה משלם לפני שאתה רואה.','את משלמת לפני שאת רואה.'],
  ['אתה מממן את הנולים','את מממנת את הנולים'],['תשלם, ותשמע גם אתה.','תשלמי, ותשמעי גם את.'],
  ['החיילים מתלוננים על האורז, אדוני.','החיילים מתלוננים על האורז, גבירתי.'],['מבעד לסל אתה שומע:','מבעד לסל את שומעת:'],
  ['לא מסתדרים. תן לי לבדוק','לא מסתדרים. תני לי לבדוק'],['תן לי לכתוב חוקים חדשים','תני לי לכתוב חוקים חדשים'],
  ['בוא איתי להר. שבעה ימים מתחת למפל הקפוא. תחזור אחר, או לא תחזור.','בואי איתי להר. שבעה ימים מתחת למפל הקפוא. תחזרי אחרת, או לא תחזרי.'],
  ['אל תודה לי, תנצח.','אל תודי לי, תנצחי.'],['נדמה לך שהוא יודע משהו שאתה לא.','נדמה לך שהוא יודע משהו שאת לא.'],
  ['אתה לא חושב על מלחמה.','את לא חושבת על מלחמה.'],['כשהם חושבים שאתה לא רואה.','כשהם חושבים שאת לא רואה.'],
  ['תמיד נעים לעשות עסקים עם אדון.','תמיד נעים לעשות עסקים עם גבירה.'],['אתה שומע אותו כל הלילה.','את שומעת אותו כל הלילה.'],
  ['״אם תרגיש משהו','״אם תרגישי משהו'],['אתה בחרת בו.','את בחרת בו.'],['״כן, אדוני.״','״כן, גבירתי.״'],['כשאתה חוזר.','כשאת חוזרת.']];
 const FEM_COURT=[['כל מה שתעשה לה','כל מה שתעשי לה'],['כל מה שתעשה לו','כל מה שתעשי לו'],['לפי מה שאתה מעריך','לפי מה שאת מעריכה']];
 const swap=(h,tb)=>{for(const[a,b]of tb)h=h.split(a).join(b);return h};
 {const o=choice;choice=function(html,opts){try{if(typeof html==='string'){let h=html;const m=/data-cast="(\w+)"/.exec(h),C=m&&CAST[m[1]];
   if(he&&C&&C.L&&C.L.fem)h=h.replace(/(class="rel-lbl"[^>]*>)(נאמן לך|מעריך אותך|ניטרלי|חשדן|עוין)/,(x,a,b)=>a+LBLF[b]);
   const bio=C?`<p>${C.bio}</p>`:null,court=!!(bio&&h.includes(bio));
   if(court&&(RK().met['n_'+m[1]]|0)>0)h=h.replace(bio,greet(m[1],true)+bio);
   if(fLead04()){if(he){if(ENC5)h=swap(h,FEM_ENC);if(court)h=swap(h,FEM_COURT)}else if(ENC5)h=h.replace(/\b([Mm])y lord\b/g,'$1y lady')}
   if(h!==html){const a=[...arguments];a[0]=h;return o.apply(this,a)}}}catch(e){}return o.apply(this,arguments)}}
 if(he){const o=renderCourt;renderCourt=function(){const r=o.apply(this,arguments);try{document.querySelectorAll('#coBody .cmember').forEach(b=>{const cv=b.querySelector('canvas[data-cast]'),C=cv&&CAST[cv.dataset.cast],l=b.querySelector('.rel-lbl');if(C&&C.L&&C.L.fem&&l&&LBLF[l.textContent])l.textContent=LBLF[l.textContent]})}catch(e){}return r}}
 /* ---- retainers ---- */
 const RL={
  4:[['״החרב שלי שלך, {אדוני|גבירתי}. גם בלילה, גם בגשם.״','“My sword is yours, {my lord|my lady}. At night too, in the rain too.”'],
   ['״כשאני אמות, תקברו אותי ליד השער. משם אראה מי בא.״','“When I die, bury me by the gate. From there I will see who comes.”'],
   ['״אבי שירת בית אחד כל חייו. עכשיו אני [מבין|מבינה] למה.״','“My father served one house all his life. Now I understand why.”']],
  3:[['״הבית הזה טוב אליי. אני לא [שוכח|שוכחת].״','“This house has been good to me. I do not forget.”'],
   ['״{תן|תני} לי משימה קשה, {אדוני|גבירתי}. הקלות משעממות אותי.״','“Give me a hard task, {my lord|my lady}. The easy ones bore me.”'],
   ['״הצעירים שואלים אותי עליך. אני [מספר|מספרת] להם רק את הטוב. כמעט.״','“The young ones ask me about you. I tell them only the good. Almost.”']],
  2:[['״אני [משרת|משרתת], {אדוני|גבירתי}. זה מה שסמוראי עושה.״','“I serve, {my lord|my lady}. That is what a samurai does.”'],
   ['״האורז בסדר, הדרכים ארוכות. אין לי תלונות. כמעט.״','“The rice is fine, the roads are long. I have no complaints. Almost.”'],
   ['״ראיתי בתים קמים ונופלים. נראה מה יהיה עם הבית הזה.״','“I have seen houses rise and fall. We will see about this one.”']],
  1:[['״השכר מאחר, והכבוד עוד יותר.״','“The pay is late, and the honour later still.”'],
   ['״יש בתים אחרים ביפן, {אדוני|גבירתי}. אני רק [אומר|אומרת].״','“There are other houses in Japan, {my lord|my lady}. I am only saying.”'],
   ['[הוא מסתכל|היא מסתכלת] על הדרך יותר מאשר עליך.','[He|She] watches the road more than [he|she] watches you.']]};
 const RX={gift:[['״לא ציפיתי לזה. לא אשכח, {אדוני|גבירתי}.״','“I did not expect this. I will not forget, {my lord|my lady}.”'],['״בבית הזה רואים את מי ששומר עליו. תודה.״','“In this house, those who guard it are seen. Thank you.”']],
  karo:['״הבית מדבר איתי כשהוא לא מעז לדבר איתך.״','“The house talks to me when it does not dare talk to you.”'],
  fin:['״כל מטבע רשום. גם אלה שהזזת בלי לשאול.״','“Every coin is written down. Even the ones you moved without asking.”'],
  gov:['״המחוז שלך בידיים טובות. המסים נספרים פעמיים.״','“Your province is in good hands. The taxes are counted twice.”'],
  old:['״החזקתי את הבית הזה פעם. עכשיו אני רק [מחזיק|מחזיקה] את החרב לידו. ככה זה צריך להיות.״','“I held this house once. Now I only hold the sword beside it. That is how it should be.”']};
 const seen=new Map();
 const retLine=r=>{const l=loy(r),nm=String(r.name||''),sf=!!(r.look&&r.look.female),sd=hs(nm)+day(),was=seen.get(nm);seen.set(nm,l);
  let p;
  if(was!=null&&l>=was+5)p=pk(RX.gift,sd);
  else if((S.lineage||[]).some(x=>x&&x.name===nm))p=RX.old;
  else if(S.karo===nm&&sd%2)p=RX.karo;
  else if(S.posts&&S.posts.finance===nm&&sd%2)p=RX.fin;
  else if(S.posts&&S.posts.gov&&Object.values(S.posts.gov).includes(nm)&&sd%2)p=RX.gov;
  else if((r.kills|0)>=10&&sd%3===0)p=[`״${r.kills|0} אויבים נפלו לצידך. אני [סופר|סופרת] כל אחד.״`,`“${r.kills|0} enemies have fallen beside you. I count every one.”`];
  else p=pk(RL[l>=80?4:l>=60?3:l>=30?2:1],sd);
  return fx(T(p[0],p[1]),sf)};
 {const o=retRow;retRow=function(r){const d=o.apply(this,arguments);try{if(d&&r&&S){const q=document.createElement('div');q.className='retSay';q.style.cssText='grid-column:1/-1;font-size:12.5px;font-style:italic;opacity:.85;margin:2px 0';q.textContent=retLine(r);const bx=d.lastElementChild;if(bx&&bx.tagName==='DIV'&&bx.style.gridColumn)d.insertBefore(q,bx);else d.append(q)}}catch(e){}return d}}}
/* ===== end 訪 ===== */
