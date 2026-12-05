#!/usr/bin/env python3
"""女 duel result follows the winner's warrior (Wn.look.female, e.g. Tomoe): xvEnd announce/card/share and the
lock-push log; the FX win-detect regex accepts the feminine form. Same strings in he.html and en.html (TX)."""
import sys
R=[("const Wn=XV.f[wi],L=XV.f[1-wi];","const Wn=XV.f[wi],L=XV.f[1-wi],wF=!!(Wn.look&&Wn.look.female);"),
 ("announce(TX(`${Wn.name} מנצח!`","announce(TX(`${Wn.name} ${wF?'מנצחת':'מנצח'}!`"),
 ("${TX('ניצח!','wins!')}","${TX(wF?'ניצחה!':'ניצח!','wins!')}"),
 ("`${esc(Wn.name)} סיים עם ${Wn.hp}","`${esc(Wn.name)} ${wF?'סיימה':'סיים'} עם ${Wn.hp}"),
 ("${Wn.name} לקח את הסיבוב האחרון","${Wn.name} ${wF?'לקחה':'לקח'} את הסיבוב האחרון"),
 ("/( wins!| מנצח!)$/","/( wins!| מנצחת?!)$/"),
 ("const Wn=diff>0?P:E,Ls=diff>0?E:P,dec=Math.abs(diff)>=15;","const Wn=diff>0?P:E,Ls=diff>0?E:P,dec=Math.abs(diff)>=15,wf=!!(Wn.look&&Wn.look.female);"),
 ("${Wn.name} גובר בנעילה ודוחף את","${Wn.name} ${wf?'גוברת':'גובר'} בנעילה ${wf?'ודוחפת':'ודוחף'} את"),
 ("${Wn.name} חזק יותר (${Math.max(a,b)} מול ${Math.min(a,b)}) ודוחף את ${Ls.name} לאחור!${dec","${Wn.name} ${wf?'חזקה':'חזק'} יותר (${Math.max(a,b)} מול ${Math.min(a,b)}) ${wf?'ודוחפת':'ודוחף'} את ${Ls.name} לאחור!${dec")]
for p in sys.argv[1:]:
    t=open(p,encoding='utf8').read()
    for a,b in R:
        assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w',encoding='utf8').write(t); print('patched',p)
