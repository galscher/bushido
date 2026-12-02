#!/usr/bin/env python3
"""動 fight animation patch (2026-12-02): K.O. collapse + K.O. framing, draw-only push-apart, per-foe intro kanji.
Usage: python3 patch_anim.py <dir>   (edits <dir>/he.html and <dir>/en.html in place)"""
import sys, os

EDITS = [
 # 1a. the fall: knees buckle, topple back with weight, small bounce and settle; body keeps its colours
 ("const D=rm?.2:.5,kf=clamp(n.ko/D,0,1),e=kf*kf,b=rm?0:Math.sin(clamp((n.ko-D)/.2,0,1)*Math.PI)*.07;fall=-(1.42*e)+b;kx=-26*e;A=1-.5*clamp((n.ko-D-.5)/1.2,0,1);",
  "/* 動 K.O. collapse 2026-12-02: the knees give first (the body sinks and folds a little forward), then it topples back onto the ground with weight, one small bounce and a settle; the legs stay together and the body keeps its colours */"
  "const B=rm?0:.2,D=rm?.2:.46,u=n.ko,bk=B?clamp(u/B,0,1):1,kf=clamp((u-B)/D,0,1),e=kf*kf,v=u-B-D,b=(rm||v<0)?0:Math.sin(clamp(v/.2,0,1)*Math.PI)*.075+Math.sin(clamp((v-.2)/.14,0,1)*Math.PI)*.022;"
  "const wide=!!(a&&a.img&&a.img.naturalWidth>a.img.naturalHeight*1.2);/* a crawler or serpent sinks flat instead of tipping over */"
  "fall=wide?-.12*e+b*.4:-1.36*e+.06*bk*(1-e)+b;kx=(wide?-10:-26)*e;A=1-.2*clamp((u-B-D-.6)/1.2,0,1);if(!rm){const sq=bk*(1-e);n.sy=1-.15*sq-(wide?.3:.05)*e;n.sx=1+.04*sq+(wide?.05*e:0)}f._ko=[fall,kx];", 1),
 # 1b. the dead body darkens only slightly
 ("Math.min(.45,Math.max(0,n.ko)*.8)", "Math.min(.18,Math.max(0,n.ko)*.4)/* 動 2026-12-02 */", 1),
 # 1c. puppet legs: no sideways splay when dead, both legs together
 ("else if(o.dead){const e=clamp((n.ko||0)/.5,0,1);lA=24*e;rA=-30*e;lL=-4*e;tw=-6*e;rate=10}",
  "else if(o.dead){/* 動 2026-12-02: legs stay together as the body goes down */const e=clamp(((n.ko||0)-.2)/.46,0,1);lA=-3*e;rA=-3*e;lL=0;rL=0;tw=-3*e;rate=16}", 1),
 # 2 + 1d. hud draw loop: push-apart and the fallen body's extent kept in frame
 ("const d=artDims(q.f,q.sc,q.p,q.id);let sh=0;if(d){const mn=cx0+6,mx=cx0+vw-6,l=q.ox-d.L,r=q.ox+d.R;",
  "const d=artDims(q.f,q.sc,q.p,q.id);let sh=0;if(d){const mn=cx0+6,mx=cx0+vw-6,kq=dwKo(q,d)/* 動 2026-12-02 */,l=Math.min(q.ox-d.L,kq[0]),r=Math.max(q.ox+d.R,kq[1]);", 1),
 ("q.f._artSh=(q.f._artSh==null?sh:", "sh=dwFix(q,sh,cx0,vw);q.f._dx=q.ox+sh;/* 動 */q.f._artSh=(q.f._artSh==null?sh:", 1),
 ("/* in the arena the warrior is drawn sharp, above the pixel world */\nlet ART_Q=[];",
  "/* 動 draw-only spacing 2026-12-02: at close range the two painted warriors are drawn a little apart, by their sprites' half-widths,\n"
  "   by how far each body reaches (measured once from the art: blades and stray hair left out, a crawler's legs counted), so neither hides inside the other (a big crawling boss no longer covers the hero). Only the drawn x moves: real positions, reach and hits are untouched.\n"
  "   The fallen body's length is known too, so the frame and the K.O. camera can keep it in view. */\n"
  "function dwCore(a){if(a._dwC)return a._dwC;let r=[.2,.8];try{const im=a.img;if(im&&im.naturalWidth){const w=64,h=Math.max(8,Math.round(64*im.naturalHeight/im.naturalWidth)),c=mkCanvas(w,h),g=c.getContext('2d');g.drawImage(im,0,0,w,h);const d=g.getImageData(0,0,w,h).data,col=[];let mx=0;\n"
  " for(let x=0;x<w;x++){let n=0;for(let y=0;y<h;y++)if(d[(y*w+x)*4+3]>40)n++;col.push(n);mx=Math.max(mx,n)}const th=mx*(w/h>1.2?.12:.35);let l=0,rr=w-1;while(l<rr&&col[l]<th)l++;while(rr>l&&col[rr]<th)rr--;if(rr>l)r=[l/w,(rr+1)/w]}}catch(e){r=[.2,.8]}return a._dwC=r}\n"
  "/* how far the body (not the blade or a stray lock of hair) reaches from the warrior's foot, to the left and to the right, in world pixels */\n"
  "function dwExt(z){try{const a=artReady(z.id,'idle');if(!a||!a.img||!a.img.naturalHeight)return null;const f=z.f,bulk=clamp(1+((f.look&&f.look.build||1)-1)*.35,.9,1.15),Ht=190*z.sc*(a.hs||1)*((ART[z.id]&&ART[z.id]._sc)||1),Wd=Ht*a.img.naturalWidth/a.img.naturalHeight*bulk,c=dwCore(a),R=(c[1]-a.ax)*Wd,L=(a.ax-c[0])*Wd;\n"
  " return(f.facing||1)>0?[Math.max(0,L),Math.max(0,R)]:[Math.max(0,R),Math.max(0,L)]}catch(e){return null}}\n"
  "/* after the frame-edge shift: if the two bodies would be drawn inside each other, each steps back half the overlap (measured between the\n"
  "   frame-edge positions); when one cannot step further without leaving the frame (at most 40% of a body may leave it), the other takes the rest */\n"
  "function dwFix(q,sh,cx0,vw){const f=q.f;f._dwC0=q.ox+sh;f._dwW=f._dwA=0;try{if(ART_Q.length<2||(f!==P&&f!==E))return sh;const o=ART_Q.find(z=>z.f!==f&&(z.f===P||z.f===E));if(!o)return sh;\n"
  " const ea=dwExt(q),eb=dwExt(o);if(!ea||!eb)return sh;const s=Math.sign(q.ox-o.ox)||(f===P?-1:1),need=(s<0?ea[1]+eb[0]:ea[0]+eb[1])+4*q.sc,xo=o.f._dwC0!=null?o.f._dwC0:o.ox+(o.f._artSh||0),ov=need-s*(q.ox+sh-xo);if(ov<=0)return sh;\n"
  " const share=Math.min(ov,320*q.sc)*.5,want=share+Math.max(0,(o.f._dwW||0)-(o.f._dwA||0)),bw=.4*(ea[0]+ea[1]);let h=sh+s*want;\n"
  " if(s<0)h=Math.max(h,Math.min(sh,cx0+6-bw-q.ox+ea[0]));else h=Math.min(h,Math.max(sh,cx0+vw-6+bw-q.ox-ea[1]));f._dwW=share;f._dwA=s*(h-sh);return h}catch(e){return sh}}\n"
  "function dwKo(q,d){const f=q.f;if(!(f.dead||f.hp<=0)||!f._ko){f._koExt=0;return[1e9,-1e9]}const ext=Math.max(0,-f._ko[1]*q.sc+d.Ht*Math.sin(Math.max(0,-f._ko[0]))),x=q.ox;f._koExt=ext;return(f.facing||1)>0?[x-ext-10,-1e9]:[1e9,x+ext+10]}\n"
  "let ART_Q=[];", 1),
 # 1e. K.O. camera: aim between the winner and the loser's drawn body, wide enough for both
 ("if(e.k==='ko')return[rtCZ(e.win?1.8:2),e.f.x,k(e.win?.004:.003)];",
  "if(e.k==='ko'){/* 動 2026-12-02: the K.O. shot frames the fallen body and the winner */const L=e.f,Wn=L===P?E:P,lx=L._dx!=null?L._dx:L.x,b0=lx-(L.facing||1)*(L._koExt||0),wx=Wn?(Wn._dx!=null?Wn._dx:Wn.x):lx,lo=Math.min(lx,b0,wx)-75,hi=Math.max(lx,b0,wx)+75;return[Math.min(rtCZ(e.win?1.8:2),rtFit(hi-lo)),(lo+hi)/2,k(e.win?.004:.003)]}", 1),
 # 3. intro splash kanji per foe kind
 ("function anVS(foeSrc,label){",
  "/* 動 2026-12-02: the intro splash names the kind of foe: 鬼 only for oni, 蛇 Orochi, 狐 fox spirits, 雷 Raijin, 風 Fujin..., 妖 any other yokai, 将 a human boss */\n"
  "const YOK_KJ={orochi:'蛇',kitsune:'狐',tamamo:'狐',fox:'狐',raijin:'雷',raiju:'雷',fujin:'風',oni_red:'鬼',oni_blue:'鬼',shuten:'鬼',ushioni:'鬼',ushi:'鬼',oni:'鬼',tsuchigumo:'蜘',jorogumo:'蜘',omukade:'蟲',tengu:'天',karasu:'烏',kappa:'河',yukionna:'雪',nue:'鵺',kamaitachi:'鼬',gasha:'骨'};\n"
  "function yokKj(f){try{if(!f)return'妖';if(!f.yokai)return'将';let ids=[f.artId,f.id,f.hjq,f.mmq];try{if(typeof LADDER!=='undefined'){const i=LADDER.findIndex(x=>x.n===f.name);if(i>=0)ids.push(LADDER_ART[i])}}catch(e){}\n"
  " for(const k of ids)if(k&&YOK_KJ[k])return YOK_KJ[k];const L=f.look||{};if(L.horns)return'鬼';if(L.tails&&L.ears)return'狐';return'妖'}catch(e){return'妖'}}window.bsdYokKj=yokKj;/* the boss banner lives in another block */\n"
  "function anVS(foeSrc,label){", 1),
 ("anBrush(g,(foeSrc.yokai||foeSrc.tier==='boss')?'鬼':'敵',",
  "anBrush(g,(foeSrc.yokai||foeSrc.tier==='boss')?yokKj(foeSrc)/* 動 */:'敵',", 1),
 ("kj:f.yokai?'鬼':'将',", "kj:f.yokai?(window.bsdYokKj?window.bsdYokKj(f):'鬼')/* 動 */:'将',", 1),
]

def patch(path):
    s = open(path, encoding='utf-8').read()
    for a, b, n in EDITS:
        c = s.count(a); assert c == n, (path, c, n, a[:70])
        assert s.count(b) == 0 or a in b, ('already patched?', path, b[:70])
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)
    print('patched', path, len(EDITS), 'edits')

if __name__ == '__main__':
    d = sys.argv[1]
    for fn in ('he.html', 'en.html'):
        patch(os.path.join(d, fn))
