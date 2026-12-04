#!/usr/bin/env python3
"""2026-12-04e: 元服 genpuku / 裳着 mogi, an heir's coming-of-age scene (gp_block.js) inserted after the 2026-12-04d block.
Idempotent: an existing 元服 block is replaced. Usage: patch_gp.py <dir with he.html en.html>"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
BEGIN = '/* ===== 2026-12-04e 元服 genpuku'
END = '/* ===== end 2026-12-04e 元服 ===== */\n'
ANCHOR = "/* ===== end 2026-12-04d ===== */\nv31Init();initTitle();show('title');requestAnimationFrame(frame);"
def rep(t, old, new, n=1, tag=''):
    c = t.count(old)
    assert c == n, f'{tag}: expected {n}, found {c}: {old[:70]!r}'
    return t.replace(old, new)
def patch(t, lang):
    if BEGIN in t:  # re-apply: drop the old block first
        assert t.count(BEGIN) == 1 and t.count(END) == 1, 'gp markers'
        i, j = t.index(BEGIN), t.index(END) + len(END)
        t = t[:i] + t[j:]
    # anchors the block relies on (must exist exactly once: last dayTick wrapper chain is extended at the end of file)
    for a, tag in (("const ADULT=8;", 'ADULT'), ("const fLead04=()=>", 'fLead04'), ("var KYB5={sty:", 'KYB5'),
                   ("try{LGC_H.run=runScene;LGC_H.SC=SC}catch(e){}", 'LGC_H'), ("const dlgQueue=run=>", 'dlgQueue'),
                   ("for(const h of c.heirs){h.age++;", 'age++')):
        assert t.count(a) == 1, f'{tag}: expected 1, found {t.count(a)}'
    blk = open(H + '/gp_block.js').read()
    assert blk.startswith(BEGIN) and blk.endswith(END)
    t = rep(t, ANCHOR, "/* ===== end 2026-12-04d ===== */\n" + blk + "v31Init();initTitle();show('title');requestAnimationFrame(frame);", tag='blk')
    return t
if __name__ == '__main__':
    d = sys.argv[1]
    for lang in ('he', 'en'):
        p = f'{d}/{lang}.html'; t = open(p).read(); t2 = patch(t, lang)
        if t2 != t: open(p, 'w').write(t2)
        print('patched' if t2 != t else 'unchanged', p)
