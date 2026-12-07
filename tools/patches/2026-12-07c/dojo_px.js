/* 画素 2026-12-07 scout: the sensei and the students are drawn as pixel sprites like the painted warrior: each figure (body and
   bokken) is drawn once into a small canvas at one pixel per scene unit, hardened (no soft edges), outlined in dark ink and blitted
   nearest-neighbour; poses are snapped to steps and cached, so the cut plays as sprite frames. Presentation only. */
{const oM=man,oB=bokken,CA=new Map();let pend=null;
 const OUT=[26,18,16];
 const bake=(p,b)=>{const s=p.s,x0=Math.floor(p.x-40*s),y0=Math.floor(p.y-78*s),W=Math.ceil(80*s),H=Math.ceil(82*s);
  const c=c2(W,H),cg=c.getContext('2d');cg.setTransform(1,0,0,1,-x0,-y0);oM(cg,p.P,p.x,p.y,s,p.o);oB(cg,b.P,b.x,b.y,b.a,b.len,b.s);
  const im=cg.getImageData(0,0,W,H),d=im.data,on=new Uint8Array(W*H);
  for(let i=0;i<W*H;i++){if(d[i*4+3]>=110){on[i]=1;const a=d[i*4+3]/255;d[i*4]=Math.round(d[i*4]/a);d[i*4+1]=Math.round(d[i*4+1]/a);d[i*4+2]=Math.round(d[i*4+2]/a);d[i*4+3]=255}else d[i*4+3]=0}
  for(let yy=0;yy<H;yy++)for(let xx=0;xx<W;xx++){const i=yy*W+xx;if(on[i])continue;
   if((xx>0&&on[i-1])||(xx<W-1&&on[i+1])||(yy>0&&on[i-W])||(yy<H-1&&on[i+W])){d[i*4]=OUT[0];d[i*4+1]=OUT[1];d[i*4+2]=OUT[2];d[i*4+3]=235}}
  cg.setTransform(1,0,0,1,0,0);cg.putImageData(im,0,0);return{c,x0,y0,W,H}};
 const flush=g=>{if(pend){const p=pend;pend=null;oM(p.g,p.P,p.x,p.y,p.s,p.o)}};
 man=function(g,P,x,y,s,o){flush();pend={g,P,x:Math.round(x),y:Math.round(y),s,o:Object.assign({},o||{})};
  const q=pend.o;if(q.lean)q.lean=Math.round(q.lean*2)/2;return};
 bokken=function(g,P,x,y,a,len,s){if(!pend||pend.g!==g)return oB.apply(this,arguments);const p=pend;pend=null;
  try{const A=Math.round(a/(Math.PI/20))*(Math.PI/20),hx=Math.round(x),hy=Math.round(y),o=p.o;
   const dx=hx-x,dy=hy-y;if(o.hl)o.hl=[Math.round(o.hl[0]+dx),Math.round(o.hl[1]+dy)];if(o.hr)o.hr=[Math.round(o.hr[0]+dx),Math.round(o.hr[1]+dy)];
   const key=[p.x,p.y,s,hx,hy,A.toFixed(3),len,JSON.stringify(o),p.P&&p.P.tod,p.P&&p.P.lit].join('|');
   let e=CA.get(key);if(!e){if(CA.size>260)CA.clear();e=bake(p,{P,x:hx,y:hy,a:A,len,s});CA.set(key,e)}
   const sm=g.imageSmoothingEnabled;g.imageSmoothingEnabled=false;g.drawImage(e.c,e.x0,e.y0,e.W,e.H);g.imageSmoothingEnabled=sm;
   return[hx+Math.sin(A)*len,hy-Math.cos(A)*len]}catch(err){oM(p.g,p.P,p.x,p.y,p.s,p.o);return oB.apply(this,arguments)}}}
