#!/usr/bin/env python3
"""整 UI polish and game states (2026-12-02). Usage: python3 patch_ui.py <dir>  (edits <dir>/he.html and <dir>/en.html)"""
import sys, os

CSS = r'''<style id="ui整">
/* 整 UI polish 2026-12-02 */
/* 1. fight tip strip: exactly two lines. overflow clips at the padding edge, so the vertical breathing room
      moves from padding into a transparent border (painted by the background); the 1px frame becomes a ring. */
html body #app #scr-fight#scr-fight:not([hidden]) #log{padding-top:0!important;padding-bottom:0!important;border-style:solid!important;border-color:transparent!important;border-width:7px 1px!important;background-clip:border-box!important;box-shadow:0 0 0 1px var(--ad-line,rgba(226,184,120,.22))!important}
/* 3. war deployment screen: with the autopilot on, its pills (stop / speed) dock low over the bottom bar
      ("Auto deploy", "Fight!"); give the bar a strip of room below it so nothing is covered. */
body:has(#autoStop.low:not([hidden])) #sjOv .sjwrap,body:has(#spdBtn.low:not([hidden])) #sjOv .sjwrap{padding-bottom:calc(66px + env(safe-area-inset-bottom,0px));gap:3px}
body:has(#autoStop.low:not([hidden])) #sjOv .sjtop{flex-shrink:0}
body:has(#autoStop.low:not([hidden])) #sjOv .sjwrap:has(#sjGo) .sjlog:empty{display:none}
/* 4a. achievement pill: its painted medal (30x40) made the "compact" pill 50px tall, so it covered the message
       toast stacked 38px under it (e.g. "Hanami" / "Rank up"). A smaller medal keeps the pill ~36px; a little more air below. */
#achToast .k .mdTm{width:20px!important;height:26px!important}
html:root body:has(#achToast.on) #toast#toast,html:root body:has(#achToast.on) #fxPop#fxPop{top:calc(var(--dj-tb,50px) + 42px)!important}
html:root body:has(#scr-fight:not([hidden])):has(#achToast.on) #toast#toast,html:root body:has(#scr-fight:not([hidden])):has(#achToast.on) #fxPop#fxPop{top:calc(var(--lyhb,112px) + 92px)!important}
/* end 整 */
</style>
'''

def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:80], c, n)
    return s.replace(a, b)

def patch(s, lang):
    # CSS block before the single </head>
    assert '<style id="ui整">' not in s, 'already patched'
    s = rep(s, '</head>', CSS + '</head>')
    # 2. name prompt: truthful eyebrow (leaderboard + actual wins)
    s = rep(s, "<div class=\"eyebrow\">${TX('שלושה ניצחונות! · טבלת השיאים','Three victories! · Leaderboard')}</div>",
            "<div class=\"eyebrow\">${/* 整 truthful win count 2026-12-02 */TX('טבלת השיאים · '+(S.wins|0)+' ניצחונות','Leaderboard · '+(S.wins|0)+' victories')}</div>")
    return s

def main(d):
    for lang in ('he', 'en'):
        p = os.path.join(d, lang + '.html')
        s = open(p, encoding='utf-8').read()
        s2 = patch(s, lang)
        open(p, 'w', encoding='utf-8').write(s2)
        print('patched', p, len(s2) - len(s))

if __name__ == '__main__':
    main(sys.argv[1])
