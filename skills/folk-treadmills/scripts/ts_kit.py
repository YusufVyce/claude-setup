# 12 voxel treadmills, 6 rarities, one shared palette and one shared belt size (cells of 0.3 stud; belt |x| < 16, y 6-8, z -31..64).
# Every treadmill = <Name> (body) + <Name>Belt (separate mesh, same origin, so it can scroll). Player runs toward -Z.
from kitlib import *
from pro_lib import MB
from vg import VG, bayer
import numpy as np
C_ = .3
FZ = lambda a: np.floor(a).astype(int)
def new(hw=44, h=96, z0=-62, z1=80): return VG(hw, h, z0, z1, PAL.names, list(G.GLOW))
def fin(g, name, light=True):
    """mesh; a solid over 17k triangles is cut along z into <Name>, <Name>B, <Name>C (same origin) to stay under the 20k MeshPart limit"""
    P = g.mesh(Prop(name), MB, C_, light); n = int(math.ceil(P.solid.tris / 17000)); P.extra = []
    if n > 1:
        S0 = P.solid; zc = [sum(S0.V[i][2] for i in f) / len(f) for f in S0.F]; order = sorted(range(len(zc)), key=lambda i: -zc[i]); k = math.ceil(len(order) / n); P.solid = MB()
        for c in range(n):
            Q = P if c == 0 else Prop(name + 'BCD'[c - 1])
            if c: P.extra.append(Q)
            for i in order[c * k:(c + 1) * k]:
                b = len(Q.solid.V); Q.solid.V += [S0.V[v] for v in S0.F[i]]; Q.solid.F.append(tuple(range(b, b + len(S0.F[i])))); Q.solid.UV.append(S0.UV[i]); Q.solid.SM.append(False)
    return P
PI = math.pi

# ------------------------------------------------------------------ shared parts
def chassis(g, a, b, trim, w=31, stud=None, tiers=3):
    """stepped plinth, trim row, entry step with studs, belt bed"""
    g.put(g.box(0, w + 2, 0, 2, -50, 74), a); g.put(g.box(0, w, 2, 5, -49, 73), b); g.put(g.box(0, w + 1, 5, 6, -50, 74), trim); g.put(g.box(0, 21, 0, 2, 74, 78), a)
    if stud: g.re(g.box(0, 21, 1, 2, 76, 79) & (FZ(g.X) % 6 == 2), stud); g.put(g.box(w, w + 1, 3, 4, -46, 70) & ((FZ(g.Z) + 60) % 8 < 2), stud)
def roller(g, c, rib, hub):
    r = np.hypot(g.Y - 6, g.Z - 68); g.put((r < 5) & (g.X < 17), c); g.put((r < 5.8) & (g.X < 17) & (FZ(g.X) % 5 == 2), rib); g.put((r < 3) & (g.X >= 17) & (g.X < 19), hub)
def bed(g, c): g.put(g.box(0, 17, 5, 6, -31, 64), c)
def belt(name, a, b, seam, pat, pitch=4):
    """pat(zi, X) -> [(mask, colour)] painted on the top row only"""
    g = new(18, 10, -34, 70); m = g.box(0, 17, 6, 8, -31, 64); zi = FZ(g.Z); g.put(m, a); g.put(m & ((zi // pitch) % 2 == 0), b); g.put(m & (zi % pitch == 0), seam); t = m & (g.Y > 7)
    for k, col in pat(zi, FZ(g.X)): g.put(t & k, col)
    return fin(g, name + 'Belt', False)
def chev(zi, X, c1, c2=None, pitch=18, w=3, reach=11):
    v = (zi - X + 180) % pitch; r = [((X < reach) & (v < w), c1)]
    return r + ([((X < reach) & ((v == w) | (v == pitch - 1)), c2)] if c2 else [])
def wallz(g, z0=-30, z1=66): return (g.X >= 19) & (g.X < 27) & (g.Z >= z0) & (g.Z < z1)
def gem(g, x, y, z, r, c, sy=1.0): k = np.abs(g.X - x) + np.abs(g.Z - z) + np.abs(g.Y - y) * sy < r; g.put(k, c); return k
def octy(g, x, z): dx, dz = np.abs(g.X - x), np.abs(g.Z - z); return np.maximum(np.maximum(dx, dz), (dx + dz) * .7071)
def back(g, c, z=-50, w=19, h=36): g.put((g.X < w) & (g.Y >= 6) & (g.Y < h) & (g.Z >= z) & (g.Z < z + 2), c)
def tunnel_rings(g, z, n, cols, glow, wid=18, top=34, step=1.0, depth=3):
    """receding octagonal frames: the calculated throat"""
    a = np.maximum(g.X, np.maximum((g.Y - (top - wid)), (g.X + g.Y - (top - 8)) * .9))
    for k in range(n):
        z1 = z - k * depth; r = wid - k * step; ring = (g.Y >= 6) & (a >= r - 1) & (a < wid + 3) & (g.Z >= z1 - depth) & (g.Z < z1); g.add(ring, cols[k % len(cols)])
        if glow: g.put((g.Y >= 6) & (a >= r - 1) & (a < r) & (g.Z >= z1 - 1) & (g.Z < z1) & (k % 2 == 0), glow)
def log(g, axis, c0, c1, r, l0, l1, bark=('wood2', 'wood3'), end=('sand4', 'sand3')):
    """round log: bark rings every 6 cells, end grain in concentric circles"""
    A = {'x': (g.Y - c0, g.Z - c1, g.X0), 'y': (g.X - c0, g.Z - c1, g.Y), 'z': (g.X - c0, g.Y - c1, g.Z)}[axis]; q = np.hypot(A[0], A[1]); L = A[2]; m = (q < r) & (L >= l0) & (L < l1); th = np.arctan2(A[0], A[1])
    g.put(m, bark[1]); g.re(m & ((FZ(th / PI * 3) + FZ(L / 12)) % 2 == 0), bark[0]); e = m & ((L < l0 + 1) | (L >= l1 - 1)) & (q < r - .8); g.re(e, end[0]); g.re(e & (FZ(q) % 2 == 0), end[1])

# ================================================================== COMMON
def lumber():
    g = new(); chassis(g, 'wood1', 'wood2', 'wood4', stud='iron3'); g.re(g.shell(g.box(30, 31, 2, 5, -49, 73)) & ((FZ(g.Z) + 60) % 9 == 0), 'wood1'); bed(g, 'black1'); roller(g, 'wood3', 'wood1', 'iron4')
    log(g, 'z', 23, 11, 5, -30, 66); log(g, 'z', 23, 19, 3.6, -30, 40)
    for z in (62, 30, -4):
        log(g, 'y', 23, z, 5.4, 6, 26 if z < 40 else 22); top = 26 if z < 40 else 22
        for y in (9, 11, 13): g.put((np.hypot(g.X - 23, g.Z - z) < 6.2) & (g.Y >= y) & (g.Y < y + 1), 'sand3')
        g.put((np.hypot(g.X - 23, g.Z - z) < 3) & (g.Y >= top) & (g.Y < top + 1), 'leaf3')
    for x, z in ((25, -36), (25, -46)): log(g, 'y', x, z, 6, 6, 50)
    log(g, 'x', 47, -41, 6, -34, 34); log(g, 'x', 38, -36, 3, -30, 30)
    for k in range(2):                                             # plank sign board behind the belt (blank)
        pass
    pl = (g.X < 20) & (g.Y >= 6) & (g.Y < 44) & (g.Z >= -50) & (g.Z < -47); g.put(pl, 'wood3'); g.re(pl & (FZ(g.X0 + 60) % 6 == 0), 'wood1'); g.re(pl & ((FZ((g.X0 + 60) / 6) + FZ(g.Y / 11)) % 2 == 0) & (FZ(g.X0 + 60) % 6 != 0), 'wood4')
    q = np.hypot(g.X0, g.Y - 58); th = np.arctan2(g.Y - 58, g.X0); R = 15 + 2.6 * (((th / (math.tau / 20)) % 1)); sw = (np.abs(g.Z + 40) < 1.1) & (q < R) & (q > 3); g.put(sw, 'iron4'); g.put(sw & (q > 14), 'iron3'); g.put(sw & (np.abs(q - 9) < .8), 'iron3'); g.put((q < 4) & (np.abs(g.Z + 40) < 3), 'iron2'); g.put((q < 2) & (np.abs(g.Z + 40) < 4), 'gold3')
    g.put((g.X < 4) & (g.Y >= 40) & (g.Y < 58) & (g.Z >= -38) & (g.Z < -36), 'wood2'); g.tags = {'Saw': (np.hypot(g.X0, g.Y - 58) < 18) & (np.abs(g.Z + 40) < 2) & (sw | (q <= 3.2))}; return fin(g, 'Lumber')
def lumber_belt(): return belt('Lumber', 'wood3', 'wood4', 'wood1', lambda z, X: [((X % 8 == 0), 'wood2')] + chev(z, X, 'sand4', None, 24, 2, 9), 6)

def irongym():
    g = new(); chassis(g, 'black2', 'iron2', 'red3', 28, 'iron5'); bed(g, 'black1'); roller(g, 'iron3', 'black1', 'red3')
    r = (np.abs((g.X - 22) / 6) ** 4 + np.abs((g.Y - 8) / 6) ** 4 <= 1) & (g.Z >= -30) & (g.Z < 66); g.put(r, 'black3'); g.re(r & (g.X > 17.5) & (g.X < 20) & (g.Y > 12), 'red3'); g.re(g.shell(r) & (g.X > 26) & ((FZ(g.Z) + 60) % 10 < 2) & (g.Y < 11), 'iron3')
    mc = (np.abs(g.X / 24) ** 6 + np.abs((g.Z + 38) / 11) ** 6 <= 1) & (g.Y >= 6) & (g.Y < 18 - np.maximum(0, np.abs(g.Z + 38) - 7)); g.put(mc, 'black3'); g.re(mc & (g.Y > 15) & ((FZ(g.X0 + 60)) % 4 == 0), 'black1'); g.re(g.shell(mc) & (g.Z > -29) & (FZ(g.Y) == 12), 'red3')
    for y in range(6, 54):                                         # slanted uprights, 1 back per 4 up
        z = -24 - (y - 6) // 4; g.put((g.X >= 20) & (g.X < 25) & (np.abs(g.Z - z) < 3) & (g.Y >= y) & (g.Y < y + 1), 'iron3'); g.put((g.X >= 20) & (g.X < 25) & (g.Z - z > 2) & (g.Z - z < 3) & (g.Y >= y) & (g.Y < y + 1) & (y % 8 < 5), 'iron5')
    for y in (30, 24):
        hb = (np.abs(g.X - 22.5) < 2) & (np.abs(g.Y - y) < 2) & (g.Z > -32) & (g.Z < (14 if y == 30 else -10)); g.put(hb, 'black3' if y == 30 else 'iron3'); g.re(hb & (FZ(g.Z) % 3 == 0) & (g.Z > -8), 'black2'); g.put(hb & (g.Z > 11), 'red3')
    sc = (g.X < 25) & (g.Y >= 46) & (g.Y < 72); sl = -40 - FZ((g.Y - 46) / 5); sc &= (g.Z >= sl - 3) & (g.Z < sl + 2); sc &= ~((g.X > 23) & ((g.Y < 48) | (g.Y > 70))); g.put(sc, 'iron2'); f = sc & (g.Z >= sl + 1); g.re(f & (g.X > 22), 'red3'); g.re(f & ((g.Y < 48) | (g.Y >= 70)), 'red3'); g.re(f & (g.X <= 21) & (g.Y >= 49) & (g.Y < 69), 'black1')
    bar = FZ((g.X0 + 21) / 4); h = 52 + 3 + (bar * 5 % 7) * 1.6; g.put(f & (g.X < 20) & (FZ(g.X0 + 21) % 4 < 3) & (g.Y >= 51) & (g.Y < h), '*lime'); g.put(f & (g.X < 20) & (np.abs(g.Y - 66) < 1) & (FZ(g.X0 + 60) % 5 < 4), '*cyan')
    g.put((np.abs(g.X - 8) < 3) & (g.Y >= 44) & (g.Y < 47) & (g.Z > -42) & (g.Z < -34), 'iron3'); g.put((g.X < 2.5) & (g.Y >= 43) & (g.Y < 47) & (g.Z > -38) & (g.Z < -33), '*lava'); return fin(g, 'IronGym')
def irongym_belt(): return belt('IronGym', 'black2', 'black2', 'black1', lambda z, X: [((X == 15), 'iron4')] + [((X < 12) & ((z + X) % 12 == 0), 'black3')] + chev(z, X, 'red3', None, 30, 2, 8), 8)

# ================================================================== UNCOMMON
def bloom():
    g = new(); chassis(g, 'stone1', 'stone3', 'leaf2', stud='stone5'); g.bricks(g.box(30, 31, 2, 5, -49, 73), 8, 3, ('stone2', 'stone3', 'stone4'), False); bed(g, 'wood1'); roller(g, 'wood3', 'leaf2', 'gold3')
    zi = FZ(g.Z); h = 16 + FZ((30 - g.Z) / 24) * 3 + ((zi + 60) % 12 < 6); hd = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(hd, 'leaf2'); d = bayer(FZ((g.X0 + g.Y) / 3), FZ(g.Z / 3)) + (g.Y - 6) / 22; sh = g.shell(hd); g.re(sh & (d > .75), 'leaf3'); g.re(sh & (d > 1.25), 'leaf4')
    for k in range(8):                                             # flowers on an alternating 12 pitch
        z = 60 - k * 12; y = 10 + (k % 2) * 5; col = ('pink4', 'cream5', 'red4')[k % 3]
        for yy, xx, zz in ((y, 18.5, z), (y, 27.5, z)): d = np.abs(g.Y - yy) + np.abs(g.Z - zz); d2 = np.maximum(np.abs(g.Y - yy), np.abs(g.Z - zz)); m = (np.abs(g.X - xx) < 1); g.put(m & (d2 < 2.6) & (d < 4) & (d > 1.4), col); g.put(m & (d < 1.5), 'gold4')
    for k in range(3): z = 48 - k * 30; g.put((np.abs(g.X - 23) < 3) & (np.abs(g.Z - z) < 2) & (g.Y >= 14) & (g.Y < 26), 'cream4'); cap = (g.Y >= 24) & (g.Y < 30) & (np.hypot(g.X - 23, g.Z - z) < 7 - np.maximum(0, (g.Y - 25) * 1.1)); g.put(cap, 'red3'); g.re(cap & (FZ(g.X0 + 60) % 4 == 0) & (FZ(g.Z + 60) % 4 == 0), 'cream5')
    for q in range(90):                                            # two vines braiding up and over as an arch
        t = q / 89; a = PI * t
        for s in (0, PI): x = 27 * math.cos(a) + 2.4 * math.cos(t * 26 + s); y = 8 + 44 * math.sin(a) ** .8; z = -38 + 2.4 * math.sin(t * 26 + s); g.put((np.abs(g.X0 - x) < 2.2) & (np.abs(g.Y - y) < 2.2) & (np.abs(g.Z - z) < 2.2), 'leaf2' if s else 'leaf1')
        if q % 7 == 3: x = 27 * math.cos(a); y = 8 + 44 * math.sin(a) ** .8; dx, dy = math.cos(a), math.sin(a); u = (g.X0 - x) * dx + (g.Y - y) * dy; v = np.abs(-(g.X0 - x) * dy + (g.Y - y) * dx); lf = (u > 1) & (u < 8) & (v < 2.8 - np.abs(u - 4) * .6) & (np.abs(g.Z + 38) < 1); g.add(lf, 'leaf4'); g.re(lf & (v < .7), 'leaf3')
    q = np.hypot(g.X0, g.Y - 56); th = np.arctan2(g.X0, g.Y - 56); pr = 11 + 8 * np.abs(np.cos(th * 4)); pet = (q < pr) & (g.Z >= -38) & (g.Z < -34 + FZ(q / 8)); g.put(pet, 'pink3'); g.re(pet & (q > pr - 2), 'pink4'); g.re(pet & (np.abs(np.sin(th * 4)) < .16) & (q < 16), 'pink2'); ce = (q < 8) & (g.Z >= -34) & (g.Z < -31 + (q < 5)); g.put(ce, 'gold3'); g.re(ce & ((FZ(g.X0 + 60) + FZ(g.Y)) % 3 == 0), 'gold5'); g.put((q < 2) & (g.Z >= -31) & (g.Z < -29), '*gold')
    back(g, 'leaf1', -44, 22, 54); g.re(g.shell((g.X < 22) & (g.Y >= 6) & (g.Y < 40) & (g.Z < -41)) & (bayer(FZ(g.X0 / 4), FZ(g.Y / 4)) > .6), 'leaf2'); return fin(g, 'Bloom')
def bloom_belt(): return belt('Bloom', 'leaf2', 'leaf3', 'leaf1', lambda z, X: chev(z, X, 'pink4', 'pink2', 20, 3, 10) + [((X >= 13) & (X < 15) & (z % 6 < 3), 'cream5')], 5)

def mineshaft():
    g = new(); chassis(g, 'stone0', 'stone1', 'wood3', stud='iron4'); bed(g, 'black0'); roller(g, 'iron2', 'black1', 'gold3'); zi = FZ(g.Z); blk = (zi + 60) // 8; h = 12 + (blk * 5 % 4) * 2 + np.clip((20 - zi) // 24, 0, 3) * 3
    w = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(w, 'stone2'); g.bricks(w, 8, 5, ('stone2', 'stone1', 'stone3', 'stone2'), True)
    for k in range(7):
        z = 58 - k * 14; y = 9 + (k % 2) * 4; c = ('*cyan', 'gold4', '*mag', 'gold4', '*lime', '*cyan', 'gold4')[k]
        for x in (19, 27): gem(g, x, y, z, 3.4, c); gem(g, x, y + 2, z + 3, 2.2, c)
    for z in (46, 4): g.put((np.abs(g.X - 23) < 2.4) & (np.abs(g.Z - z) < 2.4) & (g.Y >= 6) & (g.Y < 30), 'wood2'); g.put((g.X >= 15) & (g.X < 25) & (np.abs(g.Z - z) < 1.6) & (g.Y >= 28) & (g.Y < 31), 'wood3'); lb = (np.abs(g.X - 17) < 2.6) & (np.abs(g.Z - z) < 2.6); g.put(lb & (g.Y >= 19) & (g.Y < 26), 'iron2'); g.put((np.abs(g.X - 17) < 1.8) & (np.abs(g.Z - z) < 3) & (g.Y >= 20) & (g.Y < 25), '*gold'); g.put((np.abs(g.X - 17) < 3) & (np.abs(g.Z - z) < 1.8) & (g.Y >= 20) & (g.Y < 25), '*gold'); g.put((np.abs(g.X - 17) < .8) & (np.abs(g.Z - z) < .8) & (g.Y >= 26) & (g.Y < 28), 'iron3')
    for k, z in enumerate((-28, -38, -48)):                        # three timber sets, each 2 cells smaller
        i = 22 - k * 1.5; H = 42 - k * 2; g.put((g.X >= i) & (g.X < i + 5) & (np.abs(g.Z - z) < 3) & (g.Y >= 6) & (g.Y < H), 'wood3'); g.re((g.X >= i) & (g.X < i + 5) & (np.abs(g.Z - z) < 3) & (g.Y < H) & (FZ(g.Y) % 9 == 0), 'wood1'); g.put((g.X < i + 8) & (np.abs(g.Z - z) < 3.4) & (g.Y >= H) & (g.Y < H + 5), 'wood2'); g.re((g.X < i + 8) & (np.abs(g.Z - z) < 3.4) & (g.Y >= H) & (g.Y < H + 5) & (FZ(g.X) % 7 == 3), 'wood4'); g.put((np.abs(g.X - i - 2.5) < 1) & (np.abs(g.Y - H + 4) < 1) & (g.Z - z > 2) & (g.Z - z < 4), 'iron5')
    e = (np.abs(g.X0 / 38) ** 3 + np.abs((g.Y - 20) / (40 + 4 * np.sin(g.X0 * .22))) ** 3 + np.abs((g.Z + 44) / 15) ** 3) <= 1; hole = (g.X < 21) & (g.Y < 42) & (g.Z > -56); rk = e & ~hole & (g.Y >= 6) & (g.m == 0); g.put(rk, 'stone1'); s = g.shell(rk); b = FZ(g.Y / 6) * 3 + FZ((g.X0 + 60) / 7) + FZ((g.Z + 70) / 6); g.re(s & (b % 3 == 0), 'stone2'); g.re(s & (b % 5 == 1), 'stone3')
    for x, y, z, c in ((30, 34, -32, '*cyan'), (12, 56, -33, 'gold4'), (27, 48, -34, '*mag'), (34, 20, -33, 'gold4')): gem(g, x, y, z, 4.2, c, .7)
    g.put((g.X < 21) & (g.Y >= 6) & (g.Y < 42) & (g.Z >= -56) & (g.Z < -53), 'black0'); return fin(g, 'Mineshaft')
def mineshaft_belt(): return belt('Mineshaft', 'black1', 'black1', 'black0', lambda z, X: [((z % 8 < 3) & (X < 15), 'wood3'), ((z % 8 == 0) & (X < 15), 'wood1'), ((X >= 8) & (X < 10), 'iron4'), ((X == 10), 'iron2')] + chev(z, X, 'gold4', None, 32, 2, 5), 8)

# ================================================================== RARE
def sugar():
    g = new(44, 100); chassis(g, 'wood3', 'cream4', 'pink4', stud='aqua4'); g.re(g.box(30, 31, 2, 5, -49, 73) & (g.Y > 3.2 + np.sin(g.Z * .5) * 1.0), 'pink4'); bed(g, 'wood1'); roller(g, 'pink4', 'cream5', 'aqua4')
    q = np.hypot(g.X - 23, g.Y - 11); th = np.arctan2(g.Y - 11, g.X - 23); c = (q < 5) & (g.Z >= -30) & (g.Z < 66); g.put(c, 'cream5'); g.re(c & (((th / math.tau) + g.Z / 14) % 1 < .5), 'red3')
    for k in range(6): z = 58 - k * 17; r = 4.6; y = 15; d = (g.Y >= y) & (g.Y < y + 8) & (np.hypot(g.X - 23, g.Z - z) < r - np.maximum(0, g.Y - y - 2) * .62); g.put(d, ('aqua4', 'gold4', 'purple4', 'leaf4')[k % 4]); g.re(d & ((FZ(g.X0 + 60) + FZ(g.Y) + FZ(g.Z + 60)) % 5 == 0), 'cream5')
    R = 24; cy = 36; q = np.hypot(g.X0, g.Y - cy); th = np.arctan2(g.X0, g.Y - cy); tor = np.hypot(q - R, g.Z + 38) < 9; g.put(tor & (g.Y >= 6), 'sand3'); ic = tor & (g.Z > -37 + np.sin(th * 9) * 1.6) & (g.Y >= 6); ic2 = (np.hypot(q - R, g.Z + 38) < 9.8) & (g.Z > -36 + np.sin(th * 9) * 2) & (g.Y >= 6); g.put(ic2, 'pink3'); g.re(ic2 & (g.Z > -30.5), 'pink4')
    cell = FZ((th + PI) / math.tau * 40); ring = FZ(q / 4); sp = g.shell(ic2) & ((cell * 7 + ring * 3) % 5 == 0) & (FZ(q) % 4 < 2) & (g.Z > -33); hue = (cell + ring * 2) % 4
    for i, col in enumerate(('aqua4', 'gold4', 'cream5', 'leaf4')): g.re(sp & (hue == i), col)
    for z, x, y in ((-20, 36, 62),):                               # swirl lollipops
        g.put((np.abs(g.X - x) < 2) & (np.abs(g.Z - z) < 2) & (g.Y >= 2) & (g.Y < y), 'cream5'); qq = np.hypot(g.X - x, g.Y - y); tt = np.arctan2(g.Y - y, g.X - x); lp = (qq < 8) & (np.abs(g.Z - z) < 2); g.put(lp, 'cream5'); g.put(lp & (((tt / math.tau) * 2 + qq / 7) % 1 < .5), 'purple4')
    for x, w, y0 in ((0, 8, 69), (0, 6, 74), (0, 4, 78), (0, 2, 82)): g.put((octy(g, 0, -38) < w) & (g.Y >= y0) & (g.Y < y0 + 4), 'cream5'); g.re((octy(g, 0, -38) < w) & (g.Y >= y0) & (g.Y < y0 + 1), 'cream4')
    d = np.hypot(np.hypot(g.X0, g.Z + 38), g.Y - 89) < 4; g.put(d, 'red3'); g.re(d & (g.X0 < -1) & (g.Y > 90), 'red5'); tunnel_rings(g, -34, 4, ('wood2', 'wood3'), None, 17, 32, 1, 3); g.add((np.hypot(g.X0, g.Y - cy) < 22) & (g.Y >= 6) & (g.Z >= -47) & (g.Z < -44), 'pink2'); dm = g.X + np.abs(g.Y - 18); g.put((g.X < 17) & (g.Z >= -44) & (g.Z < -43) & (dm < 10) & (FZ(dm) % 3 == 0), '*mag'); return fin(g, 'Sugar')
def sugar_belt(): return belt('Sugar', 'cream4', 'cream5', 'cream3', lambda z, X: [(((z + X) // 5) % 2 == 0, 'pink4')] + [((X >= 13) & (X < 15) & (z % 6 < 3), 'aqua4')], 10)

def tidal():
    g = new(46, 92); chassis(g, 'sand2', 'sand3', 'aqua4', stud='cream5'); g.re(g.shell(g.box(30, 31, 2, 5, -49, 73)) & (bayer(g.Z, g.Y) > .7), 'sand4'); bed(g, 'navy1'); roller(g, 'aqua3', 'navy2', 'gold4')
    h = 13 + 4 * np.sin(g.Z * .26) + np.clip((20 - g.Z) / 14, 0, 4); w = (np.abs(g.X - 23 - np.where(g.Y > h - 3, -1.5, 0)) < 4.5) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < h); g.put(w, 'aqua2'); lay = FZ(h - g.Y); g.re(w & (lay < 2), 'cream5'); g.re(w & (lay >= 2) & (lay < 4), 'aqua4'); g.re(w & (lay >= 6) & (lay < 7), 'aqua3')
    for k in range(5):                                             # branching coral on a 22 pitch
        z = 54 - k * 22; col = ('pink3', 'red4', 'purple4')[k % 3]
        for dx, H in ((-2, 9), (1, 14), (4, 10)): g.put((np.abs(g.X - 29 - dx * .6) < 1) & (np.abs(g.Z - z - dx) < 1) & (g.Y >= 2) & (g.Y < 6 + H), col); g.put((np.abs(g.X - 29 - dx * .6) < 1.8) & (np.abs(g.Z - z - dx) < 1.8) & (np.abs(g.Y - 6 - H) < 1.6), col[:-1] + '5')
    th = np.arctan2(g.X0, g.Y - 10); q = np.hypot(g.X0, g.Y - 10); lob = ((th + 1.5) / 3.0 * 9); R = 56 + 5 * np.abs(np.sin(lob * PI)); fan = (np.abs(th) < 1.5) & (q < R); dz = -50 + (1 - (q / 60) ** 2) * 6 + np.abs(np.sin(lob * PI)) * 3; sh = fan & (g.Z >= dz - 4) & (g.Z < dz) & (g.Y >= 6); g.put(sh, 'pink4'); g.re(sh & (np.abs(np.sin(lob * PI)) < .28), 'pink2'); band = FZ(q / 7); g.re(sh & (band % 2 == 0) & (np.abs(np.sin(lob * PI)) >= .28), 'cream4'); g.re(sh & (q > R - 2.5), 'gold3')
    op = (g.X < 17) & (g.Y < 32) & (g.X + g.Y < 42); g.cut(sh & op); tunnel_rings(g, -42, 5, ('aqua1', 'navy2'), '*cyan', 18, 32, 1, 2); back(g, 'navy0', -54, 18, 34)
    pc = np.sqrt(g.X0 ** 2 + (g.Y - 45) ** 2 + (g.Z + 36) ** 2); g.put((pc < 10) & (g.Y < 43) & (g.Z < -30), 'gold3'); g.put(pc < 8, 'cream5'); g.put((pc < 8) & (g.X0 + g.Y - 45 + (g.Z + 36) > 4), '*white'); g.put((pc < 8) & (g.Y < 41), 'cream4')
    for z in (30,):
        sx, sy = 27.5, 10; a = np.arctan2(g.Y - sy, g.Z - z); r = np.hypot(g.Y - sy, g.Z - z); st = (np.abs(g.X - sx) < 1) & (r < 2.4 + 3.4 * np.abs(np.cos(a * 2.5 - PI / 4)) ** 2); g.put(st, 'red4'); g.put(st & (r < 1.4), 'gold4')
    for k in range(7): a = k * 2.4; gem(g, 32 + (k % 3), 30 + k * 7, -30 + 6 * math.sin(a), 2.2, '*cyan')
    return fin(g, 'Tidal')
def tidal_belt(): return belt('Tidal', 'aqua2', 'aqua3', 'aqua1', lambda z, X: [((z + FZ(3 * np.sin(X * .6))) % 10 < 2, 'aqua4'), ((z + FZ(3 * np.sin(X * .6))) % 20 == 2, 'cream5')] + chev(z, X, '*cyan', None, 24, 2, 8), 5)

# ================================================================== EPIC
def frost():
    g = new(46, 104); chassis(g, 'navy1', 'ice2', 'ice4', stud='cream5'); bed(g, 'navy0'); roller(g, 'ice3', 'navy1', 'cream5'); zi = FZ(g.Z); h = 12 + np.clip((62 - zi) // 18, 0, 5) * 3; w = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(w, 'ice2'); g.bricks(w, 9, 4, ('ice2', 'ice3', 'ice2', 'ice4'), True); cap = (g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= h) & (g.Y < h + 2); g.put(cap, 'cream5'); dr = (g.X >= 27) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y < h) & (g.Y >= h - 1 - (zi * 7 % 5)); g.put(dr, 'cream5')
    for k in range(5):
        z = 56 - k * 20; hh = 12 + k * 3
        for dx, dz, H, r in ((0, 0, 16, 2.6), (2, 4, 10, 1.8), (-2, -4, 9, 1.8)):
            t = np.clip((g.Y - hh) / H, 0, 1); c = (g.Y >= hh) & (g.Y < hh + H) & (np.maximum(np.abs(g.X - 23 - dx), np.abs(g.Z - z - dz)) < np.where(t < .6, r, r * (1 - t) / .4 + .3)); g.put(c, 'ice3'); g.re(c & (g.X < 23 + dx), 'ice4'); g.re(c & (t > .75), 'cream5');
            if dx == 0: g.re(c & (np.abs(g.Y - hh - 5) < 2) , '*cyan')
    # wolf head: layered fur planes, stepped muzzle, long ears
    hd = (np.abs(g.X0 / 27) ** 4 + np.abs((g.Y - 50) / 19) ** 4 + np.abs((g.Z + 40) / 15) ** 4) <= 1; g.put(hd, 'ice3'); ck = (g.X >= 18) & (g.X < 30 - np.abs(g.Y - 30) * .18) & (g.Y >= 6) & (g.Y < 52) & (np.abs(g.Z + 40) < 12); g.put(ck, 'ice2'); s = g.shell((hd | ck)); g.scales(ck | (hd & (g.Z < -34)), 6, 5, 'ice1', 'ice3', 'ice4'); g.re(g.shell(hd) & (g.Y > 58) & (g.X < 9 - (g.Y - 58) * .2), 'navy2')
    jl = (g.X >= 22) & (g.X < 34) & (g.Y >= 24) & (g.Y < 46) & (g.Z > -40) & (g.Z < -28); fl = jl & (g.X < 24 + (46 - g.Y) * .25 + (FZ(g.Y) % 5)); g.put(fl, 'cream5'); g.re(fl & (FZ(g.Y) % 5 == 0), 'ice4')
    mz = (g.X < 13 - (g.Z + 28) * .1) & (g.Y >= 35) & (g.Y < 48 - np.maximum(0, g.Z + 22) * .2) & (g.Z > -36) & (g.Z < 0); g.put(mz, 'cream5'); g.re(mz & (g.X < 5) & (g.Y > 41), 'ice3'); g.re(mz & (g.Y < 37), 'ice2'); g.put((g.X < 5) & (g.Y >= 41) & (g.Y < 46) & (g.Z >= -3) & (g.Z < 2), 'navy0'); g.put((np.abs(g.X - 2.5) < 1) & (g.Y >= 44) & (g.Y < 45) & (g.Z >= 1) & (g.Z < 2), 'navy3')
    for k in range(6): z = -5 - k * 4.2; L = (9, 5, 6, 5, 7, 5)[k]; t = (35 - g.Y) / L; g.put((np.maximum(np.abs(g.X - 11 - k * .3), np.abs(g.Z - z)) < 1.9 * (1 - t)) & (t >= 0) & (t < 1), 'cream5')
    by = 52 + FZ((g.X - 4) / 3); ey = (g.X >= 8) & (g.X < 18) & (g.Y >= by - 1) & (g.Y < by + 4) & (g.Z >= -32) & (g.Z < -22); g.put((g.X >= 6) & (g.X < 21) & (g.Y >= by + 4) & (g.Y < by + 7) & (g.Z >= -30) & (g.Z < -21), 'navy2'); g.put(ey, 'navy0'); g.put(ey & (g.Z >= -24) & (g.X >= 9) & (g.X < 17), '*cyan'); g.put(ey & (g.Z >= -24) & (FZ(g.X) == 12), 'navy0')
    t = (g.Y - 62) / 30; ear = (t >= 0) & (t < 1) & (np.abs(g.X - 19 - t * 5) < 8 * (1 - t)) & (np.abs(g.Z + 40) < 5 * (1 - t) + 1); g.put(ear, 'ice3'); g.re(ear & (g.Z > -38) & (np.abs(g.X - 19 - t * 5) < 4.6 * (1 - t)), 'navy2'); g.re(ear & (t > .8), 'cream5')
    g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < 34) & (g.Z > -52) & (g.Z < -26)); tunnel_rings(g, -28, 7, ('ice1', 'navy2', 'ice2'), '*cyan', 18, 34, 1, 3); back(g, 'navy0', -53, 19, 36); dm = g.X + np.abs(g.Y - 18); g.put((g.X < 12) & (g.Z >= -51) & (g.Z < -50) & (dm < 9) & (FZ(dm) % 3 == 0), '*cyan'); return fin(g, 'Frost')
def frost_belt(): return belt('Frost', 'ice2', 'ice3', 'ice1', lambda z, X: [(((z * 2 + X) % 17 == 0) | ((z * 2 - X) % 23 == 0), 'cream5')] + chev(z, X, '*cyan', '*white', 18, 3, 11), 6)

def neon():
    g = new(44, 96); chassis(g, 'black0', 'black2', 'black3', stud='*cyan'); bed(g, 'black0'); roller(g, 'black3', '*mag', '*cyan'); zi = FZ(g.Z); h = 14 + np.clip((60 - zi) // 30, 0, 3) * 4
    w = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(w, 'black2'); u = (zi + 60); row = FZ(g.Y); sh = g.shell(w); g.re(sh & (u % 12 == 0), 'black1'); tr = sh & (((row == 9) & (u % 24 < 14)) | ((row == 12) & (u % 24 >= 12)) | ((u % 24 == 13) & (row >= 9) & (row <= 12))); g.re(tr, '*cyan'); g.re(sh & (u % 24 == 2) & (row >= 8) & (row <= 10), '*mag'); top = (g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= h) & (g.Y < h + 1); g.put(top, 'black3'); g.put(top & ((g.X < 19) | (g.X > 27)), '*mag')
    for z in (60, 22):
        H = 30 if z > 30 else 38; p = octy(g, 23, z); g.put((p < 5) & (g.Y >= 6) & (g.Y < H), 'black3'); g.put((p < 5.8) & (g.Y >= 6) & (g.Y < H) & (FZ(g.Y) % 8 < 2), '*cyan' if z > 30 else '*mag'); g.put((p < 6.4) & (g.Y >= H) & (g.Y < H + 2), 'black2'); cq = np.maximum(np.abs(g.X - 23), np.abs(g.Z - z)) + np.abs(g.Y - H - 8) * .5; g.put(cq < 5, '*cyan' if z > 30 else '*mag'); g.put((p < 3) & (g.Y >= H + 2) & (g.Y < H + 4), 'purple3')
    hexd = np.maximum(g.X * .866 + np.abs(g.Y - 36) * .5, np.abs(g.Y - 36)); hexd = np.maximum(g.X, g.X * .5 + np.abs(g.Y - 36) * .866)
    for k in range(6):                                              # nested hexagon frames marching back, alternate hue, each 1.5 smaller
        z = -22 - k * 5; R = 33 - k * 2.2; fr = (hexd >= R - 4) & (hexd < R) & (np.abs(g.Z - z) < 2.4) & (g.Y >= 6); g.put(fr, 'black3' if k % 2 else 'black2'); g.put(fr & (hexd >= R - 4) & (hexd < R - 3), ('*cyan', '*mag')[k % 2]); g.put(fr & (hexd >= R - 1) & (np.abs(g.Z - z) < 1), ('*mag', '*cyan')[k % 2]); ang = np.arctan2(g.Y - 36, g.X0); g.put(fr & (np.abs(((ang / (PI / 3) + .5) % 1) - .5) < .06) & (hexd > R - 5), 'purple4')
    g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < 34) & (g.Z > -50) & (g.Z < 64))
    g.put((hexd < 20) & (g.Y >= 6) & (g.Z >= -52) & (g.Z < -50), 'black0'); gx, gy = FZ(g.X0 + 60), FZ(g.Y); gr = (hexd < 19) & (g.Z >= -50) & (g.Z < -49) & (g.Y >= 6); g.put(gr & ((gy < 30) & ((gy % 4 == 0) | (np.abs(g.X0 / np.maximum(4, 34 - gy)) * 8 % 1 < .12))), '*violet'); sun = gr & (np.hypot(g.X0, g.Y - 36) < 11) & (g.Y > 30); g.put(sun, '*mag'); g.put(sun & (gy % 4 == 0) & (gy < 40), 'black0'); g.put(sun & (gy > 40), '*gold')
    for k in range(4): g.put((g.X >= 34) & (g.X < 40) & (g.Y >= 6) & (g.Y < 24 + (k * 11 % 3) * 9) & (g.Z >= -48 + k * 7) & (g.Z < -43 + k * 7), 'black2'); g.re(g.shell((g.X >= 34) & (g.X < 40) & (g.Z >= -48 + k * 7) & (g.Z < -43 + k * 7)) & (g.Y > 8) & (FZ(g.Y) % 4 == 1) & (FZ(g.Z) % 2 == 0), ('*cyan', '*mag')[k % 2])
    return fin(g, 'Neon')
def neon_belt(): return belt('Neon', 'black1', 'black1', 'black0', lambda z, X: [((z % 10 == 0) & (X < 14), '*violet'), ((X == 7), '*violet')] + chev(z, X, '*cyan', '*mag', 20, 3, 13) + [((X >= 15), '*mag')], 10)

# ================================================================== LEGENDARY
def royal():
    g = new(46, 108); chassis(g, 'stone2', 'cream4', 'gold3', stud='red3'); g.bricks(g.box(30, 31, 2, 5, -49, 73), 8, 3, ('cream4', 'cream3', 'cream5'), False); bed(g, 'red1'); roller(g, 'gold3', 'gold5', 'red3'); zi = FZ(g.Z); h = 14 + np.clip((62 - zi) // 24, 0, 4) * 4
    w = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(w, 'cream4'); g.bricks(w, 10, 4, ('cream4', 'cream5', 'cream4', 'cream3'), True); g.put((g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= h) & (g.Y < h + 1), 'gold3'); mer = wallz(g) & (g.Y >= h + 1) & (g.Y < h + 5) & ((zi + 60) % 8 < 5); g.put(mer, 'cream5'); g.re(mer & (g.Y >= h + 4), 'gold3')
    for k in range(4): z = 52 - k * 24; m = np.abs(g.X - 27.5) < 1; yy = 11 + k * 3; d = np.abs(g.Z - z) + np.abs(g.Y - yy) * .8; g.put(m & (d < 5), 'gold3'); g.put(m & (d < 3.4), 'red3'); g.put((np.abs(g.X - 28.5) < 1) & (d < 1.6), '*lava')
    p = octy(g, 32, -38); tw = (p < 10) & (g.Y >= 6) & (g.Y < 58); g.put(tw, 'cream4'); g.bricks(tw, 8, 5, ('cream4', 'cream5', 'cream3', 'cream4'), False);
    for y in (16, 36, 56): g.put((p < 11) & (g.Y >= y) & (g.Y < y + 2), 'gold3')
    g.put((p < 12) & (g.Y >= 58) & (g.Y < 61), 'cream5'); g.put((p < 12) & (p > 9) & (g.Y >= 61) & (g.Y < 64) & ((FZ(g.X0 + 60) + FZ(g.Z + 60)) % 6 < 3), 'cream5'); rf = (g.Y >= 61) & (g.Y < 90) & (p < 10 - (g.Y - 61) * .34); g.put(rf, 'navy3'); g.re(rf & (FZ(g.Y) % 4 == 0), 'navy2'); g.re(rf & (FZ(g.Y) % 4 == 2) & ((FZ(g.X0 + 60) + FZ(g.Z + 60)) % 3 == 0), 'navy4'); g.put((np.abs(g.X - 32) < 2) & (np.abs(g.Z + 38) < 2) & (g.Y >= 84) & (g.Y < 92), 'gold3'); gem(g, 32, 92, -38, 4.4, 'gold4', .7)
    for y in (24, 44): g.put((np.abs(g.X - 32) < 2) & (g.Y >= y) & (g.Y < y + 8) & (g.Z > -30) & (g.Z < -27), 'gold3'); g.put((np.abs(g.X - 32) < 1) & (g.Y >= y + 1) & (g.Y < y + 7) & (g.Z > -29) & (g.Z < -26), '*gold')
    gt = (g.X < 24) & (g.Y >= 6) & (g.Y < 54) & (np.abs(g.Z + 40) < 7); ar = np.maximum(g.X, np.hypot(g.X, np.maximum(0, g.Y - 22))); op = ar < 18; g.put(gt & ~op, 'cream4'); g.bricks(gt & ~op & (g.Z > -35), 9, 5, ('cream4', 'cream5', 'cream3'), False); ang = np.arctan2(g.Y - 22, g.X); vs = gt & (ar >= 18) & (ar < 22) & (g.Z > -35); g.put(vs, 'gold3'); g.re(vs & (FZ(np.where(g.Y > 22, ang / PI * 18, g.Y / 4)) % 2 == 0), 'gold4'); g.put((g.X < 25) & (g.Y >= 54) & (g.Y < 56) & (np.abs(g.Z + 40) < 8), 'gold3')
    pc = op & (g.Y >= 24) & (np.abs(g.Z + 41) < 1) & ((FZ(g.X0 + 60) % 5 == 0) | (FZ(g.Y) % 6 == 0)) & (g.Y < 40); g.put(pc, 'iron2'); g.put(op & (g.Y >= 22) & (g.Y < 24) & (np.abs(g.Z + 41) < 1) & (FZ(g.X0 + 60) % 5 == 0), 'gold4'); tunnel_rings(g, -44, 3, ('red1', 'red2'), '*gold', 18, 40, 1, 2); back(g, 'red0', -52, 20, 42)
    q = np.hypot(g.X0, g.Z + 40); a = np.arctan2(g.Z + 40, g.X0); k12 = ((a / (PI / 4)) % 1); pts = 64 + 12 * (1 - np.abs(k12 - .5) * 2); cr = (q < 15) & (q > 12.4) & (g.Y >= 56) & (g.Y < pts); g.put(cr, 'gold3'); g.re(cr & (g.Y < 60), 'gold4'); g.re(cr & (g.Y >= 60) & (g.Y < 61), 'gold2'); g.put((q < 15.8) & (q > 14) & (np.abs(g.Y - 58) < 1.2) & (np.abs(k12 - .5) < .12), '*lava'); g.put((q < 12.4) & (g.Y >= 56) & (g.Y < 64 + np.sqrt(np.maximum(0, 12.4 ** 2 - q ** 2)) * .6), 'red3'); gem(g, 0, 78, -40, 5, 'gold4', .7); g.put((q < 14.6) & (q > 12.8) & (np.abs(g.Y - pts - 1) < 1.2) & (np.abs(k12 - .5) < .1), 'cream5'); return fin(g, 'Royal')
def royal_belt(): return belt('Royal', 'red2', 'red3', 'red1', lambda z, X: [((X >= 12) & (X < 14), 'gold3'), ((X >= 14), 'red1'), ((X < 11) & ((z + X) % 14 == 0), 'red1'), ((X < 11) & ((z - X) % 14 == 0), 'red1'), ((np.abs(X - 0) + np.abs((z % 28) - 14) < 4), 'gold4'), ((np.abs(X - 0) + np.abs((z % 28) - 14) < 2), '*gold')], 28)

def phantom():
    g = new(46, 100); chassis(g, 'black0', 'purple1', 'black2', stud='*lime'); bed(g, 'black0'); roller(g, 'purple2', 'black1', '*lime'); zi = FZ(g.Z); w = (g.X >= 20) & (g.X < 26) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < 11); g.put(w, 'stone1'); g.bricks(w, 8, 3, ('stone1', 'stone2', 'purple1'), True); k = (zi + 60) % 6; bar = (np.abs(g.X - 23) < 1) & (k < 2) & (g.Y >= 11) & (g.Y < 24 + (zi // 6 % 2) * 2) & (g.Z >= -30) & (g.Z < 62); g.put(bar, 'black2'); tip = (np.abs(g.X - 23) < 2) & (k < 2) & (np.abs(g.Y - 25 - (zi // 6 % 2) * 2) < 1) & (g.Z >= -30) & (g.Z < 62); g.put(tip, 'iron3')
    for y in (14, 21): g.put((np.abs(g.X - 23) < 1) & (g.Y >= y) & (g.Y < y + 1) & (g.Z >= -30) & (g.Z < 62), 'black3')
    for z, H in ((60, 22), (24, 28)):
        p = np.maximum(np.abs(g.X - 23), np.abs(g.Z - z)); g.put((p < 5) & (g.Y >= 6) & (g.Y < H), 'stone2'); g.bricks((p < 5) & (g.Y >= 6) & (g.Y < H), 5, 4, ('stone1', 'stone2', 'stone3'), False); g.put((p < 6.4) & (g.Y >= H) & (g.Y < H + 2), 'stone3')
        for dx, dz, L in ((0, 0, 10), (3, 3, 6), (-3, 2, 7), (2, -3, 5)): g.put((np.abs(g.X - 23 - dx) < 1.4) & (np.abs(g.Z - z - dz) < 1.4) & (g.Y >= H + 2) & (g.Y < H + 2 + L), 'cream4'); g.put((np.abs(g.X - 23 - dx) < .8) & (np.abs(g.Z - z - dz) < .8) & (g.Y >= H + 2 + L) & (g.Y < H + 5 + L), '*lime')
    a = np.arctan2(g.Z + 40, g.X0); q = np.hypot(g.X0, (g.Z + 40) * 1.35); rib = np.abs(np.sin(a * 5)); R = 34 * np.sqrt(np.maximum(0, 1 - ((g.Y - 34) / 31) ** 2)) * (.93 + .07 * rib); pk = (q < R) & (g.Y >= 6); sk = pk & (q > R - 5); g.put(pk & ~sk & (g.Z < -48), 'black0'); g.put(sk, 'gold2'); g.re(sk & (rib > .5), 'gold3'); g.re(sk & (rib < .16), 'wood2')
    g.re(sk & (rib > .9) & (g.Y > 40), 'gold4'); mouth = (g.X < 19) & (g.Y >= 6) & (g.Y < 34 - np.maximum(0, g.X - 10) * .8) & (g.Z > -52); g.cut(mouth); tz = FZ((g.X0 + 60) / 6); edge = (g.X < 19) & (g.Z > -40) & pk & (g.Y >= 30 - (FZ(g.X0 + 60) % 6)) & (g.Y < 35 - np.maximum(0, g.X - 10) * .8) & (tz % 2 == 0) & (q > R - 5); g.put(edge, 'gold3')
    ex = (g.X >= 8) & (g.X < 22) & (g.Y >= 40) & (g.Y < 40 + (22 - g.X) * .9) & (g.Z > -40) & pk; g.put(ex & sk, '*lime'); g.put(ex & sk & (g.Y >= 40 + (22 - g.X) * .9 - 2), 'black0'); g.put((g.X < 3.5 - (g.Y - 36) * .5) & (g.Y >= 36) & (g.Y < 42) & (g.Z > -40) & sk, '*lime')
    st = (g.Y >= 62) & (g.Y < 78); cx = FZ((g.Y - 62) / 3) * 1.2; g.put(st & (np.maximum(np.abs(g.X0 - cx), np.abs(g.Z + 40)) < 4.5 - (g.Y - 62) * .13), 'leaf2'); g.re(st & (FZ(g.X0 + g.Z + 80) % 3 == 0), 'leaf1'); hat = octy(g, 0, -40)
    for k in range(9): y = 58 + (k % 2);
    tunnel_rings(g, -36, 5, ('purple1', 'black1'), '*lime', 18, 32, 1, 3); back(g, 'black0', -54, 19, 36); dm = np.abs(np.hypot(g.X0, g.Y - 18) - 5); g.put((g.Z >= -52) & (g.Z < -51) & (dm < 1), '*lime'); g.put((g.Z >= -52) & (g.Z < -51) & (np.hypot(g.X0, g.Y - 18) < 2), '*lime'); return fin(g, 'Phantom')
def phantom_belt(): return belt('Phantom', 'purple1', 'purple2', 'black0', lambda z, X: [((X >= 14), 'black1')] + chev(z, X, '*lime', 'black0', 18, 3, 11) + [((X >= 12) & (X < 14) & (z % 9 < 2), '*lime')], 5)

# ================================================================== MYTHIC
def kraken():
    g = new(52, 112, -66, 80); chassis(g, 'navy0', 'navy1', 'gold3', stud='aqua4'); bed(g, 'navy0'); roller(g, 'gold3', 'navy2', 'aqua4'); zi = FZ(g.Z); h = 11 + np.clip((62 - zi) // 24, 0, 4) * 2; w = wallz(g) & (g.Y >= 6) & (g.Y < h); g.put(w, 'wood1'); sh = g.shell(w); g.re(sh & (FZ(g.Y) % 3 == 0), 'wood2'); g.re(sh & ((zi + 60 + (FZ(g.Y / 3) % 2) * 7) % 14 == 0), 'wood0'); g.re(sh & ((zi + 60 + (FZ(g.Y / 3) % 2) * 7) % 14 == 2) & (FZ(g.Y) % 3 == 1), 'gold4'); g.put((g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= h) & (g.Y < h + 1), 'gold3')
    man = (np.abs(g.X0 / 29) ** 2.6 + np.abs((g.Y - 64) / 40) ** 2.6 + np.abs((g.Z + 42) / 19) ** 2.6) <= 1; man &= (g.Y > 34); g.put(man, 'purple3'); g.re(man & (g.Y > 84), 'purple4'); g.re(man & (g.Y < 48), 'purple2'); s = g.shell(man); row = FZ(g.Y / 8); u = g.along() + (row % 2) * 6; d = np.hypot((u % 12) - 6, (g.Y % 8) - 4); g.re(s & (d < 2.6) & (g.Y > 66), 'aqua4'); g.re(s & (d < 1.2) & (g.Y > 66), '*cyan')
    skirt = (g.X >= 18) & (g.X < 30) & (g.Y >= 6) & (g.Y < 40) & (np.abs(g.Z + 42) < 14); g.put(skirt, 'purple2'); g.re(skirt & (FZ(g.Y / 5) % 2 == 0), 'purple3')
    ex = np.sqrt((g.X - 15) ** 2 + (g.Y - 56) ** 2 + (g.Z + 27) ** 2); g.put(ex < 10, 'purple2'); g.put(ex < 8.6, 'cream5') if False else None; g.put((ex < 10.2) & (g.Z > -23), '*gold'); g.put((ex < 10.8) & (g.Z > -22) & (np.abs(g.X - 14) < 2) & (np.abs(g.Y - 56) < 6), 'black0'); lid = (ex < 11.4) & (g.Y > 61 + (g.X - 15) * .4); g.put(lid, 'purple3'); g.re(lid & (g.Y < 63 + (g.X - 15) * .4), 'purple1')
    cr = np.abs(g.X0) < 24; pk = ((g.X0 / 5 + .5) % 1);
    # tentacles: 4 a side, quadratic coils with suckers every 6 cells
    paths = [((26, 8, -30), (48, 20, -10), (30, 30, 10)), ((24, 8, -36), (50, 4, 20), (34, 24, 44)), ((28, 20, -44), (50, 60, -40), (40, 74, -20)), ((27, 8, -26), (40, 4, 46), (24, 22, 62))]
    g.tags = {}
    for i, P_ in enumerate(paths):
        TG = np.zeros(g.m.shape, bool); g.tags['T%d' % i] = TG
        P0, P1, P2 = [np.array(p, float) for p in P_]
        for q in range(46):
            t = q / 45; c = (1 - t) ** 2 * P0 + 2 * t * (1 - t) * P1 + t * t * P2; r = 5.6 * (1 - t) + 1.2; R = int(r) + 2; c = np.round(c); d = (np.maximum(np.maximum(np.abs(g.X - c[0]), np.abs(g.Y - c[1])), np.abs(g.Z - c[2])) <= r) & (np.abs(g.X - c[0]) + np.abs(g.Y - c[1]) + np.abs(g.Z - c[2]) <= r * 2.2); g.put(d, 'purple%d' % (3 + (q // 4) % 2)); TG |= d
            if q % 4 == 1: g.put(d & (g.X < c[0] - r + 1.4) & (np.abs(g.Y - c[1]) < r * .5) & (np.abs(g.Z - c[2]) < r * .5), 'pink4')
        end = np.round(P2)
        for q in range(9): a = q / 8 * 2.6; rr = 4; TG |= g.put((np.abs(g.X - end[0]) < 1.4) & (np.abs(g.Y - end[1] - 4 - rr * math.sin(a)) < 1.6) & (np.abs(g.Z - end[2] - rr * math.cos(a)) < 1.6), 'purple4')
    g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < 34) & (g.Z > -54)); tunnel_rings(g, -26, 8, ('purple1', 'pink2', 'purple2'), '*cyan', 18, 34, 1, 3); back(g, 'navy0', -54, 20, 38)
    for k in range(10): x = -16.5 + k * 3.67; L = 4 + (k % 2) * 3; t = (34 - g.Y) / L; g.put((np.abs(g.X0 - x) < 1.7 * (1 - t)) & (np.abs(g.Z + 26) < 1.7) & (t >= 0) & (t < 1), 'cream5')
    for x, z in ((34, 50), (36, 12), (34, -4)): g.put((np.hypot(g.X - x, g.Z - z) < 3) & (g.Y < 5), 'sand3'); gem(g, x, 6, z, 3.4, 'gold4')
    return fin(g, 'Kraken')
def kraken_belt(): return belt('Kraken', 'navy2', 'navy3', 'navy1', lambda z, X: [((np.abs((X % 8) - 4) + np.abs((z % 8) - 4) < 2), 'navy1')] + chev(z, X, '*cyan', 'aqua4', 18, 3, 11) + [((X >= 14), 'gold3'), ((X >= 14) & (z % 5 == 0), 'gold5')], 8)

# ================================================================== SECRET
def singularity():
    g = new(50, 112, -66, 80); chassis(g, 'black0', 'purple0', 'gold3', stud='*violet'); bed(g, 'black0'); roller(g, 'black2', '*violet', 'gold4'); zi = FZ(g.Z); side = g.box(30, 31, 2, 5, -48, 70); g.re(side & (((zi * 5) % 17) == 0) & (FZ(g.Y) == 2 + (zi % 3)), '*white')
    for k in range(6):                                              # floating rail slabs: gap 2, each 3 higher, gold frame, star-map inlay
        z1 = 66 - k * 16; y0 = 8 + k * 3; sl = (g.X >= 19) & (g.X < 27) & (g.Z >= z1 - 14) & (g.Z < z1) & (g.Y >= y0) & (g.Y < y0 + 7); g.put(sl, 'black1'); g.re(sl & ((g.Y < y0 + 1) | (g.Y >= y0 + 6)), 'gold3'); g.re(sl & ((g.Z < z1 - 13) | (g.Z >= z1 - 1)), 'gold3'); sh = g.shell(sl); zz, yy = FZ(g.Z - z1 + 14), FZ(g.Y - y0); g.re(sh & ((zz * 3 + yy * 5) % 11 == 0) & (yy > 1) & (yy < 5), '*white'); g.re(sh & ((zz + yy * 2 + k) % 13 == 3) & (yy > 1) & (yy < 5), '*violet'); g.put((np.abs(g.X - 23) < 2) & (np.abs(g.Z - z1 + 7) < 2) & (g.Y >= 6) & (g.Y < y0), 'purple2'); g.put((np.abs(g.X - 23) < 1) & (np.abs(g.Z - z1 + 7) < 3) & (g.Y >= 6) & (g.Y < y0), '*violet'); cq = np.maximum(np.abs(g.X - 23), np.abs(g.Z - z1 + 7)) + np.abs(g.Y - y0 - 13) * .5; g.put(cq < 4.5, ('purple4', 'aqua4', 'pink4')[k % 3]); g.put((cq < 4.5) & (np.abs(g.Y - y0 - 13) < 2), ('*violet', '*cyan', '*mag')[k % 3])
    cy = 60; r = np.sqrt(g.X0 ** 2 + (g.Y - cy) ** 2 + (g.Z + 40) ** 2);
    px = (g.X >= 21) & (g.X < 31) & (np.abs(g.Z + 42) < 9) & (g.Y >= 6) & (g.Y < 40 + (31 - g.X)); g.put(px, 'black2'); g.bricks(px, 10, 6, ('black1', 'black2', 'purple1', 'black2'), False)
    for y in (12, 24, 36): g.put((g.X >= 20) & (g.X < 32) & (np.abs(g.Z + 42) < 10) & (g.Y >= y) & (g.Y < y + 2) , 'gold3'); g.re((g.X >= 20) & (g.X < 32) & (np.abs(g.Z + 42) < 10) & (g.Y >= y) & (g.Y < y + 2) & ((zi + 80) % 4 == 0), 'gold5')
    g.put((np.abs(g.X - 26) < 1.4) & (g.Z > -34) & (g.Z < -32) & (g.Y >= 8) & (g.Y < 38) & (FZ(g.Y) % 12 > 2), '*violet')
    g.put((g.X < 32) & (np.abs(g.Z + 42) < 8) & (g.Y >= 36) & (g.Y < 42) & (g.X > -1), 'black2'); g.re((g.X < 32) & (np.abs(g.Z + 42) < 8) & (g.Y >= 36) & (g.Y < 42) & ((g.Y < 37) | (g.Y >= 41)), 'gold3'); g.re((g.X < 20) & (g.Z > -35) & (g.Y >= 38) & (g.Y < 40) & (FZ(g.X) % 6 < 3), '*violet')
    q = np.hypot(g.X0, g.Z + 40); th = np.arctan2(g.Z + 40, g.X0); disc = (q >= 15) & (q < 42) & (np.abs(g.Y - cy - g.X0 * 0) < 1.0 + (q < 24)); v = (q - 15) / 27; sw = ((th / math.tau) * 3 + q / 22) % 1; gap = (q > 29) & (q < 31)
    for lo, hi, col in ((-1, .18, '*white'), (.18, .42, '*gold'), (.42, .66, '*mag'), (.66, .86, '*violet'), (.86, 2, 'purple3')): g.put(disc & ~gap & (v >= lo) & (v < hi), col)
    g.put(r < 14, 'black0'); halo = np.abs(np.hypot(g.X0, g.Y - cy) - 16) < 1.3; g.put(halo & (np.abs(g.Z + 40) < 1.6), '*gold'); g.put((np.abs(np.hypot(g.X0, g.Y - cy) - 18.4) < 1) & (np.abs(g.Z + 40) < 1), '*mag')
    R = 30; qz = np.hypot(g.X0, g.Y - cy); tz = np.arctan2(g.Y - cy, g.X0); gr = (np.abs(qz - R) < 2) & (np.abs(g.Z + 40) < 3) & (np.abs(g.Y - cy) > 4); sg = FZ((tz + PI) / math.tau * 36); g.put(gr, 'gold3'); g.re(gr & (sg % 2 == 0) & (np.abs(qz - R) < 1), 'black1'); g.put((np.abs(qz - R) < 3) & (np.abs(g.Z + 40) < 4) & (sg % 9 == 4), 'gold4'); g.put((np.abs(qz - R) < 1.2) & (np.abs(g.Z + 40) < 4.6) & (sg % 9 == 4), '*cyan')
    for x, y, z, s in ((40, 44, -46, 3), (44, 78, -44, 3)): e = np.maximum(np.maximum(np.abs(g.X - x), np.abs(g.Z - z)), np.abs(g.Y - y) * .45); k = e < s; g.put(k, 'black2'); g.re(k & (FZ(g.Y) % 5 == 0), 'gold3'); g.put((np.abs(g.X - x) < s + 1) & (np.abs(g.Y - y) < 1) & (np.abs(g.Z - z) < 1), '*violet')
    tunnel_rings(g, -36, 5, ('black1', 'purple1'), '*violet', 18, 34, 1, 3); back(g, 'black0', -54, 20, 38); a = (np.arctan2(g.Y - 20, g.X0) / math.tau * 3 + np.hypot(g.X0, g.Y - 20) / 12) % 1; pr = (g.Z >= -52) & (g.Z < -51) & (np.hypot(g.X0, g.Y - 20) < 13); g.put(pr & (a < .4), '*violet'); g.put(pr & (a < .15), '*cyan'); g.put(pr & (np.hypot(g.X0, g.Y - 20) < 3), '*white'); return fin(g, 'Singularity')
def singularity_belt(): return belt('Singularity', 'black1', 'purple0', 'black0', lambda z, X: [((z * 7 + X * 11) % 47 == 0, '*white')] + chev(z, X, '*violet', '*mag', 18, 3, 12) + [((X >= 14) & (X < 16), 'gold3'), ((X >= 14) & (X < 16) & (z % 6 == 0), '*cyan')], 18)

SET = [('Lumber', 'Common', lumber), ('IronGym', 'Common', irongym), ('Bloom', 'Uncommon', bloom), ('Mineshaft', 'Uncommon', mineshaft), ('Sugar', 'Rare', sugar), ('Tidal', 'Rare', tidal),
       ('Frost', 'Epic', frost), ('Neon', 'Epic', neon), ('Royal', 'Legendary', royal), ('Phantom', 'Legendary', phantom), ('Kraken', 'Mythic', kraken), ('Singularity', 'Secret', singularity)]
