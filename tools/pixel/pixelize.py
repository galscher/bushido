#!/usr/bin/env python3
"""Bushido pixel-art converter.

Turns the game's painted art (art/*.webp) into real pixel-art sprites:
  1. crop to content, downscale to a low "pixel grid" with a box filter
  2. hard alpha (no semi-transparent pixels)
  3. quantize every sprite to ONE shared game palette (consistent look)
  4. remove orphan pixels, add a 1px dark selective outline
  5. upscale with nearest-neighbour back to the original canvas size,
     so files stay drop-in replacements (same name, same size, same anchor).

Usage:
  python3 pixelize.py --src art --out out/art [--only musashi_idle,i_w_katana]
                      [--palette palette.png] [--sheet out/compare.png]
"""
import argparse, glob, os, sys
from PIL import Image, ImageFilter

# target height of the pixel grid, by asset kind (in "fat pixels")
GRID = {
    'por': 128,   # portraits / faces
    'char': 160,  # fighters: idle / atk / blk poses
    'boss': 200,  # big yokai and bosses (wide sprites)
    'item': 80,   # i_* icons: weapons, armour, horses, ships, units, beasts
}
BOSSES = {'orochi', 'omukade', 'tsuchigumo', 'jorogumo', 'ushioni', 'nue', 'gasha', 'shuten', 'raijin', 'fujin'}
OUTLINE = (24, 16, 22, 255)
PALETTE_SIZE = 48  # colours per sprite


def kind_of(name):
    if name.startswith('i_'):
        return 'item'
    base, _, pose = name.rpartition('_')
    if pose == 'por':
        return 'por'
    return 'boss' if base in BOSSES else 'char'


def build_palette(paths, n=PALETTE_SIZE):
    """One palette for the whole game, sampled from all sources."""
    tiles = []
    for p in paths:
        im = Image.open(p).convert('RGBA')
        im.thumbnail((96, 96))
        bg = Image.new('RGBA', im.size, (0, 0, 0, 0))
        tiles.append(Image.alpha_composite(bg, im))
    W = sum(t.width for t in tiles)
    H = max(t.height for t in tiles)
    mosaic = Image.new('RGB', (W, H), (0, 0, 0))
    x = 0
    for t in tiles:
        rgb = Image.new('RGB', t.size, (0, 0, 0))
        rgb.paste(t, mask=t.split()[3].point(lambda a: 255 if a > 128 else 0))
        mosaic.paste(rgb, (x, 0))
        x += t.width
    pal = mosaic.quantize(n - 1, method=Image.Quantize.MEDIANCUT)
    pal_img = Image.new('P', (1, 1))
    colors = pal.getpalette()[:3 * (n - 1)] + list(OUTLINE[:3])
    pal_img.putpalette(colors + [0] * (768 - len(colors)))
    return pal_img


def pixelize(src, pal_img, grid_h=None, fixed=0):
    im = Image.open(src).convert('RGBA')
    W, H = im.size
    bbox = im.split()[3].point(lambda a: 255 if a > 24 else 0).getbbox() or (0, 0, W, H)
    name = os.path.splitext(os.path.basename(src))[0]
    gh = grid_h or GRID[kind_of(name)]
    # integer pixel size -> crisp result; icons use their longest side (a katana is wide, not tall)
    ref = max(W, H) if kind_of(name) == 'item' else H
    scale = max(1, round(ref / gh))
    if kind_of(name) == 'item':              # keep thin things (blades, spears) at least ~12 px thick
        scale = max(1, min(scale, min(W, H) // 12))
    if fixed:                                # --scale N: the finest grid, every N source pixels become one (keeps hair strands, knuckles)
        scale = fixed
    sw, sh = max(1, W // scale), max(1, H // scale)
    small = im.resize((sw, sh), Image.BOX)

    # hard alpha
    a = small.split()[3].point(lambda v: 255 if v >= 110 else 0)
    # quantize colours to the shared palette (no dithering: clean pixel clusters)
    if pal_img is not None:      # optional: force one shared palette (--palette)
        rgb = small.convert('RGB').quantize(palette=pal_img, dither=Image.Dither.NONE).convert('RGB')
    else:                        # default: own palette per sprite, built from its opaque pixels only
        flat = Image.new('RGB', small.size, (0, 0, 0))
        flat.paste(small.convert('RGB'), mask=a)
        pal = flat.quantize(PALETTE_SIZE, method=Image.Quantize.MAXCOVERAGE, kmeans=2)
        rgb = flat.quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
    out = Image.merge('RGBA', (*rgb.split(), a))

    px = out.load()
    # remove orphan opaque pixels (no opaque 4-neighbour)
    for y in range(sh):
        for x in range(sw):
            if px[x, y][3] and not any(
                0 <= x + dx < sw and 0 <= y + dy < sh and px[x + dx, y + dy][3]
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = (0, 0, 0, 0)
    # 1px selective outline (sel-out): each outline pixel takes the darkened colour of the sprite pixel it touches,
    # so the edge reads as shading instead of a flat black wire; dark areas keep a near-black edge
    mask = out.split()[3]
    grown = mask.filter(ImageFilter.MaxFilter(3))
    m, g = mask.load(), grown.load()
    src = [row[:] for row in [[px[x, y] for x in range(sw)] for y in range(sh)]]
    for y in range(sh):
        for x in range(sw):
            if g[x, y] and not m[x, y]:
                nb = [src[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1))
                      if 0 <= x + dx < sw and 0 <= y + dy < sh and src[y + dy][x + dx][3]]
                if nb:
                    r = sum(c[0] for c in nb) / len(nb); gg = sum(c[1] for c in nb) / len(nb); b = sum(c[2] for c in nb) / len(nb)
                    k = .32
                    px[x, y] = (int(r * k + OUTLINE[0] * (1 - k)), int(gg * k + OUTLINE[1] * (1 - k)), int(b * k + OUTLINE[2] * (1 - k)), 255)
                else:
                    px[x, y] = OUTLINE

    big = out.resize((sw * scale, sh * scale), Image.NEAREST)
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    canvas.paste(big, (0, 0))
    return canvas, (sw, sh, scale)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='art')
    ap.add_argument('--out', required=True)
    ap.add_argument('--only', default='')
    ap.add_argument('--palette', default='', help="'shared' = one palette for all sprites, or a palette PNG; default per-sprite")
    ap.add_argument('--sheet', default='', help='write a before/after contact sheet')
    ap.add_argument('--scale', type=int, default=0, help='fixed pixel size in source pixels (2 = finest detail)')
    ap.add_argument('--colors', type=int, default=0, help='colours per sprite (default 48)')
    args = ap.parse_args()

    allp = sorted(glob.glob(os.path.join(args.src, '*.webp')))
    if not allp:
        sys.exit('no .webp files in ' + args.src)
    only = {s.strip() for s in args.only.split(',') if s.strip()}
    todo = [p for p in allp if not only or os.path.splitext(os.path.basename(p))[0] in only]
    os.makedirs(args.out, exist_ok=True)

    global PALETTE_SIZE
    if args.colors: PALETTE_SIZE = args.colors
    pal_img = None
    if args.palette == 'shared':
        pal_img = build_palette(allp)
    elif args.palette and os.path.exists(args.palette):
        pal_img = Image.open(args.palette)

    pairs = []
    for p in todo:
        res, info = pixelize(p, pal_img, fixed=args.scale)
        dst = os.path.join(args.out, os.path.basename(p))
        res.save(dst, 'WEBP', lossless=True)
        pairs.append((p, dst))
        print(f'{os.path.basename(p)}: grid {info[0]}x{info[1]} x{info[2]}')

    if args.sheet:
        rows = []
        for a, b in pairs:
            A, B = Image.open(a).convert('RGBA'), Image.open(b).convert('RGBA')
            r = Image.new('RGBA', (A.width + B.width + 20, max(A.height, B.height)), (58, 52, 64, 255))
            r.alpha_composite(A, (0, 0)); r.alpha_composite(B, (A.width + 20, 0))
            r.thumbnail((1000, 360), Image.NEAREST)
            rows.append(r)
        sheet = Image.new('RGBA', (1000, sum(r.height + 10 for r in rows)), (30, 26, 34, 255))
        y = 0
        for r in rows:
            sheet.alpha_composite(r, (0, y)); y += r.height + 10
        sheet.save(args.sheet)
        print('sheet ->', args.sheet)


if __name__ == '__main__':
    main()
