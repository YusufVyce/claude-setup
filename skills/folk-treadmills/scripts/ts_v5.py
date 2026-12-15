# Fifth wave, no animals: four seasons (Spring Summer Autumn Winter) and six elements (Glacier Boulder Cascade Cyclone Inferno Thunder).
from ts_v2 import *
A = {}
def cryst(g, x, z, r, y0, h, c, lx=0, lz=0, tip=.45):
    """faceted crystal, leaning outward by lx / lz cells over its height"""
    t = (g.Y - y0) / h; q = octy_(g, x + lx * t, z + lz * t); k = (t >= 0) & (t < 1) & (q < r * np.where(t < 1 - tip, 1, (1 - t) / tip)); g.put(k, c); return k
def octy_(g, x, z): dx, dz = np.abs(g.X - x), np.abs(g.Z - z); return np.maximum(np.maximum(dx, dz), (dx + dz) * .7071)
def ring_(g, R, z=-58): return np.hypot(g.X0, g.Z - z), np.arctan2(g.X0, g.Z - z)
def speck(g, k, c, a=5, b=3, m=11, v=2): g.re(k & ((FZ((g.X0 + 80) / 2) * a + FZ(g.Y / 2) * b + FZ((g.Z + 130) / 2) * 7) % m < v), c)

def spring():
    g = big('wood1', 'leaf2', 'pink4', stud='pink5', ro=('pink3', 'wood1', 'cream5'), hw=60, h=112)
    for i, z in enumerate((56, 42, 28, 14, 0, -14)):
        bx(g, 19, 29, 6, 10, z - 6, z + 6, 'leaf3'); c = ('pink', 'gold', 'purple', 'red', 'orange', 'pink')[i]; bx(g, 24, 26, 10, 18 + i % 2 * 4, z, z + 2, 'leaf2'); g.put((np.abs(g.X - 24) + np.abs(g.Z - z) < 5) & (np.abs(g.Z - z) < 2) & (g.Y >= 10) & (g.Y < 15), 'leaf3'); H = 18 + i % 2 * 4; k = (octy_(g, 24, z) < 4.4) & (g.Y >= H) & (g.Y < H + 6); g.put(k, c + '3'); g.put((octy_(g, 24, z) < 4.4) & (g.Y >= H + 6) & (g.Y < H + 9) & (((g.X > 25) & (g.Z > z + 1)) | ((g.X < 23) & (g.Z < z - 1)) | ((g.X > 25) & (g.Z < z - 1)) | ((g.X < 23) & (g.Z > z + 1))), c + '4'); g.tags['T%d' % i] = (np.abs(g.X - 24) < 5) & (np.abs(g.Z - z) < 5) & (g.Y >= H) & (g.Y < H + 9) & (g.m > 0)
    pads(g, 'wood1', 'leaf2', 46); tr = (np.hypot(g.X0, (g.Z + 56) * 1.05) < 31 + np.clip(16 - g.Y, 0, 12) * .6 + 2 * np.sin(np.arctan2(g.X0, g.Z + 56) * 9)) & (g.Y >= 4) & (g.Y < 46); g.put(tr, 'wood2'); g.re(tr & (FZ((np.arctan2(g.X0, g.Z + 56) + PI) * 9) % 3 == 0), 'wood1'); seg(g, (10, 44, -56), (34, 70, -56), 9, 6, 'wood2'); seg(g, (0, 44, -56), (0, 74, -60), 12, 8, 'wood2')
    M = np.zeros(g.m.shape, bool)
    for x, y, z, r, c in ((0, 84, -58, 24, 'pink4'), (32, 74, -56, 20, 'pink3'), (20, 72, -36, 15, 'pink4'), (22, 76, -76, 18, 'pink3'), (0, 72, -84, 16, 'pink3'), (0, 72, -36, 13, 'pink5'), (14, 96, -56, 12, 'pink5'), (44, 66, -46, 10, 'pink5')): k = ell(g, x, y, z, r, r * .72, r, c, 2.5, 40); M |= k
    speck(g, M, 'cream5', m=13, v=1); g.tags['Canopy'] = M & (g.Y >= 58); bx(g, 30, 32, 40, 58, -37, -35, 'wood1'); k = bx(g, 26, 36, 32, 42, -41, -31, 'aqua3'); g.re(k & (g.Y > 39), 'aqua4'); front(g, disc2(g, 31, 37, 2.2), 'wood0', 0, 2, -50, -28); bx(g, 30, 32, 31, 33, -31, -28, 'wood2')
    throat(g, ('wood1', 'wood2'), '*mag', -26, 4); return fin(g, 'Spring')
def spring_belt(): return belt('Spring', 'leaf3', 'leaf3', 'leaf2', lambda z, X: [(((z * 7 + X * 5) % 29 < 2), 'pink4'), (((z * 5 + X * 3) % 37 == 0), 'gold5')] + chev(z, X, 'pink4', 'cream5', 24, 3, 9), 12)
A['Spring'] = [('Canopy', tag('Canopy'), (0, 56, -56), 'rockZ', 2, 2, 0, False)] + [('Tulip%d' % (i + 1), tag('T%d' % i), (24, 18 + i % 2 * 4, z), 'rockZ', 8, 4, i, True) for i, z in enumerate((56, 42, 28, 14, 0, -14))]

def summer():
    g = big('sand1', 'sand3', 'aqua3', stud='cream5', ro=('aqua3', 'sand2', 'gold4'), hw=64, h=118)
    for i, z in enumerate((54, 36, 18, 0, -18)):
        q = np.hypot(g.Z - z, g.Y - 19); k = (q < 14) & (g.Y < 20) & (g.Y >= 6) & (g.X >= 21) & (g.X < 27) & (np.abs(g.Z - z) < 8.5)
        g.put(k, 'red3'); g.re(k & (q > 11.5), 'cream5'); g.re(k & (q > 12.8), 'leaf2'); g.re(k & (q < 9) & (FZ(g.Z - z + 40) % 4 == 1) & (FZ(g.Y) % 5 == 1), 'black0')
    pads(g, 'sand1', 'sand3', 54); H = bx(g, 0, 30, 6, 44, -78, -28, 'sand4'); g.re(H & (FZ(g.X0 + 80) % 5 == 0), 'sand2'); bx(g, 28, 32, 6, 46, -32, -26, 'wood3'); bx(g, 28, 32, 6, 46, -80, -74, 'wood3'); bx(g, 0, 32, 40, 44, -30, -26, 'wood3')
    for s in range(6): w = 42 - s * 6; k = (g.X < w) & (g.Y >= 42 + s * 4) & (g.Y < 47 + s * 4) & (g.Z >= -88 + s * 4) & (g.Z < -18 - s * 5); g.put(k, 'gold2' if s % 2 else 'gold3'); g.re(k & (FZ(g.X0 + 90) % 4 < 1) & (g.Y < 44 + s * 4), 'wood3')
    q = np.hypot(g.X0, g.Y - 88); a = np.arctan2(g.X0, g.Y - 88); sz = (g.Z >= -62) & (g.Z < -54); d = (q < 19) & sz; ry = (q >= 19) & (q < 21 + 8 * (np.cos(a * 6) > .2)) & (g.Z >= -60) & (g.Z < -56); g.put(ry, 'orange3'); g.put(d, 'gold4'); g.re(d & (q > 16), '*gold'); g.put((q < 13) & (g.Z >= -54) & (g.Z < -52), 'gold5'); bx(g, 0, 4, 64, 74, -62, -54, 'wood3'); g.tags['Sun'] = (q < 31) & (g.Z >= -63) & (g.Z < -51) & ((q >= 13) | (g.Y > 74)) & (g.Y >= 58) & ~((g.X < 4) & (g.Y < 69))
    for (x, z) in ((48, -44),):
        tk = path(g, ((46, 4, z), (44, 36, z), (50, 66, z - 4)), 4.6, 3.6, ('wood3', 'wood2'), 14); fr = np.zeros(g.m.shape, bool)
        for dx, dz in ((14, 0), (-16, 2), (2, 15), (0, -16), (9, 11), (-10, -11), (9, -11), (-10, 12)): fr |= path(g, ((50, 66, z - 4), (50 + dx * .6, 74, z - 4 + dz * .6), (50 + dx, 60, z - 4 + dz)), 3.6, 2.4, ('leaf3', 'leaf2'), 8)
        for dx, dz in ((4, 3), (-4, 3)): fr |= ell(g, 50 + dx, 62, z - 2 + dz, 3.4, 3.4, 3.4, 'wood2', 2.2)
        g.tags['Palm'] = fr & (g.Y >= 56)
    bl = (np.hypot(g.X - 42, np.hypot(g.Y - 13, g.Z + 16)) < 8) & (g.Y >= 4); g.put(bl, 'cream5'); th = FZ((np.arctan2(g.X - 42, g.Z + 16) + PI) / math.tau * 6) % 3; g.re(bl & (th == 0), 'red3'); g.re(bl & (th == 1), 'aqua3'); g.tags['Ball'] = bl; sb = (np.abs(g.X - 36) < 2.1) & (((g.Z + 62) / 8) ** 2 + ((g.Y - 30) / 28) ** 2 < 1) & (g.Y >= 4); g.put(sb, 'aqua4'); g.re(sb & (np.abs(g.Z + 62) < 1.5), 'pink3'); throat(g, ('aqua2', 'sand2'), '*gold', -26, 4); return fin(g, 'Summer')
def summer_belt(): return belt('Summer', 'sand4', 'sand4', 'sand3', lambda z, X: [((z + FZ(3 * np.sin(X * .6))) % 24 < 3, 'aqua4'), ((z + FZ(3 * np.sin(X * .6))) % 24 == 3, 'cream5')] + [((X >= 14), 'aqua3')], 12)
A['Summer'] = [('Sun', tag('Sun'), (0, 88, -58), 'spinZ', 40, 1, 0, False), ('Palm', tag('Palm'), (50, 62, -48), 'rockZ', 5, 2, 0, True), ('Ball', tag('Ball'), (42, 13, -16), 'spinX', 60, 1, 0, True)]

def autumn():
    g = big('wood0', 'wood2', 'orange3', stud='gold4', ro=('orange2', 'wood1', 'gold4'), hw=62, h=112)
    for i, z in enumerate((54, 34, 14, -6)):
        bx(g, 19, 29, 6, 8, z - 9, z + 9, ('orange3', 'gold3', 'red3', 'orange2')[i])
        if i % 2 == 0: k = ell(g, 24, 13, z, 7.6, 7, 7.6, 'orange3', 2.6, 8); g.re(k & (FZ((np.arctan2(g.X - 24, g.Z - z) + PI) / math.tau * 10) % 2 == 0), 'orange2'); bx(g, 23, 25, 19, 23, z - 1, z + 1, 'leaf2')
        else:
            for dx, dz, H in ((0, 3, 14), (-2, -4, 11)): bx(g, 23 + dx, 25 + dx, 8, H, z + dz - 1, z + dz + 1, 'cream4'); k = ell(g, 24 + dx, H + 2, z + dz, 5, 4, 5, 'red3', 2.4, H); g.re(k & ((FZ(g.X) + FZ(g.Z + 80)) % 5 == 0), 'cream5')
    pads(g, 'wood0', 'wood2', 52); C0 = bx(g, 0, 32, 6, 44, -84, -28, 'wood3'); g.re(C0 & (FZ(g.Y) % 6 < 1), 'wood1')
    for z0 in (-34, -84): k = (np.abs(g.X - 31) < 3) & (g.Y >= 6) & (g.Y < 46) & (g.Z >= z0) & (g.Z < z0 + 6); g.put(k, 'wood2'); g.re(k & (FZ(g.Y) % 6 < 2), 'sand4')
    gb = (g.Y >= 44) & (g.X < 34 - (g.Y - 44) * 1.0) & (g.Z >= -82) & (g.Z < -30); g.put(gb, 'wood3'); g.re(gb & (FZ(g.Y) % 6 < 1), 'wood1'); X, Y = Y2(g); front(g, disc2(g, 0, 54, 6), 'wood1', 0, 2, -60, -26); front(g, disc2(g, 0, 54, 4.4), '*gold', 0, 2, -60, -26); front(g, ((X < 1) | (np.abs(Y - 54) < 1)) & disc2(g, 0, 54, 4.4) & False, 'wood1')
    d = (g.X + (g.Y - 44)); rf = (d >= 34) & (d < 40) & (g.Y >= 38) & (g.Y < 82) & (g.Z >= -88) & (g.Z < -24); g.put(rf, 'red2'); hs = (FZ(g.Y / 4) * 5 + FZ((g.Z + 90) / 4) * 3) % 7
    for i, c in enumerate(('red3', 'orange3', 'orange2', 'gold3', 'red2', 'orange3', 'gold4')): g.re(rf & (hs == i), c)
    ch = bx(g, 12, 22, 62, 92, -72, -62, 'stone2') & (g.X0 > 0); g.m[(g.X0 < 0) & (g.X >= 12) & (g.X < 22) & (g.Y >= 72) & (g.Z >= -72) & (g.Z < -62)] = 0; g.re(ch & (FZ(g.Y) % 4 == 0), 'stone1'); bx(g, 10, 24, 90, 94, -74, -60, 'stone3'); g.m[(g.X0 < 0) & (g.X >= 10) & (g.X < 24) & (g.Y >= 88) & (g.Z >= -74) & (g.Z < -60)] = 0
    tk = seg(g, (46, 4, -40), (46, 40, -42), 5, 4, 'wood1'); M = np.zeros(g.m.shape, bool)
    for x, y, z, r, c in ((46, 46, -42, 13, 'orange3'), (46, 58, -44, 11, 'red3'), (50, 42, -34, 8, 'gold3'), (44, 68, -44, 7, 'gold4'), (48, 50, -54, 9, 'red2')): M |= ell(g, x, y, z, r, r * .8, r, c, 2.4, 32)
    M &= g.X > 33; speck(g, M, 'gold4', m=11, v=1); g.tags['Tree'] = M & (g.Y >= 40) & (g.X > 41)
    for x, z in ((40, -18), (50, -16)): ell(g, x, 7, z, 7, 4, 6, 'orange2' if x == 40 else 'red3', 2.2, 4)
    throat(g, ('wood1', 'wood2'), '*gold', -26, 4); return fin(g, 'Autumn')
def autumn_belt(): return belt('Autumn', 'wood3', 'wood3', 'wood2', lambda z, X: [(((z * 7 + X * 5) % 23 < 2), 'orange3'), (((z * 5 + X * 11) % 31 < 2), 'red3'), (((z * 3 + X * 7) % 41 == 0), 'gold4')] + chev(z, X, 'gold4', None, 24, 3, 9), 12)
A['Autumn'] = [('Tree', tag('Tree'), (46, 40, -42), 'rockZ', 4, 2, 0, True)]

def winter():
    g = big('navy1', 'ice4', 'cream5', stud='red4', ro=('red3', 'cream5', 'red3'), hw=56, h=120)
    for i, z in enumerate((54, 36, 18, 0, -18)):
        k = ell(g, 24, 6, z, 7, 5, 9, 'cream5', 2.4, 6)
        if i % 2 == 0: c, t = (('red3', 'gold4'), ('leaf3', 'red3'), ('purple3', 'gold4'))[i // 2]; b = bx(g, 19, 29, 6, 18, z - 5, z + 5, c); g.re(b & ((np.abs(g.X - 24) < 1.2)), t); bx(g, 18, 30, 16, 20, z - 6, z + 6, c); g.re(g.box(18, 30, 16, 20, z - 6, z + 6) & (np.abs(g.X - 24) < 1.2), t); bx(g, 21, 23, 20, 24, z - 2, z + 2, t); bx(g, 25, 27, 20, 24, z - 2, z + 2, t)
        else: k = path(g, ((24, 8, z + 3), (24, 34, z + 4), (24, 24, z - 5)), 2.4, 2.4, ('red3', 'cream5'), 12)
    pads(g, 'navy1', 'ice4', 46); T = np.zeros(g.m.shape, bool); g.put(g.box(18, 28, 6, 40, -66, -30), 'wood2'); q, a = ring_(g, 0, -58)
    for i, (y0, r0, h) in enumerate(((20, 42, 30), (42, 34, 26), (62, 25, 24), (80, 16, 20))):
        t = (g.Y - y0) / h; R = r0 * (1 - t * .72) + 1.6 * np.cos(a * 10); k = (t >= 0) & (t < 1) & (q < R); g.put(k, 'leaf2' if i % 2 else 'leaf1'); g.re(k & (t > .12) & (q > R - 3) & (t < .3), 'leaf3'); g.re(k & (t < .14), 'cream5'); T |= k; g.re(k & (t > .8), 'cream5'); g.put((q < r0 + 2 * np.cos(a * 10)) & (q > r0 - 6) & (g.Y >= y0 - 2) & (g.Y < y0 + 3), 'cream5')
        for j in range(8): th = (j + (i % 2) * .5) / 8 * math.tau + .2; x_, z_ = math.sin(th) * (r0 - 2), -58 + math.cos(th) * (r0 - 2); ell(g, abs(x_), y0 + 1, z_, 3.2, 3.2, 3.2, ('*lava', '*gold', '*cyan', '*mag')[(i + j) % 4], 2.3) if x_ >= -.01 else None
    s_ = np.hypot(g.X0, g.Y - 108); b = np.arctan2(g.X0, g.Y - 108); k = (s_ < 4 + 7 * np.abs(np.cos(b * 2.5)) ** 2) & (np.abs(g.Z + 58) < 2.6); g.put(k, 'gold4'); g.put((s_ < 4) & (np.abs(g.Z + 58) < 3.4), '*gold'); bx(g, 0, 2, 96, 104, -59, -57, 'wood2'); g.tags['Star'] = (s_ < 12) & (np.abs(g.Z + 58) < 4) & (g.Y > 99); g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < 34) & (g.Z > -52)); throat(g, ('wood1', 'leaf1'), '*gold', -22, 5); g.put((np.maximum(g.X / 22, (g.Y - 6) / 32) < 1) & (np.maximum(g.X / 18, (g.Y - 6) / 28) >= 1) & (g.Y >= 6) & (g.Z >= -30) & (g.Z < -18), 'wood2')
    for x, z in ((42, -22),): k = ell(g, x, 8, z, 8, 8, 8, 'cream5', 2.3, 4)
    return fin(g, 'Winter')
def winter_belt(): return belt('Winter', 'ice4', 'ice4', 'ice3', lambda z, X: [(((z * 7 + X * 5) % 31 < 2), 'cream5')] + chev(z, X, 'red3', 'cream5', 24, 3, 9) + [((X >= 14) & (z % 8 < 4), 'red3'), ((X >= 14) & (z % 8 >= 4), 'cream5')], 12)
A['Winter'] = [('Star', tag('Star'), (0, 108, -58), 'spinY', 60, 1, 0, False)]

def glacier():
    g = big('navy1', 'ice2', 'ice5', stud='*cyan', ro=('ice4', 'navy1', '*cyan'), hw=60, h=114)
    for i, z in enumerate((54, 34, 14, -6, -22)): bx(g, 19, 29, 6, 10, z - 9, z + 9, 'ice2'); cryst(g, 24, z, 5, 8, 22 + i * 3, 'ice4', 0, 0); cryst(g, 22, z + 6, 3.2, 8, 12 + i, '*cyan'); cryst(g, 26, z - 6, 3.4, 8, 14 + i, 'ice5')
    pads(g, 'navy1', 'ice2', 48); ell(g, 0, 22, -62, 36, 24, 32, 'ice2', 3, 4); bx(g, 18, 30, 6, 42, -62, -28, 'ice3'); bx(g, 0, 30, 34, 44, -62, -28, 'ice3'); g.bricks(g.box(0, 30, 6, 44, -62, -28), 10, 8, ('ice3', 'ice4', 'ice3', 'ice2'), False)
    for x, z, r, y0, h, c, lx, lz in ((0, -60, 13, 30, 80, 'ice4', 0, 0), (18, -56, 10, 30, 62, 'ice5', 8, 4), (14, -78, 11, 20, 66, 'ice3', 6, -10), (34, -60, 9, 8, 56, 'ice4', 10, 0), (30, -80, 9, 6, 44, 'ice3', 9, -8), (34, -40, 7, 6, 38, 'ice5', 8, 8), (8, -42, 7, 38, 36, 'aqua4', 4, 6), (44, -24, 6, 4, 24, 'ice4', 4, 4), (40, -14, 4, 4, 14, '*cyan', 3, 2), (0, -92, 8, 10, 40, 'ice4', 0, -6)):
        k = cryst(g, x, z, r, y0, h, c, lx, lz)
        if c[0] != '*': t = (g.Y - y0) / h; g.re(k & (g.Z - (z + lz * t) > r * .35) & (g.X - (x + lx * t) > -r * .2), 'ice5' if c != 'ice5' else 'cream5'); g.re(k & (g.Z - (z + lz * t) < -r * .3), 'ice2')
    for x in (4, 12, 20, 27): t = (36 - g.Y) / (9 + x % 5); g.put((np.abs(g.X - x) < 2.8 * (1 - t) + .3) & (t >= 0) & (t < 1) & (g.Y > 24) & (g.Z >= -28) & (g.Z < -24), 'ice5')
    throat(g, ('navy1', 'ice1'), '*cyan', -30, 4); return fin(g, 'Glacier')
def glacier_belt(): return belt('Glacier', 'ice3', 'ice4', 'ice2', lambda z, X: [(((z * 2 + X) % 17 == 0) | ((z * 2 - X) % 23 == 0), 'ice5')] + chev(z, X, '*cyan', 'ice5', 24, 3, 11) + [((X >= 15), 'ice5')], 12)
A['Glacier'] = []

def boulder():
    g = big('wood0', 'stone1', 'leaf3', stud='leaf4', ro=('stone3', 'stone1', '*violet'), hw=62, h=112)
    for i, z in enumerate((54, 36, 18, 0, -18)): k = ell(g, 24, 10, z, 7, 8 + i % 2 * 3, 8, ('stone2', 'stone3', 'sand2')[i % 3], 3.4, 6); g.re(k & (g.Y > 14 + i % 2 * 3), 'leaf3'); cryst(g, 22, z + 6, 2.8, 6, 12, 'purple4' if i % 2 else '*violet', -0.5, 2)
    pads(g, 'wood0', 'stone1', 52); q, a = ring_(g, 0, -62); M = np.zeros(g.m.shape, bool)
    for i, (y0, y1, r, c) in enumerate(((4, 14, 46, 'wood1'), (14, 26, 43, 'stone1'), (26, 34, 40, 'sand2'), (34, 46, 38, 'stone2'), (46, 54, 33, 'orange1'), (54, 66, 29, 'stone2'), (66, 72, 24, 'sand2'), (72, 84, 20, 'stone3'))):
        R = r + 2.4 * np.sin(a * 7 + i * 1.7) + 1.6 * np.sin(a * 13 + i); k = (q < R) & (g.Y >= y0) & (g.Y < y1); g.put(k, c); speck(g, k, c[:-1] + str(int(c[-1]) + 1), m=9, v=1); M |= k
        if i in (3, 5, 7): g.put((q < R + 1) & (g.Y >= y1 - 2) & (g.Y < y1 + 1), 'leaf3'); g.put((q < R + 1) & (q > R - 5) & (g.Y >= y1 - 5) & (g.Y < y1) & (FZ((a + PI) * 11) % 3 == 0), 'leaf2')
    g.cut((g.X < 22) & (g.Y >= 6) & (g.Y < 40) & (g.Z > -30)); X, Y = Y2(g); ri = (np.hypot(X / 1.0, (Y - 20) * 1.02)); gd = (ri[:, :, None] < 31) & (g.Z > -40) & (g.Y >= 6) & (g.Z < -16); g.put(gd & (ri[:, :, None] > 22) & (g.Z < -22) & (g.Y < 50), 'purple1')
    for j in range(13): th = -1.25 + j / 12 * 2.5; cx, cy = math.sin(th) * 26, 20 + math.cos(th) * 25; cryst(g, abs(cx), -24, 3.6 + j % 3 * .6, max(6, cy - 5), 13, ('*violet', 'purple4', 'purple3')[j % 3], math.sin(th) * -2, 8) if cx >= 0 else None
    for x, z, y, s in ((14, -54, 84, 1), (28, -58, 66, .9), (36, -72, 46, 1), (0, -70, 84, 1.2)):
        for t in range(3): g.put((octy_(g, x, z) < (7 - t * 2) * s) & (g.Y >= y + 2 + t * 6) & (g.Y < y + 9 + t * 6), 'leaf%d' % (2 + t % 2))
        bx(g, max(0, x - 1), x + 1, y - 2, y + 4, z - 1, z + 1, 'wood2')
    throat(g, ('purple0', 'purple1'), '*violet', -26, 4); return fin(g, 'Boulder')
def boulder_belt(): return belt('Boulder', 'stone1', 'stone2', 'stone0', lambda z, X: [(((z // 8) * 5 + (X // 6) * 3) % 4 == 0, 'stone3'), (((z * 7 + X * 5) % 43 < 2), 'leaf3')] + chev(z, X, '*violet', None, 24, 3, 9), 8)
A['Boulder'] = []

def cascade():
    g = big('stone0', 'stone1', 'aqua3', stud='aqua4', ro=('aqua3', 'stone1', 'cream5'), hw=62, h=112)
    for i, z in enumerate((54, 36, 18, 0, -18)):
        bx(g, 19, 29, 6, 8, z - 9, z + 9, 'aqua3'); k = ell(g, 25, 8, z, 5, 7 + i % 2 * 4, 6, ('stone2', 'stone3')[i % 2], 3, 6); g.re(k & (g.Y > 12 + i % 2 * 4), 'leaf3'); lp = (np.hypot(g.X - 21, g.Z - z - 7) < 3.6) & (g.Y >= 8) & (g.Y < 10); g.put(lp, 'leaf4'); bx(g, 20, 22, 10, 12, z + 6, z + 8, 'pink4')
    pads(g, 'stone0', 'stone1', 54); q, a = ring_(g, 0, -70)
    for i, (y0, y1, hx, z0, z1) in enumerate(((4, 24, 46, -100, -30), (24, 46, 42, -100, -34), (46, 66, 38, -98, -44), (66, 86, 32, -96, -52))): R = hx + 2 * FZ(np.sin(FZ(g.Z / 6) * 2.3 + i * 2) * 1.5); k = (g.X < R) & (g.Y >= y0) & (g.Y < y1) & (g.Z >= z0) & (g.Z < z1 + 2 * np.sin(g.X0 * .4 + i)); g.put(k, 'stone2'); g.bricks(k, 12, 8, ('stone2', 'stone3', 'stone2', 'stone1'), False); g.put((g.X < R + 1) & (g.Y >= y1 - 2) & (g.Y < y1 + 1) & (g.Z >= z0) & (g.Z < z1 + 2), 'leaf3')
    X, Y = Y2(g); F_ = np.zeros(g.m.shape, bool)
    def fall(x0, x1, ya, yb, zf):
        k = (g.X >= x0) & (g.X < x1) & (g.Y >= ya) & (g.Y < yb) & (g.Z >= zf) & (g.Z < zf + 4); g.put(k, 'aqua3'); s = FZ(g.X + 2) % 6; g.re(k & (s < 2), 'aqua4'); g.re(k & (s == 3) & (FZ(g.Y / 5 + g.X) % 3 == 0), 'cream5'); return k
    F_ |= fall(0, 14, 64, 88, -51); fall(0, 18, 46, 66, -43); F_ |= fall(22, 34, 8, 48, -33); top = (g.X < 14) & (g.Y >= 86) & (g.Y < 88) & (g.Z >= -94) & (g.Z < -47); g.put(top, 'aqua3'); g.put((g.X < 18) & (g.Y >= 64) & (g.Y < 67) & (g.Z >= -54) & (g.Z < -38), 'aqua4'); g.put((g.X < 36) & (g.Y >= 45) & (g.Y < 48) & (g.Z >= -46) & (g.Z < -28), 'aqua3'); g.re(g.box(0, 36, 45, 48, -46, -28) & (FZ(g.X + 2) % 6 < 2), 'aqua4')
    for x, z, r, y in ((6, -47, 5, 67), (14, -46, 4, 67), (2, -40, 4, 48), (12, -39, 5, 48), (26, -27, 5, 9), (32, -26, 5, 9), (38, -24, 4, 8), (22, -24, 4, 8)): ell(g, x, y, z, r, r * .8, r, 'cream5', 2.3)
    bx(g, 20, 50, 4, 8, -30, -8, 'aqua3'); g.re(g.box(20, 50, 6, 8, -30, -8) & (FZ(g.Z + FZ(2 * np.sin(g.X)) + 60) % 8 < 2), 'aqua4')
    for x, z, y, h in ((26, -60, 88, 0), (36, -60, 66, 0)): ell(g, x, y, z, 8, 7, 8, 'leaf2', 2.3); ell(g, x - 3, y + 4, z + 2, 5, 5, 5, 'leaf4', 2.3)
    g.put((g.X < 22) & (g.X >= 18) & (g.Y >= 6) & (g.Y < 38) & (g.Z >= -34) & (g.Z < -28), 'stone3'); g.put((g.X < 22) & (g.Y >= 34) & (g.Y < 40) & (g.Z >= -34) & (g.Z < -28), 'stone3'); throat(g, ('navy1', 'aqua1'), '*cyan', -28, 4); return fin(g, 'Cascade')
def cascade_belt(): return belt('Cascade', 'aqua2', 'aqua3', 'aqua2', lambda z, X: [((z + FZ(3 * np.sin(X * .6))) % 12 < 2, 'aqua4'), ((z + FZ(3 * np.sin(X * .6))) % 24 == 2, 'cream5')] + [((X >= 14), 'stone3'), ((X >= 14) & (z % 6 < 1), 'stone1')], 12)
A['Cascade'] = []

def cyclone():
    g = big('navy2', 'ice3', 'cream5', stud='ice5', ro=('cream4', 'ice2', 'cream5'), hw=62, h=122)
    for i, z in enumerate((52, 26, 0)):
        ell(g, 24, 9, z, 6, 6, 9, 'cream5', 2.4, 6); ell(g, 24, 9, z + 8, 5, 5, 6, 'cream4', 2.4, 6); bx(g, 24, 26, 10, 30, z, z + 2, 'wood3'); u, v = g.X - 24, g.Y - 28; r = np.hypot(u, v); th = np.arctan2(v, u); k = (r < 9) & (np.abs(g.Z - z - 3) < 1.1); g.put(k, ('aqua3', 'orange3', 'pink3')[i]); g.re(k & (FZ((th + r * .12 + PI) / math.tau * 10) % 2 == 0), 'cream5'); g.re(k & (r > 7.6), ('aqua4', 'orange4', 'pink4')[i]); g.put((r < 2.2) & (np.abs(g.Z - z - 4) < 1.1), 'gold4'); g.tags['W%d' % i] = (r < 9.5) & (g.Y > 18) & (g.m > 0) & (g.Z > z + 2) & (g.Z < z + 6)
    pads(g, 'navy2', 'ice3', 50); bx(g, 18, 30, 6, 40, -66, -28, 'cream4'); bx(g, 0, 30, 34, 42, -66, -28, 'cream4'); ell(g, 0, 22, -70, 30, 22, 22, 'cream4', 2.8, 4)
    for x, y, z, r in ((24, 14, -30, 10), (32, 24, -38, 12), (28, 38, -34, 11), (14, 44, -30, 10), (0, 46, -30, 10), (38, 10, -48, 11), (36, 26, -62, 13), (22, 40, -70, 14), (0, 42, -80, 14), (30, 12, -82, 13), (0, 14, -92, 12)): k = ell(g, x, y, z, r, r * .85, r, 'cream5', 2.4, 4); g.re(k & (g.Y < y - r * .45), 'ice4')
    for i in range(7):
        y0 = 46 + i * 10; R = 14 + i * i * .62 + i * 1.6; ox = 5 * math.sin(i * .9) * 0; q = np.hypot(g.X0 - ox, g.Z + 56 - 3 * math.sin(i)); a = np.arctan2(g.X0 - ox, g.Z + 56); w = (FZ((a + PI) / math.tau * 10 + g.Y * .12) % 2 == 0); k = (q < R + (g.Y - y0) * .3) & (g.Y >= y0) & (g.Y < y0 + 10) & (g.Y < 120); g.put(k, 'ice4' if i % 2 else 'ice3'); g.re(k & w, 'cream5'); g.re(k & (FZ((a + PI) / math.tau * 10 + g.Y * .12) % 5 == 4), 'ice2'); g.tags['R%d' % i] = k
    for i, (y, R, c) in enumerate(((70, 24, 'wood3'), (92, 36, 'leaf3'))): ell(g, R, y + 4, -50, 4, 4, 4, c, 3); g.tags['R%d' % ((y - 46) // 10)] |= (np.abs(g.X - R) < 5) & (np.abs(g.Y - y - 4) < 5) & (np.abs(g.Z + 50) < 5) & (g.m > 0)
    g.put((g.X < 12) & (g.Y >= 42) & (g.Y < 46) & (np.abs(g.Z + 56) < 12), 'cream5'); throat(g, ('navy2', 'ice2'), '*white', -26, 4); return fin(g, 'Cyclone')
def cyclone_belt(): return belt('Cyclone', 'ice4', 'ice5', 'ice4', lambda z, X: [(((z + X * 2) % 24 < 3), 'cream5'), (((z + X * 2 + 8) % 24 < 2), 'ice3')] + [((X >= 15), 'ice2')], 12)
A['Cyclone'] = [('Ring%d' % (i + 1), tag('R%d' % i), (0, 51 + i * 10, -56), 'spinY', (150, 130, 115, 100, 90, 80, 70)[i], 1, 0, False) for i in range(7)] + [('Pinwheel%d' % (i + 1), tag('W%d' % i), (24, 28, z + 3), 'spinZ', 180, 1, 0, True) for i, z in enumerate((52, 26, 0))]

def inferno():
    g = big('black0', 'black1', 'red2', stud='*lava', ro=('red2', 'black1', '*lava'), hw=58, h=124)
    for i, z in enumerate((54, 32, 10, -12)):
        k = (octy_(g, 24, z) < 6) & (g.Y >= 6) & (g.Y < 16 + i * 2); g.put(k, 'black2'); g.re(k & (FZ(g.Y) % 6 < 2), 'black3'); bx(g, 17 + 1, 30, 16 + i * 2, 19 + i * 2, z - 6, z + 6, 'gold2'); M = np.zeros(g.m.shape, bool)
        for r, h, c in ((5, 10, '*lava'), (3.6, 15, 'orange4'), (2, 18, '*gold')): t = (g.Y - 19 - i * 2) / h; M |= g.put((np.hypot(g.X - 24 + 1.4 * np.sin(g.Y * .6), g.Z - z) < r * np.sqrt(np.clip(1 - t, 0, 1))) & (t >= 0) & (t < 1), c)
        g.tags['F%d' % i] = M; bx(g, 20, 28, 6, 8, z - 14, z - 6, '*lava')
    pads(g, 'black0', 'black1', 48); bx(g, 18, 34, 6, 48, -74, -28, 'black2'); bx(g, 0, 34, 36, 48, -74, -28, 'black2'); ell(g, 0, 26, -72, 32, 22, 18, 'black1', 3, 4); g.bricks(g.box(0, 34, 6, 48, -74, -28), 10, 8, ('black2', 'black3', 'black2', 'black1'), False); g.re(g.box(0, 34, 8, 46, -74, -28) & (g.Z > -30) & (((FZ(g.X * 3) + FZ(g.Y * 2)) % 23) < 2), '*lava'); bx(g, 0, 38, 48, 54, -78, -24, 'black3'); bx(g, 0, 40, 52, 56, -80, -22, 'gold2'); g.re(g.box(0, 40, 52, 56, -80, -22) & (FZ(g.X0 + 90) % 8 < 2), 'gold4')
    X, Y = Y2(g); front(g, (X + np.abs(Y - 42) < 6), '*lava', 2, 2, -60, -20)
    g.put((np.hypot(g.X0, g.Z + 52) < 32) & (g.Y >= 56) & (g.Y < 60), 'black2'); g.put((np.hypot(g.X0, g.Z + 52) < 28) & (g.Y >= 58) & (g.Y < 62), '*lava')
    def tongue(x, z, r, h, y0, c, bend=0, lit=None):
        t = (g.Y - y0) / h; R = r * np.where(t < .3, .75 + t / .3 * .25, np.sqrt(np.clip((1 - t) / .7, 0, 1)) ** 1.5); k = (t >= 0) & (t < 1) & (np.hypot(g.X0 - x - bend * np.sin(t * 5) * r * .35, g.Z - z) < R); g.put(k, c)
        if lit: g.re(k & (t > .05) & (np.hypot(g.X0 - x - bend * np.sin(t * 5) * r * .35, g.Z - z) < R - 1.5) & (t > .72), lit)
        return k
    FA, FB, FC = [np.zeros(g.m.shape, bool) for _ in range(3)]
    for j in range(7): th = j / 7 * math.tau; FA |= tongue(math.sin(th) * 22, -52 + math.cos(th) * 22, 9, 26 + j % 3 * 6, 60, 'red3', 1 if j % 2 else -1, 'orange3')
    for j in range(5): th = j / 5 * math.tau + .5; FB |= tongue(math.sin(th) * 12, -52 + math.cos(th) * 12, 9, 42 + j % 2 * 6, 60, 'orange3', 1 if j % 2 else -1, 'gold4')
    FC |= tongue(0, -52, 11, 60, 60, 'gold4', .8, '*gold'); g.tags['FlameC'] = FC; g.tags['FlameB'] = FB & ~FC; g.tags['FlameA'] = FA & ~FB & ~FC
    for y in (14, 28): bx(g, 34, 38, y, y + 6, -50, -40, '*lava')
    cryst(g, 42, -22, 6, 4, 20, 'black3', 2, 3); cryst(g, 46, -32, 4, 4, 14, '*lava', 2, 1); cryst(g, 36, -14, 4, 4, 12, 'black2', 1, 2); throat(g, ('red1', 'black1'), '*lava', -28, 4); return fin(g, 'Inferno')
def inferno_belt(): return belt('Inferno', 'black1', 'black1', 'black0', lambda z, X: [((z * 3 + X * 7) % 19 < 2, '*lava'), ((z * 5 + X * 3) % 29 == 0, '*gold')] + chev(z, X, 'orange3', 'red2', 18, 3, 11) + [((X >= 15), '*lava')], 9)
A['Inferno'] = [('FlameA', tag('FlameA'), (0, 60, -52), 'spinY', 30, 1, 0, False), ('FlameB', tag('FlameB'), (0, 60, -52), 'spinY', -45, 1, 0, False), ('FlameC', tag('FlameC'), (0, 60, -52), 'bob', .5, 6, 0, False)] + [('Brazier%d' % (i + 1), tag('F%d' % i), (24, 19 + i * 2, z), 'bob', .3, 7, i * 1.6, True) for i, z in enumerate((54, 32, 10, -12))]

def thunder():
    g = big('navy0', 'navy1', 'gold3', stud='*cyan', ro=('gold3', 'navy1', '*cyan'), hw=64, h=122)
    for i, z in enumerate((54, 34, 14, -6)):
        bx(g, 20, 28, 6, 10, z - 7, z + 7, 'navy2'); k = (octy_(g, 24, z) < 4) & (g.Y >= 10) & (g.Y < 26 + i * 2); g.put(k, 'iron2')
        for y in range(12, 25 + i * 2, 4): g.put((octy_(g, 24, z) < 5.6) & (g.Y >= y) & (g.Y < y + 2), 'orange3')
        ell(g, 24, 29 + i * 2, z, 5, 5, 5, 'iron5', 2.4); g.put((np.abs(g.Y - 29 - i * 2) < 1.1) & (octy_(g, 24, z) < 6), '*cyan')
    pads(g, 'navy0', 'navy1', 50); bx(g, 18, 32, 6, 46, -70, -28, 'navy2'); bx(g, 0, 32, 34, 46, -70, -28, 'navy2'); g.re(g.box(0, 32, 6, 46, -70, -28) & (FZ(g.Y) % 10 < 1), 'navy0'); bx(g, 0, 34, 44, 48, -72, -26, 'gold3'); ell(g, 0, 24, -72, 28, 20, 16, 'navy1', 3, 4); X, Y = Y2(g)
    def bolt(pts, w, z0, z1, c, e=None):
        d = np.full(X.shape, 99.)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]): L = (xb - xa) ** 2 + (yb - ya) ** 2; t = np.clip(((X - xa) * (xb - xa) + (Y - ya) * (yb - ya)) / L, 0, 1); d = np.minimum(d, np.hypot(X - xa - t * (xb - xa), Y - ya - t * (yb - ya)))
        k = (d[:, :, None] < w) & (g.Z >= z0) & (g.Z < z1); g.put(k, c); return k
    B1 = bolt(((44, 62), (54, 46), (43, 42), (54, 26), (44, 23), (50, 6)), 5, -44, -38, 'gold4'); B2 = bolt(((44, 62), (54, 46), (43, 42), (54, 26), (44, 23), (50, 6)), 2.4, -45, -37, '*gold'); bx(g, 44, 56, 4, 8, -48, -34, 'navy2')
    M = np.zeros(g.m.shape, bool)
    for x, y, z, r, c in ((0, 66, -56, 24, 'navy2'), (22, 64, -52, 20, 'navy2'), (42, 66, -50, 15, 'navy3'), (12, 80, -54, 19, 'navy3'), (0, 60, -34, 14, 'navy3'), (18, 60, -32, 12, 'navy3'), (32, 76, -60, 15, 'navy2'), (16, 64, -78, 19, 'navy1'), (36, 62, -72, 14, 'navy1'), (0, 88, -58, 15, 'purple3'), (52, 64, -56, 10, 'navy2'), (34, 58, -36, 11, 'navy2')): k = ell(g, x, y, z, r, r * .72, r, c, 2.4, 48); M |= k
    g.re(M & (g.Y < 55), 'navy1'); g.tags['Cloud'] = M & ~(B1 | B2) & (g.Y >= 56); bx(g, 20, 24, 10, 36, -28, -26, '*cyan')
    z1 = np.zeros(X.shape, bool)
    for (xa, ya), (xb, yb) in (((10, 92), (2, 74)), ((2, 74), (12, 76)), ((12, 76), (2, 56))): L = (xb - xa) ** 2 + (yb - ya) ** 2; t = np.clip(((g.X0[:, :, 0] - xa) * (xb - xa) + (Y - ya) * (yb - ya)) / L, 0, 1); z1 |= np.hypot(g.X0[:, :, 0] - xa - t * (xb - xa), Y - ya - t * (yb - ya)) < 2.8
    Z1 = front(g, z1, '*gold', 2, 2, -100, -14, flat=False); g.tags['Cloud'] |= Z1; front(g, (X + np.abs(Y - 41) < 5), '*gold', 2, 2, -60, -25)
    throat(g, ('navy0', 'purple1'), '*cyan', -28, 4); return fin(g, 'Thunder')
def thunder_belt(): return belt('Thunder', 'navy1', 'navy1', 'navy0', lambda z, X: [((z + np.abs((X % 8) - 4) * 2) % 24 < 2, '*cyan')] + chev(z, X, 'gold4', '*gold', 24, 3, 10) + [((X >= 15), 'gold3')], 12)
A['Thunder'] = [('Cloud', tag('Cloud'), (0, 66, -56), 'bob', .2, 2, 0, False)]

FIFTH = [('Spring', 'Epic', spring), ('Summer', 'Epic', summer), ('Autumn', 'Epic', autumn), ('Winter', 'Epic', winter), ('Glacier', 'Legendary', glacier), ('Boulder', 'Legendary', boulder), ('Cascade', 'Legendary', cascade), ('Cyclone', 'Legendary', cyclone), ('Inferno', 'Mythic', inferno), ('Thunder', 'Mythic', thunder)]
