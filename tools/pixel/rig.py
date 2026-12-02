#!/usr/bin/env python3
"""Auto-rig Bushido fighter sprites for puppet animation.

For each <id>_<pose>.webp (idle/atk/blk) find, in normalised 0..1 sprite coords:
  hipY   - row where the legs split (from below, the first row whose opaque runs
           form two big separate groups stops; above it the body is one piece)
  crotchX- x of the gap between the legs at the hip row
  neckY  - narrowest opaque row in the upper body (between head and shoulders)
  headX  - centre of the head row
  feet   - [xL, xR] x of the two leg groups near the ground
Writes rig.json  {id: {pose: {...}}} and an optional debug sheet.

Non-humanoid monsters (snakes, centipedes, spiders) get kind 'wave' or 'crawl'
instead, animated by slicing (see the runtime).
"""
import sys, os, glob, json
from PIL import Image, ImageDraw

WAVE = {'orochi', 'omukade'}
CRAWL = {'tsuchigumo', 'ushioni', 'nue', 'kamaitachi'}
# robes, hakama, loincloths: the legs may swing only a little, or the cloth tears
SKIRT = {'kojiro', 'ronin2', 'musashi', 'tengu', 'yukionna', 'tamamo', 'jorogumo', 'benkei', 'raijin', 'oni_blue', 'oni_red', 'shuten', 'tomoe', 'gasha', 'fujin'}


def runs(row, minw):
    out, s = [], None
    for x, v in enumerate(row + [0]):
        if v and s is None:
            s = x
        elif not v and s is not None:
            if x - s >= minw:
                out.append((s, x))
            s = None
    return out


def rig_one(path):
    im = Image.open(path).convert('RGBA')
    W, H = im.size
    a = im.split()[3].load()
    M = [[1 if a[x, y] > 100 else 0 for x in range(W)] for y in range(H)]
    rows = [y for y in range(H) if any(M[y])]
    if not rows:
        return None
    top, bot = rows[0], rows[-1]
    bh = bot - top
    minw = max(2, W // 80)
    # legs: walk up from the ground while there are >=2 runs of decent size
    hip = None
    legs_seen = 0
    for y in range(bot - int(bh * .04), top + int(bh * .45), -1):
        r = [g for g in runs(M[y], minw) if g[1] - g[0] >= W * .02]
        if len(r) >= 2:
            legs_seen += 1
            last2 = r
            hip = y
        elif legs_seen > bh * .05:
            break
    if hip is None or legs_seen < bh * .05:
        hip = top + int(bh * .58)
        cx = W // 2
        feet = [W * .4, W * .6]
    else:
        # gap between the two widest runs at the hip row
        r = sorted(last2, key=lambda g: g[1] - g[0], reverse=True)[:2]
        r.sort()
        cx = (r[0][1] + r[1][0]) // 2
        fr = sorted([g for g in runs(M[bot - int(bh * .06)], minw) if g[1] - g[0] >= W * .035], key=lambda g: g[1] - g[0], reverse=True)[:2]
        fr.sort()
        feet = [(g[0] + g[1]) / 2 for g in fr] if len(fr) == 2 else [cx - W * .08, cx + W * .08]
    # neck: narrowest row between 8% and 32% of body height, measured as width of the run nearest the head centre
    best = None
    for y in range(top + int(bh * .1), top + int(bh * .32)):
        rr = runs(M[y], 1)
        if not rr:
            continue
        w = max(g[1] - g[0] for g in rr)
        if best is None or w < best[0]:
            best = (w, y, rr)
    neck = best[1] if best else top + int(bh * .2)
    hr = runs(M[top + max(1, int((neck - top) * .5))], 1)
    headX = (max(hr, key=lambda g: g[1] - g[0])[0] + max(hr, key=lambda g: g[1] - g[0])[1]) / 2 if hr else W / 2
    fm = (feet[0] + feet[1]) / 2
    if abs(cx - fm) > W * .12:
        cx = int(fm)
    return {'hipY': round(hip / H, 4), 'crotchX': round(cx / W, 4), 'neckY': round(neck / H, 4),
            'headX': round(headX / W, 4), 'feet': [round(f / W, 4) for f in feet],
            'top': round(top / H, 4), 'bot': round(bot / H, 4)}


def main():
    src = sys.argv[1]
    out = sys.argv[2]
    only = set(sys.argv[3].split(',')) if len(sys.argv) > 3 and sys.argv[3] else None
    rig = {}
    for p in sorted(glob.glob(os.path.join(src, '*.webp'))):
        n = os.path.basename(p)[:-5]
        if n.startswith('i_'):
            continue
        cid, _, pose = n.rpartition('_')
        if pose not in ('idle', 'atk', 'blk') or (only and cid not in only):
            continue
        kind = 'wave' if cid in WAVE else 'crawl' if cid in CRAWL else 'biped'
        r = rig_one(p)
        if r and kind == 'biped' and not (.55 <= r['hipY'] <= .82 and abs(r['crotchX'] - .5) <= .2):
            print('  no leg cut (body mode):', n, r['hipY'], r['crotchX']); r = {'kind': 'body'}; kind = 'body'
        if r:
            r.setdefault('kind', kind)
            if r['kind'] == 'biped': r['lim'] = 6 if cid in SKIRT else 10
            rig.setdefault(cid, {})[pose] = r
    json.dump(rig, open(out, 'w'), indent=0)
    print(len(rig), 'fighters rigged ->', out)
    if len(sys.argv) > 4:
        sheet = []
        for cid in rig:
            for pose, r in rig[cid].items():
                im = Image.open(os.path.join(src, f'{cid}_{pose}.webp')).convert('RGBA')
                bg = Image.new('RGBA', im.size, (60, 56, 70, 255)); bg.alpha_composite(im)
                d = ImageDraw.Draw(bg); W, H = im.size
                d.line([(0, r['hipY'] * H), (W, r['hipY'] * H)], fill=(0, 255, 0, 255), width=3)
                d.line([(0, r['neckY'] * H), (W, r['neckY'] * H)], fill=(255, 0, 255, 255), width=3)
                d.line([(r['crotchX'] * W, r['hipY'] * H), (r['crotchX'] * W, H)], fill=(255, 255, 0, 255), width=3)
                bg.thumbnail((220, 260)); sheet.append(bg)
        cols = 9
        S = Image.new('RGBA', (cols * 222, ((len(sheet) + cols - 1) // cols) * 262), (20, 20, 24, 255))
        for i, s in enumerate(sheet):
            S.alpha_composite(s, ((i % cols) * 222, (i // cols) * 262))
        S.save(sys.argv[4])


if __name__ == '__main__':
    main()
