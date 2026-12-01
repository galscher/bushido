#!/usr/bin/env python3
"""Bushido page <-> game documents.

  extract <page.html> <dir>            write <dir>/he.html and <dir>/en.html (the two game documents)
  pack <page.html> <dir> <out.html>    put <dir>/he.html and en.html back into the page (writes out.html)
  gh <out.html> <repo index.html>      rebuild the GitHub index.html: its Firebase header + the page from <out.html>
  testcopy <dir> <art dir> <testdir>   local test copy: debug hooks on (if(false)window.__ -> if(true)), art copied
  same <a.html> <b.html>               do two pages carry the same game documents?

The page is the artifact's index.html (read it with the Artifact tool, action read + path index.html).
Never publish a test copy: the published build keeps if(false)window.__ (anti-cheat)."""
import sys, json, os, shutil
KEY = 'window.DOCS={he:'
MARK = '<!doctype html>\n<!-- Bushido'
enc = lambda s: json.dumps(s, ensure_ascii=False).replace('</', '<\\/')
def split(t):
    i = t.index(KEY) + len(KEY); he, e1 = json.JSONDecoder().raw_decode(t, i)
    j = t.index('en:"', e1) + 3; en, e2 = json.JSONDecoder().raw_decode(t, j)
    return he, en, i, e1, j, e2
cmd = sys.argv[1]
if cmd == 'extract':
    he, en, *_ = split(open(sys.argv[2]).read()); os.makedirs(sys.argv[3], exist_ok=True)
    open(sys.argv[3] + '/he.html', 'w').write(he); open(sys.argv[3] + '/en.html', 'w').write(en); print('ok', len(he), len(en))
elif cmd == 'pack':
    t = open(sys.argv[2]).read(); he, en, i, e1, j, e2 = split(t)
    he2 = open(sys.argv[3] + '/he.html').read(); en2 = open(sys.argv[3] + '/en.html').read()
    for d in (he2, en2):
        assert 'if(true)window.__' not in d, 'debug hooks are on: this is a test copy'
    new = t[:i] + enc(he2) + t[e1:j] + enc(en2) + t[e2:]
    k = new.index(MARK); open(sys.argv[4], 'w').write(new[k:]); print('ok', len(new) - k)
elif cmd == 'gh':
    new = open(sys.argv[2]).read(); g = open(sys.argv[3]).read()
    open(sys.argv[3], 'w').write(g[:g.index(MARK)] + new[new.index(MARK):]); print('ok')
elif cmd == 'testcopy':
    d, art, out = sys.argv[2:5]; os.makedirs(out, exist_ok=True)
    for n in ('he', 'en'):
        open(f'{out}/{n}.html', 'w').write(open(f'{d}/{n}.html').read().replace('if(false)window.__', 'if(true)window.__'))
    if os.path.exists(out + '/art'): shutil.rmtree(out + '/art')
    shutil.copytree(art, out + '/art'); print('ok: serve with  cd', out, '&& python3 -m http.server 8106')
elif cmd == 'same':
    a = split(open(sys.argv[2]).read())[:2]; b = split(open(sys.argv[3]).read())[:2]; print('same' if a == b else 'DIFFERENT')
