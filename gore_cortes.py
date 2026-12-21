#!/usr/bin/env python3
"""gore_cortes.py: Doom death frames cut at the waist, after DERP's cutMask.

Translation of platform/scene3d/gore_cut.cpp, gore_guts.cpp and gore_cuts_stock.h
of DERP (commit 7d10b8d). The cut height is the rule of ragdoll_gore.cpp's goreHalvesOf
(waist = half way between the hips and the chest joint; chest = hip + 0.45 (neck - hip)).

DERP, the DOOM Engine Remaster Project - https://github.com/robongrui/derp  (GPL-3.0)

Usage:  py gore_cortes.py DOOM2.WAD salida [semilla]
Writes, per death frame, NAME_legs.png (what is under the cut, with the cut face painted) and
NAME_torso.png (what is over it, plus the hands that hang beside the hips), both with the
original canvas size and the original sprite offsets (the PNG's grAb chunk), plus hoja.png.
Needs Pillow (py -m pip install pillow).
"""
import os, struct, sys
from PIL import Image

# ---------------------------------------------------------------- data (numbers read from DERP / the WAD)
# standing: first standing frame (its top offset is DERP's standingTop); hip, neck: heights in units of the
# rig (hand rig of death_pose.RIGS and joint_finder.find_head on the pain frame G1); guts: last xdeath frame.
MONSTERS = {
    'POSS': dict(standing='POSSA1', hip=27.0, neck=42.0, guts='POSSU0', frames='HIJKL'),
    'SPOS': dict(standing='SPOSA1', hip=27.0, neck=42.0, guts='SPOSU0', frames='HIJKL'),
}
# gore_cuts_stock.h: rectangles x0,y0,x1,y1 (inclusive) of texels under the cut that belong to the upper half.
DROPS = {
    'POSSH0': [(6, 20, 14, 26), (32, 22, 38, 29)],
    'POSSI0': [(25, 16, 34, 28)],
    'POSSJ0': [(30, 14, 42, 33)],
    'POSSK0': [(40, 11, 47, 21)],
    'POSSL0': [(37, 5, 46, 16)],
    'SPOSH0': [(0, 25, 7, 31), (27, 22, 32, 27)],
    'SPOSI0': [(25, 20, 34, 32), (1, 19, 6, 21)],
    'SPOSJ0': [(30, 14, 41, 33)],
    'SPOSK0': [(40, 11, 47, 21)],
    'SPOSL0': [(38, 5, 51, 16)],
}


# ---------------------------------------------------------------- WAD and pictures
def read_wad(path):
    d = open(path, 'rb').read()
    kind, count, off = struct.unpack_from('<4sii', d, 0)
    lumps = {}
    for i in range(count):
        pos, size, name = struct.unpack_from('<ii8s', d, off + 16 * i)
        lumps.setdefault(name.rstrip(b'\0').decode('ascii', 'replace').upper(), d[pos:pos + size])
    return lumps


class Picture:
    def __init__(self, raw):
        self.width, self.height, self.left, self.top = struct.unpack_from('<hhhh', raw, 0)
        self.t = [[-1] * self.width for _ in range(self.height)]
        for x in range(self.width):
            pos = struct.unpack_from('<i', raw, 8 + 4 * x)[0]
            while raw[pos] != 255:
                start, length = raw[pos], raw[pos + 1]
                for k in range(length):
                    if 0 <= start + k < self.height:
                        self.t[start + k][x] = raw[pos + 3 + k]
                pos += length + 4


def hash32(x):
    x &= 0xFFFFFFFF
    x ^= x >> 16; x = (x * 0x7feb352d) & 0xFFFFFFFF
    x ^= x >> 15; x = (x * 0x846ca68b) & 0xFFFFFFFF
    x ^= x >> 16
    return x


def hash_unit(x, y, seed):
    return (hash32(((x * 73856093) ^ (y * 19349663) ^ seed) & 0xFFFFFFFF) & 0xFFFFFF) / 16777216.0


def png_with_offsets(img, left, top, path):
    """PNG with a grAb chunk so GZDoom/UZDoom use the sprite's own offsets."""
    import zlib
    img.save(path)
    data = open(path, 'rb').read()
    chunk = struct.pack('>ii', left, top)
    crc = zlib.crc32(b'grAb' + chunk) & 0xFFFFFFFF
    grab = struct.pack('>I', len(chunk)) + b'grAb' + chunk + struct.pack('>I', crc)
    i = data.index(b'IDAT') - 4
    open(path, 'wb').write(data[:i] + grab + data[i:])


# ---------------------------------------------------------------- DERP's insides (gore_guts.cpp)
class Guts:
    def __init__(self, pic, pal):
        self.w, self.h = pic.width, pic.height
        self.colour = [pic.t[r][c] for r in range(pic.height) for c in range(pic.width)]
        self.bone = nearest(pal, 160, 136, 104)
        self.dark = nearest(pal, 30, 4, 4)

    def at(self, x, y, seed):
        if self.w <= 0:
            return self.dark
        ox, oy = hash32(seed) % self.w, hash32(seed ^ 0x51ed27) % self.h
        sx, sy = (x + ox) % self.w, (y + oy) % self.h
        n, at = len(self.colour), sy * self.w + sx
        for k in range(n):
            c = self.colour[(at + k) % n]
            if c >= 0:
                return c
        return self.dark


def nearest(pal, r, g, b, first=16):
    best, bd = first, 1 << 30
    for i in range(first, 256):
        d = (pal[3 * i] - r) ** 2 + (pal[3 * i + 1] - g) ** 2 + (pal[3 * i + 2] - b) ** 2
        if d < bd:
            best, bd = i, d
    return best


# ---------------------------------------------------------------- cutMask (gore_cut.cpp)
def cut_frame(pic, standing_top, cut_z, seed, guts, drops, edge_dark, edge_blood):
    """Returns (legs, torso): lists of rows of palette index or -1."""
    w, h = pic.width, pic.height
    share = min(max(cut_z / max(1.0, standing_top), 0.05), 0.95)
    beyond = [[None] * w for _ in range(h)]
    mask = [[0] * w for _ in range(h)]              # 0 keep, 1 hole, 2 dark edge, 3 blood edge, 255 face
    for c in range(w):
        edge = share * pic.top + 1.6 * (hash_unit(c, 5, seed) - 0.5)
        for r in range(h):
            if pic.t[r][c] < 0:
                continue
            b = pic.top - (r + 0.5) - edge
            beyond[r][c] = b
            mask[r][c] = 1 if b > 0 else 255 if b > -2.2 else 3 if b > -3.2 else 0
    dropped = [[False] * w for _ in range(h)]
    for (x0, y0, x1, y1) in drops:                  # the hands that hang beside the hips: the top's
        for y in range(y0, min(y1, h - 1) + 1):
            for x in range(x0, min(x1, w - 1) + 1):
                if pic.t[y][x] >= 0:
                    dropped[y][x] = True
                    mask[y][x] = 1
    # the cut's face: the monster's own meat, dark skin at each end of a row, two thigh bones on its top row
    lo, hi = w, -1
    for r in range(h):
        for c in range(w):
            if mask[r][c] == 255:
                lo, hi = min(lo, c), max(hi, c)
    femurs = (lo + 0.3 * (hi - lo), lo + 0.7 * (hi - lo))

    def is_open(c, r):
        return c < 0 or r < 0 or c >= w or r >= h or pic.t[r][c] < 0 or mask[r][c] == 1
    face = {}
    for r in range(h):
        for c in range(w):
            if mask[r][c] != 255:
                continue
            top, edge = is_open(c, r - 1), is_open(c - 1, r) or is_open(c + 1, r)
            femur = top and (abs(c + 0.5 - femurs[0]) < 0.8 or abs(c + 0.5 - femurs[1]) < 0.8)
            face[(r, c)] = -2 if edge else guts.bone if femur else max(16, guts.at(c, r, seed))
    legs = [[-1] * w for _ in range(h)]
    torso = [[-1] * w for _ in range(h)]
    for r in range(h):
        for c in range(w):
            if pic.t[r][c] < 0:
                continue
            m = mask[r][c]
            if m == 0:
                legs[r][c] = pic.t[r][c]
            elif m == 3:
                legs[r][c] = edge_blood
            elif m == 255:
                v = face[(r, c)]
                legs[r][c] = edge_dark if v == -2 else v
            # torso: everything over the cut, and the hands that hung under it
            if dropped[r][c]:
                torso[r][c] = pic.t[r][c]
            elif beyond[r][c] is not None and beyond[r][c] > 0:
                torso[r][c] = pic.t[r][c]
    # NOT in DERP (its top half is a ragdoll): the torso's lower rim painted as a torn cut, so it doesn't end clean.
    for r in range(h):
        for c in range(w):
            b = beyond[r][c]
            if b is not None and 0 < b <= 1.6 and not dropped[r][c]:
                lower = r + 1 >= h or pic.t[r + 1][c] < 0 or mask[r + 1][c] in (255, 3, 0) and beyond[r + 1][c] <= 0
                if lower:
                    torso[r][c] = edge_dark if hash_unit(c, r, seed ^ 0x77) < 0.35 else max(16, guts.at(c, r, seed ^ 0x9d))
    return legs, torso


def to_image(rows, pal):
    h, w = len(rows), len(rows[0])
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for r in range(h):
        for c in range(w):
            v = rows[r][c]
            if v >= 0:
                px[c, r] = (pal[3 * v], pal[3 * v + 1], pal[3 * v + 2], 255)
    return img


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    wad, out = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1234
    L = read_wad(wad)
    pal = L['PLAYPAL'][:768]
    os.makedirs(out, exist_ok=True)
    sheets = []
    for sprite, m in MONSTERS.items():
        standing = Picture(L[m['standing']])
        standing_top = standing.top
        chest = m['hip'] + 0.45 * (m['neck'] - m['hip'])
        waist = 0.5 * (m['hip'] + chest)
        cut_z = waist + 2 * (hash32(seed ^ 0x7f4a7c15) >> 8) / 16777216.0 - 1.0   # waist +-1, as goreHalvesOf
        guts = Guts(Picture(L[m['guts']]), pal)
        edge_dark, edge_blood = nearest(pal, 30, 4, 4), nearest(pal, 140, 8, 8)
        print(f'{sprite}: standing top {standing_top}, waist {waist:.2f}, cut {cut_z:.2f} -> share {cut_z / standing_top:.3f}')
        for f in m['frames']:
            name = f'{sprite}{f}0'
            pic = Picture(L[name])
            legs, torso = cut_frame(pic, standing_top, cut_z, seed, guts, DROPS.get(name, []), edge_dark, edge_blood)
            li, ti = to_image(legs, pal), to_image(torso, pal)
            png_with_offsets(li, pic.left, pic.top, os.path.join(out, f'{name}_legs.png'))
            png_with_offsets(ti, pic.left, pic.top, os.path.join(out, f'{name}_torso.png'))
            sheets.append((name, to_image(pic.t, pal), li, ti))
    # contact sheet: original | legs | torso | both together, 4x
    S, pad = 4, 6
    W = max(i.width for _, i, _, _ in sheets)
    Hh = max(i.height for _, i, _, _ in sheets)
    sheet = Image.new('RGBA', (4 * (W * S + pad) + pad, len(sheets) * (Hh * S + pad) + pad), (60, 60, 70, 255))
    for k, (name, o, l, t) in enumerate(sheets):
        both = Image.alpha_composite(l, t)
        for j, im in enumerate((o, l, t, both)):
            big = im.resize((im.width * S, im.height * S), Image.NEAREST)
            sheet.alpha_composite(big, (pad + j * (W * S + pad), pad + k * (Hh * S + pad) + (Hh * S - big.height)))
    sheet.save(os.path.join(out, 'hoja.png'))
    print('listo:', out)


main()
