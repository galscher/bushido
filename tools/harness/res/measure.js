()=>{
const vw=innerWidth,vh=innerHeight,dpr=devicePixelRatio;const R=[];
const vis=e=>{const s=getComputedStyle(e);if(s.display=='none'||s.visibility=='hidden'||+s.opacity==0)return false;const r=e.getBoundingClientRect();return r.width>1&&r.height>1&&r.bottom>0&&r.right>0&&r.top<vh&&r.left<vw};
const path=e=>{let s=e.tagName.toLowerCase();if(e.id)return s+'#'+e.id;if(e.className&&typeof e.className=='string')s+='.'+e.className.trim().split(/\s+/).slice(0,2).join('.');const p=e.parentElement;return (p?(p.id?'#'+p.id:(p.className&&typeof p.className=='string'?'.'+p.className.trim().split(/\s+/)[0]:p.tagName.toLowerCase()))+'>':'')+s};
for(const i of document.querySelectorAll('img')){if(!/art\//.test(i.src)||!vis(i)||!i.naturalWidth)continue;const r=i.getBoundingClientRect();const cs=getComputedStyle(i);
 const sx=r.width*dpr/i.naturalWidth,sy=r.height*dpr/i.naturalHeight;const ar=(r.width/r.height)/(i.naturalWidth/i.naturalHeight);
 const tr=cs.transform!='none'?cs.transform:'';const of=cs.objectFit;
 const grid=sx*2; // device px per art cell (2-px grid)
 const bad=[];if(of=='fill'&&Math.abs(ar-1)>.03)bad.push('stretch '+ar.toFixed(2));
 if(cs.imageRendering!='pixelated'&&cs.imageRendering!='crisp-edges')bad.push('ir:'+cs.imageRendering);
 if(of=='fill'||of==''){if(Math.abs(grid-Math.round(grid))>.08&&grid>1.05)bad.push('frac cell '+grid.toFixed(2)+'dp');}
 if(r.left<-1||r.right>vw+1)bad.push('cutX');
 R.push({k:'img',sel:path(i),src:i.src.split('/').pop(),nat:i.naturalWidth+'x'+i.naturalHeight,css:r.width.toFixed(1)+'x'+r.height.toFixed(1),cell:grid.toFixed(2),of,tr:tr.slice(0,40),bad:bad.join(';')});}
for(const c of document.querySelectorAll('canvas')){if(!vis(c))continue;const cs=getComputedStyle(c);const r=c.getBoundingClientRect();
 const kx=c.width/(r.width*dpr),ky=c.height/(r.height*dpr);const bad=[];
 if(Math.abs(kx-ky)>.03*Math.max(kx,ky))bad.push('aspect '+kx.toFixed(2)+'/'+ky.toFixed(2));
 if(kx<.97)bad.push('upscaled x'+(1/kx).toFixed(2)+(cs.imageRendering=='pixelated'&&Math.abs(1/kx-Math.round(1/kx))>.05?' frac':''));
 const of=cs.objectFit;if(of!='fill'&&bad.length&&bad[0].startsWith('aspect'))bad[0]='(of:'+of+') '+bad[0];R.push({k:'cv',sel:path(c),buf:c.width+'x'+c.height,css:r.width.toFixed(1)+'x'+r.height.toFixed(1),ir:cs.imageRendering,bad:bad.join(';')});}
// text overflow & cut off
for(const e of document.querySelectorAll('body *')){if(!vis(e))continue;if(['CANVAS','IMG','svg','path','HTML','BODY'].includes(e.tagName))continue;const cs=getComputedStyle(e);
 const hasTxt=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim().length>1);
 if(hasTxt&&e.scrollWidth>e.clientWidth+2&&cs.overflowX!='auto'&&cs.overflowX!='scroll'&&e.clientWidth>0)R.push({k:'ovf',sel:path(e),txt:e.textContent.trim().slice(0,40),sw:e.scrollWidth,cw:e.clientWidth,to:cs.textOverflow});
 const r=e.getBoundingClientRect();if(hasTxt&&cs.position!='fixed'&&(r.left<-2||r.right>vw+2)){let p=e.parentElement,sc=false;while(p){const pc=getComputedStyle(p);if(/auto|scroll|hidden/.test(pc.overflowX)){const pr=p.getBoundingClientRect();if(pr.left>=-2&&pr.right<=vw+2){sc=true;break}}p=p.parentElement}if(!sc)R.push({k:'cutX',sel:path(e),txt:e.textContent.trim().slice(0,40),l:r.left|0,r:r.right|0});}
 if(hasTxt&&cs.position=='fixed'&&(r.left<-2||r.right>vw+2||r.top<-2||r.bottom>vh+2))R.push({k:'cutFixed',sel:path(e),txt:e.textContent.trim().slice(0,40)});}
const de=document.scrollingElement;R.push({k:'page',hscroll:de.scrollWidth>vw+1?de.scrollWidth:0});
const hf=document.querySelector('#helpFab');if(hf&&vis(hf)){const r=hf.getBoundingClientRect();R.push({k:'helpFab',rect:[r.left|0,r.top|0,r.width|0,r.height|0]})}
return R}
