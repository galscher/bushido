#!/usr/bin/env python3
"""Remove chroma-key magenta left in painted sprites, before pixelizing.
  defringe.py <src dir> <out dir> <name,name,...> [--edge]
Without --edge every strongly magenta pixel becomes transparent (for sprites painted on a magenta key, like Orochi).
With --edge only magenta pixels within 3 px of transparency are cleared (a halo around beasts), so purple clothes stay."""
import sys, os
from PIL import Image, ImageFilter
src, out, names = sys.argv[1], sys.argv[2], sys.argv[3].split(','); edge = '--edge' in sys.argv
os.makedirs(out, exist_ok=True)
def magenta(r, g, b): return r > 140 and b > 140 and g < 0.62 * min(r, b)
for n in names:
    im = Image.open(f'{src}/{n}.webp').convert('RGBA'); W, H = im.size; px = im.load()
    near = None
    if edge:
        a = im.split()[3].point(lambda v: 255 if v < 100 else 0).filter(ImageFilter.MaxFilter(7)); near = a.load()
    k = 0
    for y in range(H):
        for x in range(W):
            r, g, b, al = px[x, y]
            if al and magenta(r, g, b) and (not edge or near[x, y]):
                px[x, y] = (0, 0, 0, 0); k += 1
    # second pass: semi-magenta 1px rim left next to what was removed
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            r, g, b, al = px[x, y]
            if al and r > 110 and b > 110 and g < 0.75 * min(r, b) and any(px[x + dx, y + dy][3] == 0 for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
                px[x, y] = (0, 0, 0, 0); k += 1
    im.save(f'{out}/{n}.webp', 'WEBP', lossless=True); print(n, k)
