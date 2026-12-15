# Third wave: 20 more designs with their moving parts. Same grid rules: even cells, mirrored by |x|, belt lane |x| < 18 kept clear.
from ts_kit import *
from ts_more import steprail, throat, E
from ts_anim import box, cz, up, tag
A = {}
def bx(g, x0, x1, y0, y1, z0, z1, c): k = (g.X >= x0) & (g.X < x1) & (g.Y >= y0) & (g.Y < y1) & (g.Z >= z0) & (g.Z < z1); g.put(k, c); return k
def sup(g, cx, cy, cz_, rx, ry, rz, c, p=3.0, ymin=6): k = (np.abs((g.X - cx) / rx) ** p + np.abs((g.Y - cy) / ry) ** p + np.abs((g.Z - cz_) / rz) ** p <= 1) & (g.Y >= ymin); g.put(k, c); return k
def disc(g, cx, cy, r, z0, z1, c): k = (np.hypot(g.X - cx, g.Y - cy) < r) & (g.Z >= z0) & (g.Z < z1); g.put(k, c); return k
def wheelx(g, x0, x1, cy, z, r, c): k = (np.hypot(g.Y - cy, g.Z - z) < r) & (g.X >= x0) & (g.X < x1); g.put(k, c); return k
def eyes(g, x, y, z, w, h, iris, pupil='black0', slit=False):
    bx(g, x - w, x + w, y - h, y + h, z - 4, z, iris)
    if slit: bx(g, x - 1, x + 1, y - h, y + h, z - 2, z, pupil)
    else: bx(g, x - w + 2, x + 2, y - h, y + h - 2, z - 2, z, pupil); bx(g, x - w + 2, x - w + 4, y + h - 4, y + h - 2, z - 2, z, 'cream5')
def teeth(g, zs, x, y, L, w=2.1, dn=True, c='cream5'):
    for k, z in enumerate(zs): l = L[k % len(L)]; t = (y - g.Y) / l if dn else (g.Y - y) / l; g.put((np.abs(g.X - x) < w * (1 - t) + .4) & (np.abs(g.Z - z) < w * (1 - t) + .4) & (t >= 0) & (t < 1), c)
def fronteeth(g, z, y, xs, L, c='cream5'):
    for k, x in enumerate(xs): l = L[k % len(L)]; t = (y - g.Y) / l; g.put((np.abs(g.X - x) < 2.1 * (1 - t) + .4) & (g.Z >= z - 4) & (g.Z < z) & (t >= 0) & (t < 1), c)
def base(a, b, t, w=31, stud=None, b0='black0', ro=('iron3', 'black1', 'gold3'), hw=46, h=98, z0=-62): g = new(hw, h, z0); chassis(g, a, b, t, w, stud); bed(g, b0); roller(g, *ro); g.tags = {}; return g
def cheeks(g, c, x1=30, y1=38): return bx(g, 18, x1, 6, y1, -54, -26, c)

# ================================================================== COMMON
def haystack():
    g = base('wood2', 'gold2', 'gold3', stud='wood3', ro=('wood3', 'wood1', 'gold4'))
    for i, z in enumerate((56, 40, 24, 8, -8, -24)):
        k = bx(g, 20, 28, 6, 16 + (i % 2) * 4, z - 7, z + 7, 'gold3'); g.re(k & ((np.abs(g.Z - z - 4) < 1) | (np.abs(g.Z - z + 4) < 1)), 'wood3'); g.re(k & ((FZ(g.X) * 3 + FZ(g.Y) * 5 + FZ(g.Z)) % 7 == 0), 'gold4')
    for y0, w in ((6, 34), (18, 32), (30, 30), (42, 24), (54, 16), (64, 8)): k = (g.X < w) & (g.Y >= y0) & (g.Y < y0 + 12) & (g.Z >= -54 + (34 - w) // 4) & (g.Z < -28 - (34 - w) // 3); g.put(k, 'gold3' if (y0 // 6) % 2 else 'gold2'); g.re(k & ((FZ(g.X0 + 60) * 5 + FZ(g.Y) * 3 + FZ(g.Z + 70)) % 9 == 0), 'gold4')
    throat(g, ('wood1', 'wood2'), None, -26, 4); p = bx(g, -2, 2, 70, 82, -42, -38, 'wood3'); fk = (g.Z >= -42) & (g.Z < -38) & (((g.X < 8) & (g.Y >= 80) & (g.Y < 84)) | (((g.X < 2) | ((g.X >= 6) & (g.X < 8))) & (g.Y >= 84) & (g.Y < 96))); g.put(fk, 'iron4'); g.tags['Fork'] = (g.X < 8) & (g.Y >= 72) & (np.abs(g.Z + 40) < 4); return fin(g, 'Haystack')
def haystack_belt(): return belt('Haystack', 'wood3', 'gold2', 'wood1', lambda z, X: [((z * 5 + X * 3) % 12 < 2, 'gold4')] + chev(z, X, 'cream5', None, 24, 3, 9), 6)
A['Haystack'] = [('Fork', tag('Fork'), (0, 72, -40), 'rockZ', 10, 5, 0, False)]
def picnic():
    g = base('leaf1', 'leaf2', 'leaf3', stud='cream5', ro=('red3', 'cream5', 'red3'))
    for i, z in enumerate((58, 42, 26, 10, -6, -22)):
        if i % 2: k = sup(g, 24, 12, z, 6, 7, 6, 'red3', 2.4); g.re(k & (g.Y > 15), 'red4'); bx(g, 22, 26, 18, 22, z - 2, z + 2, 'leaf2')
        else: k = bx(g, 19, 29, 6, 14, z - 6, z + 6, 'sand3'); g.re(k & ((FZ(g.Z + 60) // 2 + FZ(g.Y) // 2) % 2 == 0), 'sand2'); bx(g, 19, 29, 14, 16, z - 6, z + 6, 'cream5'); bx(g, 19, 29, 14, 16, z - 2, z + 2, 'red3')
    p = bx(g, 22, 26, 6, 52, -42, -38, 'cream4'); q = np.hypot(g.X0, g.Z + 40); th = np.arctan2(g.Z + 40, g.X0)
    for k in range(7): r = 38 - k * 5; m = (np.hypot(g.X0, (g.Z + 40) * 1.6) < r) & (g.Y >= 50 + k * 3) & (g.Y < 53 + k * 3 + 1); g.put(m, 'red3'); g.re(m & (FZ((th + PI) / math.tau * 12) % 2 == 0), 'cream5')
    bx(g, 0, 2, 70, 78, -42, -38, 'gold3'); rim = (np.hypot(g.X0, (g.Z + 40) * 1.6) < 38) & (np.hypot(g.X0, (g.Z + 40) * 1.6) > 34) & (g.Y >= 46) & (g.Y < 50) & (FZ((th + PI) / math.tau * 24) % 2 == 0); g.put(rim, 'cream5'); back(g, 'leaf2', -52, 22, 20); k = bx(g, 0, 22, 6, 18, -52, -46, 'leaf3'); g.re(k & ((E(g.X) + E(g.Y)) % 5 == 0), 'pink4'); return fin(g, 'Picnic')
def picnic_belt(): return belt('Picnic', 'cream4', 'cream4', 'cream4', lambda z, X: [((z // 6) % 2 == 0, 'pink4'), ((X // 6) % 2 == 0, 'pink4'), (((z // 6) % 2 == 0) & ((X // 6) % 2 == 0), 'red3')], 12)
A['Picnic'] = [('Parasol', lambda g: (g.Y >= 46) & (g.Z < 0), (0, 46, -40), 'spinY', 25, 1, 0, False)] + [('Apple%d' % (k + 1), box(16, 32, 6, 24, z - 8, z + 8), (24, 6, z), 'bob', .4, 6, k * 2, True) for k, z in enumerate((42, 10, -22))]
def sandcastle():
    g = base('sand2', 'sand3', 'sand4', stud='aqua4', ro=('aqua3', 'sand2', 'red3')); w, h = steprail(g, 'sand3', 'sand4', 10, 2, 26); g.re(w & ((FZ(g.Z) + 60) % 8 < 1), 'sand2')
    for z in (56, 20): k = (octy(g, 23, z) < 7) & (g.Y >= 6) & (g.Y < 24); g.put(k, 'sand3'); g.put((octy(g, 23, z) < 8) & (g.Y >= 20) & (g.Y < 24), 'sand4'); g.put((octy(g, 23, z) < 8) & (g.Y >= 24) & (g.Y < 28) & ((FZ(g.X / 4) + FZ(g.Z / 4)) % 2 == 0), 'sand4')
    for x, H, r in ((28, 54, 9), (0, 66, 12)):
        o = octy(g, x, -42); k = (o < r) & (g.Y >= 6) & (g.Y < H); g.put(k, 'sand3'); g.re(k & (E(g.Y) % 6 == 0), 'sand2'); g.put((o < r + 2) & (g.Y >= H - 4) & (g.Y < H), 'sand4'); g.put((o < r + 2) & (o > r - 3) & (g.Y >= H) & (g.Y < H + 4) & ((E(g.X0 + 60) + E(g.Z + 70)) % 4 < 2), 'sand4')
    bx(g, 0, 30, 34, 42, -50, -34, 'sand3'); throat(g, ('sand2', 'wood2'), None, -34, 3); bk = (octy(g, 38, 10) < 6 + (g.Y - 2) * .16) & (g.Y >= 2) & (g.Y < 16); g.put(bk, 'red3'); g.re(bk & (g.Y >= 13), 'red4'); g.put((octy(g, 38, 10) < 6) & (g.Y >= 14) & (g.Y < 18), 'sand4'); st = np.hypot(g.X0, g.Y - 74); a = np.arctan2(g.X0, g.Y - 74); s = (st < 4 + 6 * np.abs(np.cos(a * 2.5)) ** 2) & (np.abs(g.Z + 42) < 2.1); g.put(s, 'pink4'); g.put((st < 3) & (np.abs(g.Z + 42) < 2.1), 'gold4'); bx(g, 0, 2, 66, 70, -44, -40, 'wood3'); return fin(g, 'Sandcastle')
def sandcastle_belt(): return belt('Sandcastle', 'sand3', 'sand4', 'sand2', lambda z, X: [((z + E(3 * np.sin(X * .7))) % 12 < 1, 'cream5')] + chev(z, X, 'aqua4', None, 24, 3, 9), 6)
A['Sandcastle'] = [('Star', lambda g: (g.Y >= 70) & (g.X < 14) & (np.abs(g.Z + 42) < 4), (0, 74, -42), 'spinY', 90, 1, 0, False), ('Bucket', lambda g: (g.X >= 30) & (g.Z > 0) & (g.Z < 22) & (g.Y >= 2), (38, 2, 10), 'bob', .4, 6, 0, True)]

# ================================================================== UNCOMMON
def campfire():
    g = base('leaf0', 'wood1', 'leaf2', stud='stone4', ro=('wood3', 'wood1', 'sand4'))
    for z in (52, 28, 4, -20): k = (g.X >= 18) & (g.X < 30) & (g.Y >= 6) & (g.Y < 14) & (np.hypot(g.Y - 10, g.X - 24) < 5) & (np.abs(g.Z - z) < 10); g.put(k, 'wood3'); g.re(k & (np.abs(g.Z - z) > 8), 'sand4'); g.re(k & (E(g.Y) % 2 == 0) & (np.abs(g.Z - z) < 8), 'wood2')
    for z in (64, 40, 16, -8):
        for q in range(3): g.put((octy(g, 34, z - 8) < 8 - q * 2.2) & (g.Y >= 6 + q * 8) & (g.Y < 12 + q * 8), 'leaf%d' % (2 + q % 2))
        bx(g, 33, 35, 2, 8, z - 9, z - 7, 'wood2')
    t = (g.Y - 6) / 58; tent = (t >= 0) & (t < 1) & (g.X < 36 * (1 - t)) & (g.Z >= -56) & (g.Z < -26); g.put(tent, 'red3'); g.re(tent & (E(g.Z) % 5 == 0), 'red2'); g.re(tent & (g.X > 36 * (1 - t) - 4) & (g.Z > -30), 'cream5'); op = (g.X < 20) & (g.Y < 34) & (g.Z > -52); g.cut(op & tent); throat(g, ('wood1', 'red1'), '*gold', -30, 2); bx(g, 0, 2, 60, 70, -58, -24, 'wood3');
    for s in (0,): bx(g, 34, 46, 6, 8, 20, 34, 'stone2'); q = np.hypot(g.X - 40, g.Z - 27); g.put((q < 7) & (g.Y >= 2) & (g.Y < 6), 'stone3'); g.put((q < 5) & (g.Y >= 4) & (g.Y < 6), 'wood1')
    for y, r, c in ((6, 4, '*lava'), (10, 3, '*gold'), (14, 2, '*gold')): bx(g, 40 - r, 40 + r, y, y + 4, 27 - r, 27 + r, c)
    return fin(g, 'Campfire')
def campfire_belt(): return belt('Campfire', 'wood2', 'wood3', 'wood1', lambda z, X: [(((z // 6) * 5 + X // 4) % 5 == 0, 'leaf2')] + chev(z, X, 'gold4', None, 24, 3, 9), 6)
A['Campfire'] = [('Flame', box(34, 46, 6, 20, 20, 34), (40, 6, 27), 'bob', .5, 9, 0, True)]
def pipeworks():
    g = base('iron1', 'iron2', 'leaf3', stud='iron5', ro=('iron4', 'iron2', 'red3'));
    def pipe(ax, a, b, r, l0, l1, c='leaf3'):
        U, V_, L = {'z': (g.X - a, g.Y - b, g.Z), 'y': (g.X - a, g.Z - b, g.Y), 'x': (g.Y - a, g.Z - b, g.X)}[ax]; q = np.hypot(U, V_); k = (q < r) & (L >= l0) & (L < l1); g.put(k, c); g.re(k & (U < -r * .3) & (V_ > 0), c[:-1] + '4'); f = (q < r + 2) & (((L >= l0) & (L < l0 + 4)) | ((L >= l1 - 4) & (L < l1))); g.put(f, c[:-1] + '2'); return k
    pipe('z', 24, 12, 6, -30, 30); pipe('z', 24, 12, 6, 36, 66); pipe('y', 24, 33, 6, 6, 26)
    for z in (33,): v = wheelx(g, 30, 34, 20, z, 8, 'red3'); g.cut((np.hypot(g.Y - 20, g.Z - z) < 5.5) & (np.hypot(g.Y - 20, g.Z - z) > 2.2) & (g.X >= 30) & (g.X < 34) & (np.abs(np.sin(np.arctan2(g.Y - 20, g.Z - z) * 2)) > .45)); g.tags['Valve'] = (np.hypot(g.Y - 20, g.Z - z) < 8.5) & (g.X >= 30) & (g.X < 34)
    pipe('y', 28, -42, 10, 6, 62); pipe('x', 58, -42, 8, 0, 34, 'iron4'); pipe('y', 28, -42, 10, 50, 74); q = np.hypot(g.X, g.Y - 56); d = disc(g, 0, 56, 13, -36, -30, 'gold3'); disc(g, 0, 56, 11, -32, -29, 'cream5'); th = np.arctan2(g.X0, g.Y - 56); tk = (q > 7) & (q < 10) & (g.Z >= -30) & (g.Z < -28) & (np.abs(((th / (PI / 6) + .5) % 1) - .5) < .2) & (np.abs(th) < 2.2); g.put(tk, 'black0'); nd = (np.abs(g.X0) < 1.2) & (g.Y >= 54) & (g.Y < 65) & (g.Z >= -28) & (g.Z < -26); g.put(nd, 'red3'); g.tags['Needle'] = nd; bx(g, 0, 24, 6, 44, -52, -48, 'iron2'); throat(g, ('iron1', 'leaf1'), '*lime', -36, 3)
    for x in (28,): s = sup(g, x, 82, -42, 8, 6, 8, 'cream5', 2.4); g.tags['Steam'] = s
    return fin(g, 'Pipeworks')
def pipeworks_belt(): return belt('Pipeworks', 'iron2', 'iron3', 'iron1', lambda z, X: [((np.hypot((X % 8) - 4, (z % 8) - 4) < 1.4), 'iron1')] + chev(z, X, '*lime', 'leaf1', 24, 3, 9), 8)
A['Pipeworks'] = [('Valve', tag('Valve'), (32, 20, 33), 'spinX', 120, 1, 0, True), ('Needle', tag('Needle'), (0, 56, -27), 'rockZ', 55, 4, 0, False), ('Steam', tag('Steam'), (28, 76, -42), 'bob', .8, 3, 0, True)]
def cactus():
    g = base('sand1', 'sand2', 'sand3', stud='leaf3', ro=('sand4', 'red2', 'leaf3')); w, h = steprail(g, 'sand3', 'red3', 8, 2, 30); g.re(w & (E(g.Y) % 3 == 0), 'red2')
    for i, z in enumerate((54, 26, -2)):
        q = octy(g, 23, z); k = (q < 4.4) & (g.Y >= 6) & (g.Y < 28 + i * 3); g.put(k, 'leaf3'); g.re(k & (E(g.X + g.Z) % 2 == 0), 'leaf2'); sup(g, 23, 30 + i * 3, z, 4, 3, 4, 'pink4', 2.4)
    k = (octy(g, 30, -42) < 9) & (g.Y >= 6) & (g.Y < 58); g.put(k, 'leaf3'); sup(g, 30, 58, -42, 9, 9, 9, 'leaf3', 2.4); kk = (np.hypot(g.X, np.maximum(0, g.Y - 48)) < 34) & (np.hypot(g.X, np.maximum(0, g.Y - 48)) > 20) & (g.Y >= 40) & (np.abs(g.Z + 42) < 9); g.put(kk, 'leaf3'); al = g.shell((g.Z < -30) & (g.Y >= 6)) & (g.m > 0); lf = (g.m == g.slot('leaf3')) & (g.Z < -30); g.re(lf & (E(g.X * 1.0) % 3 == 0), 'leaf2'); g.re(lf & (E(g.X) % 3 == 1) & (E(g.Y) % 4 == 0), 'cream5')
    fl = np.hypot(g.X0, g.Y - 80); a = np.arctan2(g.X0, g.Y - 80); pet = (fl < 6 + 5 * np.abs(np.cos(a * 3))) & (g.Z >= -38) & (g.Z < -34); g.put(pet, 'pink3'); g.put((fl < 4) & (g.Z >= -36) & (g.Z < -32), 'gold4'); g.tags['Flower'] = (fl < 12) & (g.Z >= -38) & (g.Z < -30) & (g.Y >= 68); bx(g, 14, 18, 58, 64, -34, -32, 'black0'); arm = (g.X >= 36) & (g.X < 46) & (g.Y >= 30) & (g.Y < 36) & (np.abs(g.Z + 42) < 4) | ((g.X >= 40) & (g.X < 46) & (g.Y >= 30) & (g.Y < 52) & (np.abs(g.Z + 42) < 4)); g.put(arm, 'leaf3'); g.tags['Arm'] = arm & (g.X >= 40); throat(g, ('red1', 'sand2'), None, -32, 3); return fin(g, 'Cactus')
def cactus_belt(): return belt('Cactus', 'sand2', 'sand3', 'red2', lambda z, X: [(((z + X) % 16 < 2) & (X > 4), 'red3')] + chev(z, X, 'leaf3', 'leaf1', 24, 3, 8), 8)
A['Cactus'] = [('Flower', tag('Flower'), (0, 80, -36), 'spinZ', 60, 1, 0, False), ('Arm', tag('Arm'), (43, 30, -42), 'rockZ', 8, 5, 0, True)]
def arcade():
    g = base('black0', 'purple1', 'mag' if False else 'pink3', stud='*cyan', ro=('purple3', '*mag', 'gold4')); w, h = steprail(g, 'purple2', 'pink3', 10, 2, 30); g.re(w & (((FZ(g.Z) + 60) // 6 + FZ(g.Y) // 4) % 2 == 0), 'purple1')
    for i, z in enumerate((56, 40, 24, 8, -8)): o = octy(g, 23, z); c = ('red3', 'gold3', 'leaf3', 'aqua3', 'pink3')[i]; yy = int(h[0, 0, 0]) if False else 16; b = (o < 4.4) & (g.Y >= 10) & (g.Y < 20 + i); g.put(b, c); g.re(b & (g.Y >= 18 + i), c[:-1] + '4')
    c = bx(g, 18, 28, 6, 80, -54, -28, 'purple2'); g.re(c & (g.X >= 26) & (np.abs((g.Y - 40) - (g.Z + 41) * 2) < 8), 'pink3'); g.re(c & (g.X >= 26) & (np.abs((g.Y - 40) - (g.Z + 41) * 2 - 16) < 4), 'gold3'); bx(g, 0, 28, 38, 46, -54, -24, 'black2'); bx(g, 0, 20, 46, 66, -46, -40, 'black0'); sc = (g.X < 18) & (g.Y >= 47) & (g.Y < 65) & (g.Z >= -42) & (g.Z < -39)
    inv = [0b0010000100, 0b0001001000, 0b0011111100, 0b0110110110, 0b1111111111, 0b1011111101, 0b1010000101, 0b0001101100]
    for r, bits in enumerate(inv):
        for cc in range(10):
            if bits >> cc & 1: g.put((FZ((g.X0 + 15) / 3) == cc) & (FZ((64 - g.Y) / 2) == r) & (g.Z >= -42) & (g.Z < -38), '*lime')
    bx(g, 0, 28, 66, 70, -54, -26, 'purple3'); m = bx(g, 0, 28, 70, 82, -50, -28, 'gold3'); g.re(m & (g.Z > -30) & (g.X < 24) & (g.Y > 71) & (g.Y < 81), '*mag'); g.put((g.X < 22) & (g.Y > 73) & (g.Y < 79) & (g.Z >= -30) & (g.Z < -27) & (E(g.X) % 3 < 2), '*gold'); bx(g, 10, 14, 46, 54, -32, -28, 'iron4'); sup(g, 12, 56, -30, 4, 4, 4, 'red3', 2.2); g.tags['Stick'] = (g.X >= 8) & (g.X < 16) & (g.Y >= 46) & (g.Y < 62) & (g.Z >= -36) & (g.Z < -24); throat(g, ('black1', 'purple1'), '*cyan', -30, 3); return fin(g, 'Arcade')
def arcade_belt(): return belt('Arcade', 'black1', 'black1', 'black0', lambda z, X: [((X < 3) & (z % 12 >= 4) & (z % 12 < 8), '*gold'), ((X >= 9) & (X < 11), 'ice2'), ((X >= 13) & (X < 15), 'ice2')] + chev(z, X, '*mag', None, 36, 3, 8), 12)
A['Arcade'] = [('Stick', tag('Stick'), (12, 46, -30), 'rockZ', 22, 6, 0, True), ('Marquee', lambda g: (g.Y >= 70) & (g.X < 30) & (g.Z < -20), (0, 70, -40), 'bob', .3, 7, 0, False)]

# ================================================================== RARE
def panda():
    g = base('leaf1', 'leaf2', 'cream5', stud='leaf4', ro=('leaf3', 'leaf1', 'cream5'))
    for i, z in enumerate(range(60, -30, -10)):
        H = (26, 20, 32, 24, 28)[i % 5]; k = (octy(g, 23, z) < 3) & (g.Y >= 6) & (g.Y < H); g.put(k, 'leaf3'); g.re(k & (FZ(g.Y) % 8 < 2), 'leaf4'); lf = (g.X >= 22) & (g.X < 32) & (np.abs(g.Z - z) < 2.1) & (np.abs(g.Y - H + 4 + (g.X - 22) * .4) < 1.6); g.put(lf, 'leaf4')
    bx(g, 22, 24, 12, 14, -28, 62, 'sand3'); cheeks(g, 'cream4'); sup(g, 0, 52, -42, 32, 24, 18, 'cream5', 3.4, 36); ear = (np.hypot(g.X - 26, g.Y - 74) < 10) & (np.abs(g.Z + 44) < 5); g.put(ear, 'black1'); g.put((np.hypot(g.X - 26, g.Y - 74) < 5) & (g.Z >= -40) & (g.Z < -38), 'pink3'); p = (np.hypot((g.X - 15) * .9, (g.Y - 56) * .8 - (g.X - 15) * -.3) < 8) & (g.Z > -34) & (g.m > 0); g.re(p, 'black1'); eyes(g, 14, 56, -22, 3, 4, 'cream5'); mz = sup(g, 0, 44, -24, 12, 7, 8, 'cream5', 2.6, 36); bx(g, 0, 5, 46, 50, -18, -14, 'black0'); throat(g, ('pink1', 'black1'), None, -26, 4); bx(g, 30, 42, 0, 14, -34, -20, 'black1'); bx(g, 32, 40, 0, 10, -20, -16, 'black2'); return fin(g, 'Panda')
def panda_belt(): return belt('Panda', 'leaf2', 'leaf3', 'leaf1', lambda z, X: [((np.hypot((X % 12) - 6, (z % 20) - 10) < 2.6), 'black1'), ((np.hypot((X % 12) - 6 - 3, (z % 20) - 6) < 1.5) | (np.hypot((X % 12) - 6 + 3, (z % 20) - 6) < 1.5) | (np.hypot((X % 12) - 6, (z % 20) - 5) < 1.5), 'black1')], 10)
A['Panda'] = [('Head', up(36, 0), (0, 36, -56), 'chomp', 10, 4, 0, False)]
def pirate():
    g = base('aqua2', 'wood2', 'gold3', stud='aqua4', ro=('wood3', 'gold2', 'gold4'), hw=46, h=104); z_ = FZ(g.Z); h = 14 + np.clip((10 - z_) // 10, 0, 4) * 4 + np.clip((z_ - 46) // 8, 0, 2) * 2; w = (g.X >= 20) & (g.X < 28) & (g.Z >= -54) & (g.Z < 66) & (g.Y >= 6) & (g.Y < h); g.put(w, 'wood3'); g.re(w & (FZ(g.Y) % 6 < 1), 'wood1'); g.put((g.X >= 18) & (g.X < 30) & (g.Z >= -54) & (g.Z < 66) & (g.Y >= h) & (g.Y < h + 2), 'gold3')
    for z in (44, 18): bx(g, 26, 30, 8, 16, z - 5, z + 5, 'black0'); cn = wheelx(g, 26, 36, 12, z, 3, 'iron2'); g.put((np.hypot(g.Y - 12, g.Z - z) < 4) & (g.X >= 34) & (g.X < 38), 'iron1'); g.tags['Cannon%d' % z] = (np.hypot(g.Y - 12, g.Z - z) < 4.5) & (g.X >= 28) & (g.X < 40)
    bx(g, 0, 30, 34, 38, -56, -28, 'wood3'); k = bx(g, 18, 30, 6, 36, -56, -30, 'wood2'); g.re(k & (FZ(g.Y) % 6 < 1), 'wood1'); w2 = bx(g, 8, 18, 36, 52, -54, -50, 'wood2'); m = bx(g, 0, 2, 38, 96, -46, -42, 'wood3'); bx(g, 0, 26, 86, 88, -46, -42, 'wood3'); sl = (g.X < 24 - np.abs(g.Y - 68) * .12) & (g.Y >= 50) & (g.Y < 86) & (g.Z >= -42 + 0) & (g.Z < -40 + 2 * np.cos((g.Y - 68) / 18 * 1.5)); g.put(sl, 'cream4'); g.re(sl & (FZ((g.X0 + 60) / 8) % 2 == 0), 'red3'); g.tags['Sail'] = sl
    q = np.hypot(g.X, g.Z + 44); nest = (octy(g, 0, -44) < 7) & (g.Y >= 88) & (g.Y < 94); g.put(nest, 'wood2'); g.put(nest & (g.Y >= 92), 'gold3')
    cb = (np.abs(g.X - 25) < 4) & (np.abs(g.Z + 34) < 4) & (g.Y >= 40) & (g.Y < 50); bx(g, 24, 26, 36, 42, -35, -33, 'iron2'); bx(g, 22, 28, 40, 48, -38, -30, 'gold3'); bx(g, 22, 28, 42, 46, -38, -30, '*gold'); throat(g, ('wood1', 'wood2'), '*gold', -32, 3); return fin(g, 'Pirate')
def pirate_belt(): return belt('Pirate', 'wood3', 'wood3', 'wood1', lambda z, X: [((X % 6 == 5), 'wood1'), (((z + (X // 6) * 8) % 24 == 0), 'wood1'), (((z + (X // 6) * 8) % 24 == 2) & (X % 6 == 2), 'iron2')] + chev(z, X, 'gold4', None, 24, 3, 9), 24)
A['Pirate'] = [('Cannon%d' % (k + 1), tag('Cannon%d' % z), (28, 12, z), 'rockZ', 8, 5, k * 2, True) for k, z in enumerate((44, 18))] + [('Sail', tag('Sail'), (0, 86, -41), 'rockX', 5, 2.4, 0, False)]
def popcorn():
    g = base('red2', 'cream4', 'red3', stud='gold4', ro=('red3', 'cream5', 'gold4')); g.re(g.box(30, 31, 2, 5, -49, 73) & (((FZ(g.Z) + 60) // 4) % 2 == 0), 'red3'); w = bx(g, 20, 26, 6, 14, -30, 66, 'cream5'); g.re(w & (((FZ(g.Z) + 60) // 6) % 2 == 0), 'red3')
    for i in range(12): z = 62 - i * 8; y = 16 + (i * 5 % 3) * 2; k = sup(g, 23 + (i % 3 - 1), y, z, 4, 4, 4, 'cream5', 2.4); g.re(k & (g.Y < y - 1), 'gold4')
    t = (g.Y - 6) / 46; k = (g.X >= 18) & (g.X < 26 + t * 8) & (g.Y >= 6) & (g.Y < 52) & (g.Z >= -54 - t * 2) & (g.Z < -30 + t * 4); fr = (g.X < 26 + t * 8) & (g.Y >= 34) & (g.Y < 52) & (g.Z >= -54) & (g.Z < -30 + t * 4); g.put(k | fr, 'cream5'); g.re((k | fr) & (FZ((g.X0 + 60) / 6) % 2 == 0), 'red3'); g.put((g.X < 36) & (g.Y >= 50) & (g.Y < 54) & (g.Z >= -56) & (g.Z < -26), 'red3'); d = (np.abs(g.X) + np.abs(g.Y - 43) < 8) & (g.Z > -27) & (g.Z < -24); g.put(d, 'gold4')
    pop = np.zeros(g.m.shape, bool)
    for i in range(22): a = i * 2.39996; r = 3 + 26 * math.sqrt(i / 22); x, z = math.cos(a) * r, -41 + math.sin(a) * r * .42; y = 72 - r * .55; m = (np.abs((g.X0 - x) / 7) ** 2.4 + np.abs((g.Y - y) / 7) ** 2.4 + np.abs((g.Z - z) / 6) ** 2.4 <= 1) & (g.Y >= 54); g.put(m, 'cream5' if i % 3 else 'cream4'); pop |= m
    g.re(pop & ((E(g.X0 + 80) * 3 + E(g.Y) * 5 + E(g.Z + 80)) % 9 == 0), 'gold4'); g.tags['Pop'] = pop
    for i, (x, y, z) in enumerate(((30, 78, -30), (36, 68, -44))): sup(g, x, y, z, 3.4, 3.4, 3.4, 'cream5', 2.4)
    g.tags['Kernel'] = (g.X >= 26) & (g.Y >= 60) & ~pop & (g.Z < -24); throat(g, ('red1', 'red2'), '*gold', -30, 3); return fin(g, 'Popcorn')
def popcorn_belt(): return belt('Popcorn', 'cream4', 'cream4', 'cream4', lambda z, X: [(((X // 4) % 2 == 0), 'red3')] + chev(z, X, 'gold4', 'wood2', 24, 3, 10), 24)
A['Popcorn'] = [('Pop', tag('Pop'), (0, 54, -41), 'bob', .6, 7, 0, False), ('Kernel', tag('Kernel'), (33, 72, -37), 'bob', 2.2, 4, 0, True)]
def jelly():
    g = base('purple1', 'purple2', 'leaf3', stud='*lime', ro=('leaf3', 'purple1', 'leaf4'))
    for i, z in enumerate((56, 38, 20, 2, -16)): r = 7 + (i % 2) * 1.4; k = sup(g, 24, 10, z, r, 8 + i % 2 * 2, r, ('leaf3', 'aqua3', 'pink3')[i % 3], 2.6); g.re(k & (g.Y > 13), ('leaf4', 'aqua4', 'pink4')[i % 3]); bx(g, 19, 21, 10, 13, z + 2, z + 4, 'black0') if False else None; g.put(k & (g.X > 28) & (np.abs(np.abs(g.Z - z) - 3) < 1) & (np.abs(g.Y - 12) < 1.2), 'black0')
    b = sup(g, 0, 38, -42, 34, 36, 18, 'leaf3', 2.8); g.re(b & (g.Y > 60), 'leaf4'); g.re(b & (g.Y < 14), 'leaf2'); g.re(b & (np.hypot(g.X0 + 16, g.Y - 64) < 5), 'cream5'); g.re(b & ((E(g.X0 + 80) * 7 + E(g.Y) * 3) % 23 == 0) & (g.Y < 56), 'leaf4'); eyes(g, 14, 54, -24, 5, 5, 'cream5'); dr = (g.X >= 22) & (g.X < 32) & (g.Z > -30) & (g.Y < 34 - (E(g.X) % 3) * 4) & (g.Y >= 6) & (g.Z < -24); g.put(dr, 'leaf3'); cr = (np.hypot(g.X0, g.Z + 42) < 11) & (g.Y >= 72) & (g.Y < 78 + 4 * (E(g.X0 + g.Z + 80) % 2)); g.put(cr, 'gold3'); g.put((np.hypot(g.X0, g.Z + 42) < 11) & (g.Y >= 72) & (g.Y < 74), 'gold4'); g.tags['Crown'] = cr; throat(g, ('leaf1', 'leaf2'), '*lime', -26, 4); return fin(g, 'Jelly')
def jelly_belt(): return belt('Jelly', 'leaf2', 'leaf3', 'leaf2', lambda z, X: [((np.hypot((X % 9) - 4, (z % 18) - 9) < 2.4), 'leaf4')] + chev(z, X, '*lime', None, 18, 2, 10), 18)
A['Jelly'] = [('Top', lambda g: (g.Y >= 36) & (g.Z < 0), (0, 36, -58), 'chomp', 9, 5, 0, False)] + [('Blob%d' % (k + 1), box(14, 36, 6, 24, z - 9, z + 9), (24, 6, z), 'bob', .5, 6, k * 1.3, True) for k, z in enumerate((56, 38, 20, 2, -16))]

# ================================================================== EPIC
def dino():
    g = base('leaf0', 'sand2', 'sand4', stud='cream5', ro=('sand3', 'wood1', 'cream5'), h=100)
    for i, z in enumerate(range(58, -30, -14)):                    # rib fence
        for q in range(9): a = q / 8 * 2.3; x, y = 28 - 8 * math.sin(a), 6 + 22 * (q / 8) + i; bx(g, int(x // 2 * 2) - 2, int(x // 2 * 2) + 2, int(y // 2 * 2), int(y // 2 * 2) + 4, z - 2, z + 2, 'cream4' if q < 7 else 'cream5')
    bx(g, 26, 30, 6, 10, -30, 64, 'sand3'); cheeks(g, 'cream4', 32, 38); g.cut((np.hypot(g.Y - 24, g.Z + 40) < 7) & (g.X > 26)); sk = sup(g, 0, 56, -44, 30, 20, 16, 'cream4', 3.4, 36); t = np.clip((g.Z + 40) / 40, 0, 1); sn = (g.X < 24 - t * 8) & (g.Y >= 36) & (g.Y < 62 - t * 14) & (g.Z >= -44) & (g.Z < 0); g.put(sn, 'cream4'); g.re(sn & (g.Y > 58 - t * 14), 'cream5'); g.re((sk | sn) & (g.Y < 40), 'sand4'); so = (np.hypot(g.X - 22, g.Y - 58) < 20) & (np.hypot(g.Y - 58, g.Z + 34) < 7) & (g.X > 18); g.put(so & (g.m > 0), 'black0'); g.put((np.hypot(g.Y - 58, g.Z + 34) < 3.2) & (g.X > 18) & (g.X < 24 + 4) & (g.m > 0), '*lava'); bx(g, 4, 10, 46, 50, -2, 2, 'black0'); br = (g.X >= 14) & (g.X < 32) & (g.Y >= 64) & (g.Y < 68) & (g.Z > -46) & (g.Z < -24); g.put(br, 'cream5'); teeth(g, range(-34, 0, 6), 17, 36, (10, 7)); fronteeth(g, -1, 36, (3, 9, 14), (7, 9)); teeth(g, range(-30, -8, 6), 20, 16, (7, 5), 2, False); throat(g, ('wood1', 'red1'), None, -30, 4); return fin(g, 'Dino')
def dino_belt(): return belt('Dino', 'sand2', 'sand3', 'wood2', lambda z, X: [((np.hypot(X - 7, (z % 28) - 10) < 2.6) | ((np.abs(X - 7) < 1) & (z % 28 >= 12) & (z % 28 < 17)) | ((np.abs(X - 4) < 1) & (z % 28 >= 11) & (z % 28 < 15)) | ((np.abs(X - 10) < 1) & (z % 28 >= 11) & (z % 28 < 15)), 'wood1')], 14)
A['Dino'] = [('Head', up(36, 6), (0, 36, -58), 'chomp', 13, 4, 0, False)]
def spider():
    g = base('black0', 'black1', 'purple2', stud='*mag', ro=('purple2', 'black1', '*mag'), hw=50, h=96); web = (g.X >= 20) & (g.X < 24) & (g.Z >= -30) & (g.Z < 64) & (g.Y >= 6) & (g.Y < 22); u = (FZ(g.Z) + 60) % 24 - 12; v = FZ(g.Y) - 14; w = web & ((np.abs(np.abs(u) - np.abs(v) * 1.5) < 1.2) | (np.abs(np.hypot(u, v * 1.2) - 7) < .8) | (np.abs(v) == 8) | (np.abs(u) >= 11)); g.put(w, 'cream4')
    for z in (64, 40, 16, -8): bx(g, 19, 25, 6, 26, z - 3, z + 1, 'black2')
    bd = sup(g, 0, 60, -50, 28, 22, 12, 'black1', 2.6, 40); g.re(bd & (np.hypot(g.X0, g.Y - 66) < 10) & ((np.abs(g.X0) < np.abs(g.Y - 66) * .8 + 1)), 'red3'); hd = sup(g, 0, 46, -34, 20, 14, 12, 'black2', 2.6, 34)
    for x, y, r in ((5, 50, 3), (13, 50, 2), (6, 44, 2), (12, 44, 2)): bx(g, x - r, x + r, y - r, y + r, -26, -22, '*mag')
    fg = (g.X >= 6) & (g.X < 12) & (g.Z >= -26) & (g.Z < -20) & (g.Y >= 22) & (g.Y < 38); t = (36 - g.Y) / 14; g.put(fg & (np.abs(g.X - 9) < 3 * (1 - t) + 1), 'cream5'); g.tags['Fang'] = fg
    legs = [((20, 50, -44), (46, 84, -44), (48, 2, -56)), ((20, 46, -40), (48, 76, -30), (46, 2, -34)), ((18, 46, -36), (46, 66, -10), (42, 2, -8)), ((18, 44, -32), (40, 60, 12), (38, 2, 16))]
    for i, P_ in enumerate(legs):
        P0, P1, P2 = [np.array(p, float) for p in P_]; T_ = np.zeros(g.m.shape, bool)
        for q in range(34): t = q / 33; c = np.round(((1 - t) ** 2 * P0 + 2 * t * (1 - t) * P1 + t * t * P2) / 2) * 2; r = 3 if t < .5 else 2.1; d = (np.abs(g.X - c[0]) < r) & (np.abs(g.Y - c[1]) < r) & (np.abs(g.Z - c[2]) < r); g.put(d, 'purple2' if (q // 5) % 2 else 'black1'); T_ |= d
        g.tags['L%d' % i] = T_ & ~hd & ~bd
    bx(g, 18, 26, 6, 40, -54, -32, 'black1'); throat(g, ('black0', 'purple1'), '*mag', -30, 4); return fin(g, 'Spider')
def spider_belt(): return belt('Spider', 'black1', 'black1', 'black1', lambda z, X: [((np.abs(np.hypot(X, (z % 36) - 18) - 7) < .7) | (np.abs(np.hypot(X, (z % 36) - 18) - 14) < .7), 'cream4'), ((X == 0) | (np.abs(X - np.abs((z % 36) - 18)) < .6), 'cream4'), (np.hypot(X, (z % 36) - 18) < 2, '*mag')], 36)
A['Spider'] = [('Leg%d' % (i + 1), tag('L%d' % i), p, 'rockY', 7, 6, i * 1.6, True) for i, p in enumerate(((20, 50, -44), (20, 46, -40), (18, 46, -36), (18, 44, -32)))] + [('Fang', tag('Fang'), (9, 38, -23), 'rockZ', 12, 6, 0, True)]
def train():
    g = base('stone1', 'iron1', 'red3', stud='gold4', ro=('iron3', 'red2', 'gold4'), h=100); bx(g, 20, 26, 6, 10, -30, 66, 'wood2')
    W = (54, 34, 14, -6)
    for z in W: k = wheelx(g, 20, 26, 17, z, 9, 'red3'); q = np.hypot(g.Y - 17, g.Z - z); th = np.arctan2(g.Y - 17, g.Z - z); g.re(k & (q > 7), 'iron4'); g.re(k & (q < 7) & (np.abs(np.sin(th * 4)) < .5), 'gold3'); g.re(k & (q < 2.4), 'gold5')
    rod = bx(g, 26, 30, 16, 20, -8, 56, 'iron5'); g.tags['Rod'] = rod; cab = bx(g, 18, 32, 6, 44, -56, -32, 'navy2'); g.re(cab & (E(g.Y) % 9 == 0), 'gold3'); bo = (np.hypot(g.X, g.Y - 54) < 22) & (g.Z >= -56) & (g.Z < -28) & (g.Y >= 34); g.put(bo, 'navy2'); g.re(bo & (E(g.Z) % 7 == 0), 'gold3'); fc = (np.hypot(g.X, g.Y - 54) < 20) & (g.Z >= -28) & (g.Z < -24) & (g.Y >= 36); g.put(fc, 'iron2'); q = np.hypot(g.X, g.Y - 54); th = np.arctan2(g.X0, g.Y - 54); g.put((q < 20) & (q > 17) & (g.Z >= -26) & (g.Z < -22) & (g.Y >= 36), 'gold3'); lm = disc(g, 0, 54, 9, -26, -20, 'gold3'); disc(g, 0, 54, 7, -22, -19, '*gold'); rv = (np.abs(q - 14) < 1.5) & (g.Z >= -24) & (g.Z < -22) & (FZ((th + PI) / math.tau * 24) % 2 == 0) & (g.Y >= 36); g.put(rv, 'iron4')
    for y, r, c in ((74, 6, 'iron2'), (84, 8, 'red3'), (88, 10, 'gold3')): g.put((octy(g, 0, -38) < r) & (g.Y >= y) & (g.Y < y + (10 if y == 74 else 4)), c)
    g.put((octy(g, 0, -52) < 5) & (g.Y >= 74) & (g.Y < 80), 'gold3'); sm = sup(g, 0, 96, -38, 9, 5, 9, 'cream5', 2.4); g.tags['Smoke'] = sm; cw = (g.X >= 18) & (g.X < 34) & (g.Y >= 6) & (g.Y < 20 - (g.Z + 28)) & (g.Z >= -32) & (g.Z < -14) & (E(g.X) % 2 == 0); g.put(cw, 'red3'); throat(g, ('black1', 'iron1'), '*gold', -30, 3); return fin(g, 'Train')
def train_belt(): return belt('Train', 'stone2', 'stone2', 'stone1', lambda z, X: [((z % 12 < 5) & (X < 15), 'wood2'), ((X >= 9) & (X < 12), 'iron4')] + chev(z, X, 'gold4', None, 36, 3, 6), 12)
A['Train'] = [('Wheel%d' % (k + 1), (lambda g, z=z: (g.X >= 20) & (g.X < 26) & (np.hypot(g.Y - 17, g.Z - z) < 9.4) & (g.Y >= 10)), (23, 17, z), 'spinX', 240, 1, 0, True) for k, z in enumerate((54, 34, 14, -6))] + [('Rod', tag('Rod'), (28, 18, 24), 'bob', .9, 8, 0, True), ('Smoke', tag('Smoke'), (0, 92, -38), 'bob', 1.2, 3, 0, False)]
def samurai():
    g = base('black1', 'red2', 'gold3', stud='gold4', ro=('wood3', 'red2', 'gold4'), hw=50, h=104); w, h = steprail(g, 'wood2', 'black2', 12, 2, 30); g.re(w & ((FZ(g.Z) + 60) % 12 < 2), 'wood1'); pn = w & ((FZ(g.Z) + 60) % 12 >= 4) & ((FZ(g.Z) + 60) % 12 < 10) & (g.Y > 8) & (g.Y < h - 2); g.re(pn, 'cream4')
    for z in (60, 12): bx(g, 21, 25, 6, 30, z - 2, z + 2, 'wood1'); lt = sup(g, 23, 34, z, 5, 7, 5, 'red3', 2.6); g.re(lt & (E(g.Y) % 2 == 0), 'red4'); bx(g, 20, 26, 26, 28, z - 3, z + 3, 'black1'); bx(g, 20, 26, 40, 42, z - 3, z + 3, 'black1'); g.tags['Lantern%d' % z] = (np.abs(g.X - 23) < 6) & (np.abs(g.Z - z) < 6) & (g.Y >= 26) & (g.Y < 42)
    for q in range(5): k = bx(g, 18, 34 - q, 6 + q * 8, 14 + q * 8, -54, -30, 'black2'); g.re(k & (FZ(g.Y) % 8 < 2), 'gold3'); g.re(k & (FZ(g.Y) % 8 >= 2) & (((FZ(g.X) + FZ(g.Z) + 80) // 2) % 3 == 0), 'red3')
    fm = (g.X < 24) & (g.Y >= 36) & (g.Y < 64) & (g.Z >= -52) & (g.Z < -28); g.put(fm, 'black1'); bx(g, 0, 22, 36, 44, -30, -24, 'red3'); bx(g, 0, 3, 46, 52, -30, -22, 'red2'); fronteeth(g, -23, 38, (4, 10, 16), (5, 4)); bx(g, 6, 18, 52, 57, -30, -26, 'black0'); bx(g, 8, 16, 53, 56, -28, -25, '*gold'); bx(g, 0, 20, 57, 61, -30, -24, 'red3');
    for q in range(6): r = 30 - q * 4.4; m = (np.hypot(g.X, (g.Z + 42) * 1.4) < r) & (g.Y >= 62 + q * 3) & (g.Y < 66 + q * 3); g.put(m, 'black2' if q % 2 else 'red2'); g.re(m & (np.hypot(g.X, (g.Z + 42) * 1.4) > r - 2), 'gold3')
    cr = np.abs(np.hypot(g.X, g.Y - 92) - 22); horn = (np.hypot(g.X, g.Y - 92) < 23) & (np.hypot(g.X, (g.Y - 98)) > 19) & (g.Y < 96) & (g.Y >= 66) & (np.abs(g.Z + 26) < 2.1); g.put(horn, 'gold3'); g.re(horn & (g.Y > 86), 'gold5'); g.tags['Crest'] = horn; disc(g, 0, 70, 4.4, -28, -22, 'gold4'); flp = (g.X >= 28) & (g.X < 38) & (g.Y >= 44) & (g.Y < 64) & (g.Z >= -52) & (g.Z < -34); g.put(flp, 'red3'); g.re(flp & (E(g.Y) % 3 == 0), 'gold3'); throat(g, ('black0', 'red1'), '*lava', -30, 3); return fin(g, 'Samurai')
def samurai_belt(): return belt('Samurai', 'sand3', 'sand3', 'sand2', lambda z, X: [((X >= 13), 'black1'), ((X >= 13) & (z % 8 < 2), 'gold3'), ((z % 24 < 1), 'black1'), ((X % 6 == 5) & (X < 13), 'sand2')] + chev(z, X, 'red3', None, 24, 3, 9), 24)
A['Samurai'] = [('Lantern%d' % (k + 1), tag('Lantern%d' % z), (23, 42, z), 'rockX', 8, 3, k * 2, True) for k, z in enumerate((60, 12))] + [('Crest', tag('Crest'), (0, 70, -26), 'rockX', 5, 4, 0, False)]

# ================================================================== LEGENDARY
def lion():
    g = base('wood1', 'gold2', 'gold4', stud='red3', ro=('gold3', 'wood2', 'red3'), hw=52, h=104); w, h = steprail(g, 'gold3', 'red3', 12, 3, 30); g.re(w & (((FZ(g.Z) + 60) // 4 + FZ(g.Y) // 4) % 2 == 0), 'gold2')
    th = np.arctan2(g.X0, g.Y - 50); q = np.hypot(g.X0, g.Y - 50); mane = np.zeros(g.m.shape, bool)
    for s, (R0, R1, z0, z1, c, n, o) in enumerate(((20, 44, -54, -48, 'wood3', 16, 0), (18, 39, -48, -42, 'red2', 16, .5), (16, 34, -42, -36, 'wood3', 14, 0))):
        R = R1 - 9 * np.abs(((th / math.tau * n + o) % 1) - .5) * 2; m = (q < R) & (g.Z >= z0) & (g.Z < z1) & (g.Y >= 36); g.put(m, c); g.re(m & (np.abs(((th / math.tau * n + o) % 1) - .5) < .14), 'gold2'); mane |= m; m2 = (q < R) & (g.Z >= z0) & (g.Z < z1) & (g.Y >= 6) & (g.Y < 36) & (g.X >= 18); g.put(m2, c); g.re(m2 & (np.abs(((th / math.tau * n + o) % 1) - .5) < .14), 'gold2')
    cheeks(g, 'gold3', 28, 38); sup(g, 0, 54, -38, 24, 20, 14, 'gold3', 3.4, 36); mz = (g.X < 13) & (g.Y >= 36) & (g.Y < 50) & (g.Z > -30) & (g.Z < -10); g.put(mz, 'cream4'); g.re(mz & (g.X < 4) & (g.Y > 44), 'gold3'); bx(g, 0, 6, 46, 51, -14, -8, 'wood1'); g.re(mz & (E(g.X + g.Y) % 4 == 0) & (g.X > 6) & (g.Y < 46), 'wood2'); eyes(g, 14, 58, -22, 4, 3, '*gold', 'black0', True); bx(g, 8, 22, 62, 65, -30, -20, 'wood2'); er = (np.hypot(g.X - 22, g.Y - 74) < 7) & (np.abs(g.Z + 36) < 4); g.put(er, 'gold3'); g.put((np.hypot(g.X - 22, g.Y - 74) < 3.6) & (g.Z > -33) & (g.Z < -31), 'pink3'); teeth(g, (-14, -20, -26), 11, 36, (10, 6, 6)); throat(g, ('red1', 'red2'), None, -30, 4); return fin(g, 'Lion')
def lion_belt(): return belt('Lion', 'gold2', 'gold3', 'wood2', lambda z, X: [((X >= 13), 'red3'), ((np.abs((X % 8) - 4) + np.abs((z % 16) - 8) < 3) & (X < 13), 'wood2')] + chev(z, X, 'cream5', 'red2', 24, 3, 9), 8)
A['Lion'] = [('Head', lambda g: (g.Y >= 36) & (g.Z < 0) & (g.Z >= -36) & (g.X < 30), (0, 36, -38), 'chomp', 12, 4, 0, False)]
def golem():
    g = base('stone0', 'stone1', 'leaf2', stud='*cyan', ro=('stone3', 'stone1', '*cyan'), hw=52, h=100); w, h = steprail(g, 'stone2', 'leaf2', 12, 4, 28); g.bricks(w, 8, 4, ('stone2', 'stone1', 'stone3'), False); g.re(w & ((FZ(g.Z) + 60) % 16 == 8) & (np.abs(g.Y - 10) < 2.2), '*cyan')
    for q, (w_, y0, y1) in enumerate(((36, 36, 48), (34, 48, 62), (26, 62, 72))): k = (g.X < w_) & (g.Y >= y0) & (g.Y < y1) & (g.Z >= -56 + q * 2) & (g.Z < -28 - q * 2); g.put(k, 'stone%d' % (2 + q % 2)); g.bricks(k, 12, 8, ('stone2', 'stone3', 'stone2', 'stone1'), False)
    ck = bx(g, 18, 36, 6, 38, -56, -30, 'stone2'); g.bricks(ck, 10, 8, ('stone2', 'stone1', 'stone3', 'stone2'), False); bx(g, 0, 30, 56, 62, -32, -24, 'stone1'); bx(g, 0, 30, 60, 64, -34, -22, 'leaf2'); bx(g, 8, 20, 48, 55, -30, -27, 'black0'); bx(g, 10, 18, 49, 54, -29, -25, '*cyan'); bx(g, 0, 4, 42, 52, -30, -24, 'stone3'); gem_ = (np.abs(g.X) + np.abs(g.Y - 68) < 6) & (g.Z > -34) & (g.Z < -28); g.put(gem_, '*cyan'); fronteeth(g, -26, 38, (3, 9, 15), (6, 8), 'stone4')
    fist = bx(g, 34, 48, 2, 18, -22, -4, 'stone3'); g.bricks(fist, 8, 6, ('stone3', 'stone2', 'stone4'), False); bx(g, 36, 46, 18, 40, -22, -10, 'stone2'); bx(g, 34, 48, 22, 26, -24, -8, 'leaf2'); g.tags['Fist'] = (g.X >= 34) & (g.X < 50) & (g.Z >= -26) & (g.Z < 0) & (g.Y < 42) & (g.Y >= 2); g.put((g.X < 22) & (g.Y >= 72) & (g.Y < 74) & (g.Z >= -50) & (g.Z < -34), 'leaf3'); bx(g, 8, 10, 74, 82, -44, -42, 'leaf2'); sup(g, 9, 84, -43, 4, 4, 4, 'pink4', 2.4); throat(g, ('stone0', 'stone1'), '*cyan', -30, 3); return fin(g, 'Golem')
def golem_belt(): return belt('Golem', 'stone2', 'stone2', 'stone1', lambda z, X: [((z % 12 == 0) | (X == 6) | (X == 14), 'stone1'), (((z // 12) * 3 + X // 7) % 4 == 0, 'stone3')] + chev(z, X, '*cyan', None, 24, 3, 10), 12)
A['Golem'] = [('Head', up(38, 0, 40), (0, 38, -58), 'chomp', 8, 3.4, 0, False), ('Fist', tag('Fist'), (41, 40, -14), 'rockX', 7, 4, 0, True)]
def ufo():
    g = base('black1', 'iron2', 'purple3', stud='*lime', ro=('iron4', 'purple2', '*lime'), hw=52, h=104); w, h = steprail(g, 'iron4', 'purple3', 10, 2, 30); g.re(w & ((FZ(g.Z) + 60) % 10 < 5) & (np.abs(g.Y - 9) < 1.2), '*lime')
    for z in (50, 14): al = sup(g, 23, 24, z, 6, 7, 6, 'leaf3', 2.4, 14); bx(g, 20, 26, 14, 18, z - 3, z + 3, 'leaf2'); bx(g, 18, 22, 22, 28, z + 4, z + 8, 'black0'); bx(g, 24, 28, 22, 28, z + 4, z + 8, 'black0'); bx(g, 22, 24, 30, 36, z - 1, z + 1, 'leaf2'); bx(g, 21, 25, 36, 40, z - 2, z + 2, '*mag'); g.tags['Alien%d' % z] = (np.abs(g.X - 23) < 7) & (np.abs(g.Z - z) < 8) & (g.Y >= 14) & (g.Y < 42)
    for x in (24,):
        for y in range(6, 46, 2): r = 30 - (y - 6) * .25; m = (np.abs(g.X - r) < 3) & (g.Y >= y) & (g.Y < y + 2) & (np.abs(g.Z + 42) < 4); g.put(m, 'iron3')
    q = np.hypot(g.X0, (g.Z + 42) * 1.15); S0 = np.zeros(g.m.shape, bool); th = np.arctan2(g.Z + 42, g.X0)
    for y, r, c in ((46, 22, 'iron2'), (48, 34, 'iron3'), (50, 42, 'iron4'), (52, 46, 'purple3'), (54, 46, 'iron4'), (56, 40, 'iron5'), (58, 32, 'iron4')): m = (q < min(r, 46)) & (g.Y >= y) & (g.Y < y + 2) & (np.abs(g.Z + 42) < 20); g.put(m, c); S0 |= m
    li = (q > 42) & (q < 47) & (g.Y >= 52) & (g.Y < 54) & (FZ((th + PI) / math.tau * 24) % 2 == 0) & S0; g.put(li, '*lime'); dm = (np.hypot(np.hypot(g.X0, g.Z + 42), (g.Y - 60) * 1.1) < 18) & (g.Y >= 60); g.put(dm, 'aqua4'); g.re(dm & (g.X0 < -6) & (g.Y > 66), 'cream5'); g.re(dm & (g.Y < 62), 'iron5'); g.tags['Saucer'] = S0 | dm; bm = (g.Y >= 34) & (g.Y < 46) & (g.X < 18 - (g.Y - 34) * .5) & (np.abs(g.Z + 44) < 4); g.put(bm, '*lime'); back(g, 'black1', -52, 22, 34); tunnel_rings(g, -38, 2, ('purple1', 'black1'), '*lime', 18, 34, 2, 6); return fin(g, 'Ufo')
def ufo_belt(): return belt('Ufo', 'black1', 'black2', 'black0', lambda z, X: [((np.abs(np.hypot(X, (z % 24) - 12) - 8) < 1.2), '*lime'), ((X >= 14), 'iron4')] + chev(z, X, '*mag', None, 24, 2, 5), 12)
A['Ufo'] = [('Saucer', tag('Saucer'), (0, 46, -42), 'bob', .8, 2, 0, False)] + [('Alien%d' % (k + 1), tag('Alien%d' % z), (23, 14, z), 'rockZ', 9, 4, k * 2, True) for k, z in enumerate((50, 14))]

# ================================================================== MYTHIC + SECRET
def hydra():
    g = base('aqua0', 'aqua1', 'gold3', stud='*lime', ro=('aqua3', 'gold2', '*lime'), hw=54, h=112, z0=-66); w, h = steprail(g, 'aqua2', 'gold3', 12, 3, 28); g.scales(w, 6, 4, 'aqua1', 'aqua2', 'aqua4')
    def head(x, y, z, s, key):
        T_ = np.zeros(g.m.shape, bool); L = [(-10 * s, 10 * s, 0, 8 * s, -12 * s, 14 * s, 'aqua3'), (-10 * s, 10 * s, 8 * s, 20 * s, -14 * s, 4 * s, 'aqua3')]
        for x0, x1, y0, y1, z0, z1, c in L: m = (g.X0 - x >= x0) & (g.X0 - x < x1) & (g.Y - y >= y0) & (g.Y - y < y1) & (g.Z - z >= z0) & (g.Z - z < z1); g.put(m, c); T_ |= m
        for sx in (-1, 1):
            for (cx, cy, cz1, r, c, d) in ((6 * s * sx, 14 * s, 4 * s, 2, '*lime', 2),): m = (np.abs(g.X0 - x - cx) < 2.1) & (np.abs(g.Y - y - cy) < 2.1) & (g.Z - z >= cz1 - 2) & (g.Z - z < cz1 + d); g.put(m, c); T_ |= m
            t = (g.Y - y - 18 * s) / (12 * s); m = (t >= 0) & (t < 1) & (np.abs(g.X0 - x - sx * (7 * s + t * 4)) < 2.6 * (1 - t) + .6) & (np.abs(g.Z - z + 8 * s + t * 6) < 2.6 * (1 - t) + .8); g.put(m, 'gold3'); T_ |= m
            for k in range(3): t = (y - g.Y) / 5; m = (np.abs(g.X0 - x - sx * 7 * s) < 2 * (1 - t) + .3) & (np.abs(g.Z - z - 10 * s + k * 6) < 1.6) & (t >= 0) & (t < 1); g.put(m, 'cream5'); T_ |= m
        m = (np.abs(g.X0 - x) < 2.1) & (g.Y - y >= 20 * s) & (g.Y - y < 24 * s) & (g.Z - z >= -14 * s) & (g.Z - z < 0); g.put(m, 'gold3'); T_ |= m; m = T_ & (g.Y - y < 2); g.re(m, 'cream4'); g.re(T_ & (np.abs(g.X0 - x) > 10 * s - 1) & ((FZ(g.Y) + FZ(g.Z) + 80) % 6 < 2), 'aqua4'); g.tags[key] = g.tags.get(key, np.zeros(g.m.shape, bool)) | T_
    def neck(P, r):
        P0, P1, P2 = [np.array(p, float) for p in P]
        for q in range(24): t = q / 23; c = np.round(((1 - t) ** 2 * P0 + 2 * t * (1 - t) * P1 + t * t * P2) / 2) * 2; d = (np.maximum(np.abs(g.X - c[0]), np.abs(g.Y - c[1])) < r) & (np.abs(g.Z - c[2]) < r); g.put(d, 'aqua3' if (q // 3) % 2 else 'aqua2'); g.re(d & (g.Z > c[2] + r - 2), 'cream4')
    neck(((24, 6, -46), (46, 30, -52), (36, 56, -36)), 6); neck(((22, 8, -50), (20, 44, -58), (6, 72, -46)), 7); head(0, 72, -40, 1.2, 'HeadC'); head(36, 52, -32, 1.0, 'HeadS'); head(-36, 52, -32, 1.0, 'HeadS'); bx(g, 18, 32, 6, 30, -58, -36, 'aqua2'); g.scales(g.box(18, 32, 6, 30, -58, -36), 6, 6, 'aqua1', 'aqua3', 'aqua4'); bx(g, 0, 32, 34, 40, -58, -36, 'aqua2'); throat(g, ('aqua0', 'aqua1'), '*lime', -36, 3); return fin(g, 'Hydra')
def hydra_belt(): return belt('Hydra', 'aqua1', 'aqua2', 'aqua0', lambda z, X: [((np.hypot((X % 8) - 4, (z % 8) - 2) < 2.4), 'aqua3')] + chev(z, X, '*lime', 'gold3', 24, 3, 11), 8)
A['Hydra'] = [('HeadMid', tag('HeadC'), (0, 72, -54), 'rockX', 9, 3, 0, False), ('HeadSide', tag('HeadS'), (36, 52, -44), 'rockY', 13, 3.4, 1.2, True)]
def glitch():
    g = base('black0', 'black1', 'black3', stud='*white', ro=('black3', '*mag', '*cyan'), hw=54, h=112, z0=-66); sd = g.box(30, 31, 2, 5, -49, 73); g.re(sd & (((FZ(g.Z) * 7) % 13) < 2), '*cyan'); g.re(sd & (((FZ(g.Z) * 5) % 17) < 2), '*mag')
    for i in range(7):                                             # rail slabs shifted sideways in a fixed 3-step error pattern, RGB ghost edges
        z1 = 64 - i * 14; dx = (0, 2, -2, 0, 4, 0, -2)[i]; H = 14 + i * 2; k = bx(g, 20 + dx, 26 + dx, 6, H, z1 - 12, z1, 'black2'); g.re(k & ((g.Y >= H - 2)), 'cream5'); bx(g, 18 + dx, 20 + dx, 8, H - 2, z1 - 12, z1 - 2, '*cyan'); bx(g, 26 + dx, 28 + dx, 8, H - 2, z1 - 10, z1, '*mag'); g.re(k & (((FZ(g.Z) + 80) // 2 + FZ(g.Y) // 2) % 2 == 0) & (i % 3 == 1), 'pink3')
    for i, (y0, y1, w0, dx) in enumerate(((6, 14, 30, 0), (14, 22, 34, 2), (22, 28, 28, -2), (28, 36, 32, 0))): k = (g.X >= 18) & (g.X < w0 + dx) & (g.Y >= y0) & (g.Y < y1) & (g.Z >= -54) & (g.Z < -30); g.put(k, 'black2' if i % 2 else 'black1'); g.re(k & (g.Z > -32) & (g.X > w0 + dx - 4), '*cyan' if i % 2 else '*mag')
    mon = bx(g, 0, 34, 38, 78, -56, -30, 'black3'); bx(g, 0, 36, 36, 40, -58, -28, 'cream4'); bx(g, 0, 36, 76, 80, -58, -28, 'cream4'); bx(g, 32, 36, 36, 80, -58, -28, 'cream4'); sc = bx(g, 0, 30, 42, 74, -32, -28, 'navy2'); g.re(sc & (E(g.Y) % 2 == 0), 'navy3')
    face = ["..##....##..", "..##....##..", "..##....##..", "............", "............", "....####....", "...##..##...", "..##....##.."]
    for r, row in enumerate(face):
        sh = (0, 0, 2, 0, -2, 0, 2, 0)[r]
        for cc, ch in enumerate(row):
            if ch == '#':
                for dx, c in ((-2, '*mag'), (2, '*cyan'), (0, '*white')): g.put((FZ((g.X0 + 24 - sh - dx) / 4) == cc) & (FZ((72 - g.Y) / 3.5) == r) & (g.Z >= -30) & (g.Z < -26) & (g.Y >= 43), c)
    for i, (x, y, z, s, c) in enumerate(((40, 84, -44, 4, '*cyan'), (46, 72, -36, 3, '*mag'), (42, 56, -50, 3, '*white'), (30, 90, -40, 3, '*mag'), (48, 92, -48, 2.1, '*cyan'), (38, 98, -38, 2.1, '*white'))): bx(g, x - s, x + s, y - s, y + s, z - s, z + s, c if i % 2 else 'black3'); bx(g, x - s, x + s, y - s, y - s + 2, z - s, z + s, c)
    g.tags['Bits'] = (g.X >= 36) & (g.Y >= 50) & (g.Z < -28) | ((g.X >= 26) & (g.Y >= 84) & (g.Z < -28)); g.tags['Screen'] = (g.Y >= 36) & (g.X < 36) & (g.Y < 82) & (g.Z < -24); bx(g, 6, 10, 80, 92, -46, -42, 'iron4'); bx(g, 12, 14, 92, 98, -46, -42, '*lava'); throat(g, ('black1', 'navy1'), '*white', -34, 3); return fin(g, 'Glitch')
def glitch_belt(): return belt('Glitch', 'black1', 'black2', 'black0', lambda z, X: [((z % 24 == 5), '*cyan'), ((z % 24 == 17), '*mag'), (((z // 2) * 7 + (X // 3) * 5) % 12 == 0, 'black3')] + [((X < 11) & (((z - X + 180) % 24) == 1), '*cyan'), ((X < 11) & (((z - X + 180) % 24) == 5), '*mag')] + chev(z - 2, X, '*white', None, 24, 3, 11), 12)
A['Glitch'] = [('Screen', tag('Screen'), (0, 36, -42), 'rockZ', 2.5, 9, 0, False), ('Bits', tag('Bits'), (40, 76, -42), 'bob', 1.4, 5, 0, True)]

THIRD = [('Haystack', 'Common', haystack), ('Picnic', 'Common', picnic), ('Sandcastle', 'Common', sandcastle), ('Campfire', 'Uncommon', campfire), ('Pipeworks', 'Uncommon', pipeworks), ('Cactus', 'Uncommon', cactus), ('Arcade', 'Uncommon', arcade),
         ('Panda', 'Rare', panda), ('Pirate', 'Rare', pirate), ('Popcorn', 'Rare', popcorn), ('Jelly', 'Rare', jelly), ('Dino', 'Epic', dino), ('Spider', 'Epic', spider), ('Train', 'Epic', train), ('Samurai', 'Epic', samurai),
         ('Lion', 'Legendary', lion), ('Golem', 'Legendary', golem), ('Ufo', 'Legendary', ufo), ('Hydra', 'Mythic', hydra), ('Glitch', 'Secret', glitch)]
