/* 速 2026-12-07 scout: on a portrait phone the ×1/×2/×3 fight-speed pill sat on the hero's head while the strip under the controls
   stayed empty; when that strip has room it docks there, bottom-left (the help button is bottom-right), else it stays where it was. */
try{const st=document.createElement('style');st.id='fsDock07';st.textContent='@media (orientation:portrait){body.fsDock07 #fspd#fspd.clP{top:auto!important;bottom:calc(14px + env(safe-area-inset-bottom,0px))!important;left:calc(10px + env(safe-area-inset-left,0px))!important;opacity:.92}body.fsDock07 #fspd#fspd.clP.clDim{opacity:.92}}';document.head.appendChild(st);
 setInterval(()=>{try{const b=document.getElementById('fspd'),fs=document.getElementById('scr-fight');let ok=false;
  if(b&&!b.hidden&&fs&&!fs.hidden&&innerHeight>innerWidth&&innerWidth<700){let bot=0;for(const e of fs.querySelectorAll('*')){if(e.id==='helpFab'||!e.getClientRects().length)continue;const r=e.getBoundingClientRect();if(r.width>0&&r.height>0&&r.bottom>bot&&getComputedStyle(e).position!=='fixed')bot=r.bottom}
   ok=innerHeight-bot>=62}
  document.body.classList.toggle('fsDock07',ok)}catch(e){}},350)}catch(e){}
