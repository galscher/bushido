#!/usr/bin/env python3
"""2026-12-07 run 3 patch: text fixes, armory RTL mirror, desktop arena width, speed pill dock, tengu hover, pixel dojo.
usage: patch_run.py WORKDIR   (edits WORKDIR/he.html and WORKDIR/en.html in place)"""
import sys,os
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
def rd(n):return open(os.path.join(H,n)).read()
PILL,TENGU,DOJO=rd('pill.js'),rd('tengu.js'),rd('dojo_px.js')
def R(t,a,b,n=1,lang=''):
    c=t.count(a)
    if c!=n: raise SystemExit(f'[{lang}] expected {n} of {a[:70]!r}, found {c}')
    return t.replace(a,b)
for L in ('he','en'):
    p=os.path.join(D,L+'.html');t=open(p).read()
    # plurals on the hero sheet
    if L=='he':
        t=R(t,'boons:n=>`${n} ברכות`','boons:n=>n===1?\'ברכה אחת\':`${n} ברכות`',lang=L)
        t=R(t,'wounds:n=>`${n} פציעות`','wounds:n=>n===1?\'פציעה אחת\':`${n} פציעות`',lang=L)
        # masculine "you take" -> neutral
        t=R(t,'כל מכה שאתה סופג חלשה','כל מכה שנספגת חלשה',lang=L)
        t=R(t,'">נזק שאתה סופג ×','">נזק נספג ×',lang=L)
        t=R(t,'<th>הנזק שאתה סופג</th>','<th>הנזק הנספג</th>',lang=L)
        t=R(t,'ומגדיל את מה שאתה סופג.','ומגדיל את הנזק הנספג.',lang=L)
        t=R(t,"'שדות אורז +1':'חוות פרות +1'","'שדות אורז ⁦+1⁩':'חוות פרות ⁦+1⁩'",lang=L)
    else:
        t=R(t,'boons:n=>`${n} boons`','boons:n=>n===1?\'1 boon\':`${n} boons`',lang=L)
        t=R(t,'wounds:n=>`${n} injuries`','wounds:n=>n===1?\'1 injury\':`${n} injuries`',lang=L)
    t=R(t,'שתף את ההישגים שלי','לשתף את ההישגים שלי',n=t.count('שתף את ההישגים שלי') or 1,lang=L)
    t=R(t,"' אתה בראש העונה. שמור על המקום.'","' בראש העונה. עכשיו להחזיק את המקום.'",lang=L)
    t=R(t,"TX('כל נקודה שתצבור השבוע תכניס אותך לטבלה.'","TX('כל נקודה שנצברת השבוע מכניסה לטבלה.'",lang=L)
    # daily result: one strike
    t=R(t,'<div class="x50big">${XV.turns} ${TX(\'מכות\',\'strikes\')}</div>','<div class="x50big">${XV.turns===1?TX(\'מכה אחת\',\'1 strike\'):XV.turns+\' \'+TX(\'מכות\',\'strikes\')}</div>',lang=L)
    # spoils deck: no mid-word breaks (tamahaga|ne)
    t=R(t,'.fcard .fc-face{overflow-wrap:anywhere;hyphens:auto}','.fcard .fc-face{overflow-wrap:break-word;hyphens:manual}',lang=L)
    # armory: keyframes move with the translate property (keeps the RTL scaleX(-1)), in whole-pixel steps
    t=R(t,'@keyframes pxRock{0%,100%{transform:translate(0,0)}25%{transform:translate(-1px,-1px)}50%{transform:translate(0,-2px)}75%{transform:translate(1px,-1px)}}',
          '@keyframes pxRock{0%,100%{translate:0 0}25%{translate:-1px -1px}50%{translate:0 -2px}75%{translate:1px -1px}}',lang=L)
    t=R(t,'@keyframes pxSway{0%,100%{transform:translateX(0)}50%{transform:translateX(1px)}}','@keyframes pxSway{0%,100%{translate:0 0}50%{translate:1px 0}}',lang=L)
    t=R(t,'@keyframes pxShift{0%,100%{transform:translateY(0)}50%{transform:translateY(-1px)}}','@keyframes pxShift{0%,100%{translate:0 0}50%{translate:0 -1px}}',lang=L)
    for k,d in (('pxShift','2.6s'),('pxRock','4.2s'),('pxSway','2.8s')):
        t=R(t,f'animation:{k} {d} ease-in-out infinite',f'animation:{k} {d} steps(2,jump-none) infinite',lang=L)
    # desktop arena: whole 2-px width (601.6 -> 600); old browsers drop the second declaration and keep the first
    t=R(t,'#scr-fight:not([hidden]){width:min(100%,max(480px,calc((100dvh - 48px)*.8)));align-self:center}',
          '#scr-fight:not([hidden]){width:min(100%,max(480px,calc((100dvh - 48px)*.8)));width:min(100%,max(480px,round(down,calc((100dvh - 48px)*.8),2px)));align-self:center}',lang=L)
    # tengu hover + speed pill dock (outermost pupDrawCv wrapper, before the mesh debug line)
    t=R(t,'\nif(false)window.__mesh={MESH','\n'+TENGU+'\n'+PILL+'\nif(false)window.__mesh={MESH',lang=L)
    # pixel dojo figures, inside the dojo IIFE
    a="/* ---------- the shared scene frame ---------- */\nfunction mkScene(){const root=document.createElement('div');root.className='djScene';root.id='djHall'"
    t=R(t,a,DOJO+'\n'+a,lang=L)
    open(p,'w').write(t);print(L,'ok')
