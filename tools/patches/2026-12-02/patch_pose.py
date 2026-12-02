#!/usr/bin/env python3
"""姿 poses (2026-12-02): the painted warriors raise the blade before a cut (wind), recoil when struck (hurt) and lie on the
ground after a K.O. (down), from new frames painted from the game's own art (art/<id>_wind|hurt|down.webp).
Usage: python3 patch_pose.py <dir>   (edits <dir>/he.html and <dir>/en.html in place; apply on top of all2)"""
import sys, os, json

DATA = r'''{"musashi":{"wind":{"src":"art/musashi_wind.webp","ax":0.3799,"w":454,"h":520},"hurt":{"src":"art/musashi_hurt.webp","ax":0.3896,"w":494,"h":520},"down":{"src":"art/musashi_down.webp","ax":0.3998,"w":544,"h":520,"bc":0.5111}},"kojiro":{"wind":{"src":"art/kojiro_wind.webp","ax":0.322,"w":739,"h":520},"hurt":{"src":"art/kojiro_hurt.webp","ax":0.322,"w":739,"h":520},"down":{"src":"art/kojiro_down.webp","ax":0.3222,"w":740,"h":520,"bc":0.5195}},"tomoe":{"wind":{"src":"art/tomoe_wind.webp","ax":0.2994,"w":738,"h":520},"hurt":{"src":"art/tomoe_hurt.webp","ax":0.3037,"w":754,"h":520},"down":{"src":"art/tomoe_down.webp","ax":0.3073,"w":768,"h":520,"bc":0.4988}},"benkei":{"wind":{"src":"art/benkei_wind.webp","ax":0.3232,"w":740,"h":520},"hurt":{"src":"art/benkei_hurt.webp","ax":0.3162,"w":712,"h":520}},"masamune":{"wind":{"src":"art/masamune_wind.webp","ax":0.359,"w":604,"h":520},"hurt":{"src":"art/masamune_hurt.webp","ax":0.359,"w":604,"h":520},"down":{"src":"art/masamune_down.webp","ax":0.359,"w":604,"h":520,"bc":0.5364}},"tadakatsu":{"wind":{"src":"art/tadakatsu_wind.webp","ax":0.4566,"w":712,"h":520},"hurt":{"src":"art/tadakatsu_hurt.webp","ax":0.4562,"w":704,"h":520},"down":{"src":"art/tadakatsu_down.webp","ax":0.4559,"w":700,"h":520,"bc":0.5287}},"yukimura":{"wind":{"src":"art/yukimura_wind.webp","ax":0.5047,"w":706,"h":520},"hurt":{"src":"art/yukimura_hurt.webp","ax":0.5048,"w":698,"h":520},"down":{"src":"art/yukimura_down.webp","ax":0.5048,"w":696,"h":520,"bc":0.5384}},"yoshitsune":{"wind":{"src":"art/yoshitsune_wind.webp","ax":0.3202,"w":674,"h":520},"hurt":{"src":"art/yoshitsune_hurt.webp","ax":0.3233,"w":686,"h":520}},"kenshin":{"wind":{"src":"art/kenshin_wind.webp","ax":0.3879,"w":522,"h":520},"hurt":{"src":"art/kenshin_hurt.webp","ax":0.3879,"w":522,"h":520},"down":{"src":"art/kenshin_down.webp","ax":0.3924,"w":544,"h":520,"bc":0.5195}},"ronin":{"wind":{"src":"art/ronin_wind.webp","ax":0.471,"w":361,"h":520},"hurt":{"src":"art/ronin_hurt.webp","ax":0.471,"w":361,"h":520},"down":{"src":"art/ronin_down.webp","ax":0.4808,"w":544,"h":520,"bc":0.5026}},"ronin2":{"wind":{"src":"art/ronin2_wind.webp","ax":0.3939,"w":398,"h":520},"hurt":{"src":"art/ronin2_hurt.webp","ax":0.4018,"w":430,"h":520}},"guard":{"wind":{"src":"art/guard_wind.webp","ax":0.504,"w":389,"h":520},"hurt":{"src":"art/guard_hurt.webp","ax":0.504,"w":389,"h":520},"down":{"src":"art/guard_down.webp","ax":0.5029,"w":544,"h":520,"bc":0.4629}},"shingen":{"wind":{"src":"art/shingen_wind.webp","ax":0.5876,"w":502,"h":520},"hurt":{"src":"art/shingen_hurt.webp","ax":0.5788,"w":558,"h":520}},"nobunaga":{"wind":{"src":"art/nobunaga_wind.webp","ax":0.448,"w":490,"h":520},"hurt":{"src":"art/nobunaga_hurt.webp","ax":0.448,"w":490,"h":520}},"oni_red":{"wind":{"src":"art/oni_red_wind.webp","ax":0.4504,"w":556,"h":520},"hurt":{"src":"art/oni_red_hurt.webp","ax":0.4511,"w":564,"h":520}},"oni_blue":{"wind":{"src":"art/oni_blue_wind.webp","ax":0.4019,"w":624,"h":520},"hurt":{"src":"art/oni_blue_hurt.webp","ax":0.4038,"w":636,"h":520}}}'''
json.loads(DATA)

BLOCK = r'''/* 姿 2026-12-02 new painted poses: a warrior who has them raises the blade before a cut (wind, the first ~40% of the wind-up,
   then the cut frame), recoils for about a fifth of a second when a blow lands (hurt; a guarded blow keeps the guard), and once the
   K.O. fall reaches the ground the tilted frame fades into a body lying on the ground (down). The frames are padded equally on both
   sides of the stance, so they share its feet anchor and height; they load only for a warrior on screen who has them, and until
   they arrive (or if one is missing) the old frames are drawn. Only drawing changes: timing, hits, reach and the AI are untouched.
   prefers-reduced-motion keeps the wind-up and the fallen body but drops the recoil and the bounce. */
const POSE2_DATA=%DATA%;
const P2={off:0,cx:.47,L:{}};
function pose2Rig(id,q,d){try{if(q==='hurt')return{kind:'body'};if(q==='down')return null;const r=PUP_RIG[id]&&PUP_RIG[id].idle;if(!r)return{kind:'body'};
 if(r.kind!=='biped'||r.crotchX==null)return Object.assign({},r);const wi=(ART[id].idle&&ART[id].idle.w)||d.w;return Object.assign({},r,{crotchX:(r.crotchX*wi+(d.w-wi)/2)/d.w})}catch(e){return{kind:'body'}}}
function pose2Get(id,k){try{const D=POSE2_DATA[id];if(P2.off||!D||!D[k])return null;const A=ART[id];if(!A||!A.idle||A._v)return null;
 let E=P2.L[id];if(!E){E=P2.L[id]={};for(const q in D){const d=D[q],e={d,img:null,ax:d.ax,w:d.w,h:d.h,hs:A.idle.hs||1,bc:d.bc||.5,rig:pose2Rig(id,q,d)};
  const im=new Image();im.decoding='async';im.onerror=()=>{e.bad=1};im.src=d.src;e.img=im;E[q]=e}}
 const e=E[k];return e&&!e.bad&&e.img&&e.img.complete&&e.img.naturalWidth>0?e:null}catch(x){return null}}
/* which new frame (if any) this moment of the fight shows (the victor's raised blade after a bout keeps its old frame) */
function pose2Pick(f,n,id,cls,st,ph,r,M,dead,now){try{if(dead||!POSE2_DATA[id])return null;pose2Get(id,'wind');
 if(n.hu&&now-n.hu<220&&!anmRM()&&st!=='block'&&cls!=='block'&&cls!=='roll'&&!(st==='atk'&&ph!=='w')){const e=pose2Get(id,'hurt');if(e)return e}
 if(r&&st==='atk'&&ph==='w'&&M){const T=Math.max(.05,M.w*(r.p2?.8:1)),k=1-r.t/T;return k<.4?pose2Get(id,'wind'):artReady(id,'atk')}}catch(e){}return null}
/* the body on the ground: its middle where the middle of the fallen frame came to rest (under the body for a wide frame, which sinks
   instead of tipping over), a small bounce as it lands */
function pose2Down(g,a,n,al,dims){try{const[Hd,Wn]=dims(a),x=-Hd*(n.dnW?0:P2.cx)-a.bc*Wn,y=-Hd-Hd*.25*(n.dnB||0);g.save();g.globalAlpha=al;g.imageSmoothingEnabled=false;
 g.drawImage(artCv(a),x,y,Wn,Hd);const kb=Math.min(.18,Math.max(0,n.ko)*.4);if(kb>0){g.globalAlpha=al*kb;g.drawImage(artBlack(a),x,y,Wn,Hd)}g.restore()}catch(e){P2.off=1}}
if(false)window.__pose2={P2,POSE2_DATA,pose2Get,pose2Pick};
'''.replace('%DATA%', DATA)

REPL = [
    # the block, before the motion module
    ("const ANM={fx:[],frz:0,lt:0,seed:7,rm:null,off:false};",
     BLOCK + "const ANM={fx:[],frz:0,lt:0,seed:7,rm:null,off:false};", 1),
    # a blow that lands (not a guard) starts the recoil
    ("else{n.fl=1;n.rd=.6;n.hv=heavy?1:0;",
     "else{n.hu=performance.now();/* 姿 2026-12-02 */n.fl=1;n.rd=.6;n.hv=heavy?1:0;", 1),
    # a blow from a fight that is not real-time
    ("if(f.hp<n.hp-.5&&now-n.ev>90&&!dead){n.fl=Math.max(n.fl,.7);",
     "if(f.hp<n.hp-.5&&now-n.ev>90&&!dead){if(!r)n.hu=now;/* 姿 2026-12-02 */n.fl=Math.max(n.fl,.7);", 1),
    # the frame choice
    (" const a=artReady(id,key)||artReady(id,'idle');if(!a)return false;\n if(n.cur!==a)",
     " const a=pose2Pick(f,n,id,cls,st,ph,r,M,dead,now)/* 姿 2026-12-02 */||artReady(id,key)||artReady(id,'idle');if(!a)return false;\n if(n.cur!==a)", 1),
    # the bounce of the landing
    ("f._ko=[fall,kx];", "f._ko=[fall,kx];n.dnB=b;n.dnW=wide;/* 姿 2026-12-02 */", 1),
    # once landed: the fallen frame fades out as the lying body fades in
    ("const[Ht,Wd]=dims(a),jit=n.sh>0?Math.sin(now*.095)*5*Math.min(1,n.sh/.12):0,A0=g.globalAlpha;",
     "const[Ht,Wd]=dims(a),jit=n.sh>0?Math.sin(now*.095)*5*Math.min(1,n.sh/.12):0,A0=g.globalAlpha;\n"
     " /* 姿 2026-12-02 */let dn=null,dk=0;const Ad=A;if(dead&&n.koL){dn=pose2Get(id,'down');if(dn){if(n.dnT==null)n.dnT=n.t;dk=clamp((n.t-n.dnT)/.12,0,1);A*=1-dk;if(n.dnW&&f._ko)f._ko=[Math.min(f._ko[0],-.6),f._ko[1]]/* the K.O. camera keeps the lying body in view */}}if(!dead)n.dnT=null;", 1),
    (" if(!dead&&!INKM&&n.sw<.3)anmTrail(g,f,n,Ht,Wd);",
     " if(dn&&dk>0)pose2Down(g,dn,n,A0*Ad*dk,dims);/* 姿 2026-12-02 */\n if(!dead&&!INKM&&n.sw<.3)anmTrail(g,f,n,Ht,Wd);", 1),
]


def main(d):
    for lang in ('he', 'en'):
        p = os.path.join(d, lang + '.html')
        t = open(p, encoding='utf-8').read()
        assert '/* 姿 2026-12-02' not in t, 'already patched: ' + p
        for old, new, n in REPL:
            c = t.count(old)
            assert c == n, (lang, old[:60], c)
            t = t.replace(old, new)
        open(p, 'w', encoding='utf-8').write(t)
        print('patched', p)


if __name__ == '__main__':
    main(sys.argv[1])
