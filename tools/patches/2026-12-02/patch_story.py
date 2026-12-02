#!/usr/bin/env python3
"""物語 story patch (2026-12-02): chapter scene cards on later rounds, a round epilogue,
rival letters and after-duel lines in each rival hero's voice, heirs' own fight lines.
Usage: python3 patch_story.py <dir>   (edits <dir>/he.html and <dir>/en.html in place)"""
import sys, os

BLOCK = r'''/* ================= 物語 story frame 2026-12-02 =================
   The 物語絵 scenes (S.vn) tell the first round. From the second round on, each chapter now opens with a short scene card
   and closes with one after its champion falls (later rounds draw their champions from sgVary, so the cards name them); the end of every round
   gets an epilogue. Flags live in S.stx={r:round,k:{key:1}}, so each card shows at most once a round. Skipped (and marked)
   in autoplay, with cut-scenes off, or on a flagged save. Also: rival letters in the rival hero's own voice (3 each, by
   duels fought), a line from the rival after each duel, and heirs (S.clan.gen>1) speak their own lines, not the founder's.
   Hebrew avoids addressing the player by gender; Tomoe writes in feminine forms. */
const STX_CH=[
 {kj:'川',i:['הנהר זוכר את כל מי שחצה אותו. עשן עולה שוב מארובות הכפר, ובשולי הדרך מחכים רונינים חדשים, רעבים מהקודמים. בסוף הפרק {ממתין|ממתינה} {C}, והשמועה על השיבה כבר הגיעה גם לשם.','The river remembers everyone who crossed it. Smoke rises again from the village, and new ronin wait by the road, hungrier than the last. At the chapter’s end {C} is waiting, and word of the return got there first.'],
  o:['ההכרעה נופלת על גדת הנהר. {C} {מרכין|מרכינה} ראש, כמו מורה מול תלמיד שאיש לא ציפה לו. מעבר לנהר, היער מתחיל ללחוש.','The verdict falls on the riverbank. {C} bows, like a teacher before a student no one expected. Beyond the river, the forest begins to whisper.']},
 {kj:'森',i:['ביער הרוחות הפנסים דולקים בלי יד שתדליק אותם, וכל צל עוטה פנים שאולות. בקצה היער מחכה {C}, ואפילו הינשופים שותקים.','In the forest of spirits the lanterns burn with no hand to light them, and every shadow wears a borrowed face. At the forest’s edge {C} waits, and even the owls fall silent.'],
  o:['{C} {נופל|נופלת}, והאדמה רועדת פעם אחרונה. בבוקר אנשי הכפר מוצאים את הפנסים כבויים, ובין העצים כבר נראים דגלי מלחמה.','{C} falls, and the ground shakes one last time. At dawn the villagers find the lanterns dark, and war banners already show between the trees.']},
 {kj:'城',i:['חומות טירת המלחמה נבנו מאבנים של טירות שנפלו. בחצר מתרגלים רובאי הפתיל, ובקומה העליונה {C} {מקשיב|מקשיבה} לתופי המלחמה.','The walls of the war castle were built from the stones of castles that fell. Matchlock men drill in the yard, and on the top floor {C} listens to the war drums.'],
  o:['כש{C} {מניח|מניחה} את החרב, העשן מתפזר והקומה העליונה ריקה. מתחת לטירה נפער סדק, וממנו עולה ריח של גופרית.','When {C} lays down the sword, the smoke clears and the top floor is empty. Beneath the castle a crack opens, and the smell of sulphur rises from it.']},
 {kj:'冥',i:['ביומי אין שמש ואין צל. הרעם והרוח שומרים על הדרך, ובסופה, ליד השער, {C} {מוזג|מוזגת} סאקה לאורח הבא.','In Yomi there is no sun and no shadow. Thunder and wind guard the road, and at its end, by the gate, {C} pours sake for the next guest.'],
  o:['הכוס של {C} מתנפצת על הרצפה. שערי יומי נפתחים החוצה, והאור הראשון נכנס פנימה. מאחור, ההדים של כל הקרבות שותקים בבת אחת.','The cup of {C} shatters on the floor. The gates of Yomi swing outward, and the first light falls inside. Behind, the echoes of every fight fall silent at once.']}];
/* the champion of chapter c on round R (later rounds draw other champions, so the cards name whoever it is) */
function stxChampOf(c,R){try{const f=foeData(R*16+c*4+3);return{n:stxE(String(f.name||'').split(/[,،]/)[0].trim()),f:!!(f.look&&f.look.female)}}catch(e){return{n:'',f:false}}}
function stxFill(t,ch){return t.replace(/\{C\}/g,ch.n||stxT('האלוף','the champion')).replace(/\{([^|{}]*)\|([^{}]*)\}/g,(m,a,b)=>ch.f?b:a)}
const STX_RV={
 musashi:{L:[['{me}. מי שמנצח רק את מי שכבר נפל לא למד דבר. בשער שלך, עם שחר. אביא שתי חרבות ואשתמש באחת.','{me}. Whoever beats only the fallen has learned nothing. At your gate, at dawn. I will bring two swords and use one.'],
   ['כתבתי ספר על חמש טבעות. בפרק על האש כתוב: להכות לפני שהיריב מוכן. זו אזהרה מראש, אז היא לא נחשבת. מחר בשחר.','I wrote a book of five rings. The chapter on fire says: strike before the foe is ready. This is fair warning, so it does not count. Tomorrow at dawn.'],
   ['בגאנריו־ג׳ימה הגעתי באיחור, והיריב איבד את סבלנותו לפני שאיבד את חרבו. הפעם אגיע בזמן. בשער שלך, עם שחר.','At Ganryū-jima I came late, and my foe lost his patience before he lost his sword. This time I will be on time. At your gate, at dawn.']],
  w:['הפסדתי. אכתוב את זה בספר, בפרק על הריק.','I lost. I will write it in the book, in the chapter on the void.'],
  l:['אין בזה בושה. גם אני נפלתי פעם, לפני שישים דו־קרבים.','No shame in it. I fell once too, sixty duels ago.']},
 kojiro:{L:[['{me}. החרב שלי נקראת "מוט הכביסה". צוחקים עליה רק פעם אחת. בשער שלך, עם שחר.','{me}. My sword is called the Drying Pole. People laugh at it only once. At your gate, at dawn.'],
   ['ראיתי סנונית מסתובבת באוויר, ולמדתי ממנה מכה שחוזרת מלמטה. מחר בשחר אראה אותה מקרוב.','I watched a swallow turn in the air and learned from it a cut that comes back from below. Tomorrow at dawn I will show it up close.'],
   ['פעם חיכיתי שעות על אי ליריב שאיחר. הפעם לא אחכה. השער שלך, השחר שלי.','Once I waited for hours on an island for a foe who came late. This time I will not wait. Your gate, my dawn.']],
  w:['הסנונית חזרה מאוחר מדי. רק הפעם.','The swallow came back too late. Just this once.'],
  l:['אמרתי. צוחקים עליה רק פעם אחת.','As I said. People laugh at it only once.']},
 tomoe:{L:[['{me}. רכבתי עם יושינאקה מקיסו ועד הבירה. מעולם לא ברחתי מפרש, ולא אתחיל עכשיו. בשער שלך, עם שחר. אבוא רכובה.','{me}. I rode with Yoshinaka from Kiso to the capital. I never ran from a rider, and I will not start now. At your gate, at dawn. I will come mounted.'],
   ['אומרים שאני שווה אלף לוחמים. אני מעדיפה לבדוק את זה מול אחד. מחר בשחר, בשער.','They say I am worth a thousand warriors. I would rather test that against one. Tomorrow at dawn, at your gate.'],
   ['באוואזו נלחמתי עד שלא נשאר בשביל מה להילחם. מאז אני בוחרת את הקרבות שלי בעצמי. הפעם בחרתי. שחר, בשער.','At Awazu I fought until there was nothing left to fight for. Since then I choose my own battles. I have chosen. Dawn, at your gate.']],
  w:['נפלתי מהאוכף. זה לא יקרה פעמיים.','Thrown from the saddle. It will not happen twice.'],
  l:['עוד ראש לאוסף. הפעם אשאיר אותו במקומו.','Another head for the collection. This time I will leave it where it is.']},
 benkei:{L:[['{me}. על גשר גוג׳ו אספתי תשע מאות תשעים ותשע חרבות. חסרה לי אחת. מחר בשחר, בשער.','{me}. On Gojō bridge I gathered nine hundred and ninety-nine swords. I am one short. Tomorrow at dawn, at your gate.'],
   ['שבעה כלי נשק אני סוחב על הגב. אחד מהם יספיק. בשער שלך, עם שחר.','I carry seven weapons on my back. One of them will do. At your gate, at dawn.'],
   ['אני נזיר, ולכן אני מתפלל לפני כל קרב. הפעם אתפלל גם בשבילך. בשחר, בשער.','I am a monk, so I pray before every fight. This time I will pray for you as well. At dawn, at your gate.']],
  w:['עוד עומד. תמיד עומד. הפעם זה לא עזר.','Still standing. I always stand. It did not help this time.'],
  l:['אלף. סוף סוף.','A thousand. At last.']},
 masamune:{L:[['{me}. עין אחת רואה מספיק. ראיתי את השם שלך עולה, ואני לא אוהב צללים על הסהר שלי. בשער, עם שחר.','{me}. One eye sees enough. I have watched your name rise, and I do not like shadows on my crescent. At your gate, at dawn.'],
   ['שלחתי ספינה עד רומא כדי שידעו שם את שמי. לשער שלך מספיק שליח אחד. מחר בשחר.','I sent a ship as far as Rome so they would know my name there. For your gate, one messenger will do. Tomorrow at dawn.'],
   ['לאודווארה הגעתי בגלימה לבנה, מוכן למות. מחר אגיע בשריון שחור, מוכן לנצח. השער שלך.','I came to Odawara in a white robe, ready to die. Tomorrow I come in black armor, ready to win. Your gate.']],
  w:['הדרקון בעל העין האחת ראה הכול, חוץ מהמכה הזאת.','The one-eyed dragon saw everything except that blow.'],
  l:['עין אחת. הספיקה.','One eye. It was enough.']},
 tadakatsu:{L:[['{me}. יותר מחמישים קרבות ואף שריטה. אני מחפש קרב ששווה פצע. מחר בשחר, בשער.','{me}. More than fifty battles and not a scratch. I am looking for a fight worth a wound. Tomorrow at dawn, at your gate.'],
   ['שפירית נחתה על להב החנית שלי ונפלה לשני חלקים. אני מקווה לקרב ארוך יותר. בשער, עם שחר.','A dragonfly landed on my spear blade and fell in two. I hope for a longer fight than that. At your gate, at dawn.'],
   ['הקרניים על הקסדה שלי הן של צבי. צבי לא בורח מהצייד, הוא בוחר את הקרקע. בחרתי: השער שלך, מחר.','The antlers on my helmet are a stag’s. A stag does not flee the hunter; it picks the ground. I have picked: your gate, tomorrow.']],
  w:['שריטה ראשונה. אשמור אותה.','My first scratch. I will keep it.'],
  l:['גם הפעם בלי שריטה.','Not a scratch this time either.']},
 yoshitsune:{L:[['{me}. למדתי חרב אצל הטנגו בהר קוראמה, בלילות, כשהנזירים ישנו. מחר בשחר אראה מה למדתי.','{me}. I learned the sword from the tengu of Mount Kurama, at night, while the monks slept. Tomorrow at dawn I will show what I learned.'],
   ['בדאן־נו־אורה קפצתי על פני שמונה ספינות. החומה שלך נמוכה יותר. השער, עם שחר.','At Dan-no-ura I leapt across eight ships. Your wall is lower. The gate, at dawn.'],
   ['בהיודוריגואה ירדנו בצוק שאפילו צבאים פוחדים ממנו. מחר אגיע מהכיוון שאיש לא מצפה לו. השאלה רק מאיזה.','At Hiyodorigoe we rode down a cliff even deer fear. Tomorrow I come from the direction no one expects. The only question is which.']],
  w:['קפצתי רחוק מדי הפעם.','I leapt too far this time.'],
  l:['הטנגו היה מרוצה. אני פחות. ציפיתי ליותר.','The tengu would be pleased. I am less so. I expected more.']},
 yukimura:{L:[['{me}. על הדגל שלי שישה מטבעות, דמי המעבר בנהר המתים. אני תמיד מוכן לשלם. השאלה אם גם הצד השני מוכן. מחר בשחר.','{me}. My banner bears six coins, the toll for the river of the dead. I am always ready to pay. The question is whether the other side is. Tomorrow at dawn.'],
   ['באוסקה בניתי מבצר קטן מחוץ לחומה וחיכיתי שיבואו. הפעם אני זה שבא. בשער שלך, עם שחר.','At Osaka I built a small fort outside the wall and waited for them to come. This time I am the one who comes. At your gate, at dawn.'],
   ['קראו לי "החייל הטוב ביפן". תואר כבד לסחוב. מחר בשחר, בשער, נבדוק אם הוא שלי.','They called me the finest soldier in Japan. A heavy title to carry. Tomorrow at dawn, at your gate, we will see if it is mine.']],
  w:['השריון האדום נפל. המטבעות נשארים בכיס. עוד לא הגיע הזמן.','The red armor fell. The coins stay in the purse. Not yet.'],
  l:['המעבורת בנהר המתים תחכה עוד קצת.','The ferry on the river of the dead can wait a little longer.']}};
const STX_HEIR=[['הדם של {F} זורם כאן. גם העקשנות.','{F}’s blood runs here. So does the stubbornness.'],
 ['החרב הזאת עברה מיד ליד בבית שלנו. באף יד היא לא נכנעה.','This sword has passed from hand to hand in our house. In no hand has it yielded.'],
 ['דור {G}. לכל דור חוב אחד: לא לבייש את הקודם.','Generation {G}. Every generation owes one debt: not to shame the one before.'],
 ['בבית סיפרו סיפורים על כאלה כמוך. היום נדע אם הם נכונים.','At home they told stories about the likes of you. Today we find out if they were true.'],
 ['אחזתי בחרב עוד לפני שידעתי לכתוב את השם {F}.','I held a sword before I could write the name {F}.'],
 ['האבות צופים מהמזבח הביתי. לא אתן להם סיבה להתבייש.','The ancestors watch from the house shrine. I will give them no reason for shame.'],
 ['השם שלי עוד חדש. היום הוא יתחיל להישמע.','My name is still new. Today it starts to be heard.'],
 ['הסיפורים על {F} ארוכים. הסיפור שלי מתחיל עכשיו.','The tales of {F} run long. Mine starts now.']];
const stxT=(h,e)=>{try{return document.getElementById('app').dir==='rtl'?h:e}catch(x){return e}};
function stxL(p){return p[stxT(0,1)]}
function stxE(s){return String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function stxSeen(R,k){const x=S&&S.stx;return !!(x&&(x.r>R||(x.r===R&&x.k&&x.k[k])))}
function stxMark(R,k){try{if(!S.stx||typeof S.stx!=='object'||!(S.stx.r>=R))S.stx={r:R,k:{}};if(S.stx.r===R)S.stx.k[k]=1}catch(e){}}
function stxOk(){try{if(!S||S._t)return false;if(localStorage.getItem('bushido-clips')==='0')return false}catch(e){}try{if(typeof autoDecide==='function'&&autoDecide())return false}catch(e){}return true}
function stxArt(card,bg){try{const box=card.querySelector('.stxArt');if(!box)return;const src=getBG(bg);if(!src||!src.width)return;const w=Math.min(720,src.width),h=Math.round(w*0.37),c=document.createElement('canvas');c.width=w;c.height=h;
 const sh=Math.min(src.height,Math.round(src.width*0.37)),sy=Math.max(0,Math.round((src.height-sh)*0.55)),g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(src,0,sy,src.width,sh,0,0,w,h);c.setAttribute('aria-hidden','true');box.prepend(c)}catch(e){console.warn('物語 art',e)}}
function stxCss(){if(document.getElementById('stxCss'))return;const st=document.createElement('style');st.id='stxCss';
 st.textContent='.stxArt{position:relative;height:128px;margin:0 0 12px;border-radius:8px;overflow:hidden;border:1px solid rgba(217,168,78,.5);background:linear-gradient(180deg,#2a1c16,#120c0a)}.stxArt canvas{display:block;width:100%;height:100%;object-fit:cover;image-rendering:pixelated}.stxArt::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,5,4,0) 55%,rgba(8,5,4,.55))}.stxSeal{position:absolute;z-index:1;top:10px;inset-inline-start:10px;min-width:40px;height:40px;padding:0 6px;box-sizing:border-box;border-radius:5px;background:#9e2419;color:#fff5e6;font:400 24px/40px "Yuji Syuku",serif;text-align:center;transform:rotate(-4deg);box-shadow:0 2px 6px rgba(0,0,0,.55)}.stxTxt{line-height:1.6;text-align:start}.stxSig{text-align:end;font-size:14px;margin-top:-4px}.stxIn{animation:stxIn .45s ease-out both}@keyframes stxIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}@media (prefers-reduced-motion:reduce){.stxIn{animation:none}}';document.head.appendChild(st)}
/* kind: 'i' chapter opens, 'o' champion falls, 'ep' the round ends */
const stxBusy=()=>{const ov=$('#overlay');return !!(ov&&(!ov.hidden||ov.classList.contains('stOn')))||!!document.getElementById('stVN')};
async function stxShow(kind,c,R){stxCss();let w=0;for(;w<480&&stxBusy();w++)await new Promise(r=>setTimeout(r,250));if(stxBusy())return 'busy';/* another scene holds the stage: never paint over it */
 const ch=STX_CH[c]||STX_CH[0],cn=(CHAPTERS[c]||CHAPTERS[0]).n;let kj=ch.kj,eb='',ti='',tx='',btn='',bg=(CHAPTERS[c]||CHAPTERS[0]).bg,extra='';
 const cp=stxChampOf(c,R);if(kind==='i'){eb=stxT(`פרק ${c+1} · סבב ${R+1}`,`Chapter ${c+1} · Round ${R+1}`);ti=cn;tx=stxFill(stxL(ch.i),cp);btn=stxT('אל הדרך','Onward')}
 else if(kind==='o'){eb=stxT(`סוף הפרק · ${cn}`,`Chapter end · ${cn}`);ti=cp.n?stxT(`${cp.n} ${cp.f?'הובסה':'הובס'}`,`${cp.n} has fallen`):cn;tx=stxFill(stxL(ch.o),cp);btn=stxT('המשך','Continue')}
 else{kj='巡';bg=CHAPTERS[0].bg;const nm=stxE(S.name||'');eb=stxT(`סוף הסבב ה־${R+1}`,`End of round ${R+1}`);ti=stxT('הדרך היא מעגל','The Way is a circle');
  tx=stxT(`ארבעה פרקים, ארבעה אלופים, וכולם קדו בפני ${nm}. אבל הדרך היא מעגל: הנהר זורם שוב, והיריבים חוזרים חזקים יותר. הסבב ה־${R+2} מתחיל, והפעם הוא קשה יותר.`,`Four chapters, four champions, and every one of them bowed to ${nm}. But the Way is a circle: the river flows again, and the foes return stronger. Round ${R+2} begins, and it is harder this time.`);
  extra=`<div class="muted stxStat" style="font-size:13px;text-align:center">${stxT(`${S.wins||0} ניצחונות · ${S.champs||0} אלופים · דור ${(S.clan&&S.clan.gen)||1}`,`${S.wins||0} wins · ${S.champs||0} champions · generation ${(S.clan&&S.clan.gen)||1}`)}</div>`;btn=stxT('הדרך נמשכת','The road goes on')}
 try{sfx(kind==='i'?'step':'gong')}catch(e){}
 const p=choice(`<div class="stxIn"><div class="stxArt"><div class="stxSeal">${kj}</div></div><div class="eyebrow">物語 · ${eb}</div><h2>${ti}</h2><p class="stxTxt" data-lt="1">${tx}</p>${extra}</div>`,[{key:'ok',label:btn,cls:'gold'}]);
 stxArt($('#ovCard'),bg);
 /* if another scene takes the overlay away, do not leave the journey waiting on a card nobody can see */
 return new Promise(res=>{let done=false;p.then(k=>{done=true;res(k)});const iv=setInterval(()=>{if(done){clearInterval(iv);return}if($('#overlay').hidden||!document.querySelector('#ovCard .stxIn')){clearInterval(iv);done=true;res('x')}},600)})}
function stxPre(ctx){const c=ctx||{kind:'ladder'};if(!S||c.kind!=='ladder'||c.redeem||c.fd)return null;const p=S.progress|0;if(p%4)return null;const R=Math.floor(p/16),ch=(p/4)%4;
 if(R<1||stxSeen(R,'i'+ch))return null;try{if(typeof gateNow==='function'&&gateNow())return null}catch(e){}
 if(!stxOk()){stxMark(R,'i'+ch);return null}stxMark(R,'i'+ch);try{save()}catch(e){}return [ch,R]}
async function stxChamp(){if(!S)return;const p=S.progress|0;if(p<4||p%4)return;const ch=((p-1)>>2)%4,R=Math.floor((p-1)/16),ok=stxOk();
 if(R>=1&&!stxSeen(R,'o'+ch)){stxMark(R,'o'+ch);if(ok)await stxShow('o',ch,R)}
 if(p%16===0&&!stxSeen(R,'ep')){stxMark(R,'ep');if(ok)await stxShow('ep',0,R)}
 try{save()}catch(e){}}
{const o=startFight;startFight=function(ctx){let k=null;try{k=stxPre(ctx)}catch(e){console.warn('物語',e)}if(!k)return o.apply(this,arguments);
 const a=arguments,me=this;return stxShow('i',k[0],k[1]).then(()=>o.apply(me,a),()=>o.apply(me,a))}}
function stxRv(){try{const r=RV(),h=HEROES[r.h];return{r,h,d:STX_RV[h.id]||STX_RV.musashi}}catch(e){return null}}
function stxLetter(){const v=stxRv();if(!v)return '';const i=((v.r.won|0)+(v.r.lost|0))%3,t=stxL(v.d.L[i]).replace('{me}',stxE(S.name||''));
 return `<p data-lt="1">${stxT('״','“')}${t}${stxT('״','”')}</p><p class="muted stxSig">— ${stxE(v.h.name)}</p>`}
function stxRvAfter(win){const v=stxRv();return v?stxL(win?v.d.w:v.d.l):''}
{const o=rivalFightDone;rivalFightDone=function(win,notes){const r=o.apply(this,arguments);try{const v=stxRv(),t=stxRvAfter(win);if(v&&t){const s=`${v.h.name}: ${stxT('״','“')}${t}${stxT('״','”')}`;
 if(win&&Array.isArray(notes))notes.push(stxE(s));else setTimeout(()=>{try{toast(s)}catch(e){}},1200)}}catch(e){console.warn('物語',e)}return r}}
function stxHeirL(base){try{const g=(S&&S.clan&&S.clan.gen)|0;if(g<=1)return base;const F=HEROES[S.hero].name;return STX_HEIR.map(p=>stxL(p).replace('{F}',F).replace('{G}',g))}catch(e){return base}}
if(false)window.__stx={show:stxShow,champ:stxChamp,pre:stxPre,letter:stxLetter,after:stxRvAfter,heir:stxHeirL,rvDone:(w,n)=>rivalFightDone(w,n),HEROES};
/* ================= /物語 ================= */
'''

FOCUS = "async function rivalDuelPlot(){const r=RV(),lvl=Math.max(2,r.lv+1);await clip("
BOON = "await boonPick(E.champ||E.tier==='boss'||ctx.kind==='foreign');"
HL = 'lines=HERO_LINES[HEROES[S.hero].id]||HERO_LINES.musashi;'

COMMON = [
    (FOCUS, BLOCK + FOCUS, 1),
    (BOON, BOON + "\n try{if(ctx.kind==='ladder'&&E.champ)await stxChamp()}catch(e){console.warn('物語',e)}/* 物語 2026-12-02 */", 1),
    (HL, 'lines=stxHeirL(HERO_LINES[HEROES[S.hero].id]||HERO_LINES.musashi);/* 物語: heirs speak as themselves */', 1),
]
PER = {
    'he.html': [
        ('<h2>${rvName()} שולח מכתב</h2><p>״שמעתי שאתה מנצח רק את מי שכבר נפל. בוא נבדוק את זה מול מישהו שעומד. בשער שלך, מחר בשחר.״</p>',
         "<h2>${rvName()} ${(()=>{try{return HEROES[RV().h].female?'שולחת':'שולח'}catch(e){return 'שולח'}})()} מכתב</h2>${stxLetter()/* 物語 */}", 1),
    ],
    'en.html': [
        ('<h2>${rvName()} sends a letter</h2><p>“I heard you only beat those who’ve already fallen. Let’s test that against someone who’s standing. At your gate, tomorrow at dawn.”</p>',
         '<h2>${rvName()} sends a letter</h2>${stxLetter()/* 物語 */}', 1),
    ],
}

def main():
    d = sys.argv[1]
    for fn in ('he.html', 'en.html'):
        p = os.path.join(d, fn)
        s = open(p, encoding='utf-8').read()
        assert 'STX_CH' not in s, f'{fn}: already patched'
        for a, b, n in COMMON + PER[fn]:
            c = s.count(a); assert c == n, f'{fn}: anchor count {c}!={n}: {a[:70]}'
            s = s.replace(a, b)
        open(p, 'w', encoding='utf-8').write(s)
        print('patched', p)

if __name__ == '__main__':
    main()
