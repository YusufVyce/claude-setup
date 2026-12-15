# Fourth wave: ten more (Bee, Penguin, Elephant, Gorilla, Rocket, Cobra, Angler, Unicorn, Dragon, StarWhale). Same rules as ts_v2.
from ts_v2 import *
A = {}
def dot(g, x, y, r, c, z0=-99, z1=40): return front(g, disc2(g, x, y, r), c, 0, 2, z0, z1, flat=False)
def both(*k):
    o = k[0]
    for q in k[1:]: o = o | q
    return o
def feathers(g, layers, arm, x1=64):
    """three overlapping feather rows on a raised arm bone; returns the wing mask (x >= 24)"""
    W = np.zeros(g.m.shape, bool); n = FZ((g.X - 22) / 6); tp = 46 + (g.X - 22) * .95 - np.maximum(0, g.X - 46) * .5
    for ly, (z0, z1, L, cs, tip) in enumerate(layers):
        bt = tp - L + n * (3.2 if ly == 0 else 1.6) + 2 * np.abs(((g.X - 22) % 6) - 3) + 2; k = (g.X >= 22) & (g.X < x1 - ly * 6) & (g.Y < tp - ly) & (g.Y > bt) & (g.Z >= z0) & (g.Z < z1) & (g.Y > 8); g.put(k, cs[0]); g.re(k & (n % 2 == 0), cs[1]); W |= k
        if tip: g.re(k & (g.Y < bt + 8), tip)
    seg(g, (22, 50, -48), (58, 82, -48), 6, 4, arm); return (W | seg(g, (22, 50, -48), (58, 82, -48), 6, 4, None)) & (g.X >= 24)

def bee():
    g = big('wood1', 'gold2', 'gold4', stud='cream5', ro=('gold3', 'wood1', 'gold4'), hw=68, h=108, z0=-116)
    for i, z in enumerate((56, 38, 20, 2, -16)):
        H = (20, 26)[i % 2]; hx = np.maximum(np.abs(g.Z - z) * .866 + np.abs(g.Y - 14) * .5, np.abs(g.Y - 14)); k = (hx < 9.5) & (g.X >= 20) & (g.X < 28) & (g.Y >= 6); g.put(k, 'orange3'); g.re(k & (hx < 7), 'gold4'); g.put((hx < 5) & (g.X >= 19) & (g.X < 29) & (g.Y >= 6), 'orange2' if i % 2 else 'gold5')
    pads(g, 'wood1', 'gold2'); t = torso(g, 'gold3'); ab = ell(g, 0, 36, -86, 25, 27, 22, 'gold3', 2.5, 4); sg = seg(g, (0, 36, -104), (0, 36, -113), 4, 1.6, 'black1'); g.re((t | ab) & (g.Z < -56) & (FZ((g.Z + 120) / 8) % 2 == 0), 'black1'); g.re(t & (g.Z > -44) & (g.Y > 34), 'cream4')
    fz = np.hypot(g.X0, g.Y - 50); st = FZ((np.arctan2(g.X0, g.Y - 50) + PI) / math.tau * 24) % 2; g.put((fz < 31 - st * 3) & (g.Z >= -52) & (g.Z < -40) & (g.Y > 34), 'cream5')
    ell(g, 0, 66, -34, 27, 22, 18, 'gold4', 3); X, Y = Y2(g); eye(g, 14, 68, 7.5, 9.5, 'black0'); front(g, (np.hypot(X, (Y - 58) * 1.2) < 8) & (Y < 58), 'black0', 0, 2, flat=False); front(g, (np.hypot(X, (Y - 54) * 1.2) < 4.4) & (Y < 55), 'pink3', 0, 2, flat=False); dot(g, 23, 57, 3.6, 'orange3')
    an = seg(g, (8, 84, -38), (17, 100, -28), 2.2, 2, 'black1') | ell(g, 17, 101, -27, 4.6, 4.6, 4.6, 'black2', 2.2); g.tags['Ant'] = an & (g.Y > 86)
    W = np.zeros(g.m.shape, bool)
    for cx, cy, rx, ry, a, z in ((43, 70, 23, 13, .5, -66), (38, 46, 15, 9, .1, -66)):
        u, v = (g.X - cx) * math.cos(a) + (g.Y - cy) * math.sin(a), -(g.X - cx) * math.sin(a) + (g.Y - cy) * math.cos(a); q = (u / rx) ** 2 + (v / ry) ** 2; k = (q < 1) & (g.Z >= z) & (g.Z < z + 4) & (g.X >= 20); g.put(k, 'ice5'); g.re(k & (q > .74), 'ice3'); g.re(k & (np.abs(v) < 1) & (q < .74), 'ice4'); W |= k
    W |= seg(g, (20, 48, -64), (32, 62, -64), 3.4, 3, 'black2'); g.tags['Wing'] = W & (g.X >= 24)
    for z in (-34, -52): seg(g, (28, 30, z), (40, 20, z + 2), 3.4, 3, 'black1'); seg(g, (40, 20, z + 2), (40, 7, z + 8), 3, 3.4, 'black2')
    dr = (g.X >= 18) & (g.X < 22) & (g.Y >= 34) & (g.Y < 40); throat(g, ('orange1', 'wood1'), '*gold', -28, 4); return fin(g, 'Bee')
def bee_belt(): return belt('Bee', 'orange3', 'orange3', 'orange3', lambda z, X: [((((z % 12) < 1) | ((X + (z // 12 % 2) * 6) % 12 < 1)), 'gold5')] + chev(z, X, 'black1', None, 24, 3, 9), 12)
A['Bee'] = [('Wing', tag('Wing'), (24, 54, -64), 'flap', 14, 9, 0, True), ('Ant', tag('Ant'), (9, 87, -37), 'rockX', 10, 5, 0, True)]

def penguin():
    g = big('navy1', 'ice2', 'cream5', stud='ice4', ro=('ice4', 'navy2', 'cream5'), hw=58, h=104)
    for i, z in enumerate((56, 36, 16, -4)):
        k = bx(g, 19, 29, 6, 14 + i % 2 * 4, z - 9, z + 9, 'ice3'); g.re(k & (g.Y > 10 + i % 2 * 4), 'cream5'); H = 14 + i % 2 * 4
        if i % 2 == 0: c = ('orange', 'aqua')[i // 2]; f = ell(g, 24, H + 5, z + 2, 3.6, 5, 8, c + '3', 2.2, H); g.re(f & (g.Y < H + 4), 'cream5'); g.put((np.abs(g.X - 24) < 1.4) & (np.abs(g.Y - H - 5) < (z - 2 - g.Z) * .8) & (g.Z > z - 12) & (g.Z < z - 4) & (g.Y >= H), c + '4'); g.put((np.abs(g.X - 24) < 1.4) & (g.Y > H + 8) & (g.Y < H + 13) & (np.abs(g.Z - z - 1) < 4.1), c + '4'); g.re(f & (np.abs(g.Y - H - 7) < 1.1) & (np.abs(g.Z - z - 6) < 1.1), 'black0')
    pads(g, 'navy1', 'ice2'); t = torso(g, 'navy1', 'cream5', 32, 34); ch = ell(g, 0, 44, -46, 27, 22, 18, 'navy1', 2.8, 34); X, Y = Y2(g); front(g, disc2(g, 0, 38, 21, 22) & (Y < 54) & (Y > 34), 'cream5', 0, 3, flat=False)
    ell(g, 0, 70, -40, 27, 24, 20, 'navy1', 2.8); front(g, (disc2(g, 11, 70, 13, 13) | disc2(g, 0, 60, 18, 8)) , 'cream5', 0, 3, flat=False); eye(g, 11, 73, 5.4, 6.4, 'black0'); dot(g, 20, 62, 3.4, 'pink4')
    bk = ell(g, 0, 64, -18, 8, 4, 10, 'orange3', 2.4) | ell(g, 0, 60, -20, 6, 3, 8, 'orange2', 2.4); g.put((g.X < 3) & (g.Y >= 90) & (g.Y < 98) & (np.abs(g.Z + 40 + (g.Y - 90) * .4) < 4), 'navy2')
    q = np.hypot(g.X0, (g.Z + 46) * 1.15); sc = (q < 31) & (g.Y >= 47) & (g.Y < 54); g.put(sc & (g.Z > -84), 'red3'); g.re(sc & (FZ((np.arctan2(g.X0, g.Z + 46) + PI) / math.tau * 20) % 2 == 0), 'cream5'); tl = (np.abs(g.X0 - 25) < 5) & (g.Y >= 34) & (g.Y < 50) & (g.Z >= -24) & (g.Z < -18); g.put((g.X0 >= 20) & (g.X0 < 30) & (g.Y >= 46) & (g.Y < 54) & (g.Z >= -34) & (g.Z < -20), 'red3'); g.put(tl, 'red3'); g.re(tl & (FZ(g.Y) % 6 < 2), 'cream5')
    fl = path(g, ((30, 52, -56), (50, 44, -52), (50, 20, -44)), 7, 4, ('navy2',)); g.tags['Flip'] = fl & (g.X > 33); ell(g, 39, 8, -24, 9, 4, 13, 'orange3', 2.8, 6)
    for dx in (-4, 4): g.re((np.abs(g.X - 39 - dx) < .9) & (g.Z > -20) & (g.Z < -8) & (g.Y < 14) & (g.Y >= 6), 'orange1')
    seg(g, (30, 20, -44), (38, 9, -28), 8, 7, 'navy1'); ell(g, 0, 16, -98, 9, 5, 6, 'navy2', 2.4); throat(g, ('navy1', 'ice1'), '*cyan', -28, 4); g.tags['Head'] = (g.Y >= 55) & (g.Z > -64); return fin(g, 'Penguin')
def penguin_belt(): return belt('Penguin', 'ice3', 'ice3', 'ice2', lambda z, X: [(((z * 2 + X) % 19 == 0), 'cream5'), ((X >= 14), 'cream5')] + chev(z, X, 'orange3', None, 24, 3, 9), 12)
A['Penguin'] = [('Head', tag('Head'), (0, 56, -44), 'rockZ', 6, 4, 0, False), ('Flip', tag('Flip'), (33, 50, -56), 'flap', 10, 5, 0, True)]

def elephant():
    g = big('red1', 'red2', 'gold3', stud='gold4', ro=('gold3', 'red2', 'cream5'), hw=68, h=108)
    for i, z in enumerate((54, 30, 6, -18)):
        k = (np.hypot(g.X - 25, g.Z - z) < 8.4) & (g.Y >= 6) & (g.Y < 20) & (g.X >= 19); g.put(k, ('red3', 'navy3')[i % 2]); g.re(k & (FZ(np.arctan2(g.X - 25, g.Z - z) * 2) % 2 == 0), 'cream5'); r_ = (np.hypot(g.X - 25, g.Z - z) < 9) & (g.X >= 19); g.put(r_ & (((g.Y >= 18) & (g.Y < 22)) | ((g.Y >= 6) & (g.Y < 8))), 'gold3'); ell(g, 25, 27, z, 5.4, 5.4, 5.4, ('gold4', 'red4')[i % 2], 3.2)
    pads(g, 'red1', 'red2', 52); t = torso(g, 'iron4', None, 36, 34, 28); g.re(t & (g.X < 24) & (g.Y > 40) & (g.Z < -56) & (g.Z > -88), 'red3'); bk = t & (g.Z < -60) & (g.Z > -86) & (g.Y > 24); g.re(bk, 'red3'); g.re(bk & ((g.Y < 28) | (g.Z > -64) | (g.Z < -82)), 'gold3')
    ell(g, 0, 70, -42, 25, 24, 20, 'iron4', 2.8); ell(g, 0, 86, -44, 19, 10, 14, 'iron4', 2.4); X, Y = Y2(g); front(g, (X < 11) & (Y > 80) & (Y < 80 + 13 - X * .7), 'red3', 2, 2, flat=False); front(g, (X < 11) & (Y > 79) & (Y < 82), 'gold3', 2, 2, flat=False); dot(g, 0, 86, 2.6, '*cyan')
    q = ((g.X - 42) / 22) ** 2 + ((g.Y - 66) / 25) ** 2; er = (q < 1) & (g.X >= 18) & (g.Z >= -52) & (g.Z < -46); g.put(er, 'iron3'); g.put((q < .62) & (g.X >= 22) & (g.Z >= -46) & (g.Z < -44), 'pink4'); g.tags['Ear'] = (q < 1) & (g.X >= 24) & (g.Z >= -52) & (g.Z < -44); ell(g, 0, 70, -42, 24, 24, 20, 'iron4', 2.8) if False else None
    eye(g, 15, 72, 5.4, 6, 'wood2'); g.put((np.abs(g.X - 15) < 6) & (np.abs(g.Y - 79) < 1.4) & (g.Z > -34) & (g.Z < -24), 'iron2')
    tk = path(g, ((0, 62, -26), (0, 36, 8), (0, 58, 12)), 9, 5, ('iron4',), 16); g.re(tk & (FZ(g.Z * .5 + g.Y * .0) % 3 == 0) & (g.Z > -20) & (g.Z < 4), 'iron3'); tip = ell(g, 0, 59, 12, 5.4, 4, 5.4, 'pink4', 2.6); g.tags['Trunk'] = (tk | tip) & (g.Z > -22)
    path(g, ((16, 56, -28), (20, 42, -12), (22, 56, 4)), 4, 2.6, ('cream5',)); g.re((np.abs(g.X - 16) < 6) & (g.Y > 48) & (g.Y < 60) & (g.Z > -32) & (g.Z < -24) & (g.m == g.slot('cream5')), 'gold3')
    for z in (-26, -86):
        k = (np.hypot(g.X - 40, g.Z - z) < 10) & (g.Y >= 6) & (g.Y < 34); g.put(k, 'iron4'); g.put((np.hypot(g.X - 40, g.Z - z) < 11) & (g.Y >= 6) & (g.Y < 11), 'iron3')
        for d in (-5, 0, 5): g.put((np.abs(g.X - 40 - d) < 1.6) & (g.Y >= 6) & (g.Y < 10) & (g.Z > z + 8) & (g.Z < z + 12), 'cream5')
    seg(g, (30, 34, -44), (39, 26, -30), 11, 10, 'iron4'); seg(g, (28, 36, -76), (39, 24, -84), 10, 10, 'iron4'); throat(g, ('red1', 'wood1'), '*gold', -28, 4); return fin(g, 'Elephant')
def elephant_belt(): return belt('Elephant', 'red2', 'red3', 'red2', lambda z, X: [((X >= 13) & (X < 15), 'gold3'), ((np.abs(X) + np.abs(z % 24 - 12) < 8), 'gold4'), ((np.abs(X) + np.abs(z % 24 - 12) < 5), 'navy3')], 12)
A['Elephant'] = [('Ear', tag('Ear'), (24, 66, -48), 'rockY', 14, 4, 0, True), ('Trunk', tag('Trunk'), (0, 58, -22), 'rockX', 6, 3, 0, False)]

def gorilla():
    g = big('wood0', 'leaf1', 'leaf3', stud='gold4', ro=('wood3', 'wood1', 'leaf4'), hw=66, h=106)
    for i, z in enumerate((52, 26, 0)):
        k = (np.hypot(g.Y - 11, g.X - 24) < 5.4) & (np.abs(g.Z - z) < 12); g.put(k, 'wood2'); g.re(k & (np.abs(g.Z - z) > 10), 'sand3'); g.re(k & (g.Y > 14), 'leaf3'); X_ = path(g, ((24, 15, z - 5), (24, 22, z), (24, 18, z + 8)), 2.6, 1.8, ('gold4',), 8); path(g, ((22, 15, z - 5), (20, 21, z - 1), (20, 17, z + 6)), 2.4, 1.6, ('gold3',), 8); path(g, ((26, 15, z - 5), (29, 21, z - 1), (29, 17, z + 6)), 2.4, 1.6, ('gold5',), 8); bx(g, 23, 25, 15, 19, z - 7, z - 4, 'wood1')
    pads(g, 'wood0', 'leaf1', 58); t = torso(g, 'black2', None, 36, 38, 28); g.re(t & (g.Z < -76), 'iron2'); ch = ell(g, 0, 46, -42, 34, 18, 16, 'black2', 2.8, 34); X, Y = Y2(g); front(g, disc2(g, 13, 46, 12, 9, 2.6) & (Y > 35), 'iron3', 2, 2, flat=False); ell(g, 32, 56, -54, 15, 14, 17, 'black2', 2.5)
    ell(g, 0, 74, -40, 21, 21, 17, 'black2', 2.8); g.put((g.X < 7) & (g.Y >= 84) & (g.Y < 100 - np.abs(g.Z + 46) * .35) & (g.Z > -60) & (g.Z < -32), 'black1'); ell(g, 22, 72, -42, 4, 6, 4, 'iron3', 2.4)
    front(g, disc2(g, 8, 76, 11, 9, 2.6), 'iron3', 2, 3, flat=False); ell(g, 0, 64, -24, 15, 10, 9, 'iron3', 2.8); bw = (g.X < 18) & (np.abs(g.Y - 87 + g.X * .1) < 3) & (g.Z > -34) & (g.Z < -18); g.put(bw, 'black1'); eye(g, 9, 78, 5, 5, 'orange2', lid='black1'); nz_ = disc2(g, 5, 68, 2.2, 1.8); front(g, nz_, 'black0', 0, 2, flat=False); front(g, (X < 11) & (np.abs(Y - 60 - X * .12) < 1.2), 'black0', 0, 2, flat=False); g.put((np.abs(g.X - 8) < 1.4) & (g.Y >= 61) & (g.Y < 65) & (g.Z >= -17) & (g.Z < -14), 'cream5')
    M = seg(g, (36, 58, -52), (54, 38, -42), 10, 9, 'black2') | seg(g, (54, 38, -42), (44, 18, -22), 10, 10, 'black1'); f = ell(g, 44, 14, -18, 11, 9, 10, 'iron3', 3, 6); g.re(f & (g.Z > -14) & (FZ(g.X - 33) % 6 < 1), 'iron1'); g.tags['Arm'] = (M | f) & (g.X > 33) & (g.Y < 56) & (g.Z > -60)
    ell(g, 42, 18, -76, 12, 14, 16, 'black2', 2.6, 6); throat(g, ('leaf0', 'wood1'), '*lime', -28, 4); g.tags['Head'] = (g.Y >= 60) & (g.Z > -62) & (g.X < 28) & ~((g.Y < 66) & (g.Z < -44)); return fin(g, 'Gorilla')
def gorilla_belt(): return belt('Gorilla', 'wood2', 'wood3', 'wood1', lambda z, X: [(((z * 5 + X * 3) % 13 < 2), 'leaf2')] + chev(z, X, 'gold4', None, 24, 3, 9) + [((X >= 15), 'leaf3')], 6)
A['Gorilla'] = [('Head', tag('Head'), (0, 62, -44), 'rockX', 5, 4, 0, False), ('Arm', tag('Arm'), (40, 54, -50), 'bob', .5, 5, 0, True)]

def rocket():
    g = big('black2', 'iron2', 'orange3', stud='gold4', ro=('iron4', 'black1', 'red3'), hw=56, h=132); w, h = steprail(g, 'iron3', 'iron5', 10, 2, 30); g.re(w & (FZ((g.Z + g.Y + 80) / 4) % 2 == 0) & (g.Y >= 8), 'gold4'); g.re(w & (FZ((g.Z + g.Y + 80) / 4) % 2 == 1) & (g.Y >= 8), 'black1')
    for i, z in enumerate((58, 22, -14)): H = 14 + i * 2; k = (octy(g, 23, z) < 4) & (g.Y >= 6) & (g.Y < H + 10); g.put(k, 'iron4'); ell(g, 23, H + 12, z, 4.4, 4, 4.4, '*lava', 2.4)
    k = bx(g, 0, 32, 6, 42, -86, -28, 'iron3'); g.re(k & (FZ(g.Y) % 12 < 1), 'iron1'); g.re(k & (FZ(g.Z + 100) % 14 < 1), 'iron1'); bx(g, 0, 34, 40, 44, -88, -26, 'black1'); g.re(g.box(0, 34, 40, 44, -27, -26) & (FZ((g.X + g.Y) / 4) % 2 == 0), 'gold4'); bx(g, 24, 28, 10, 34, -28, -26, '*cyan'); bx(g, 32, 34, 12, 34, -80, -36, 'iron2'); g.re(g.box(33, 34, 12, 34, -80, -36) & (FZ(g.Z + 80) % 6 < 3), 'black1')
    q = np.hypot(g.X0, g.Z + 58); th = np.arctan2(g.X0, g.Z + 58)
    for x, z, r in ((12, -46, 8), (20, -60, 9), (12, -72, 8), (25, -44, 6), (26, -74, 6), (0, -40, 7), (0, -76, 7)): ell(g, x, 45, z, r, 6, r, 'cream5' if r > 7 else 'cream4', 2.4, 44)
    fl = np.zeros(g.m.shape, bool)
    for y0, r, c in ((44, 7, '*gold'), (50, 6, '*lava')): fl |= g.put((q < r) & (g.Y >= y0) & (g.Y < y0 + 8), c)
    bell = (q < 13 - (g.Y - 54) * .5) & (g.Y >= 54) & (g.Y < 62); g.put(bell, 'black2'); rr = np.where(g.Y < 96, 16, 16 * np.sqrt(np.clip(1 - ((g.Y - 96) / 30) ** 2, 0, 1))); bd = (q < rr) & (g.Y >= 60) & (g.Y < 126); g.put(bd, 'cream5'); g.re(bd & (g.Y >= 100), 'red3'); g.re(bd & (g.Y >= 98) & (g.Y < 102), 'gold3'); g.re(bd & (g.Y < 64), 'iron3'); g.re(bd & (g.Y >= 68) & (g.Y < 72), 'red3'); g.re(bd & (g.Y >= 74) & (g.Y < 98) & (FZ(g.Y) % 8 < 1), 'cream3')
    X, Y = Y2(g); front(g, disc2(g, 0, 86, 9), 'iron4', 2, 4); front(g, disc2(g, 0, 86, 6.4), 'navy2', 0, 2); front(g, disc2(g, 0, 86, 5.4), '*cyan', 0, 2); front(g, (np.abs(X - 2) < 1.2) & (np.abs(Y - 89) < 1.2), 'cream5', 0, 2)
    fn = (g.X >= 13) & (np.abs(g.Z + 58) < 3) & (g.X < 14 + np.clip(88 - g.Y, 0, 16)) & (g.Y >= 56 - 0) & (g.Y > 48 + (g.X - 14) * .5) & (g.Y < 88); g.put(fn, 'red3'); f2 = (g.X < 3) & (g.Z < -70) & (g.Z > -72 - np.clip(88 - g.Y, 0, 14)) & (g.Y >= 58) & (g.Y < 88); g.put(f2, 'red3'); f3 = (g.X < 3) & (g.Z > -46) & (g.Z < -44 + np.clip(76 - g.Y, 0, 10)) & (g.Y >= 58) & (g.Y < 76); g.put(f3, 'red3'); bx(g, 0, 1.5, 124, 130, -59, -57, 'iron4'); g.tags['Rocket'] = (bd | fn | f2 | f3 | bell | (g.box(0, 2, 124, 130, -60, -56)) | ((q < 22) & (g.Y >= 76) & (g.Y < 98) & (g.X < 12))) & (g.m > 0); g.tags['Flame'] = fl & (g.Y >= 44) & ~bell
    pads(g, 'black2', 'iron2', 52, -80, -36)
    tw = (g.X >= 38) & (g.X < 48) & (g.Z >= -64) & (g.Z < -52) & (g.Y >= 6) & (g.Y < 100); ed = ((g.X < 40) | (g.X >= 46)) & ((g.Z < -62) | (g.Z >= -54)); lat = (FZ(g.Y - 6) % 14 < 2); g.put(tw & (ed | lat), 'red3'); dg = ((FZ(np.abs(((g.Y - 6) % 28) - 14) * .85) - FZ(g.X - 38)) == 0); g.put(tw & dg & ((g.Z >= -54) | (g.Z < -62)), 'red2'); bx(g, 38, 48, 98, 102, -64, -52, 'iron4'); ell(g, 43, 104, -58, 3, 3.4, 3, '*lava', 2.4); bx(g, 18, 40, 90, 94, -60, -56, 'iron4'); bx(g, 16, 20, 88, 96, -62, -54, 'gold4')
    throat(g, ('black1', 'iron1'), '*cyan', -28, 4); return fin(g, 'Rocket')
def rocket_belt(): return belt('Rocket', 'iron2', 'iron2', 'iron1', lambda z, X: [((X >= 14) & ((z + X) // 4 % 2 == 0), 'gold4'), ((X >= 14) & ((z + X) // 4 % 2 == 1), 'black1')] + chev(z, X, 'orange3', None, 24, 3, 9), 12)
A['Rocket'] = [('Rocket', tag('Rocket'), (0, 60, -58), 'bob', .35, 9, 0, False), ('Flame', tag('Flame'), (0, 44, -58), 'spinY', 260, 1, 0, False)]

def cobra():
    g = big('sand1', 'sand2', 'gold3', stud='*lime', ro=('gold3', 'aqua2', 'gold4'), hw=60, h=118); w, h = steprail(g, 'sand3', 'gold3', 10, 4, 24); g.bricks(w, 10, 6, ('sand3', 'sand2', 'sand3'), False); pads(g, 'sand1', 'sand2', 50)
    g.put(g.box(18, 30, 6, 40, -62, -30), 'sand2'); ell(g, 0, 24, -66, 34, 22, 32, 'leaf2', 2.6, 4); C0 = np.zeros(g.m.shape, bool)
    for R, y, r in ((31, 14, 11), (27, 32, 10), (19, 48, 9)):
        q = np.hypot(np.hypot(g.X0, g.Z + 68) - R, g.Y - y); k = (q < r) & (g.Y >= 6); g.put(k, 'leaf2'); an = (np.arctan2(g.X0, g.Z + 68) + PI) / math.tau; sc = (FZ(g.Y / 4) + FZ(an * 44)) % 2 == 0; g.re(k & sc, 'leaf3'); bnd = FZ(an * 16 + (y * .1)) % 4 == 0; g.re(k & bnd, 'gold3'); C0 |= k
    nk = path(g, ((0, 48, -78), (0, 60, -96), (0, 94, -56)), 11, 9, ('leaf3', 'leaf2')); hd2 = ((g.X / 35) ** 2 + ((g.Y - 74) / 29) ** 2 < 1) & ((g.X < 22) | (g.Y > 60)) & (g.Z >= -64) & (g.Z < -56); g.put(hd2, 'leaf2'); X, Y = Y2(g); rim = (X / 35) ** 2 + ((Y - 74) / 29) ** 2; front(g, rim < .76, 'leaf3', 2, 2, -90, -54); ell(g, 0, 52, -62, 15, 16, 8, 'leaf2', 2.6)
    front(g, (X < 8) & (Y > 44) & (Y < 88), 'sand4', 2, 2, -90, -50); front(g, (X < 8) & (Y > 44) & (Y < 88) & (FZ(Y) % 6 < 2), 'sand2', 0, 2, -90, -48)
    for rx, ry, c in ((7.4, 9.4, 'gold4'), (5, 7, 'black1'), (2.6, 3.6, '*lime')): front(g, disc2(g, 19, 76, rx, ry), c, 0, 2, -90, -48)
    hd = ell(g, 0, 96, -44, 18, 13, 18, 'leaf3', 2.8); sn = ell(g, 0, 91, -26, 14, 7, 14, 'leaf3', 2.8); jw = ell(g, 0, 83, -30, 13, 4, 15, 'sand4', 2.8); mo = (g.X < 11) & (g.Y >= 85) & (g.Y < 89) & (g.Z > -42) & (g.Z < -18); g.put(mo, 'red2'); g.re(hd & (g.Y > 104) & (np.abs(g.X - 5) < 2), 'gold3')
    bw = eye(g, 10, 102, 5, 4.4, white='gold4', slit=True, z0=-60, z1=-18, lid='leaf1', rim='leaf1'); front(g, disc2(g, 5, 95, 1.5), 'leaf0', 0, 2, -40, 10, flat=False)
    tt = (89 - g.Y) / 9; fgs = (np.abs(g.X - 8) < 2.2 * (1 - tt) + .3) & (np.abs(g.Z + 18) < 2.2) & (tt >= 0) & (tt < 1); g.put(fgs, 'cream5'); tg = seg(g, (0, 86, -20), (0, 84, -4), 2, 1.6, 'pink3') | seg(g, (0, 84, -4), (5, 82, 4), 1.6, 1.4, 'pink3'); g.tags['Tongue'] = tg & (g.Z > -18) & (g.X < 8); g.tags['Head'] = both(hd, sn, jw, mo, fgs, bw) | ((g.Y > 84) & (g.X < 22) & (g.Z > -36))
    g.tags['Head'] &= ~g.tags['Tongue'] & (g.Y >= 79); tl = path(g, ((34, 12, -90), (54, 8, -72), (48, 40, -58)), 6, 2.4, ('leaf3', 'gold3', 'leaf2')); g.tags['Tail'] = tl & (g.X > 42) & (g.Y > 14)
    for z in (-14,): k = (octy(g, 42, z) < 7) & (g.Y >= 6) & (g.Y < 20); g.put(k, 'gold3'); g.re(k & (FZ(g.Y) % 6 < 2), 'aqua3'); ell(g, 42, 22, z, 5, 4, 5, '*lime', 2.4)
    pads(g, 'sand1', 'sand2', 50, -24, -4); throat(g, ('aqua1', 'sand1'), '*lime', -28, 4); return fin(g, 'Cobra')
def cobra_belt(): return belt('Cobra', 'leaf2', 'leaf3', 'leaf1', lambda z, X: [((np.abs((X + z // 6 % 2 * 4) % 8 - 4) + np.abs(z % 6 - 3) < 2), 'leaf1')] + chev(z, X, '*lime', 'leaf0', 18, 3, 11) + [((X >= 14), 'gold3'), ((X >= 14) & (z % 6 < 2), 'aqua3')], 6)
A['Cobra'] = [('Head', tag('Head'), (0, 92, -56), 'rockY', 8, 3, 0, False), ('Tongue', tag('Tongue'), (0, 86, -30), 'rockY', 14, 9, 0, False), ('Tail', tag('Tail'), (46, 16, -66), 'rockZ', 8, 8, 0, True)]

def angler():
    g = big('navy0', 'navy1', 'aqua3', stud='*cyan', ro=('aqua2', 'navy1', '*cyan'), hw=62, h=116, z0=-116)
    for i, z in enumerate((56, 34, 12, -10)):
        bx(g, 19, 29, 6, 10, z - 10, z + 10, 'navy2')
        if i % 2:
            for dx, dz, H in ((0, 0, 24), (-3, 5, 17), (3, -5, 19)): k = seg(g, (24 + dx * .5, 9, z + dz * .5), (24 + dx, H, z + dz), 2.4, 2.4, 'pink3'); ell(g, 24 + dx, H, z + dz, 3, 3, 3, 'pink4', 2.2)
        else: k = (octy(g, 24, z) < 5) & (g.Y >= 10) & (g.Y < 18); g.put(k, 'aqua2'); o_ = ell(g, 24, 20, z, 6, 6, 6, 'aqua4', 2.4, 10); g.re(o_ & (np.abs(g.Y - 21) < 2.1), '*cyan'); g.put((octy(g, 24, z) < 6) & (g.Y >= 10) & (g.Y < 12), 'aqua3')
    pads(g, 'navy0', 'navy1', 46); bd = ell(g, 0, 44, -62, 40, 40, 36, 'navy2', 2.6, 4); ck = g.put(g.box(18, 34, 6, 34, -62, -32), 'navy2'); g.re((bd | ck) & (g.Y < 22), 'navy1'); ring = (g.X / 33) ** 2.6 + (np.abs(g.Y - 22) / 30) ** 2.6; lip = (ring < 1.0) & (ring >= .66) & (g.Z > -60) & (g.Z < -24) & (g.Y >= 6); g.put(lip, 'navy3'); g.cut((ring < .66) & (g.Z > -54) & (g.Z < -20) & (g.Y >= 6)); g.add((ring < .72) & (g.Z > -58) & (g.Z < -54) & (g.Y >= 6), 'purple1')
    for x, L in ((4, 12), (12, 8), (20, 13)): yt = 22 + 26 * (1 - (x / 30) ** 2.6) ** (1 / 2.6) + 1; t = (yt - g.Y) / L; g.put((np.abs(g.X - x) < 2.6 * (1 - t) + .3) & (t >= 0) & (t < 1) & (g.Z >= -28) & (g.Z < -22), 'cream5')
    for z, H in ((-24, 18), (-32, 12), (-40, 16)): t = (g.Y - 7) / H; g.put((np.abs(g.X - 23 - t * 1) < 2.8 * (1 - t) + .4) & (np.abs(g.Z - z) < 2.8 * (1 - t) + .4) & (t >= 0) & (t < 1), 'cream5')
    g.put(g.box(19, 27, 6, 9, -44, -22), 'navy3'); X, Y = Y2(g); ell(g, 25, 64, -36, 10, 10, 10, 'navy3', 2.4); eye(g, 25, 64, 7, 7.4, 'aqua4', lid='navy1', pupil='navy0', look=1, z1=-20);
    for x, y, r in ((8, 66, 3), (14, 76, 2.4), (6, 56, 2), (36, 44, 2.6), (38, 32, 2)): dot(g, x, y, r, 'aqua3', z1=-20); dot(g, x, y, r * .55, '*cyan', z1=-20)
    ant = path(g, ((0, 80, -58), (0, 116, -54), (0, 98, -22)), 4, 2.2, ('navy3', 'navy2'), 16); lu = ell(g, 0, 90, -18, 7, 8, 7, 'ice5', 2.4); g.re(lu & (np.abs(g.Y - 89) < 4.1), '*cyan'); cap = ell(g, 0, 97, -19, 5, 4, 5, 'aqua4', 2.4); g.tags['Lure'] = (ant | lu | cap) & (g.Y >= 82) & ((g.Z > -50) | (g.Y > 90))
    sp = (g.X < 2.2) & (g.Z < -62) & (g.Z > -98) & (g.Y > 60) & (g.Y < 96 - (g.Z + 62) * -.55 + (FZ(g.Z) % 6 < 2) * -4); g.put(sp, 'purple2')
    yl = np.abs(g.Y - 34); fin_ = (g.X >= 34) & (g.X < 58) & (yl < 6 + (g.X - 34) * .55) & (np.abs(g.Z + 64 + (g.X - 34) * .4) < 2.6); g.put(fin_, 'purple2'); g.re(fin_ & (FZ(g.Y) % 6 < 2), 'purple3'); g.re(fin_ & (g.X > 55), 'purple4'); g.tags['Fin'] = fin_ & (g.X >= 40)
    ell(g, 0, 40, -98, 12, 14, 12, 'navy2', 2.3); tl = (g.X < 2.4) & (g.Z < -100) & (g.Z > -114) & (np.abs(g.Y - 40) < 8 - (g.Z + 100) * 1.2); g.put(tl, 'purple2'); g.re(tl & (FZ(g.Y) % 6 < 2), 'purple3'); g.tags['Tail'] = (g.Z < -100) & (g.X < 14) & (g.Y > 8)
    throat(g, ('purple1', 'navy0'), '*cyan', -42, 2); return fin(g, 'Angler')
def angler_belt(): return belt('Angler', 'navy1', 'navy1', 'navy0', lambda z, X: [((z + FZ(3 * np.sin(X * .6))) % 12 < 2, 'navy2'), (((z * 7 + X * 5) % 41 == 0), '*cyan')] + chev(z, X, 'aqua4', None, 18, 3, 11) + [((X >= 15), '*cyan')], 12)
A['Angler'] = [('Lure', tag('Lure'), (0, 88, -56), 'rockX', 5, 3, 0, False), ('Fin', tag('Fin'), (38, 34, -66), 'rockY', 12, 4, 0, True), ('Tail', tag('Tail'), (0, 40, -100), 'rockY', 12, 4, 0, False)]

def unicorn():
    g = big('purple2', 'pink3', 'cream5', stud='gold4', ro=('gold3', 'pink3', 'cream5'), hw=66, h=122, z0=-112); RB = ('pink3', 'orange4', 'gold4', 'aqua4', 'purple4')
    for i, z in enumerate((56, 38, 20, 2, -16)): ell(g, 24, 10, z, 6, 7, 8, 'cream5', 2.4, 6); ell(g, 24, 10, z + 7, 5, 5, 5, 'cream4', 2.4, 6); k = ell(g, 24, 18 + (i % 2) * 3, z, 5.4, 5.4, 5.4, RB[i], 3.2, 6); g.re(k & (g.Y > 19 + (i % 2) * 3), RB[i][:-1] + '5')
    pads(g, 'purple2', 'pink3', 48); torso(g, 'cream5', 'pink4', 29, 30); nk = seg(g, (0, 44, -62), (0, 74, -52), 18, 15, 'cream5'); hd = ell(g, 0, 80, -42, 18, 17, 17, 'cream5', 2.6); mz = ell(g, 0, 67, -22, 12, 10, 15, 'cream5', 3.2); front(g, disc2(g, 0, 66, 9, 7, 2.6), 'pink5', 0, 3, flat=False); br = seg(g, (0, 78, -34), (0, 72, -22), 9, 9, 'cream5'); g.re(mz & (g.Y > 70), 'cream5'); X, Y = Y2(g)
    front(g, disc2(g, 5, 68, 1.6, 1.6), 'pink2', 0, 2, flat=False); front(g, (X < 8) & (np.abs(Y - 62 - X * X * .04) < 1.1), 'pink1', 0, 2, flat=False); eye(g, 12, 83, 5.4, 6.6, 'purple3', z1=-16); front(g, (X > 16) & (X < 21) & (np.abs(Y - 89 - (X - 16) * .4) < 1.2), 'black1', 0, 2, -60, -16, flat=False); dot(g, 13, 74, 2.8, 'pink3', z1=-14)
    for s, c in ((0, 'cream5'), (3, 'pink4')): t = (g.Y - 92) / 16; g.put((np.abs(g.X - 14 - t * 3) < (6 - s * .8) * (1 - t)) & (t >= 0) & (t < 1) & (np.abs(g.Z + 46 - s) < 2.6), c)
    hn = seg(g, (0, 92, -36), (0, 118, -22), 5, 1.4, 'gold4'); g.re(hn & (FZ((g.Y + g.X0 * .6) / 3) % 2 == 0), '*gold')
    for i, (x, y, z, r) in enumerate(((0, 95, -44, 8), (0, 94, -56, 10), (0, 84, -68, 11), (0, 72, -76, 11), (0, 60, -84, 10))): ell(g, x, y, z, r, r + 1, r, RB[i], 2.4)
    for i, (x, y, z, r) in enumerate(((17, 88, -56, 7), (21, 76, -58, 7), (22, 64, -58, 7), (23, 53, -54, 6))): ell(g, x, y, z, r, r + 1, r, RB[(i + 1) % 5], 2.4)
    ell(g, 5, 93, -32, 5, 5, 5, 'pink3', 2.4); W = feathers(g, ((-60, -54, 44, ('purple4', 'pink4'), '*violet'), (-54, -48, 28, ('cream5', 'cream4'), None), (-48, -44, 15, ('cream5', 'pink5'), None)), 'cream5'); g.tags['Wing'] = W & (g.X >= 30)
    seg(g, (27, 34, -42), (38, 12, -26), 8, 7, 'cream5'); k = (np.hypot(g.X - 38, g.Z + 24) < 8.4) & (g.Y >= 6) & (g.Y < 14); g.put(k, 'gold3'); g.put((np.hypot(g.X - 38, g.Z + 24) < 8.6) & (g.Y >= 14) & (g.Y < 18), 'pink4')
    for i, (x, dz) in enumerate(((-6, 0), (0, -3), (6, 0))): path(g, ((x * .3, 42, -92), (x, 54, -104), (x * 2, 18, -103 + dz)), 4.4, 3, (RB[i * 2],), sym=False)
    throat(g, ('purple1', 'pink2'), '*mag', -28, 4); g.tags['Head'] = ((g.Y >= 70) & (g.Z > -54) & (g.X < 22)) | mz | ((g.Y > 88) & (g.X < 22) & (g.Z > -60)); g.tags['Head'] &= ~g.tags['Wing']; return fin(g, 'Unicorn')
def unicorn_belt(): return belt('Unicorn', 'cream5', 'cream5', 'cream4', lambda z, X: [(((z - X) % 30 // 6 == i) & (X < 12), c) for i, c in enumerate(('pink4', 'orange4', 'gold5', 'aqua4', 'purple4'))] + [((X >= 14), 'pink3'), ((X >= 14) & (z % 10 < 2), '*gold')], 30)
A['Unicorn'] = [('Head', tag('Head'), (0, 72, -50), 'rockX', 5, 4, 0, False), ('Wing', tag('Wing'), (30, 56, -50), 'flap', 10, 4, 0, True)]

def dragon():
    g = big('black0', 'black1', 'purple2', stud='*violet', ro=('purple2', 'black1', '*violet'), hw=78, h=128, z0=-112)
    for i, z in enumerate((56, 36, 16, -4, -22)):
        bx(g, 19, 29, 6, 10, z - 9, z + 9, 'black2')
        for dx, dz, H, r, c in ((0, 0, 20 + i * 2, 5, ('*violet', 'purple4')[i % 2]), (-3, 6, 11 + i, 3, 'purple3'), (3, -6, 13 + i, 3, 'purple4')): t = (g.Y - 8) / H; g.put((np.maximum(np.abs(g.X - 24 - dx), np.abs(g.Z - z - dz)) < r * np.where(t < .35, 1, (1 - t) / .65)) & (t >= 0) & (t < 1), c)
    pads(g, 'black0', 'black1', 50); t = torso(g, 'black2', 'purple3', 34, 34, 28); ch = ell(g, 0, 50, -48, 26, 22, 18, 'black2', 2.6, 34); sc = (t | ch) & (FZ(g.Y / 4) % 2 == 0) & ((FZ(g.X0 + 80) + FZ(g.Y / 4) % 4) % 6 < 2); g.re(sc, 'black3'); X, Y = Y2(g); front(g, (X < 11) & (Y > 36) & (Y < 68), 'purple3', 0, 3, flat=False); front(g, (X < 11) & (Y > 36) & (Y < 68) & (FZ(Y) % 6 < 2), '*violet', 0, 2, flat=False)
    nk = seg(g, (0, 60, -58), (0, 86, -50), 17, 13, 'black2'); g.re(nk & (g.X < 8) & (g.Z > -48), 'purple3'); g.re(nk & (g.X < 8) & (g.Z > -48) & (FZ(g.Y) % 6 < 2), '*violet')
    hd = ell(g, 0, 98, -42, 20, 15, 19, 'black2', 2.8); sn = ell(g, 0, 93, -18, 14, 7, 18, 'black2', 3); jw = ell(g, 0, 82, -22, 12, 4, 18, 'black1', 2.8); mo = (g.X < 12) & (g.Y >= 85) & (g.Y < 89) & (g.Z > -42) & (g.Z < -6); g.put(mo, '*violet')
    for z in (-13, -21, -29): x = 12; k = (np.abs(g.X - x) < 1.6) & (np.abs(g.Z - z) < 1.6) & (g.Y >= 84) & (g.Y < 90); g.put(k, 'cream5')
    g.put((np.abs(g.X - 7) < 1.2) & (g.Y >= 84) & (g.Y < 90) & (g.Z >= -4) & (g.Z < 0), 'cream5'); front(g, disc2(g, 6, 95, 2, 1.6), '*violet', 0, 2, flat=False)
    eye(g, 11, 104, 5.4, 4.6, white='*violet', slit=True, z0=-60, z1=-14, lid='black3')
    path(g, ((12, 106, -48), (22, 120, -62), (20, 126, -80)), 5, 1.8, ('purple3', 'purple4'), 14); path(g, ((19, 96, -48), (30, 100, -60), (32, 110, -70)), 4, 1.6, ('purple3', 'purple4'), 10); seg(g, (19, 86, -40), (27, 84, -50), 3, 1.4, 'purple4')
    for y, z, s in ((112, -56, 6), (100, -68, 8), (84, -74, 9), (68, -84, 9), (54, -98, 8)): g.put((g.X < 2.2) & (np.abs(g.Z - z) < s * (1 - (g.Y - y + 10) / 20)) & (g.Y >= y - 14) & (g.Y < y + 10), '*violet')
    W = np.zeros(g.m.shape, bool); sh, wr = (24, 58), (50, 112); tips = ((76, 92), (72, 58), (56, 36), (34, 30)); x2, y2 = X, Y
    poly = [sh, wr, *tips]; ins = np.zeros(x2.shape, bool); n = len(poly)
    for i in range(n):
        (xa, ya), (xb, yb) = poly[i], poly[(i + 1) % n]; cr = ((ya > y2) != (yb > y2)) & (x2 < (xb - xa) * (y2 - ya) / (yb - ya + 1e-9) + xa); ins ^= cr
    for a, b in zip(tips, tips[1:]): mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; d = math.dist(a, b) * .42; ins &= np.hypot(x2 - mx - (mx - 50) * .18, y2 - my + (112 - my) * .02) > d * .8
    mem = ins[:, :, None] & (g.Z >= -66) & (g.Z < -64 + 2); g.put(mem, 'purple2'); g.re(mem & (FZ((g.X + g.Y * .5) / 5) % 3 == 0), 'purple1'); W |= mem
    W |= seg(g, (20, 54, -64), (*wr, -64), 6, 4, 'black2')
    for a in tips[:3]: W |= seg(g, (*wr, -64), (*a, -64), 3.4, 1.8, 'black3')
    W |= seg(g, (*wr, -64), (wr[0] + 3, wr[1] + 10, -62), 3, 1.4, 'purple4'); g.tags['Wing'] = W & (g.X >= 28)
    paw(g, 40, -20, 'black2', 'purple4', 9, 'black0'); seg(g, (29, 32, -42), (40, 12, -24), 10, 8, 'black2'); ell(g, 38, 22, -74, 12, 18, 16, 'black2', 2.6, 4); paw(g, 43, -58, 'black2', 'purple4', 8, 'black0'); tl = path(g, ((8, 20, -94), (50, 4, -108), (62, 34, -86)), 8, 3, ('black2', 'black3'), sym=False); tp = seg(g, (62, 34, -86), (64, 46, -82), 5, 1.4, '*violet', sym=False); g.tags['Tail'] = (tl | tp) & (g.X0 > 20)
    throat(g, ('purple1', 'black0'), '*violet', -28, 4); g.tags['Head'] = ((g.Y >= 78) & (g.Z > -56) & (g.X < 24) & ~((g.Y < 88) & (g.Z < -42))) | ((g.Y >= 92) & (g.X < 36) & (g.X > 3) & (g.Z > -84)); g.tags['Head'] &= ~g.tags['Wing']; return fin(g, 'Dragon')
def dragon_belt(): return belt('Dragon', 'black1', 'black1', 'black0', lambda z, X: [((z * 3 + X * 5) % 23 < 2, 'purple1')] + chev(z, X, '*violet', 'purple2', 18, 3, 12) + [((X >= 15), 'purple3')], 9)
A['Dragon'] = [('Wing', tag('Wing'), (28, 62, -64), 'flap', 10, 3, 0, True), ('Head', tag('Head'), (0, 84, -52), 'rockX', 4, 3, 0, False), ('Tail', tag('Tail'), (20, 16, -100), 'rockY', 6, 3, 0, False)]

def starwhale():
    g = big('navy0', 'purple1', 'gold3', stud='*cyan', ro=('gold3', 'navy2', '*violet'), hw=70, h=128, z0=-120); w, h = steprail(g, 'navy1', 'gold3', 10, 2, 30); g.re(w & (((FZ(g.Z) * 7 + FZ(g.Y) * 5 + 900) % 29) == 0), '*white')
    for i, z in enumerate((54, 24, -6)):
        hb = 12 + i * 2 + 2; c = ('orange3', 'aqua3', 'pink3')[i]; bx(g, 22, 24, hb - 2, hb + 8, z - 1, z + 1, 'gold3'); k = ell(g, 23, hb + 13, z, 6.6, 6.6, 6.6, c, 3); g.re(k & (FZ(g.Y) % 6 < 2), c[:-1] + '4'); q = np.hypot(g.X - 23, g.Z - z); r_ = (q > 5) & (q < 10) & (np.abs(g.Y - hb - 13) < 1.1); g.put(r_, 'gold4'); g.tags['P%d' % i] = (k | r_)
    pads(g, 'navy0', 'purple1', 46); bd = ell(g, 0, 50, -62, 42, 38, 40, 'navy2', 2.7, 2); g.put(g.box(18, 34, 6, 40, -62, -28), 'navy2'); fr = ell(g, 0, 56, -42, 38, 30, 28, 'navy2', 3, 6); body = bd | fr | g.box(18, 34, 6, 40, -62, -28); g.re(body & (g.Y > 72), 'navy1'); g.re(body & (g.Y > 58) & (g.Y < 64), 'navy3') if False else None
    g.re(body & (g.Y < 42), 'ice4'); g.re(body & (g.Y < 42) & (FZ(g.X) % 6 < 2), 'ice2'); g.re(body & (g.Y >= 42) & (g.Y < 45), 'navy0'); X, Y = Y2(g)
    eye(g, 27, 54, 5.6, 6, 'navy2', z1=-8); dot(g, 20, 47, 3.4, 'pink3')
    S = ((0, 72), (9, 68), (3, 70), (16, 62), (24, 68), (13, 54))
    for a, b in ((0, 1), (1, 3), (3, 4), (3, 5)):
        (xa, ya), (xb, yb) = S[a], S[b]; L = math.dist(S[a], S[b]); tt = np.clip(((X - xa) * (xb - xa) + (Y - ya) * (yb - ya)) / L ** 2, 0, 1); front(g, np.hypot(X - xa - tt * (xb - xa), Y - ya - tt * (yb - ya)) < .9, 'aqua4', 0, 2, flat=False)
    for i, (x, y) in enumerate(S):
        if i != 2: front(g, np.abs(X - x) + np.abs(Y - y) < (3.6 if i % 2 == 0 else 2.6), '*white' if i % 2 == 0 else '*cyan', 0, 2, flat=False)
    for y, z, q_ in ((62, -60, 4), (52, -72, 3), (70, -78, 3), (54, -88, 4)): g.re(body & (g.X > 18) & (np.abs(g.Y - y) + np.abs(g.Z - z) < q_), '*cyan' if q_ == 3 else '*white')
    for x, z, H in ((0, -80, 16), (10, -74, 12), (16, -84, 10), (6, -90, 11)): t = (g.Y - 72) / (H + 10); g.put((np.maximum(np.abs(g.X - x), np.abs(g.Z - z)) < 4 * np.where(t < .6, 1, (1 - t) / .4)) & (t >= 0) & (t < 1), '*violet' if x % 4 == 0 else 'purple4')
    sp = np.zeros(g.m.shape, bool); sp |= seg(g, (0, 82, -52), (0, 106, -52), 4, 3, '*cyan')
    for x, z in ((14, -52), (0, -38), (0, -66)): sp |= path(g, ((0, 104, -52), (x * .8, 118, -52 + (z + 52) * .8), (x, 98, z)), 3, 2.4, ('ice5', '*cyan')); sp |= ell(g, x, 97, z, 3.6, 4.4, 3.6, 'ice5', 2.2)
    g.tags['Spout'] = sp & (g.Y >= 88)
    fin_ = path(g, ((34, 30, -56), (58, 30, -50), (62, 8, -24)), 9, 5, ('navy2',)); g.re(fin_ & (g.Y < 16), 'ice4'); g.tags['Fin'] = fin_ & (g.X > 42)
    tl = path(g, ((0, 44, -90), (0, 40, -116), (0, 84, -108)), 18, 8, ('navy2',), 16); fk = (g.X < 44) & (np.abs(g.Z + 108) < 3.2) & (g.Y > 82 + g.X * .34 - 2 + (g.X < 6) * -2) & (g.Y < 92 + g.X * .75 - np.maximum(0, g.X - 22) * 1.0 + np.minimum(g.X, 6) * .3); g.put(fk, 'navy3'); g.re(fk & (g.Y < 85 + g.X * .34), '*cyan'); g.tags['Fluke'] = (fk | (tl & (g.Y > 74))) & (g.Z < -92)
    throat(g, ('navy0', 'purple1'), '*violet', -28, 4); return fin(g, 'StarWhale')
def starwhale_belt(): return belt('StarWhale', 'navy0', 'navy1', 'navy0', lambda z, X: [((z * 7 + X * 11) % 47 == 0, '*white'), ((z * 5 + X * 7) % 59 == 0, '*cyan')] + chev(z, X, '*violet', 'purple2', 18, 3, 11) + [((X >= 14) & (X < 16), 'gold3')], 18)
A['StarWhale'] = [('Planet%d' % (i + 1), tag('P%d' % i), (23, 25 + i * 2 + 2, z), 'spinY', 80, 1, 0, True) for i, z in enumerate((54, 24, -6))] + [('Spout', tag('Spout'), (0, 88, -52), 'bob', .4, 5, 0, False), ('Fin', tag('Fin'), (42, 30, -54), 'flap', 8, 3, 0, True), ('Fluke', tag('Fluke'), (0, 76, -108), 'rockX', 7, 3, 0, False)]

FOURTH = [('Bee', 'Uncommon', bee), ('Penguin', 'Rare', penguin), ('Elephant', 'Rare', elephant), ('Gorilla', 'Epic', gorilla), ('Rocket', 'Epic', rocket), ('Cobra', 'Legendary', cobra), ('Angler', 'Legendary', angler), ('Unicorn', 'Legendary', unicorn), ('Dragon', 'Mythic', dragon), ('StarWhale', 'Secret', starwhale)]
