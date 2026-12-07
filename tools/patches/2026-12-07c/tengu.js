/* 翔 2026-12-07 scout: the tengu (Kurama Tengu, the crow tengu) hovers on its wings: alive, it floats a little above its shadow
   and rises and sinks with the wing beat, higher while it moves; when it falls it sinks to the ground. Whole pixels of the painting,
   drawing only (position, reach, hits and the AI are untouched); prefers-reduced-motion keeps it on the ground. */
{const o=pupDrawCv,FLY=/art\/tengu_/;
 pupDrawCv=function(g,cv,a,q,x,y,Wd,Ht,t){try{const src=(a&&((a.d&&a.d.src)||(a.img&&a.img.src)))||'';
  if(q&&FLY.test(src)){const ch=cv.height||cv.naturalHeight||0;
   if(q._hvT!==t){const dt=q._hvT==null?0:Math.max(0,Math.min(.1,t-q._hvT));q._hvT=t;
    const tg=q.dead||anmRM()?0:(.05+(q.mv?.025:0))+.022*Math.sin(t*(q.mv?4.2:2.6));q.hv=(q.hv||0)+(tg-(q.hv||0))*Math.min(1,dt*7)}
   if(ch&&q.hv>0){const px=2*Ht/ch,dy=Math.round(Ht*q.hv/px)*px;if(dy)return o.call(this,g,cv,a,q,x,y-dy,Wd,Ht,t)}}}catch(e){}
  return o.apply(this,arguments)}}
