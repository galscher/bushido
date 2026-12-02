/* ================= 人形 the painted warriors move limb by limb =================
   Each painted frame is cut once into a body (torso, arms, head) and two legs, at the hips and the gap between the legs that the
   art pipeline measured (PUP_RIG). The legs swing one after the other when a warrior walks or runs, plant wide before a blow and step
   into it, tuck in a roll, buckle in a hit and give way in the fall; the body bobs over them and twists into the cut. Serpents
   (Orochi, the great centipede) ripple along their length and the earth spider's legs scuttle. The fight's numbers are untouched:
   this only changes how the same frames are drawn. Frames without a rig are drawn whole, as before.
   生 life: the upper body is drawn in thin bands, so hair, sleeves and the top of the body trail behind a move and swing back past
   rest on a spring (follow-through); the breath quickens and deepens as life runs low; a resting warrior shifts his weight, tightens
   his grip or rolls his shoulders now and then; the victor straightens up, proud. prefers-reduced-motion keeps it still. */
const PUP_RIG=__PUP_RIG__;
const PUP_PC=new WeakMap();
function pupRigOf(a){if(a.rig!==undefined)return a.rig;let r=null;try{const m=/art\/(.+)_(idle|atk|blk)\.webp$/.exec(a.d&&a.d.src||'');if(m&&PUP_RIG[m[1]])r=PUP_RIG[m[1]][m[2]]||null}catch(e){}a.rig=r;return r}
function pupCut(cv,r){let c=PUP_PC.get(cv);if(c)return c;const W=cv.width||cv.naturalWidth,H=cv.height||cv.naturalHeight;if(!W||!H)return null;
 if(r.kind==='wave'){c={W,H,kind:'wave'};PUP_PC.set(cv,c);return c}
 if(r.kind==='body'){c={W,H,hip:H,cx:Math.round(W/2),up:cv,kind:'body'};PUP_PC.set(cv,c);return c}
 const hip=Math.max(1,Math.min(H-2,Math.round(r.hipY*H))),cx=Math.max(1,Math.min(W-2,Math.round(r.crotchX*W))),ov=Math.round(H*.035),lh=H-hip;
 const up=mkCanvas(W,Math.min(H,hip+ov)),L=mkCanvas(cx,lh),R=mkCanvas(W-cx,lh);
 up.getContext('2d').drawImage(cv,0,0,W,up.height,0,0,W,up.height);L.getContext('2d').drawImage(cv,0,hip,cx,lh,0,0,cx,lh);R.getContext('2d').drawImage(cv,cx,hip,W-cx,lh,0,0,W-cx,lh);
 c={W,H,hip,cx,up,L,R,kind:r.kind};PUP_PC.set(cv,c);return c}
/* the pose of the limbs this frame, eased so a change of action never snaps */
function pupPose(n,o,dt){const q=n.pp||(n.pp={lA:0,rA:0,lL:0,rL:0,tw:0,by:0,wp:0,lag:0,lv:0,fT:2+Math.random()*3,fw:0,fb:0,br:0,bt:0});const rm=anmRM();let lA=0,rA=0,lL=0,rL=0,tw=0,by=0,rate=14;
 const sp=Math.min(1.6,Math.abs(n.vx)/190),moving=!o.dead&&(o.st==='walk'||Math.abs(n.vx)>40);
 if(rm){}
 else if(o.dead){const e=clamp((n.ko||0)/.5,0,1);lA=24*e;rA=-30*e;lL=-4*e;tw=-6*e;rate=10}
 else if(o.cls==='roll'){lA=-34;rA=30;lL=20;rL=24;tw=8;rate=24}
 else if(o.cls==='strike'){const rel=clamp(((n.sw||0)-.12)/.4,0,1),k=1-rel*.7;lA=-13*k;rA=17*k;rL=6*(1-rel);tw=7*k;rate=n.sw<.08?40:14}
 else if(o.cls==='wind'||o.windup){lA=-7;rA=11;tw=-6;by=2;rate=16}
 else if(o.cls==='block'){lA=-5;rA=8;tw=-3;rate=18}
 else if(o.cls==='hurt'||o.cls==='hit'){lA=9;rA=-5;tw=-7;rate=16}
 else if(moving){q.wp+=dt*(5+sp*6);const a=Math.sin(q.wp),run=sp>1.2?1.5:1;lA=a*17*run;rA=-a*17*run;lL=Math.max(0,-a)*13*run;rL=Math.max(0,a)*13*run;by=-Math.abs(Math.cos(q.wp))*5*run;tw=3*run+a*1.5;rate=22}
 else{const ws=Math.sin(n.t*.85+(o.ph0||0)*1.7);lA=ws*2;rA=-ws*1.5;tw=ws*.8;rate=8}
 /* life: follow-through spring, breath by health, idle fidgets, the victor's bearing */
 if(!rm&&!o.dead){const hp=clamp(o.hpr==null?1:o.hpr,0,1),tired=hp<.35;
  let lt=clamp(-n.vx/650,-1,1)*.045;if(o.cls==='strike')lt-=.035*(1-clamp(((n.sw||0)-.05)/.35,0,1));else if(o.cls==='hurt'||o.cls==='hit')lt+=.05;else if(o.cls==='roll')lt+=.03;
  q.lv+=((lt-q.lag)*90-q.lv*9)*dt;q.lag+=q.lv*dt;
  q.bt+=dt*(tired?4.6:2.3);q.br=Math.sin(q.bt)*(tired?1:.45);
  const idle=!moving&&(o.cls==='idle'||o.cls==='block');if(idle){q.fT-=dt;if(q.fT<=0){q.fT=2.5+Math.random()*4;const r=Math.random();q.fw=r<.4?(Math.random()<.5?-4:4):r<.7?0:2;q.fb=r>=.4&&r<.7?-3:0}}
  q.fw*=Math.exp(-dt*1.6);q.fb*=Math.exp(-dt*2);if(idle){tw+=q.fw;by+=q.fb+(tired?2.5:0);if(tired)tw+=3}
  if(o.win&&idle){tw-=4;by-=2}}
 q.mv=moving;q.dead=!!o.dead;
 const k=1-Math.exp(-dt*rate);for(const[key,v]of[['lA',lA],['rA',rA],['lL',lL],['rL',rL],['tw',tw],['by',by]])q[key]+=(v-q[key])*k;return q}
/* draws one frame (or its white/red/black tint) cut into parts, inside the transform the motion module already set up */
function pupDrawCv(g,cv,a,q,x,y,Wd,Ht,t){const r=pupRigOf(a);if(!r||!q)return false;const c=pupCut(cv,r);if(!c)return false;const s=Ht/c.H,sx=Wd/c.W,D=Math.PI/180;
 if(c.kind==='wave'){const N=14,sw=c.W/N,amp=Ht*.018*(q.dead?0:q.mv?1.25:.7);for(let i=0;i<N;i++){const dy=Math.sin(t*5-i*.7)*amp*(.3+.7*i/N);g.drawImage(cv,i*sw,0,sw+1,c.H,x+i*sw*sx,y+dy,(sw+1)*sx,Ht)}return true}
 if(c.kind==='crawl'){const hip=c.hip;const N=8,sw=c.W/N;for(let i=0;i<N;i++){const dy=q.dead?0:-Math.max(0,Math.sin(t*(q.mv?14:4)+i*Math.PI*.5))*Ht*(q.mv?.025:.008);g.drawImage(cv,i*sw,hip,sw+1,c.H-hip,x+i*sw*sx,y+hip*s+dy,(sw+1)*sx,(c.H-hip)*s)}g.drawImage(c.up,0,0,c.W,c.up.height,x,y,Wd,c.up.height*s);return true}
 const hx=x+c.cx*sx,hy=y+c.hip*s,lim=r.lim||10,la=Math.max(-lim,Math.min(lim,q.lA)),ra=Math.max(-lim,Math.min(lim,q.rA)),ll=Math.min(q.lL,lim*.8),rl=Math.min(q.rL,lim*.8);
 if(c.kind!=='body'){
 g.save();g.translate(hx-c.cx*sx*.35,hy-ll*s);g.rotate(la*D);g.drawImage(c.L,-c.cx*sx*.65,0,c.L.width*sx,c.L.height*s);g.restore();
 g.save();g.translate(hx+(c.W-c.cx)*sx*.35,hy-rl*s);g.rotate(ra*D);g.drawImage(c.R,-(c.W-c.cx)*sx*.35,0,c.R.width*sx,c.R.height*s);g.restore()}
 g.save();if(c.kind==='body')g.translate(hx,hy);else{g.translate(hx,hy+q.by*s);g.rotate(q.tw*D*.6)}
 /* the upper body in bands: the higher the band, the more it trails (hair and head most, the hips not at all); the chest swells with the breath */
 const N=typeof PQ!=='undefined'&&PQ?5:12,uh=c.up.height,bh=Math.ceil(uh/N),lag=(q.lag||0)*c.W,br=q.br||0;
 for(let i=0;i<N;i++){const y0=i*bh;if(y0>=uh)break;const h0=Math.min(bh+1,uh-y0),wy=Math.max(0,1-(y0+h0/2)/c.hip),w=Math.pow(wy,1.6),dx=lag*w,ch=wy>.2&&wy<.75?1+br*.012*Math.sin((wy-.2)/.55*Math.PI):1,dy=-br*1.2*wy;
  const ww=Wd*ch;g.drawImage(c.up,0,y0,c.W,h0,-c.cx*sx*ch+dx*sx,-c.hip*s+y0*s+dy*s,ww,h0*s)}
 g.restore();return true}
