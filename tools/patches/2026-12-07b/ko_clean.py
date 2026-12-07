anchor="return o.call(this,who,text,mine)}}\n/* the speech bubble never sits under the speed pill"
blk=r"""return o.call(this,who,text,mine)}}
/* 決 2026-12-07 run 2: a clean K.O. The foe's last words waited for nothing and covered the top of the 斬 cut-in; now a
   K.O. caption waits until the cut-in has passed (~1.2 s after "K.O."), and the next speaker's caption keeps the one before it
   readable for 1.3 s. The "+N 🏆" float of a fight rises from the trophy pill in the top bar, not over the fighters' names. */
{const o08=vcCap;let at08=-1e9,who08='';
 vcCap=function(who,text,mine){const self=this,a=arguments;try{const now=performance.now(),fs=document.getElementById('scr-fight');
  if(fs&&!fs.hidden){let w=0;const ko=(typeof E!=='undefined'&&E&&(E.dead||E.hp<=0))||(typeof P!=='undefined'&&P&&(P.dead||P.hp<=0));
   if(ko&&typeof BT!=='undefined'&&BT&&BT.ko&&now-BT.ko.t0<1180)w=BT.ko.t0+1180-now;
   if(who!==who08&&now+w<at08+1300)w=at08+1300-now;
   at08=now+w;who08=who;
   if(w>30){setTimeout(()=>{try{const f2=document.getElementById('scr-fight');if(f2&&!f2.hidden)o08.apply(self,a)}catch(e){}},w);return}}}catch(e){}
  return o08.apply(this,a)}}
try{new MutationObserver(rs=>{try{const fs=document.getElementById('scr-fight');if(!fs||fs.hidden)return;const p=document.getElementById('ptsPill');if(!p||!p.getClientRects().length)return;const q=p.getBoundingClientRect();if(q.width<4)return;
 for(const r of rs)for(const f of r.addedNodes)if(f.nodeType===1&&f.classList.contains('ptsfly')){f.classList.add('pf08');f.style.left=Math.round(q.left+q.width/2)+'px';f.style.top=Math.round(Math.max(0,q.top-4))+'px'}}catch(e){}}).observe(document.body,{childList:true})}catch(e){}
document.head.insertAdjacentHTML('beforeend','<style>.ptsfly.pf08{font-size:16px}.hshNum b .hb08{font:400 .62em system-ui,sans-serif;color:#c9b894;margin-inline-start:6px;white-space:nowrap}@media (prefers-reduced-motion:reduce){.ptsfly.pf08{animation:none;opacity:0}}</style>');
/* the speech bubble never sits under the speed pill"""
HP={'he':("const nums=num(T2.k.hp,f.maxHp,","const nums=num(T2.k.hp,`${f.maxHp}<i class=\"hb08\">בקרב <bdi>${Math.round(f.maxHp*1.6)}</bdi></i>`,"),
    'en':("const nums=num(T2.k.hp,f.maxHp,","const nums=num(T2.k.hp,`${f.maxHp}<i class=\"hb08\">in battle ${Math.round(f.maxHp*1.6)}</i>`,")}
for f in ['he','en']:
    s=open(f+'.html').read();assert s.count(anchor)==1,f;s=s.replace(anchor,blk)
    a,b=HP[f];assert s.count(a)==1;s=s.replace(a,b)
    open(f+'.html','w').write(s);print(f,'ok')
