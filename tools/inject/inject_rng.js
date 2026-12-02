/* ================= 運 fortune: more chance in every corner, with the same average =================
   Camp fights: a critical blow lands anywhere from 1.2x to 1.8x (the old fixed 1.5x is the average), and each foe meets you
   in a temper, fierce, stoic, cunning or berserk, or calm as before, shown over his head as the fight opens. The spoils can hide
   a lucky find; the estate's days bring small random happenings; a newborn heir can be gifted, or frail.
   The two-player duel and the daily challenge are untouched, so they stay equal for everyone. */
const RNG_TEMPER={
 fierce:{n:'{{猛 עז רוח|猛 Fierce}}',c:'#ff6a4a',hp:.9,dmg:1.12},
 stoic:{n:'{{剛 איתן|剛 Stoic}}',c:'#9fc8ff',hp:1.12,dmg:.92},
 wily:{n:'{{狡 ערמומי|狡 Cunning}}',c:'#c79aff',hp:1,dmg:1,wild:1},
 berserk:{n:'{{狂 משתולל|狂 Berserk}}',c:'#ff3a6a',hp:1,dmg:.95,low:1.25}};
function rngTemperMul(a,d){try{const T=a&&a.temper&&RNG_TEMPER[a.temper];if(!T)return 1;let m=T.dmg;if(T.wild)m*=rnd(.72,1.28);if(T.low&&a.hp<a.maxHp*.4)m*=T.low;return m}catch(e){return 1}}
function rngCritMul(){try{if(typeof RT!=='undefined'&&RT&&RT.mode==='x50')return 1.5}catch(e){}return rnd(1.2,1.8)}
{const o=startFight;startFight=function(ctx){const r=o.apply(this,arguments);try{if(E&&!E.isPlayer&&!E.temper&&!(ctx&&ctx.def)){const x=Math.random();const k=x<.14?'fierce':x<.28?'stoic':x<.4?'wily':x<.5?'berserk':null;
 if(k){const T=RNG_TEMPER[k];E.temper=k;E.maxHp=Math.max(1,Math.round(E.maxHp*T.hp));E.hp=E.hpLag=E.maxHp;const ref=E;setTimeout(()=>{try{if(E===ref&&!ref.dead)floatText(ref.x,(typeof GROUND!=='undefined'?GROUND:400)-330,T.n,T.c,24)}catch(e){}},1600)}}}catch(e){}return r}}
/* the spoils: one fight in twelve hides a lucky find, one in sixty a treasure */
{const o=rollLoot;rollLoot=function(E2,ctx){const out=o.apply(this,arguments);try{const x=Math.random(),sp=Math.max(1,foePower(E2,ctx));
 if(x<.0167){const gg=Math.round(sp*120*LOOTMUL);S.gold+=gg;S.res.tama=(S.res.tama||0)+2;out.push(['coin',`{{✦ אוצר נדיר: ${gg} זהב · 2 טמאהגנה|✦ Rare treasure: ${gg} gold · 2 tamahagane}}`,'{{מטמון שהיריב הסתיר בקיר הטירה|A hoard the enemy hid in the castle wall}}'])}
 else if(x<.0833){const gg=Math.round(sp*40*LOOTMUL);S.gold+=gg;out.push(['coin',`{{✧ מציאה: ${gg} זהב|✧ Lucky find: ${gg} gold}}`,'{{ארנק שנשמט מחגורת היריב|A purse that slipped from the enemy’s belt}}'])}}catch(e){}return out}}
/* the estate's days: small happenings, good a little more often than bad */
const RNG_EV=[
 [5,()=>{const g=Math.round(15+Math.random()*45);S.gold+=g;return`{{סוחר נודד קנה ממך עודפים: +${g} זהב|A travelling merchant bought your surplus: +${g} gold}}`}],
 [4,()=>{const room=Math.max(0,soldierCap()-S.est.soldiers),a=Math.min(room,1+Math.floor(Math.random()*3));if(!a)return null;S.est.soldiers+=a;return`{{רונין נודדים ביקשו לשרת אותך: +${a} חיילים|Wandering ronin asked to serve you: +${a} soldiers}}`}],
 [3,()=>{S.est.mor=clamp(S.est.mor+5,0,100);return'{{פסטיבל בכפר: המורל עלה|A village festival: morale rises}}'}],
 [2,()=>{const a=1+Math.floor(Math.random()*4);S.res.sat=(S.res.sat||0)+a;return`{{האיכרים מצאו עורק ברזל בנחל: +${a} חול ברזל|The peasants found iron in the stream: +${a} iron sand}}`}],
 [3,()=>{const g=Math.min(Math.max(0,S.gold),Math.round(10+Math.random()*30));if(!g)return null;S.gold-=g;return`{{שודדים פשטו על השיירה: −${g} זהב|Bandits raided the caravan: −${g} gold}}`}],
 [2,()=>{S.est.mor=clamp(S.est.mor-4,0,100);return'{{מחלה בכפר: המורל ירד|Sickness in the village: morale falls}}'}]];
{const o=dayTick;dayTick=function(notes){const r=o.apply(this,arguments);try{if(S&&S.clan&&Array.isArray(notes)){
 for(const h of S.clan.heirs||[])if(h.gift&&!h.giftSaid){h.giftSaid=1;notes.push(h.gift==='frail'?`{{${h.name} נולד${h.female?'ה':''} חלוש${h.female?'ה':''}|${h.name} was born frail}}`:h.gift==='rare'?`{{✦ ${h.name} נולד${h.female?'ה':''} עם מתנה נדירה: כל התכונות +2|✦ ${h.name} was born with a rare gift: every stat +2}}`:`{{${h.name} מחונן${h.female?'ת':''}: ${(STATS.find(q=>q[0]===h.giftK)??[0,h.giftK])[1]} +3|${h.name} is gifted: ${(STATS.find(q=>q[0]===h.giftK)??[0,h.giftK])[1]} +3}}`)}
 if(Math.random()<.12){const tot=RNG_EV.reduce((a,e)=>a+e[0],0);let x=Math.random()*tot;for(const e of RNG_EV){if(x<e[0]){const s=e[1]();if(s)notes.push('🎲 '+s);break}x-=e[0]}}}}catch(e){}return r}}
/* heirs: one in eight is gifted in one stat, one in twenty-five has a rare gift, one in twelve is frail */
{const o=makeHeir;makeHeir=function(){const h=o.apply(this,arguments);try{const x=Math.random(),ks=Object.keys(h.stats||{});if(!ks.length)return h;const k=ks[Math.floor(Math.random()*ks.length)];
 if(x<.04){for(const q of ks)h.stats[q]+=2;h.gift='rare'}else if(x<.165){h.stats[k]+=3;h.gift='gifted';h.giftK=k}else if(x<.248){h.stats[k]=Math.max(3,h.stats[k]-2);h.gift='frail';h.giftK=k}}catch(e){}return h}}
