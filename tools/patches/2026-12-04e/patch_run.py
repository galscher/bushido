#!/usr/bin/env python3
"""2026-12-04 run 5: real-time gear wear, empty consolation line, tip wrap, fortune-card padding, tech hall desktop buffer.
Usage: patch_run.py <work dir with he.html and en.html>. Idempotent (skips a change already applied)."""
import sys
D = sys.argv[1]

WEAR = r"""/* ===== 2026-12-04e 研 real-time wear =====
   wear() was tuned for turn-based exchanges; a real-time fight lands 2-4 blows a second through resolveHit, so a blade went
   100 -> 0 in 10-25 s and every break took a forge level (even after a win). In real time the player's wear is scaled like
   damage (RT_DMG), and gear that entered the fight at 40% or more cannot be destroyed inside that one fight: it stops chipped. */
{const o=wear;wear=function(f,type,amt){try{if(f&&f.isPlayer&&typeof RT!=='undefined'&&RT&&RT.on){
  if(f._wRT!==RT){f._wRT=RT;f._w0={w:typeof f.wd==='number'?f.wd:100,a:typeof f.ad==='number'?f.ad:100}}
  amt*=.25;const k=type==='w'?'w':'a',cur=k==='w'?f.wd:f.ad;
  if(f._w0[k]>=40&&typeof cur==='number'&&cur<=Math.max(15,amt*3.5+1))return}}catch(e){}return o(f,type,amt)}}
/* ===== end 2026-12-04e 研 ===== */
"""
ANCHOR = "/* ===== end 2026-12-04e 元服 ===== */\n"

CSS = """
/* 2026-12-04e 画: lesson tip wraps to two lines instead of an ellipsis (en 360), fortune-card text clear of the inset frame */
html body #scr-fight:not([hidden]) #ftTut small{white-space:normal;max-width:none;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
@media (max-width:420px){html body .fcard .fc-face{padding-inline:7px}}
"""
CSS_ANCHOR = "html body #scr-fight:not([hidden]) #ftTut small{font-size:11.5px;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:60vw}\n"

TECH_OLD = "function buildDom(){const d=Math.min(2,Math.max(1,window.devicePixelRatio||1))*((typeof PM!=='undefined'&&PM.m===2)?.5:1),dd=Math.max(1,Math.round(d*4)/4);V.dpr=dd;\n const pan=document.createElement('div');pan.className='thPan';"
TECH_NEW = "function buildDom(){/* 2026-12-04e: the hall is shown up to ~900 px wide on desktop; paint the buffer at that size, not 360 */const up=Math.min(2.5,Math.max(1,Math.min(window.innerWidth||W,940)/W/Math.max(1,window.devicePixelRatio||1))),d=Math.min(2,Math.max(1,window.devicePixelRatio||1))*up*((typeof PM!=='undefined'&&PM.m===2)?.5:1),dd=Math.max(1,Math.round(d*4)/4);V.dpr=dd;\n const pan=document.createElement('div');pan.className='thPan';"

LOSS = {'he': ('<div class="muted">+${lg} זהב · +${lx} ניסיון</div>', '${lg||lx?`<div class="muted">+${lg} זהב · +${lx} ניסיון</div>`:\'\'}'),
        'en': ('<div class="muted">+${lg} gold · +${lx} experience</div>', '${lg||lx?`<div class="muted">+${lg} gold · +${lx} experience</div>`:\'\'}')}

def once(t, a, what):
    n = t.count(a); assert n == 1, f'{what}: anchor found {n} times'

for L in ('he', 'en'):
    p = f'{D}/{L}.html'; t = open(p).read()
    if '2026-12-04e 研 real-time wear' not in t:
        once(t, ANCHOR, 'wear'); t = t.replace(ANCHOR, ANCHOR + WEAR)
    if '2026-12-04e 画: lesson tip' not in t:
        once(t, CSS_ANCHOR, 'css'); t = t.replace(CSS_ANCHOR, CSS_ANCHOR + CSS.lstrip('\n'))
    if '2026-12-04e: the hall is shown' not in t:
        once(t, TECH_OLD, 'tech'); t = t.replace(TECH_OLD, TECH_NEW)
    a, b = LOSS[L]
    if b not in t:
        once(t, a, 'loss'); t = t.replace(a, b)
    open(p, 'w').write(t); print(L, 'ok')
