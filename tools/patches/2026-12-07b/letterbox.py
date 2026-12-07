import sys
old="""{const o=hud;hud=function(g){o(g);try{if($('#scr-fight').hidden)return;const e=RTC.ev,tg=e&&e.lb?1:0;RTC.lb+=(tg-RTC.lb)*.12;if(RTC.lb>.01){const hh=Math.round(VH*.085*RTC.lb),hy=Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0)||(typeof hudCov==='function'&&!hudCov()?104:0);g.fillStyle='#000';g.fillRect(0,0,W,hy+hh);g.fillRect(0,VH-hh,W,hh)}"""
new="""{const o=hud;hud=function(g){/* 幕 2026-12-07 run 2: when the HUD is drawn inside the canvas (duel, daily) the bars go under it, not over it */let inC08=0;try{inC08=!$('#scr-fight').hidden&&typeof hudCov==='function'&&!hudCov()&&!Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0)}catch(e){}
 const lb08=hy=>{const e=RTC.ev,tg=e&&e.lb?1:0;RTC.lb+=(tg-RTC.lb)*.12;if(RTC.lb>.01){const hh=Math.round(VH*.085*RTC.lb);g.fillStyle='#000';g.fillRect(0,0,W,hy+hh);g.fillRect(0,VH-hh,W,hh)}};
 if(inC08)try{lb08(0)}catch(e){}
 o(g);try{if($('#scr-fight').hidden)return;if(!inC08)lb08(Math.round(window.bsdHudY?window.bsdHudY(g.canvas,W):0)||0);"""
for f in ['he','en']:
    s=open(f+'.html').read();assert s.count(old)==1,f;s=s.replace(old,new);open(f+'.html','w').write(s);print(f,'ok')
