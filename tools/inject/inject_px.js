/* ================= 画素 one pixel grid for everything =================
   The arena's world is painted at its full 800x500 (one world unit, one pixel), the same grain as the painted warriors
   (a phone with four cores or fewer, or 2 GB of memory, keeps the old 400x250). When the game's own frame-rate guard (PQ) steps
   in, the grass rests and the sparks are drawn directly, so the motion stays smooth.
   The flashes, sparks and dust of the blows are drawn on that same grid instead of as smooth lines, so they read as pixel art.
   Two blades meeting throw embers: single pixels that leave a short trail, cool from white through yellow, orange and red,
   bounce once on the ground and die out. A band of grass grows at the warriors' feet, each blade a column of pixels that sways in
   the wind and bends away from a foot that passes; the night field of red spider lilies keeps its flowers. Only drawing changes. */
const PXF={c:null,e:[],gr:{}};
/* only the box the particles fly in is cleared and copied, so a lone spark costs little */
function pxBox(){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;const now=performance.now(),add=(x,y,r)=>{if(!isFinite(x)||!isFinite(y))return;x0=Math.min(x0,x-r);y0=Math.min(y0,y-r);x1=Math.max(x1,x+r);y1=Math.max(y1,y+r)};
 for(const p of ANM.fx){const s=(now-p.t0)/1000;if(p.k==='spk')add(p.x+p.vx*s,p.y+p.vy*s+.5*p.g*s*s,40);else add(p.x+(p.vx||0)*s,p.y+(p.vy||0)*s,(p.r||20)*2.4)}
 for(const p of PXF.e)add(p.x,p.y,8);if(x1<x0)return null;x0=Math.max(0,Math.floor(x0));y0=Math.max(0,Math.floor(y0));x1=Math.min(W,Math.ceil(x1));y1=Math.min(H,Math.ceil(y1));return x1>x0&&y1>y0?[x0,y0,x1-x0,y1-y0]:null}
{const o=anmFxDraw;anmFxDraw=function(g){if(INKM||(typeof PQ!=='undefined'&&PQ)){if(PXF.lb&&PXF.c){PXF.c.getContext('2d').clearRect(...PXF.lb);PXF.lb=null}const r=o.apply(this,arguments);try{pxEmbers(g)}catch(e){}return r}try{let c=PXF.c;if(!c||c.width!==W){c=PXF.c=mkCanvas(W,H)}const b=c.getContext('2d'),bx=pxBox();if(PXF.lb){b.setTransform(1,0,0,1,0,0);b.clearRect(...PXF.lb)}PXF.lb=bx;
 b.setTransform(1,0,0,1,0,0);b.imageSmoothingEnabled=false;o.call(this,b);pxEmbers(b);if(bx){g.save();g.imageSmoothingEnabled=false;g.drawImage(c,bx[0],bx[1],bx[2],bx[3],bx[0],bx[1],bx[2],bx[3]);g.restore()}}catch(e){return o.apply(this,arguments)}}}
/* embers: from every clash of steel, more from a parry, fewer from a cut into flesh */
{const o=anmSparks;anmSparks=function(x,y,k,heavy,fr,dir,sc){o.apply(this,arguments);try{if(INKM||!isFinite(x)||!isFinite(y))return;const rm=anmRM(),hit=k==='hit',n=rm?4:(k==='parry'?26:hit?(heavy?10:6):16)>>(typeof PQ!=='undefined'&&PQ?1:0),now=performance.now();
 if(PXF.e.length>260)PXF.e.splice(0,PXF.e.length-200);
 for(let i=0;i<n;i++){const a=hit?(dir>0?0:Math.PI)+(anmR()-.5)*1.6:-Math.PI/2+(anmR()-.5)*2.9,v=(hit?120:160)+anmR()*(hit?260:380);
  PXF.e.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-(hit?0:60),t0:now,d:(hit?380:520)+anmR()*520,b:0,px:x,py:y,big:anmR()<.18})}}catch(e){}}}
const PX_RAMP=['#ffffff','#fff6c8','#ffe07a','#ffb53a','#ff7a1a','#e0441a','#8a1a10'];
function pxEmbers(b){const L=PXF.e;if(!L.length)return;const now=performance.now(),G=typeof GROUND!=='undefined'?GROUND:446;let j=0;
 for(const p of L){const u=(now-p.t0)/p.d;if(u>=1)continue;L[j++]=p;const dt=Math.min(.05,Math.max(0,(now-(p.lt||p.t0))/1000));p.lt=now;
  p.px=p.x;p.py=p.y;p.vy+=900*dt;p.vx*=Math.exp(-dt*1.4);p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.y>G&&p.vy>0){p.y=G;if(p.b<1){p.vy*=-.32;p.vx*=.6;p.b++}else{p.vy=0;p.vx*=.8}}
  const ci=Math.min(PX_RAMP.length-1,Math.floor(u*u*PX_RAMP.length*1.1)),x=Math.round(p.x),y=Math.round(p.y),tx=Math.round(p.px),ty=Math.round(p.py),s=p.big?2:1;
  b.globalAlpha=u>.8?(1-u)*5:1;b.fillStyle=PX_RAMP[Math.min(PX_RAMP.length-1,ci+2)];
  const dx=tx-x,dy=ty-y,st=Math.max(Math.abs(dx),Math.abs(dy));for(let k=1;k<=Math.min(st,4);k++)b.fillRect(Math.round(x+dx*k/st),Math.round(y+dy*k/st),1,1);
  b.fillStyle=PX_RAMP[ci];b.fillRect(x,y,s,s)}
 L.length=j;b.globalAlpha=1}
/* grass at the warriors' feet: its colour is read from the painted ground of the arena, once per arena */
function pxGrass(k){let G=PXF.gr[k];if(G)return G;G=PXF.gr[k]={t:[],ok:false};try{const bg=getBG(k),c=bg.getContext?bg:null;if(!c)return G;const d=c.getContext('2d').getImageData(0,Math.round(c.height*.9),c.width,Math.round(c.height*.06)).data;
 let r=0,g=0,bl=0,n=0;for(let i=0;i<d.length;i+=16){r+=d[i];g+=d[i+1];bl+=d[i+2];n++}r/=n;g/=n;bl/=n;const lum=(r+g+bl)/3,night=lum<70,lily=night&&r>g*1.4;
 const base=night?[Math.round(r*.6+8),Math.round(g*.9+18),Math.round(bl*.7+10)]:[Math.round(r*.55+22),Math.round(g*.75+34),Math.round(bl*.45+8)];
 const sh=(m,a)=>`rgb(${Math.min(255,Math.round(base[0]*m+a))},${Math.min(255,Math.round(base[1]*m+a*1.2))},${Math.min(255,Math.round(base[2]*m+a*.4))})`;
 G.col=[sh(.55,0),sh(.8,4),sh(1,10),sh(1.2,22)];G.lily=lily;G.ok=true;
 const R=rng(9173+k*31);for(let x=2;x<W;x+=4+Math.floor(R()*7)){if(R()<.22)continue;const row=R()<.6?0:1,y=(typeof GROUND!=='undefined'?GROUND:446)+2+row*7+Math.floor(R()*4),n=2+Math.floor(R()*3);
  for(let i=0;i<n;i++)G.t.push({x:x+i*1.6-n*.8,y,h:(row?9:6)+Math.floor(R()*(row?9:7)),ph:R()*6.3,lean:(R()-.5)*3,fl:lily&&R()<.05})}}catch(e){}return G}
function pxGrassDraw(g,t){if(INKM||typeof arenaKind==='undefined'||(typeof PQ!=='undefined'&&PQ))return;const G=pxGrass(arenaKind);if(!G.ok)return;const rm=anmRM(),fs=[P,E].filter(f=>f&&!f.dead);g.save();
 for(const b of G.t){let bend=b.lean+(rm?0:Math.sin(t*1.7+b.x*.045+b.ph*.3)*1.6+Math.sin(t*.6+b.x*.01)*1.2);
  for(const f of fs){const d=b.x-(f.dx??f.x);if(Math.abs(d)<34)bend+=Math.sign(d||1)*(1-Math.abs(d)/34)*6}
  /* one rect per run of pixels that share a column and a shade (3-5 per blade instead of one per pixel) */
  const bx=Math.round(b.x);let j0=0,o0=0,c0=0;for(let j=0;j<=b.h;j++){const q=j/b.h,ox=j<b.h?Math.round(bend*q*q):1e9,ci=Math.min(3,Math.floor(q*4));if(j===0){o0=ox;c0=ci;continue}
   if(ox!==o0||ci!==c0){g.fillStyle=G.col[c0];g.fillRect(bx+o0,b.y-j+1,1,j-j0);j0=j;o0=ox;c0=ci}}
  if(b.fl){const ox=Math.round(bend);g.fillStyle='#e8202a';g.fillRect(Math.round(b.x)+ox-1,b.y-b.h-1,3,1);g.fillRect(Math.round(b.x)+ox,b.y-b.h-2,1,3);g.fillStyle='#ff8a6a';g.fillRect(Math.round(b.x)+ox,b.y-b.h-1,1,1)}}
 g.restore()}
{const o=drawAmbient;drawAmbient=function(g,dt){const r=o.apply(this,arguments);try{if(P&&E&&!$('#scr-fight').hidden)pxGrassDraw(g,performance.now()/1000)}catch(e){}return r}}
/* the camp's scenes, the estate, the village, the shrine, the portraits' backdrops: every pixel-painted picture gets twice the
   grid in each direction (four times the pixels: roof tiles, ripples on the river, single drops of rain) where it stays light,
   up to 360k pixels a picture; big war maps keep their grid, and a weak phone keeps the old one */
const PX_LOW=(navigator.hardwareConcurrency||8)<=4||(navigator.deviceMemory||8)<=2;
{const o=pixelPaint;pixelPaint=function(target,lw,lh,paint,levels){try{if(!INKM&&!PX_LOW&&!(typeof PQ!=='undefined'&&PQ)&&lw*lh*4<=360000){if(!target.lw){target.lw=lw*2;target.lh=lh*2}return o.call(this,target,lw*2,lh*2,paint,levels)}}catch(e){}return o.apply(this,arguments)}}
