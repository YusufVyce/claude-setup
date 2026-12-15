# 12 more designs (same helpers, same belt). Shapes are drawn on even cells so they survive the 2-cell block pass exactly.
from ts_kit import *
E = lambda a: np.floor(a / 2).astype(int)
def steprail(g, a, trim, base=10, rise=4, run=24, top=62, x0=20, x1=26, z1=66):
    h = base + np.clip((top - FZ(g.Z)) // run, 0, 5) * rise; w = (g.X >= x0) & (g.X < x1) & (g.Z >= -30) & (g.Z < z1) & (g.Y >= 6) & (g.Y < h); g.put(w, a); g.put((g.X >= x0 - 2) & (g.X < x1 + 2) & (g.Z >= -30) & (g.Z < z1) & (g.Y >= h) & (g.Y < h + 2), trim); return w, h
def throat(g, cols, glow, z=-28, n=4, top=34): g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < top) & (g.Z > -52) & (g.Z < z + 2)); tunnel_rings(g, z, n, cols, glow, 18, top, 2, 6); back(g, cols[0], -52, 20, top + 2)

# ---- COMMON
def cobble():
    g = new(); chassis(g, 'stone1', 'stone2', 'stone4', 28, 'leaf3'); bed(g, 'stone0'); roller(g, 'stone3', 'stone1', 'leaf3'); w, h = steprail(g, 'stone2', 'leaf2', 12, 2, 24); b = FZ(g.Z / 6) * 3 + FZ(g.Y / 4) * 5
    for i, c in enumerate(('stone2', 'stone3', 'stone2', 'stone1')): g.re(w & (b % 4 == i), c)
    for q, (r, y) in enumerate(((30, 6), (28, 18), (26, 30), (22, 40))): k = (g.X < r) & (g.X >= 18 if q < 3 else g.X > -1) & (g.Y >= y) & (g.Y < y + 12) & (g.Z >= -50) & (g.Z < -30 - q * 2); g.put(k, 'stone%d' % (2 + q % 2)); g.bricks(k, 8, 6, ('stone2', 'stone3', 'stone4', 'stone2'), False)
    g.put((g.X < 26) & (g.Y >= 40) & (g.Y < 44) & (g.Z >= -52) & (g.Z < -32), 'stone4'); g.put((g.X < 24) & (g.Y >= 52) & (g.Y < 54) & (g.Z >= -50) & (g.Z < -36), 'leaf3'); g.re(g.shell(g.Y > 50) & (E(g.X) % 3 == 0), 'leaf4'); back(g, 'stone0', -50, 20, 42); return fin(g, 'Cobble')
def cobble_belt(): return belt('Cobble', 'stone2', 'stone3', 'stone1', lambda z, X: [(((z // 6) * 3 + X // 5) % 4 == 0, 'stone4'), ((X + (z // 6 % 2) * 2) % 5 == 0, 'stone1')] + chev(z, X, 'cream4', None, 24, 2, 8), 6)
def boxcar():
    g = new(); chassis(g, 'wood2', 'sand3', 'wood3', 28, 'wood1'); bed(g, 'wood1'); roller(g, 'sand3', 'wood2', 'cream5')
    def crate(x, y, z, r, c='sand3'):
        k = (np.abs(g.X0 - x) < r) & (g.Y >= y) & (g.Y < y + 2 * r) & (np.abs(g.Z - z) < r); g.put(k, c); g.re(k & (np.abs(g.X0 - x) < 1.2), 'sand5'); g.re(k & (np.abs(g.Z - z) < 1.2), 'sand5'); g.re(k & (np.abs(g.Y - y - r) < .6) & (np.abs(g.X0 - x) > r - 3), 'wood2')
    for sx in (-1, 1):
        for i, (z, r) in enumerate(((58, 6), (44, 5), (30, 7), (14, 5), (0, 8), (-20, 6))): crate(sx * 23, 6, z, r, ('sand3', 'sand2', 'sand4')[i % 3]);
        crate(sx * 23, 20, 30, 4, 'sand4'); crate(sx * 23, 22, 0, 5, 'sand2')
        for y, r, c in ((6, 10, 'sand3'), (26, 8, 'sand2'), (42, 6, 'sand4')): crate(sx * 26, y, -40, r, c)
    k = (g.X < 34) & (g.Y >= 54) & (g.Y < 64) & (np.abs(g.Z + 40) < 10); g.put(k, 'sand3'); g.re(k & (np.abs(g.Y - 59) < 1.2), 'sand5'); g.re(k & (g.Z > -31) & (E(g.X) % 5 == 4), 'wood3'); fl = (g.X >= 8) & (g.X < 30) & (g.Y >= 62 + (g.X - 8) * .3) & (g.Y < 66 + (g.X - 8) * .3) & (g.Z > -34) & (g.Z < -30); s = star = (g.X + np.abs(g.Y - 59) < 8) & (g.Z > -31) & (g.Z < -28); g.put(s, 'red3'); g.put(s & (g.X + np.abs(g.Y - 59) < 4), 'cream5'); back(g, 'sand2', -50, 20, 54); return fin(g, 'Boxcar')
def boxcar_belt(): return belt('Boxcar', 'sand2', 'sand3', 'wood2', lambda z, X: [((z % 6 < 1), 'wood3'), ((X < 2), 'sand5')] + chev(z, X, 'red3', None, 24, 3, 9), 12)

# ---- UNCOMMON
def barn():
    g = new(44, 96); chassis(g, 'wood1', 'leaf2', 'leaf3', stud='cream5'); bed(g, 'wood1'); roller(g, 'gold3', 'wood2', 'red3'); k = (FZ(g.Z) + 60) % 12; post = (np.abs(g.X - 23) < 2) & (k < 4) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < 22); g.put(post, 'cream4'); g.put((np.abs(g.X - 23) < 2) & (k < 4) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 22) & (g.Y < 24), 'cream5')
    for y in (10, 16): g.put((np.abs(g.X - 23) < 1) & (g.Z >= -30) & (g.Z < 64) & (g.Y >= y) & (g.Y < y + 4), 'cream5')
    for z in (54, 14): q = np.hypot(g.Y - 11, g.Z - z); b = (q < 6) & (g.X >= 27) & (g.X < 35); g.put(b, 'gold3'); g.re(b & (FZ(q) % 2 == 0), 'gold4'); g.re(b & (E(g.X) % 4 == 2), 'gold2')
    top = np.where(g.X < 14, 62 - (g.X // 2) * 1.0, 55 - (g.X - 14) * 1.6); wall = (g.X < 30) & (g.Y >= 6) & (g.Y < np.minimum(top, 60)) & (g.Z >= -52) & (g.Z < -34); g.put(wall, 'red3'); g.re(wall & (FZ(g.X0 + 60) % 4 == 0), 'red2'); rf = (g.X < 34) & (g.Y >= top) & (g.Y < top + 4) & (g.Z >= -56) & (g.Z < -30) & (g.Y >= 24); g.put(rf, 'stone2'); g.re(rf & (E(g.Z) % 3 == 0), 'stone3'); g.re(rf & (g.Z >= -32), 'cream5')
    g.re(wall & (g.Z > -35) & ((np.abs(g.X - 21) < 2) | (np.abs(g.Y - 36) < 2)) & (g.X < 23) & (g.Y < 38), 'cream5'); lw = wall & (g.Z > -35) & (g.X < 8) & (g.Y >= 42) & (g.Y < 54); g.re(lw, 'cream5'); g.re(lw & (g.X < 6) & (g.Y >= 44) & (g.Y < 52), 'wood1'); g.put((g.X < 6) & (g.Y >= 44) & (g.Y < 48) & (g.Z >= -38) & (g.Z < -32), 'gold3'); throat(g, ('wood1', 'wood2'), '*gold', -36, 3)
    g.put((np.abs(g.X - 36) < 5) & (g.Y >= 6) & (g.Y < 50) & (np.abs(g.Z + 44) < 5), 'stone4'); g.re((np.abs(g.X - 36) < 5) & (g.Y < 50) & (np.abs(g.Z + 44) < 5) & (E(g.Y) % 5 == 0), 'stone2'); g.put((np.abs(g.X - 36) < 5 - (g.Y - 50) * .5) & (g.Y >= 50) & (g.Y < 58) & (np.abs(g.Z + 44) < 5 - (g.Y - 50) * .5), 'red3'); return fin(g, 'Barn')
def barn_belt(): return belt('Barn', 'wood2', 'wood3', 'wood1', lambda z, X: [((X % 6 == 5), 'wood1'), ((z * 5 + X * 3) % 29 < 2, 'gold3')] + chev(z, X, 'cream5', None, 24, 3, 9), 12)
def tire():
    g = new(44, 90); chassis(g, 'black1', 'iron2', 'gold3', stud='black0'); g.re(g.box(30, 31, 2, 5, -49, 73) & (((FZ(g.Z) + FZ(g.Y) + 60) // 4) % 2 == 0), 'black1'); bed(g, 'black0'); roller(g, 'gold3', 'black1', 'iron4')
    def tyre(x, cy, z, r, axis='x', t=4):
        q = np.hypot(g.Y - cy, g.Z - z) if axis == 'x' else np.hypot(g.X - x, g.Z - z); n = np.abs(g.X - x) if axis == 'x' else np.abs(g.Y - cy); k = (q < r) & (q > r * .42) & (n < t); g.put(k, 'black2'); a = np.arctan2(g.Y - cy, g.Z - z) if axis == 'x' else np.arctan2(g.X - x, g.Z - z); g.re(k & (q > r - 2) & (FZ((a + PI) / math.tau * 16) % 2 == 0), 'black1'); g.re(k & (n > t - 1.2) & (np.abs(q - r * .72) < 1), 'cream4'); g.put((q <= r * .42) & (n < t - 2), 'iron4'); g.put((q < r * .2) & (n < t), 'red3')
    for i, z in enumerate((54, 34, 14, -6)): tyre(23, 18, z, 10, 'x', 4)
    g.put((g.X >= 20) & (g.X < 26) & (g.Z >= -30) & (g.Z < 64) & (g.Y >= 6) & (g.Y < 8), 'iron2')
    for y in (9, 17, 25): tyre(30, y, 64 if False else -40, 11, 'y', 4)
    q = np.hypot(g.X0, g.Y - 34); a = np.arctan2(g.Y - 34, g.X0); big = (q < 34) & (q > 20) & (np.abs(g.Z + 40) < 9) & (g.Y >= 6); g.put(big, 'black2'); g.re(big & (q > 30) & (((FZ((a + PI) / math.tau * 32) + FZ((g.Z + 60) / 6)) % 2) == 0), 'black1'); g.re(big & (np.abs(q - 25) < 1.4) & (np.abs(g.Z + 40) > 7), 'cream5'); lg = big & (np.abs(g.Z + 40) > 7) & (np.abs(q - 28) < 1.5) & (FZ((a + PI) / math.tau * 12) % 3 == 0); g.re(lg, 'gold3'); rim = (q <= 21) & (q > 18) & (np.abs(g.Z + 40) < 8) & (g.Y >= 6); g.put(rim, 'iron4'); g.put((q <= 18) & (g.Y >= 6) & (g.Z < -46) & (g.Z > -50), 'iron1'); sp = (q <= 18) & (g.Y >= 6) & (np.abs(g.Z + 45) < 1.5) & (np.abs(((a / (math.tau / 10)) % 1) - .5) > .36); g.put(sp, 'red3'); g.put((q < 5) & (np.abs(g.Z + 44) < 3), 'gold3');
    for x, z in ((36, 20),): k = (np.abs(g.X - x) < 4) & (np.abs(g.Z - z) < 4) & (g.Y < 4); t = (g.Y - 2) / 12; c = (t >= 0) & (t < 1) & (np.maximum(np.abs(g.X - x), np.abs(g.Z - z)) < 4 * (1 - t) + .6); g.put(k, 'red2'); g.put(c, 'red3'); g.re(c & (np.abs(t - .5) < .15), 'cream5')
    return fin(g, 'Tire')
def tire_belt(): return belt('Tire', 'black2', 'black2', 'black0', lambda z, X: [(((z + X) // 3) % 4 == 0, 'black1'), ((X < 1), 'cream5'), ((X >= 14) & ((z // 4) % 2 == 0), 'gold3'), ((X >= 14) & ((z // 4) % 2 == 1), 'black0')] + chev(z, X, 'gold3', None, 30, 3, 9), 6)

# ---- RARE
def frog():
    g = new(46, 92); chassis(g, 'wood1', 'leaf1', 'leaf3', stud='pink4'); bed(g, 'leaf1'); roller(g, 'leaf3', 'leaf1', 'gold4')
    for i in range(6):
        z = 56 - i * 16; y = 10 + i * 2; q = np.hypot(g.X - 23, (g.Z - z) * .8); g.put((np.abs(g.X - 23) < 1.2) & (np.abs(g.Z - z) < 1.2) & (g.Y >= 6) & (g.Y < y), 'leaf2'); pad = (q < 6.4) & (g.Y >= y) & (g.Y < y + 2) & ~((g.X > 23) & (np.abs(g.Z - z) < 1.6)); g.put(pad, 'leaf3'); g.re(pad & (q > 5), 'leaf4')
        if i % 2 == 0: f = np.abs(g.X - 23) + np.abs(g.Z - z); g.put((f < 4) & (g.Y >= y + 2) & (g.Y < y + 4), 'pink3'); g.put((f < 2.6) & (g.Y >= y + 4) & (g.Y < y + 6), 'pink5'); g.put((f < 1.4) & (g.Y >= y + 4) & (g.Y < y + 8), 'gold4')
    bd = (np.abs(g.X0 / 35) ** 2.8 + np.abs((g.Y - 30) / 25) ** 2.8 + np.abs((g.Z + 42) / 18) ** 2.8) <= 1; bd &= g.Y >= 6; g.put(bd, 'leaf3'); g.re(bd & (g.Y < 24), 'cream4'); row = FZ(g.Y / 8); sp = g.shell(bd) & (g.Y > 40) & (np.hypot((g.along() + row % 2 * 7) % 14 - 7, g.Y % 8 - 4) < 2.6); g.re(sp, 'leaf2'); lip = bd & (g.Y >= 34) & (g.Y < 38) & (g.Z > -44); g.re(lip, 'leaf1')
    for yz in (0,): e = np.sqrt((g.X - 19) ** 2 + (g.Y - 56) ** 2 + (g.Z + 36) ** 2); g.put(e < 11, 'leaf3'); g.put((e < 11) & (g.Z > -29), 'gold4'); g.put((e < 11) & (g.Z > -28) & (np.abs(g.Y - 56) < 2) & (np.abs(g.X - 19) < 6), 'black0'); g.re((e < 11) & (g.Y > 61), 'leaf4')
    for x, z in ((34, -22),): k = (np.abs(g.X - x) < 7) & (g.Y >= 0) & (g.Y < 18) & (np.abs(g.Z - z) < 8); g.put(k, 'leaf3'); g.re(k & (g.Y > 15), 'leaf4')
    for dx in (-6, 0, 6): g.put((np.abs(g.X - 34 - dx) < 2.1) & (g.Y >= 0) & (g.Y < 10) & (g.Z >= -14) & (g.Z < -6), 'leaf4'); g.put((np.abs(g.X - 34 - dx) < 3.1) & (g.Y >= 0) & (g.Y < 8) & (g.Z >= -8) & (g.Z < -4), 'gold4')
    throat(g, ('pink1', 'pink2'), None, -26, 4); g.put((g.X < 4) & (g.Y >= 40) & (g.Y < 42) & (g.Z > -26) & (g.Z < -23), 'leaf1'); return fin(g, 'Frog')
def frog_belt(): return belt('Frog', 'pink2', 'pink3', 'pink1', lambda z, X: [((X < 2), 'pink1'), ((np.hypot((X % 10) - 5, (z % 10) - 5) < 1.6) & (X > 3), 'pink4')] + chev(z, X, 'cream5', None, 20, 3, 10), 20)
def burger():
    g = new(46, 92); chassis(g, 'red2', 'cream4', 'red3', stud='gold4'); g.re(g.box(30, 31, 2, 5, -49, 73) & ((FZ(g.Z) + 60) // 4 % 2 == 0), 'red3'); bed(g, 'wood1'); roller(g, 'gold3', 'red3', 'cream5')
    for i in range(12):                                            # fries fence: heights on a 5-step cycle
        z = 62 - i * 8; h = (18, 22, 16, 24, 20)[i % 5]; k = (g.X >= 21) & (g.X < 25) & (np.abs(g.Z - z) < 2.1) & (g.Y >= 6) & (g.Y < h); g.put(k, 'gold3'); g.re(k & (g.Y > h - 3), 'gold4')
    g.put((g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < 12), 'red3'); g.re((g.X >= 18) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 8) & (g.Y < 10), 'cream5')
    R = np.hypot(g.X0, (g.Z + 40) * 1.35); sq = (np.abs(g.X0 / 34) ** 3 + np.abs((g.Z + 40) / 20) ** 3) ** (1 / 3); th = np.arctan2(g.Z + 40, g.X0)
    for y0, y1, r, c in ((6, 14, .98, 'gold2'), (34, 36, 1.06, 'leaf3'), (36, 44, 1.0, 'wood1'), (44, 46, 1.04, 'gold4'), (46, 50, .98, 'red3'), (50, 54, 1.04, 'leaf3')): k = (sq < r + (.05 * np.sin(th * 12) if c == 'leaf3' else 0)) & (g.Y >= y0) & (g.Y < y1); g.put(k, c); g.re(k & (c == 'wood1') & (E(g.X0 + g.Y + 60) % 5 == 0), 'wood2')
    g.put((sq < .96) & (sq > .6) & (g.Y >= 14) & (g.Y < 34), 'cream3'); g.re((sq < .96) & (g.Y >= 14) & (g.Y < 34) & (E(g.Y) % 4 == 0), 'cream4'); dr = (sq < 1.06) & (sq > .9) & (g.Y >= 40 - (FZ((th + PI) / math.tau * 14) * 5 % 3) * 3) & (g.Y < 46) & (FZ((th + PI) / math.tau * 14) % 2 == 0); g.put(dr, 'gold4')
    for q, r in enumerate((1.0, 1.0, .97, .92, .85, .74, .58, .36)): k = (sq < r) & (g.Y >= 54 + q * 2.75) & (g.Y < 54 + (q + 1) * 2.75 + .5); g.put(k, 'gold3' if q > 1 else 'gold2')
    sd = g.shell(g.Y > 56) & (((E(g.X0 + 80) * 3 + E(g.Z + 80) * 5 + E(g.Y) * 2) % 13) == 0); g.re(sd, 'cream5'); e = (np.abs(g.X - 13) < 5) & (np.abs(g.Y - 62) < 5) & (g.Z > -25) & (sq < 1.02)
    throat(g, ('red1', 'red2'), '*gold', -22, 5); g.put((np.abs(g.X - 12) < 4.1) & (g.Y >= 58) & (g.Y < 66) & (g.Z >= -26) & (g.Z < -18), 'cream5'); g.put((np.abs(g.X - 12) < 2.1) & (g.Y >= 58) & (g.Y < 62) & (g.Z >= -18) & (g.Z < -17), 'black0'); g.re((np.abs(g.X - 11) < 2.1) & (g.Y >= 58) & (g.Y < 62) & (g.Z >= -20), 'black0'); g.put((np.abs(g.X0) < 2) & (np.abs(g.Z + 40) < 2) & (g.Y >= 70) & (g.Y < 86), 'wood3'); o = np.hypot(np.hypot(g.X0, g.Z + 40), g.Y - 86) < 4.4; g.put(o, 'leaf3'); g.re(o & (g.Z > -38), 'red3'); return fin(g, 'Burger')
def burger_belt(): return belt('Burger', 'cream4', 'cream4', 'cream3', lambda z, X: [(((z // 8) + (X // 8)) % 2 == 0, 'red3')] + chev(z, X, 'gold4', 'wood1', 24, 3, 8), 64)

# ---- EPIC
def mecha():
    g = new(48, 96); chassis(g, 'iron1', 'iron2', 'gold3', stud='*lava'); g.re(g.box(30, 31, 2, 5, -49, 73) & ((FZ(g.Z) + 60) % 16 < 8), 'iron3'); bed(g, 'black0'); roller(g, 'iron3', 'gold3', 'red3'); w, h = steprail(g, 'iron3', 'iron2', 14, 4, 30); g.re(w & ((FZ(g.Z) + 60) % 14 < 2), 'iron1'); g.re(w & ((FZ(g.Z) + 60) % 14 == 7) & (np.abs(g.Y - 11) < 1.2), 'gold3'); g.re(w & (g.Y > h - 3), 'red3')
    for z in (58, 20):                                             # piston arms
        g.put((g.X >= 27) & (g.X < 35) & (np.abs(g.Z - z) < 5) & (g.Y >= 2) & (g.Y < 14), 'iron2'); g.put((np.abs(g.X - 31) < 2.1) & (np.abs(g.Z - z) < 2.1) & (g.Y >= 14) & (g.Y < 24), 'iron5'); g.put((np.abs(g.X - 31) < 4.1) & (np.abs(g.Z - z) < 4.1) & (g.Y >= 24) & (g.Y < 30), 'red3'); g.put((np.abs(g.X - 31) < 2.1) & (np.abs(g.Z - z) < 2.1) & (g.Y >= 30) & (g.Y < 32), '*lava')
    hd = (g.X < 26 - np.maximum(0, g.Y - 60) * .5) & (g.Y >= 34) & (g.Y < 74) & (g.Z >= -54) & (g.Z < -26 - np.maximum(0, g.Y - 58) * .5); g.put(hd, 'iron4'); g.re(hd & (g.Y < 40), 'iron3'); g.re(hd & (g.X > 22) & (E(g.Y) % 6 == 0), 'iron2'); g.re(hd & (g.X < 4) & (g.Y > 60), 'red3'); g.put((g.X < 6) & (g.Y >= 72) & (g.Y < 78) & (g.Z >= -52) & (g.Z < -34), 'red3'); g.put((g.X < 4) & (g.Y >= 78) & (g.Y < 84) & (g.Z >= -50) & (g.Z < -42), 'red4')
    vz = (g.X < 24) & (g.Y >= 50 + (g.X // 8) * 2) & (g.Y < 58 + (g.X // 8) * 2) & (g.Z >= -30) & (g.Z < -24); g.put(vz, 'black1'); ey = (g.X >= 6) & (g.X < 20) & (g.Y >= 52 + (g.X // 8) * 2) & (g.Y < 56 + (g.X // 8) * 2) & (g.Z >= -26) & (g.Z < -24); g.put(ey, '*cyan'); g.put(ey & (np.abs(g.X - 13) < 2), '*white'); br = (g.X < 28) & (g.Y >= 60 + (g.X // 8) * 2) & (g.Y < 64 + (g.X // 8) * 2) & (g.Z >= -32) & (g.Z < -22) & (g.X >= 4); g.put(br, 'gold3')
    jw = (g.X >= 18) & (g.X < 32) & (g.Y >= 6) & (g.Y < 44) & (g.Z >= -50) & (g.Z < -26); g.put(jw, 'iron3'); g.re(jw & (E(g.Y) % 5 == 0), 'iron1'); g.re(jw & (g.Z > -28) & (np.abs(g.X - 25) < 3) & (g.Y > 12) & (g.Y < 40) & (E(g.Y) % 5 == 2), '*lava'); g.put((g.X >= 30) & (g.X < 38) & (np.hypot(g.Y - 52, g.Z + 40) < 10), 'iron2'); g.put((g.X >= 38) & (g.X < 40) & (np.hypot(g.Y - 52, g.Z + 40) < 6), 'gold3'); g.put((g.X >= 34) & (g.X < 38) & (g.Y >= 56) & (g.Y < 84) & (np.abs(g.Z + 42) < 2.1), 'iron4'); g.put((g.X >= 34) & (g.X < 38) & (g.Y >= 84) & (g.Y < 88) & (np.abs(g.Z + 42) < 2.1), '*lava'); throat(g, ('iron1', 'iron2'), '*cyan', -28, 4); t = (g.X < 18) & (g.Y >= 30) & (g.Y < 36) & (g.Z >= -28) & (g.Z < -24); g.put(t & (E(g.X) % 3 < 2), 'iron5'); return fin(g, 'Mecha')
def mecha_belt(): return belt('Mecha', 'iron2', 'iron2', 'iron1', lambda z, X: [((X >= 13) & (((z + X) // 3) % 2 == 0), 'gold3'), ((X >= 13) & (((z + X) // 3) % 2 == 1), 'black1'), ((X == 12), 'iron4')] + chev(z, X, '*cyan', 'iron4', 20, 3, 10), 8)
def volcano():
    g = new(48, 98); chassis(g, 'black0', 'stone0', 'stone2', stud='*lava'); sd = g.box(30, 31, 2, 5, -49, 73); g.re(sd & (np.abs(g.Y - 3.5 - np.sin(FZ(g.Z) * .4) * 1.2) < .9), '*lava'); bed(g, 'black0'); roller(g, 'stone2', 'black0', '*lava');
    for i in range(8):
        z = 60 - i * 12; h = (14, 20, 16, 24, 18, 26, 22, 28)[i]; p = np.maximum(np.abs(g.X - 23), np.abs(g.Z - z)); k = (p < 4.1) & (g.Y >= 6) & (g.Y < h); g.put(k, 'stone1' if i % 2 else 'stone0'); g.re(k & (g.Y >= h - 2), 'stone3'); g.put((np.abs(g.X - 23) < 3) & (np.abs(g.Z - z + 6) < 2.1) & (g.Y >= 6) & (g.Y < 12), '*lava')
    for q in range(16):                                            # cone: 16 courses, radius by a power curve, notched by 10 gullies
        y = 6 + q * 4; r = 1 - .62 * (q / 15) ** .75; th = np.arctan2(g.Z + 42, g.X0); e = np.sqrt((g.X0 / 40) ** 2 + ((g.Z + 42) / 22) ** 2); gul = np.abs(np.sin(th * 5 + .6)) < .24; k = (e < r) & (g.Y >= y) & (g.Y < y + 4); g.put(k, ('stone0', 'stone1', 'stone1', 'stone2')[q % 4]); g.re(k & gul & (e > r - .16), '*lava' if q > 3 else 'red2')
    e = np.sqrt((g.X0 / 40) ** 2 + ((g.Z + 42) / 22) ** 2); g.cut((e < .28) & (g.Y >= 64)); g.put((e < .3) & (g.Y >= 60) & (g.Y < 66), '*lava'); g.put((e < .2) & (g.Y >= 64) & (g.Y < 68), '*gold')
    for x, z, y, r in ((0, -42, 78, 8), (8, -40, 86, 6), (4, -46, 92, 6)): k = (np.abs((g.X - x) / r) ** 2.6 + np.abs((g.Y - y) / (r * .7)) ** 2.6 + np.abs((g.Z - z) / r) ** 2.6) <= 1; g.put(k, 'stone3'); g.re(k & (g.Y > y + 1), 'stone4')
    by = 46 + FZ(g.X / 4) * 2; ey = (g.X >= 6) & (g.X < 18) & (g.Y >= by) & (g.Y < by + 6) & (g.Z > -34) & (g.Z < -24); g.put(ey, 'black0'); g.put(ey & (g.Y >= by + 2) & (g.X >= 8) & (g.X < 16) & (g.Z > -26), '*gold'); g.put((g.X >= 4) & (g.X < 22) & (g.Y >= by + 6) & (g.Y < by + 10) & (g.Z > -36) & (g.Z < -22), 'stone2'); throat(g, ('black0', 'red1'), '*lava', -22, 5);
    for k in range(5): x = k * 4.2; L = 4 + (k % 2) * 4; t = (34 - g.Y) / L; g.put((np.abs(g.X - x) < 2.1) & (t >= 0) & (t < 1) & (g.Z >= -26) & (g.Z < -22), 'stone3')
    return fin(g, 'Volcano')
def volcano_belt(): return belt('Volcano', 'black1', 'black2', 'black0', lambda z, X: [(((z * 3 + X * 5) % 31 < 2) | ((z * 3 - X * 5) % 37 < 2), '*lava')] + chev(z, X, '*gold', '*lava', 18, 3, 11), 6)

# ---- LEGENDARY
def shark():
    g = new(48, 98); chassis(g, 'navy1', 'aqua2', 'cream4', stud='gold4'); bed(g, 'navy0'); roller(g, 'aqua3', 'navy1', 'cream5'); z_ = FZ(g.Z); h = 12 + 2 * E(3 * (1 + np.sin(g.Z * .2))) + np.clip((20 - z_) // 20, 0, 3) * 2; w = (g.X >= 20) & (g.X < 26) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < h); g.put(w, 'aqua2'); g.re(w & (g.Y > h - 3), 'cream5'); g.re(w & (g.Y > h - 5) & (g.Y <= h - 3), 'aqua4')
    for z in (44, 6): t = (g.Y - 12) / 22; f = (t >= 0) & (t < 1) & (np.abs(g.X - 30) < 2.1) & (g.Z > z - 8 + t * 10 - 8) & (g.Z < z + 10 - t * 10 + t * 2); g.put(f, 'iron3'); g.put((np.abs(g.X - 30) < 3) & (g.Y >= 2) & (g.Y < 12) & (np.abs(g.Z - z) < 8), 'aqua2')
    nose = np.clip((g.Z + 60) / 64, 0, 1); hw = 30 - 16 * np.maximum(0, (g.Z + 34) / 34) ** 1.4; up = (g.X < hw) & (g.Y >= 36) & (g.Y < 70 - np.maximum(0, g.Z + 44) * .52 - (g.X / 30) ** 2 * 12) & (g.Z >= -56) & (g.Z < 2); g.put(up, 'iron3'); g.re(up & (g.Y < 42), 'cream5'); g.re(up & (g.Y > 58), 'iron4' if False else 'iron3');
    for k in range(4): gl = up & (g.X > hw - 5) & (np.abs(g.Z + 50 - k * 4) < 1) & (g.Y > 44) & (g.Y < 56); g.re(gl, 'iron1')
    ck = (g.X >= 18) & (g.X < 30) & (g.Y >= 6) & (g.Y < 38) & (g.Z >= -56) & (g.Z < -24 + np.maximum(0, 16 - g.Y) * 1.2); g.put(ck, 'iron3'); g.re(ck & (g.X < 24), 'cream4'); g.re(ck & (g.Y < 12), 'cream5'); ez = (np.abs(g.X - 20) < 14) & (np.abs(g.Y - 52) < 3) & (np.abs(g.Z + 24) < 3) & (g.X < hw + 1) & (g.X > hw - 4); g.put(ez, 'black0'); g.put(ez & (g.Y > 52) & (g.Z > -24), '*gold'); bw = (g.X < hw + 2) & (g.X > hw - 6) & (g.Y >= 55) & (g.Y < 59) & (g.Z > -32) & (g.Z < -16); g.put(bw, 'iron2'); ns = (np.abs(g.X - 5) < 1.2) & (g.Z > -1) & (g.Y >= 42) & (g.Y < 44) & up; g.re(ns, 'iron1')
    for row, (off, L) in enumerate(((1, 8), (6, 6))):              # two rows of triangular teeth on a 6-cell pitch along the jaw line
        for k in range(11):
            z = -30 + k * 3; x = float(np.clip(30 - 16 * max(0, (z + 34) / 34) ** 1.4, 8, 30)) - off - 1; t = (36 - g.Y) / L; g.put((np.abs(g.X - x) < 2.1 * (1 - t) + .4) & (np.abs(g.Z - z) < 1.6 * (1 - t) + .4) & (t >= 0) & (t < 1) & (k % 2 == row), 'cream5')
    for k in range(6): z = -34 + k * 5; t = (g.Y - 16) / 8; g.put((np.abs(g.X - 20) < 2.1 * (1 - t) + .4) & (np.abs(g.Z - z) < 2 * (1 - t) + .4) & (t >= 0) & (t < 1) & (z < -10), 'cream5')
    t = (g.Y - 64) / 28; f = (t >= 0) & (t < 1) & (g.X < 2.1) & (g.Z < -30 - t * 14) & (g.Z > -52 - t * 4); g.put(f, 'iron3'); g.re(f & (t > .8), 'iron2'); throat(g, ('red1', 'pink1'), None, -30, 4); g.put((g.X >= 30) & (g.X < 46) & (g.Y >= 14) & (g.Y < 18) & (g.Z > -50 + (g.X - 30)) & (g.Z < -24 - (g.X - 30) * .4), 'iron3'); return fin(g, 'Shark')
def shark_belt(): return belt('Shark', 'navy2', 'navy3', 'navy1', lambda z, X: [((z + E(4 * np.sin(X * .5))) % 12 < 2, 'aqua3')] + chev(z, X, 'cream5', 'aqua4', 20, 3, 11) + [((X >= 14), 'aqua2')], 6)
def clockwork():
    g = new(46, 100); chassis(g, 'wood1', 'wood2', 'gold3', stud='gold4'); g.re(g.box(30, 31, 2, 5, -49, 73) & ((FZ(g.Z) + 60) % 10 < 2), 'gold2'); bed(g, 'black0'); roller(g, 'gold2', 'wood1', 'gold4')
    g.tags = {}
    def gear(x, cy, z, r, n, ax, t, c, c2):
        a, b, m = (g.Y - cy, g.Z - z, np.abs(g.X - x)) if ax == 'x' else (g.X0 - x, g.Y - cy, np.abs(g.Z - z)); q = np.hypot(a, b); th = np.arctan2(b, a); R = r - 2 * (((th / (math.tau / n)) % 1) > .5); k = (q < R) & (m < t); g.put(k, c); g.tags[(ax, x, z)] = k | ((q < r * .2) & (m < t + 1.2)); g.re(k & (q > r - 4) & (m > t - 1), c2); hol = (q > r * .34) & (q < r * .66) & (np.abs(((th / (math.tau / 5)) % 1) - .5) < .3) & (m < t); g.re(hol, 'wood0'); g.put((q < r * .2) & (m < t + 1.2), 'red3')
    for i, z in enumerate((52, 32, 12, -8)): gear(23, 18, z, 10, 10, 'x', 3, 'gold3' if i % 2 else 'iron3', 'gold4' if i % 2 else 'iron5')
    g.put((g.X >= 20) & (g.X < 26) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < 8), 'wood2')
    tw = (g.X < 28) & (g.Y >= 6) & (g.Y < 78) & (g.Z >= -52) & (g.Z < -32); g.put(tw, 'wood3'); g.re(tw & (FZ(g.X0 + 60) % 8 == 0), 'wood1'); g.re(tw & (g.X >= 24), 'wood2');
    for y in (38, 74): g.put((g.X < 30) & (g.Y >= y) & (g.Y < y + 4) & (g.Z >= -54) & (g.Z < -30), 'gold3'); g.re((g.X < 30) & (g.Y >= y + 1) & (g.Y < y + 3) & (g.Z > -31) & (E(g.X) % 3 == 0), 'gold5')
    for q in range(9): g.put((g.X < 28 - q * 3) & (g.Y >= 78 + q * 2) & (g.Y < 80 + q * 2) & (g.Z >= -52 + q) & (g.Z < -32 - q), 'red2' if q % 2 else 'red3')
    q = np.hypot(g.X0, g.Y - 57); th = np.arctan2(g.X0, g.Y - 57); f = (q < 17) & (g.Z >= -32) & (g.Z < -29); g.put(f, 'gold3'); g.put((q < 14) & (g.Z >= -32) & (g.Z < -29), 'cream5'); tk = (q > 10) & (q < 13) & (np.abs((((th + PI) / (PI / 6)) + .5) % 1 - .5) * q < 2.4) & (g.Z >= -30) & (g.Z < -28); g.put(tk & (np.abs((((th + PI) / (PI / 6)) + .5) % 1 - .5) < .16), 'wood1'); g.re((q < 13) & (g.Z >= -30) & (g.X0 > -1) & (g.X0 < 1.2) & (g.Y > 57) & (g.Y < 68), 'black0'); g.re((q < 13) & (g.Z >= -30) & (np.abs(g.Y - 57 - g.X0 * .5) < 1) & (g.X0 > 0) & (g.X0 < 9), 'red3'); g.put((q < 2.1) & (g.Z >= -30) & (g.Z < -26), 'gold4'); gear(34, 46, -40, 14, 14, 'z', 3, 'gold2', 'gold4'); gear(-34, 46, -40, 14, 14, 'z', 3, 'gold2', 'gold4'); g.put((np.abs(g.X - 36) < 3) & (np.abs(g.Z + 46) < 3) & (g.Y >= 6) & (g.Y < 70), 'gold3'); g.re((np.abs(g.X - 36) < 3) & (np.abs(g.Z + 46) < 3) & (g.Y < 70) & (E(g.Y) % 6 == 0), 'gold5'); g.put((np.abs(g.X - 36) < 4.1) & (np.abs(g.Z + 46) < 4.1) & (g.Y >= 70) & (g.Y < 74), 'wood1'); throat(g, ('wood1', 'gold2'), '*gold', -34, 3); return fin(g, 'Clockwork')
def clockwork_belt(): return belt('Clockwork', 'wood2', 'wood3', 'wood0', lambda z, X: [((X % 8 == 7), 'wood1'), ((X >= 12) & (X < 14), 'gold3'), ((X >= 12) & (X < 14) & (z % 6 < 2), 'gold5')] + chev(z, X, 'gold4', 'gold2', 20, 3, 10), 5)

# ---- MYTHIC
def phoenix():
    g = new(52, 112, -62, 80); chassis(g, 'red0', 'red1', 'gold3', stud='*gold'); bed(g, 'red0'); roller(g, 'gold3', 'red2', '*lava');
    for i in range(8):                                             # feather rail: overlapping blades, 12 pitch, red -> orange -> gold
        z = 62 - i * 12; h = 16 + i * 2; t = np.clip((g.Y - 6) / h, 0, 1); k = (g.X >= 20) & (g.X < 26) & (g.Y >= 6) & (g.Y < 6 + h) & (g.Z < z + 2 - t * 6) & (g.Z > z - 12 - t * 2 + t ** 3 * 8); g.put(k, 'red2'); g.re(k & (t > .4), 'red3'); g.re(k & (t > .65), 'gold3'); g.re(k & (t > .85), '*gold'); g.re(k & (np.abs(g.Z - z + 5 + t * 3) < .6) & (t < .85), 'gold4')
    for i in range(7):                                             # wings: 7 fans a side, angle 20 + 13 i degrees
        a = math.radians(16 + i * 12); L = 50 - abs(i - 3) * 3; dx, dy = math.cos(a), math.sin(a); u = (g.X - 16) * dx + (g.Y - 34) * dy; v = np.abs(-(g.X - 16) * dy + (g.Y - 34) * dx); w = 5.2 * np.sqrt(np.clip(1 - (u / L - .45) ** 2 * 2.4, 0, 1)); k = (u > 0) & (u < L) & (v < w) & (np.abs(g.Z + 46 - (i % 2) * 2) < 2.1) & (g.Y >= 8); f = u / L; g.put(k, 'red2'); g.re(k & (f > .35), 'red3'); g.re(k & (f > .6), 'gold3'); g.re(k & (f > .82), '*gold'); g.re(k & (v < .8) & (f < .82), 'gold4')
    bd = (np.abs(g.X0 / 24) ** 2.6 + np.abs((g.Y - 34) / 30) ** 2.6 + np.abs((g.Z + 40) / 14) ** 2.6) <= 1; bd &= g.Y >= 6; g.put(bd, 'red3'); g.scales(bd, 8, 6, 'red1', 'red3', 'gold3'); hd = (np.abs(g.X0 / 15) ** 3 + np.abs((g.Y - 66) / 13) ** 3 + np.abs((g.Z + 34) / 13) ** 3) <= 1; g.put(hd, 'red3'); g.re(hd & (g.Y < 62), 'gold3'); t = (g.Z + 26) / 16; bk = (t >= 0) & (t < 1) & (g.X < 8 * (1 - t) + 1.2) & (g.Y >= 60 - t * 6) & (g.Y < 70 - t * 8); g.put(bk, 'gold3'); g.re(bk & (g.Y < 63 - t * 7), 'gold2'); g.re(bk & (g.X < 1.2), 'gold5')
    ey = (g.X >= 8) & (g.X < 16) & (g.Y >= 66) & (g.Y < 72) & (g.Z > -30) & (g.Z < -22); g.put(ey & hd, 'black0'); g.re(ey & hd & (g.Y < 70) & (g.Z > -27), '*gold'); g.put((g.X >= 6) & (g.X < 18) & (g.Y >= 72 + E(g.X - 6)) & (g.Y < 76 + E(g.X - 6)) & (g.Z > -34) & (g.Z < -22), 'gold3')
    for i in range(5): a = math.radians(60 + i * 15); L = 26 - abs(i - 2) * 4; x0 = (i - 2) * 4; u = g.Y - 76; k = (u > -2) & (u < L) & (np.abs(g.X0 - x0 - u * (i - 2) * .22) < 2.6 * (1 - u / L) + .6) & (np.abs(g.Z + 38 + u * .3) < 2.1); g.put(k, 'red3'); g.re(k & (u > L * .4), 'gold3'); g.re(k & (u > L * .7), '*gold')
    throat(g, ('red0', 'red2'), '*lava', -28, 4); return fin(g, 'Phoenix')
def phoenix_belt(): return belt('Phoenix', 'red1', 'red2', 'red0', lambda z, X: [(((z + X) % 9 < 1), 'gold2')] + chev(z, X, '*gold', '*lava', 18, 3, 11) + [((X >= 14), 'gold3'), ((X >= 14) & (z % 6 < 2), '*gold')], 18)

# ---- SECRET
def prism():
    g = new(56, 110, -62, 80); chassis(g, 'purple0', 'cream5', 'gold4', stud='*white'); hue = ('red4', 'gold3', 'gold5', 'leaf4', 'aqua4', 'ice3', 'purple4', 'pink4'); hz = FZ((g.Z + 60) / 8) % 8
    for i, c in enumerate(hue): g.re(g.box(30, 31, 2, 5, -49, 73) & (hz == i), c)
    bed(g, 'purple0'); roller(g, 'cream5', 'pink4', '*white'); gk = ('*lava', '*gold', '*lime', '*cyan', '*violet', '*mag')
    for i in range(6):                                             # rail crystals, one hue each: square prism + 4-course point, lit left face
        z = 58 - i * 16; H = 18 + i * 4; c = ('red', 'gold', 'leaf', 'aqua', 'ice', 'pink')[i]; p = np.maximum(np.abs(g.X - 23), np.abs(g.Z - z)); t = np.clip((g.Y - H) / 8, 0, 1); k = (g.Y >= 6) & (g.Y < H + 8) & (p < 4.1 * (1 - t) + .3); g.put(k, c + '3'); g.re(k & (g.X < 23), c + '4'); g.re(k & (t > .3), c + '5'); g.put((np.abs(g.X - 23) < 2.1) & (np.abs(g.Z - z) < 5) & (g.Y >= 10) & (g.Y < H - 4) & (E(g.Y) % 2 == 0), gk[i]); g.put((p < 6.1) & (g.Y >= 6) & (g.Y < 10), 'cream5'); g.put((p < 6.1) & (g.Y >= 8) & (g.Y < 10), 'gold4')
    g.put((g.X >= 21) & (g.X < 25) & (g.Z >= -30) & (g.Z < 64) & (g.Y >= 6) & (g.Y < 9), 'cream4')
    q = np.hypot(g.X0, g.Y - 26); arc = (g.Y >= 26); b = FZ((q - 20) / 4)                                   # rainbow arch, 8 bands of 4 cells, stepping back 2 per band
    for i, c in enumerate(hue): k = (b == 7 - i) & (g.Z >= -50) & (g.Z < -30 - (7 - i) * 2 + 8) & (np.where(arc, True, (g.X >= 20) & (g.X < 52) & (FZ((g.X - 20) / 4) == 7 - i)) & (g.Y >= 6)); k = np.where(arc, (b == 7 - i), (g.X >= 20) & (FZ((g.X - 20) / 4) == 7 - i)) & (g.Z >= -50) & (g.Z < -36 + i * 2) & (g.Y >= 6); g.put(k, c); g.re(k & (np.where(arc, q, g.X) % 4 < 1), 'cream5')
    for s, (x, y, r, H) in enumerate(((0, 62, 8, 34), (14, 58, 6, 24), (27, 50, 5, 18))): t = np.clip((g.Y - y - H * .6) / (H * .4), 0, 1); p = np.maximum(np.abs(g.X - x), np.abs(g.Z + 42)); k = (g.Y >= y - 6) & (g.Y < y + H) & ((g.Z > -50) | (g.Y > 60)) & (p < r * (1 - t) + .3); g.put(k, ('pink4', 'ice4', 'purple4')[s]); g.re(k & (g.X < x), ('pink5', 'ice5', 'purple5')[s]); g.put(k & (p < r * .5) & False, 'cream5'); g.put((np.abs(g.X - x) < max(1.2, r * .3)) & (np.abs(g.Z + 42 - r) < 1.2) & (g.Y >= y) & (g.Y < y + H * .55), ('*mag', '*cyan', '*violet')[s])
    throat(g, ('purple1', 'purple2'), '*white', -36, 3); dm = g.X + np.abs(g.Y - 20); bk = (g.Z >= -50) & (g.Z < -48) & (dm < 18)
    for i in range(6): g.put(bk & (FZ(dm / 3) == i), gk[i])
    return fin(g, 'Prism')
def prism_belt():
    hue = ('*lava', '*gold', '*lime', '*cyan', '*violet', '*mag'); return belt('Prism', 'purple1', 'purple1', 'purple0', lambda z, X: [((X < 12) & (((z - X + 180) % 72) // 12 == i) & ((z - X + 180) % 12 < 3), c) for i, c in enumerate(hue)] + [((X >= 14), 'cream5'), ((X >= 14) & (z % 6 < 2), 'gold4')], 12)

MORE = [('Cobble', 'Common', cobble), ('Boxcar', 'Common', boxcar), ('Barn', 'Uncommon', barn), ('Tire', 'Uncommon', tire), ('Frog', 'Rare', frog), ('Burger', 'Rare', burger), ('Mecha', 'Epic', mecha), ('Volcano', 'Epic', volcano), ('Shark', 'Legendary', shark), ('Clockwork', 'Legendary', clockwork), ('Phoenix', 'Mythic', phoenix), ('Prism', 'Secret', prism)]
