#!/usr/bin/env python3
"""肉 living bodies (2026-12-02): the painted warriors are drawn as a smooth mesh instead of rigid paper pieces.
Usage: python3 patch_mesh.py <dir>   (edits <dir>/he.html and <dir>/en.html in place; apply after patch_anim/story/ui)"""
import sys

BLOCK = r'''/* 肉 2026-12-02 living bodies: the painted frame is no longer cut into rigid pieces that hinge at the hip. Each frame is redrawn,
   once a frame, row by row (columns for a crawler or a serpent) at its own pixel size into a small canvas, every row moved by a smooth
   field, like a skin over a skeleton: the feet stay planted (a walking warrior plants one foot while the other swings forward and lifts),
   the hips carry the weight and drop as the knees bend (the knees push forward), the spine bends through the torso into a lean, the chest
   swells with the breath (the sprite itself no longer bobs), the hair and the top of the robe trail a move and swing back. Lean and the
   wind-up/lunge offsets follow a spring, so a blow overshoots and settles and a hit whips the body back. A change of painted frame
   (stance, cut, guard) is a cut on the fast part of the move: the new frame is drawn whole at once and the old one only lingers behind
   it for about four frames as a faint trailing silhouette (motion blur), never as a double exposure over the body. Rows move by whole pixels of the painting, so the pixel grid never smears. Only drawing changes: positions, reach, timing,
   damage and the AI are the fight's own. The frame-rate guard (PQ), the ink style and an error fall back to the old cut-out drawing;
   prefers-reduced-motion keeps only a quiet breath. */
const MESH={err:0,off:0};
function meshOn(){try{return !MESH.off&&MESH.err<6&&!INKM&&!(typeof PQ!=='undefined'&&PQ)}catch(e){return false}}
function meshKind(a){try{if(!a||!a.img||!a.img.naturalWidth)return'';const r=pupRigOf(a);if(r&&r.kind)return r.kind;return a.img.naturalWidth>a.img.naturalHeight*1.2?'wave0':'body'}catch(e){return''}}
const E2=v=>Math.round(v/2)*2;
const meshUp=k=>k==='biped'||k==='body';
/* a spring that overshoots a little and settles (semi-implicit, small steps so a long frame stays stable) */
function meshSpr(n,k,tg,rate,dt,z){const vk='_v'+k;let x=n[k]||0,v=n[vk]||0;const w=Math.min(40,rate*.85),d=z||.5;let r=Math.min(dt,.1);while(r>1e-6){const h=Math.min(r,1/120);v+=(w*w*(tg-x)-2*d*w*v)*h;x+=v*h;r-=h}n[k]=x;n[vk]=v}
/* the skeleton this frame, in the warrior's own units (about 190 to the full height), from what the motion module already decided */
function meshPose(n,o,dt,q){const m=q.m||(q.m={hx:0,hd:0,fB:0,fF:0,lB:0,lF:0,ln:0,tp:0,gp:0,gw:0,st:0,br:0});m.st++;q.n=n;
 const rm=anmRM(),D=n.dx||0,cls=o.cls,sc=q.sc||1;let hx=D*.75,tp=D*.3,hd=0,fB=0,fF=0,lB=0,lF=0,ln=Math.sin((n.rot||0)*.8)*150+(n.kr||0)*130+(q.tw||0)*1.1;
 if(o.dead||rm){hx=0;tp=0;ln=0}
 else if(cls==='roll'){hx=0;tp=0;ln=0;hd=10}
 else if(cls==='strike'){const sw=n.sw||0,rel=clamp((sw-.12)/.4,0,1);fF=D*1.05;fB=D*.12;hd=7*(1-rel);lF=sw<.15?8*Math.sin(Math.PI*sw/.15):0}
 else if(cls==='wind'||o.windup){fB=D*.25;fF=D*.05;hd=6}
 else if(cls==='block'){fB=D*.2;fF=D*.1;hd=3}
 else if(cls==='hurt'||cls==='hit'){fB=fF=D*.3;hd=5}
 else if(!q.mv&&q.by>0)hd=q.by*.9;
 /* the walk: a foot stays planted on the ground (it slides back under the body as fast as the body moves), then swings forward and lifts */
 const sp=Math.abs(n.vx||0)/sc,mv=!o.dead&&!rm&&cls!=='roll'&&!!q.mv&&sp>25;m.gw+=((mv?1:0)-m.gw)*Math.min(1,dt*10);
 if(m.gw>.01){const run=sp>260,A=run?30:22,T=Math.max(.28,Math.min(.8,2*A/(.6*Math.max(sp,40))));if(mv)m.gp=(m.gp+dt/T)%1;const dir=Math.sign(n.vx||1)*(q.face||1),w=m.gw;
  const ft=ph=>{ph=(ph%1+1)%1;if(ph<.6)return[dir*A*(1-2*ph/.6),0];const s=(ph-.6)/.4,e=s*s*(3-2*s);return[dir*A*(-1+2*e),Math.sin(Math.PI*s)*(run?12:8)]};
  const a=ft(m.gp),b=ft(m.gp+.5);fB+=a[0]*w;lB+=a[1]*w;fF+=b[0]*w;lF+=b[1]*w;hd+=(1.6+1.6*Math.cos(4*Math.PI*m.gp))*w;hx+=(a[0]+b[0])*.25*w}
 const k=1-Math.exp(-dt*(cls==='strike'?34:20));m.hx+=(hx-m.hx)*k;m.tp+=(tp-m.tp)*k;m.hd+=(hd-m.hd)*k;m.fB+=(fB-m.fB)*k;m.fF+=(fF-m.fF)*k;m.lB+=(lB-m.lB)*k;m.lF+=(lF-m.lF)*k;
 meshSpr(m,'ln',ln,30,dt,.38);m.br=rm?Math.sin((n.t||0)*1.8)*.35:(q.br||0)}
/* the field turned into rows (or columns) of the painting: [sx,sy,sw,sh,dx,dy,dw,dh] in the small canvas */
function meshMap(a,q,c,r,kind,Ht){const mm=q._mm||(q._mm=new Map());let e=mm.get(a);if(e&&e.st===q.m.st)return e;if(mm.size>8)mm.clear();
 const W=c.W,H=c.H,u=H*(q.sc||1)/Ht,PX=E2(W*.3),PY=E2(H*.12),L=[],m=q.m,n=q.n||{},cl=v=>Math.max(-PX+2,Math.min(PX-2,E2(v)));
 const add=(sx,sy,sw,sh,dx,dy,dh)=>{const p=L[L.length-1];if(p&&dh===sh&&p[7]===p[3]&&p[0]===sx&&p[2]===sw&&p[4]-p[0]===dx-sx){
   if(p[1]+p[3]===sy&&p[5]+p[7]===dy){p[3]+=sh;p[7]+=dh;return}if(sy+sh===p[1]&&dy+dh===p[5]){p[1]=sy;p[5]=dy;p[3]+=sh;p[7]+=dh;return}}L.push([sx,sy,sw,sh,dx,dy,sw,dh])};
 if(meshUp(kind)){const B=2,body=kind!=='biped',hip=E2(body?H*.72:c.hip),cx=body?W:E2(c.cx),Lh=H-hip,hd=clamp(m.hd*u,-Lh*.05,Lh*.25),hx=m.hx*u,top=m.tp*u,ln=m.ln*u,lag=(q.lag||0)*W*1.15,br=m.br||0;
  const legs=body?[[0,W,(m.fB+m.fF)*.5*u,(m.lB+m.lF)*.5*u*.5]]:[[0,cx,m.fB*u,m.lB*u],[cx,W,m.fF*u,m.lF*u]];
  for(const[x0,x1,f,l0]of legs){const l=clamp(l0,0,Lh*.2),d=Math.max(0,hd+l),kn=.28*Math.sqrt(Math.max(0,2*Lh*d-d*d)),y0=hip+hd,Ld=Lh-hd-l;
   for(let y=hip;y<H;y+=B){const h=Math.min(B,H-y),v=(y+h/2-hip)/Lh,Y0=E2(y0+(y-hip)*Ld/Lh),Y1=E2(y0+(y+h-hip)*Ld/Lh);if(Y1<=Y0)continue;
    add(x0,y,x1-x0,h,x0+cl(hx*(1-v)+f*v+kn*Math.sin(Math.PI*v)),Y0,Y1-Y0)}}
  let yd=hip+hd;for(let y=hip;y>0;y-=B){const h=Math.min(B,y),ya=y-h,w=clamp((hip-(ya+h/2))/hip,0,1),s=1+br*.07*(w>.3&&w<.78?Math.sin(Math.PI*(w-.3)/.48):0),Y1=E2(yd);yd-=h*s;const Y0=E2(yd);if(Y1<=Y0)continue;
   add(0,ya,W,h,cl(hx+top*w+ln*Math.pow(w,1.3)+lag*w*w),Y0,Y1-Y0)}}
 else{const CB=Math.max(2,2*Math.round(W/180)),hip=kind==='crawl'?E2(Math.max(2,Math.min(H-2,c.hip))):H,dead=!!q.dead,t=n.t||0,mv=!!q.mv,D=(n.dx||0)*u*.45,br=m.br||0;
  const ox=x=>{const xm=x/W;return E2(D*xm*xm*1.4)};
  for(let x=0;x<W;x+=CB){const w=Math.min(CB,W-x),xm=(x+w/2)/W,X0=x+ox(x),X1=x+w+ox(x+w);if(X1<=X0)continue;
   let dyb=0,lift=0,rise=br*H*.012*Math.sin(Math.PI*xm);
   if(!dead){if(kind==='crawl'){dyb=Math.sin(t*3-xm*5)*H*.008;lift=Math.max(0,Math.sin(t*(mv?14:4)+xm*4*Math.PI))*H*(mv?.045:.01)}
    else dyb=Math.sin(t*5-xm*7)*H*(kind==='wave0'?.008:.02)*(mv?1.25:.7)*(.3+.7*xm)}
   const Yt=E2(dyb-rise),Yh=E2(hip+dyb);if(Yh>Yt)L.push([x,0,w,hip,X0,Yt,X1-X0,Yh-Yt]);
   if(hip<H){const Yb=E2(H-lift);if(Yb>Yh)L.push([x,hip,w,H-hip,X0,Yh,X1-X0,Yb-Yh])}}}
 /* the small canvas is drawn at half the painting's size: one pixel per cell of its 2-px grid, so nothing of the art is lost */
 for(const s of L){s[4]=(s[4]+PX)/2;s[5]=(s[5]+PY)/2;s[6]/=2;s[7]/=2}
 e={st:q.m.st,L,PX,PY,OW:Math.ceil((W+2*PX)/2),OH:Math.ceil((H+PY)/2),sig:L.join(';')};mm.set(a,e);return e}
function meshDraw(g,cv,a,q,x,y,Wd,Ht,t){const kind=meshKind(a);if(!kind)return false;const r=pupRigOf(a)||{kind};const c=meshUp(kind)&&kind!=='body'?pupCut(cv,r):{W:cv.width||cv.naturalWidth,H:cv.height||cv.naturalHeight,hip:Math.round((r.hipY||1)*(cv.height||cv.naturalHeight))};
 if(!c||!c.W||!c.H)return false;if(kind==='crawl'&&c.hip==null)c.hip=Math.round((r.hipY||.7)*c.H);
 const M=meshMap(a,q,c,r,kind,Ht),pool=q._oc||(q._oc=new Map());let oc=pool.get(cv);if(!oc){if(pool.size>8)pool.clear();oc=mkCanvas(M.OW,M.OH);pool.set(cv,oc)}
 if(oc.width!==M.OW||oc.height!==M.OH){oc.width=M.OW;oc.height=M.OH;oc._sig=null}const b=oc.getContext('2d');if(oc._sig!==M.sig){b.setTransform(1,0,0,1,0,0);b.globalCompositeOperation='source-over';b.globalAlpha=1;b.clearRect(0,0,M.OW,M.OH);b.imageSmoothingEnabled=false;
 /* a pose that did not move since the last frame is not drawn again */for(const s of M.L)b.drawImage(cv,s[0],s[1],s[2],s[3],s[4],s[5],s[6],s[7]);oc._sig=M.sig}
 const s=Ht/c.H,sx=Wd/c.W,X=x-M.PX*sx,Y=y-M.PY*s,w=M.OW*2*sx,h=M.OH*2*s;g.drawImage(oc,0,0,M.OW,M.OH,X,Y,w,h);
 if(a.img&&cv===artCv(a))q._last={oc,a,X,Y,w,h};return true}
/* the afterimage of a fast move is the bent body of the last frame, not the flat painting */
function meshGhost(g,n,a){try{const q=n&&n.pp,L=q&&q.mesh&&q._last;if(!L||L.a!==a)return false;g.drawImage(L.oc,L.X,L.Y,L.w,L.h);return true}catch(e){return false}}
{const o=pupPose;pupPose=function(n,ob,dt){const q=o.apply(this,arguments);try{if(q)meshPose(n,ob,dt,q)}catch(e){MESH.err++}return q}}
{const o=pupDrawCv;pupDrawCv=function(g,cv,a,q,x,y,Wd,Ht,t){if(q&&q.mesh&&q.m&&meshOn()){try{if(meshDraw(g,cv,a,q,x,y,Wd,Ht,t))return true}catch(e){MESH.err++;console.warn('mesh',e)}}return o.apply(this,arguments)}}
if(false)window.__mesh={MESH,meshOn,meshKind,meshDraw,meshPose,artCv:a=>artCv(a)};
const ANM={fx:[],frz:0,lt:0,seed:7,rm:null,off:false};'''

EDITS = [
 ("const ANM={fx:[],frz:0,lt:0,seed:7,rm:null,off:false};", BLOCK, 1),
 # springs: lean and the wind-up/lunge offset overshoot and settle
 ("const k=1-Math.exp(-dt*rate);n.dx=anmEase(n.dx,tdx,k);n.rot=anmEase(n.rot,trot,k);",
  "const k=1-Math.exp(-dt*rate);if(meshOn()&&!rm&&!dead){/* 肉 */meshSpr(n,'dx',tdx,rate,dt);meshSpr(n,'rot',trot,rate,dt)}else{n.dx=anmEase(n.dx,tdx,k);n.rot=anmEase(n.rot,trot,k)}", 1),
 # the breath moves the chest (in the mesh), not the whole sprite
 ("else if(cls==='idle'){tsy=1+br*.016;tsx=1-br*.008;tdx=ws*2.4;trot=ws*.013}",
  "else if(cls==='idle'){const mo=meshOn();/* 肉 */tsy=mo?1:1+br*.016;tsx=mo?1:1-br*.008;tdx=ws*2.4;trot=ws*.013}", 1),
 # a change of frame dissolves in about four frames
 ("n.xf=Math.min(1,n.xf+dt/.12);", "n.xf=Math.min(1,n.xf+dt/(meshOn()?.075:.12));/* 肉 */", 1),
 # the mesh carries the lean and the sideways offsets; the feet stay on the ground
 ("const[Ht,Wd]=dims(a),jit=n.sh>0?Math.sin(now*.095)*5*Math.min(1,n.sh/.12):0,A0=g.globalAlpha;\n g.save();g.translate(ox+(shift||0),oy);g.scale(face,1);g.translate((n.dx+n.kb+kx+jit)*sc,n.by*sc);",
  "const[Ht,Wd]=dims(a),jit=n.sh>0?Math.sin(now*.095)*5*Math.min(1,n.sh/.12):0,A0=g.globalAlpha;\n"
  " /* 肉 */if(pq){pq.sc=sc;pq.face=face;pq.mesh=meshOn()?meshKind(a):''}const mz=!!(pq&&pq.mesh),mU=mz&&meshUp(pq.mesh)&&!dead&&cls!=='roll',mW=mz&&!meshUp(pq.mesh)&&!dead;\n"
  " g.save();g.translate(ox+(shift||0),oy);g.scale(face,1);g.translate(((mU?0:mW?.6:1)*n.dx+n.kb+kx+jit)*sc,(mU?0:n.by)*sc);", 1),
 ("g.rotate(n.rot+n.kr+fall);const sk=-n.kr*.7;if(sk)g.transform(1,0,sk,1,0,0);",
  "g.rotate((mU?.2:1)*n.rot+(mU?.3:1)*n.kr+fall);const sk=mU?0:-n.kr*.7;if(sk)g.transform(1,0,sk,1,0,0);", 1),
 ("if(n.xf<1&&n.prev&&n.prev.img){const[h2,w2]=dims(n.prev);g.globalAlpha=A0*A*(1-n.xf);pupDrawCv(",
  "if(n.xf<1&&n.prev&&n.prev.img){const[h2,w2]=dims(n.prev);g.globalAlpha=A0*A*(mz?.4*(1-n.xf):1-n.xf);pupDrawCv(", 1),
 ("g.globalAlpha=A0*A*Math.min(1,n.xf*2);pupDrawCv(g,artCv(a),a,pq,-a.ax*Wd,-Ht,Wd,Ht,n.t)||g.drawImage(artCv(a),-a.ax*Wd,-Ht,Wd,Ht);",
  "g.globalAlpha=A0*A*(mz?1:Math.min(1,n.xf*2));pupDrawCv(g,artCv(a),a,pq,-a.ax*Wd,-Ht,Wd,Ht,n.t)||g.drawImage(artCv(a),-a.ax*Wd,-Ht,Wd,Ht);", 1),
 # the afterimage follows the bent body
 ("g.translate(dr*st,0);g.globalAlpha=al*.3*k/i;g.drawImage(FXB.artCv(a),-a.ax*Wd,-Ht,Wd,Ht)",
  "g.translate(dr*st,0);g.globalAlpha=al*.3*k/i;(typeof meshGhost==='function'&&meshGhost(g,n,a))/* 肉 */||g.drawImage(FXB.artCv(a),-a.ax*Wd,-Ht,Wd,Ht)", 1),
]

def patch(path):
    s = open(path, encoding='utf-8').read()
    assert '/* 肉 2026-12-02' not in s, ('already patched', path)
    for a, b, n in EDITS:
        c = s.count(a); assert c == n, (path, c, n, a[:70])
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path)

if __name__ == '__main__':
    d = sys.argv[1]
    for n in ('he', 'en'):
        patch(f'{d}/{n}.html')
