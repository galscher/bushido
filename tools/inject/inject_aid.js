/* ================= 助太刀 a companion steps in (after the party battles of the old samurai RPGs) =================
   Camp fights: the first time your warrior is pressed below 40% of his life, the strongest of your house (an adult heir or a
   retainer) bursts in with one blow (12% of the foe's life, never the killing one), with a cut-in that names him. Once a fight.
   The duel and the daily challenge are untouched. */
function ksCut(kanji,name,sub,src){try{const d=document.createElement('div');d.className='ksCut';d.innerHTML=`${src?`<img src="${src}" alt="">`:''}<div><b>${kanji}</b><span>${name}</span>${sub?`<small>${sub}</small>`:''}</div>`;document.body.appendChild(d);try{sfx('gong')}catch(e){}setTimeout(()=>d.classList.add('out'),1250);setTimeout(()=>d.remove(),1700)}catch(e){}}
(function(){try{const st=document.createElement('style');st.textContent=`.ksCut{position:fixed;left:0;right:0;top:30%;z-index:9999;display:flex;align-items:center;gap:14px;padding:12px 18px;background:linear-gradient(90deg,rgba(120,10,10,.95),rgba(20,8,8,.92) 70%,rgba(20,8,8,0));color:#ffe9b0;border-top:2px solid #e6b450;border-bottom:2px solid #e6b450;animation:ksIn .25s ease-out;pointer-events:none}
.ksCut img{width:96px;height:96px;object-fit:cover;object-position:top;border:2px solid #e6b450;image-rendering:pixelated;background:#000}
.ksCut b{display:block;font-size:40px;line-height:1;letter-spacing:4px;text-shadow:0 2px 0 #000}.ksCut span{display:block;font-size:18px;font-weight:700}.ksCut small{display:block;font-size:12px;opacity:.85}
.ksCut.out{transition:opacity .4s,transform .4s;opacity:0;transform:translateX(40px)}@keyframes ksIn{from{transform:translateX(-60px);opacity:0}to{transform:none;opacity:1}}@media (prefers-reduced-motion:reduce){.ksCut{animation:none}}`;document.head.appendChild(st)}catch(e){}})();
/* 助太刀: the strongest of the house steps in once a camp fight, when you are pressed */
function ksAlly(){try{const c=S&&S.clan;if(!c)return null;let best=null;
 for(const h of c.heirs||[])if(h.age>=ADULT){const p=Object.values(h.stats||{}).reduce((a,b)=>a+b,0);if(!best||p>best.p)best={n:h.name,p,f:!!h.female,kj:'{{יורש|Heir}}'}}
 for(const r of c.ret||[]){const p=40+(r.level||1)*6;if(!best||p>best.p)best={n:r.name,p,kj:'{{נאמן|Retainer}}'}}return best}catch(e){return null}}
{const o=hud;hud=function(g){const r=o.apply(this,arguments);try{if(P&&E&&!E.dead&&E.hp>1&&P.hp>0&&P.rt&&!(window.TGX&&window.TGX.XV)&&!$('#scr-fight').hidden&&!P._ksAid&&P.hp<P.maxHp*.4){P._ksAid=1;const al=ksAlly();
  if(al){const dmg=Math.min(E.hp-1,Math.round(E.maxHp*.12));E.hp-=dmg;try{floatText(E.x,(typeof GROUND!=='undefined'?GROUND:400)-280,`助太刀 −${dmg}`,'#ffd24a',30);shake=Math.max(shake,10)}catch(e){}
   ksCut('助太刀',`${al.n} {{${al.f?'נכנסת':'נכנס'} לקרב!|joins the fight!}}`,`${al.kj} · {{מכה אחת למען הבית|one blow for the house}}`,null)}}}catch(e){}return r}}
