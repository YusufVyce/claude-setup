# Fine side props: sculpted on their own grid with 1-cell (0.3 stud) steps instead of the body's 2-cell blocks, so a tulip is a tulip.
# RAILS[name](g, add) clears nothing itself: apply() removes the old side pieces, then the function builds a low curb (coarse) and adds props.
from ts_kit import *
from vg import VG
def new_(hw=14, h=48, d=14): return VG(hw, h, -d, d, PAL.names, list(G.GLOW))
def L(p, prof, c, x=0, z=0, sx=1, sz=1, mod=None):
    """lathe round Y: prof = [(y, r) ...]; mod(angle) scales the radius"""
    y = np.array([a for a, _ in prof], float); r = np.array([b for _, b in prof], float); R = np.interp(p.Y, y, r); a = np.arctan2(p.X0 - x, p.Z - z); R = R * (mod(a) if mod else 1); k = (p.Y >= y[0]) & (p.Y < y[-1]) & (np.hypot((p.X0 - x) / sx, (p.Z - z) / sz) < R); p.put(k, c); return k
def LX(p, prof, c, y=0, z=0):
    """lathe round X (wheels): prof = [(x, r) ...]"""
    X = np.array([a for a, _ in prof], float); r = np.array([b for _, b in prof], float); k = (p.X0 >= X[0]) & (p.X0 < X[-1]) & (np.hypot(p.Y - y, p.Z - z) < np.interp(p.X0, X, r)); p.put(k, c); return k
def S(p, x, y, z, r, c, ry=None, rz=None): k = ((p.X0 - x) / r) ** 2 + ((p.Y - y) / (ry or r)) ** 2 + ((p.Z - z) / (rz or r)) ** 2 < 1; p.put(k, c); return k
def K(p, a, b, r0, r1, c):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((p.X0 - a[0]) * d[0] + (p.Y - a[1]) * d[1] + (p.Z - a[2]) * d[2]) / max(1e-6, d @ d), 0, 1); k = (p.X0 - a[0] - t * d[0]) ** 2 + (p.Y - a[1] - t * d[1]) ** 2 + (p.Z - a[2] - t * d[2]) ** 2 < (r0 + (r1 - r0) * t) ** 2; p.put(k, c); return k
def C(p, pts, r0, r1, c, n=14):
    P = [np.array(q, float) for q in pts]; f = lambda t: (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; M = np.zeros(p.m.shape, bool); cs = c if isinstance(c, tuple) else (c,)
    for i in range(n): M |= K(p, f(i / n), f((i + 1) / n), r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, cs[i % len(cs)])
    return M
def B(p, x0, x1, y0, y1, z0, z1, c): k = (p.X0 >= x0) & (p.X0 < x1) & (p.Y >= y0) & (p.Y < y1) & (p.Z >= z0) & (p.Z < z1); p.put(k, c); return k
def ang(p, x=0, z=0): return np.arctan2(p.X0 - x, p.Z - z)
def sect(p, n, x=0, z=0, tw=0): return FZ((ang(p, x, z) + PI + tw) / math.tau * n)
def lit(p, k, c, dy=.0): p.re(k & (p.Y > dy), c)

# ------------------------------------------------------------------ the kit
def tulip(c):
    p = new_(); L(p, [(0, 5), (2, 5), (3, 3.4)], 'wood1'); C(p, ((0, 2, 0), (0, 8, 0), (0, 17, 0)), 1.1, 1.1, 'leaf2')
    for s in (-1, 1): C(p, ((s, 2, 0), (s * 6, 8, s * 1), (s * 4.6, 15, s * 2)), 2, .7, ('leaf3', 'leaf3', 'leaf4'))
    k = L(p, [(16, 1.4), (18, 4), (21, 5), (24, 4.4), (27, 3.6)], c + '3', mod=lambda a: 1 + .06 * np.cos(3 * a)); tip = (p.Y > 24.5) & (np.cos(3 * ang(p)) < -.1); p.m[tip & k] = 0; p.re(k & (np.cos(3 * ang(p)) > .55), c + '4'); p.re(k & (np.abs(np.cos(1.5 * ang(p))) < .16), c + '2'); S(p, 0, 23, 0, 2, 'gold4'); return p
def melon():
    p = new_(14, 26, 14); q = np.hypot(p.Z, p.Y - 14); s = (np.abs(p.X0) < 4 - (14 - p.Y) * .02) & (p.Y < 14); k = s & (q < 13.5); p.put(k, 'red3'); p.re(k & (q > 10.6), 'cream5'); p.re(k & (q > 11.6), 'leaf3'); p.re(k & (q > 12.6), 'leaf1')
    for z, y in ((-6, 11), (0, 11), (6, 11), (-3, 7), (3, 7), (0, 4)): p.re(k & (np.hypot((p.Z - z) * 1.4, p.Y - y) < 1.2) & (np.abs(p.X0) > 2), 'black0')
    p.re(k & (p.Y > 12.9) & (q < 10.6), 'red4'); return p
def pumpkin(s=1.0, face=False):
    p = new_(); k = L(p, [(0, 5 * s), (2, 7 * s), (5, 8 * s), (9, 7 * s), (11, 4.6 * s)], 'orange3', mod=lambda a: .9 + .1 * np.abs(np.cos(4 * a))); p.re(k & (np.abs(np.cos(4 * ang(p))) < .3), 'orange2'); p.re(k & (np.abs(np.cos(4 * ang(p))) > .96) & (p.Y > 5), 'orange4'); C(p, ((0, 10, 0), (0, 14, 0), (2, 15, 0)), 1.3, .9, 'leaf1'); C(p, ((0, 11, 0), (-4, 13, 2), (-5, 10, 3)), .8, .6, 'leaf3'); return p
def toadstool(c='red', s=1.0):
    p = new_(); L(p, [(0, 3 * s), (3, 2.4 * s), (9, 2 * s), (11, 2.6 * s)], 'cream4'); L(p, [(9, 6.6 * s), (10, 7 * s)], 'cream3'); k = L(p, [(10, 7.4 * s), (12, 7 * s), (15, 5 * s), (17, 2 * s), (17.6, .6)], c + '3')
    for a, y, r in ((.3, 11.5, 1.6), (1.6, 12.5, 1.4), (2.9, 11.5, 1.6), (4.2, 12.5, 1.4), (5.4, 11.6, 1.5), (0, 15, 1.2), (2.2, 15, 1.2), (4.3, 15, 1.2)): R = np.interp(y, [10, 12, 15, 17], [7.4, 7, 5, 2]) * s; p.re(k & ((p.X0 - math.sin(a) * R) ** 2 + (p.Y - y) ** 2 + (p.Z - math.cos(a) * R) ** 2 < r * r * 2), 'cream5')
    return p
def gift(c, t):
    p = new_(); k = B(p, -6, 6, 0, 10, -6, 6, c + '3'); p.re(k & (np.abs(p.X0) < 1.2), t); p.re(k & (np.abs(p.Z) < 1.2), t); k = B(p, -7, 7, 9, 12, -7, 7, c + '4'); p.re(k & (np.abs(p.X0) < 1.2), t); p.re(k & (np.abs(p.Z) < 1.2), t)
    for s in (-1, 1): C(p, ((0, 12, 0), (s * 5, 18, 0), (s * 5, 12.6, 0)), 1.1, 1.1, t); K(p, (0, 12.4, 0), (s * 3, 12.4, 4), 1, .7, t)
    S(p, 0, 12.8, 0, 1.7, t); return p
def cane():
    p = new_(14, 34, 14); M = C(p, ((0, 0, 4), (0, 12, 4), (0, 22, 4)), 1.8, 1.8, 'cream5'); M |= C(p, ((0, 21, 4), (0, 31, 4), (0, 30, -1)), 1.8, 1.8, 'cream5'); M |= C(p, ((0, 30, -1), (0, 29, -5.4), (0, 23, -5)), 1.8, 1.6, 'cream5'); p.re(M & (FZ((p.Y + p.X0 + p.Z * 1.2) / 2.5) % 2 == 0), 'red3'); S(p, 0, 12, 5, 1.6, 'red3');
    for s in (-1, 1): C(p, ((0, 12, 6), (s * 4, 15, 7), (s * 3.4, 11, 7)), 1, .9, 'leaf3')
    return p
def crystal(c, hi, lo, hs=(24, 15, 12), base='stone2', glow=False):
    """faceted six-sided prisms with pointed tips, light and dark facets"""
    p = new_(14, 40, 14); L(p, [(0, 6.4), (2, 6), (4, 3)], base, mod=lambda a: 1 + .08 * np.cos(5 * a))
    for (x, z, lx, lz, r), h in zip(((0, 0, .3, 0, 3.4), (-3.6, 2, -3.4, 1.4, 2.5), (3.4, -2, 3.6, -1, 2.3), (1.4, 4, 1, 3.4, 1.8)), hs + (hs[-1] * .75,)):
        t = np.clip((p.Y - 1) / h, 0, 1); dx, dz = p.X0 - x - lx * t, p.Z - z - lz * t; a = np.arctan2(dx, dz); f = FZ((a + PI) / math.tau * 6); m = (a + PI) % (math.tau / 6) - math.tau / 12; rr = np.hypot(dx, dz) * np.cos(m); k = (p.Y >= 1) & (p.Y < 1 + h) & (rr < r * np.where(t < .66, .84 + .16 * t / .66, (1 - t) / .34)); p.put(k, c); p.re(k & (f % 3 == 0), hi); p.re(k & (f % 3 == 2), lo); p.re(k & (t > .64) & (t < .7), hi)
    return p
def mossrock(c='stone', s=1.0, fl=True):
    p = new_(); rng = np.random.default_rng(int(s * 100)); M = np.zeros(p.m.shape, bool)
    for x, y, z, r in ((0, 3, 0, 6), (-3, 3, 3, 4), (3, 2.4, -3, 4.4), (1, 6, 1, 4)): M |= (np.abs(p.X0 - x) / (r * s * 1.05)) ** 3.2 + (np.abs(p.Y - y * s) / (r * s * .95)) ** 3.2 + (np.abs(p.Z - z) / (r * s)) ** 3.2 < 1
    M &= (p.X0 + p.Y * .7 + p.Z * .4 < 10 * s); p.put(M, c + '3'); p.re(M & (p.X0 - p.Z > 4), c + '2'); p.re(M & (p.X0 - p.Z < -5), c + '4'); o = np.pad(M, 1); top = M & ~o[1:-1, 2:, 1:-1]; th = M & (~np.pad(M, ((0, 0), (0, 2), (0, 0)))[:, 2:, :]) & (p.Y > 3); p.re(th, 'leaf3'); p.re(top & (p.Y > 3) & ((FZ(p.X0 + 20) + FZ(p.Z + 20) * 3) % 5 == 0), 'leaf4')
    if fl:
        for (dx, dz) in ((2, 0), (-2, 0), (0, 2), (0, -2)): S(p, -2 + dx, 8.4 * s, 1 + dz, 1.3, 'pink4', 1)
        S(p, -2, 9 * s, 1, 1.1, 'gold4')
    return p
def flame(p, y, s=1.0, cols=('red3', 'orange3', 'gold4'), core='*gold'):
    """one licking flame: red skin, orange and gold tongues showing on all four faces"""
    h = 14 * s; t = np.clip((p.Y - y) / h, 0, 1); dx, dz = p.X0 - 1.3 * s * np.sin(t * 5) * t, p.Z - 1.0 * s * np.cos(t * 4) * t; w = 4.6 * s * np.where(t < .28, .72 + t, ((1 - t) / .72) ** 1.1); k = (p.Y >= y) & (p.Y < y + h) & (np.hypot(dx, dz) < w); p.put(k, cols[0]); m = np.minimum(np.abs(dx), np.abs(dz)); p.re(k & (t < .72) & (m < w * .52), cols[1]); p.re(k & (t < .5) & (m < w * .34), cols[2]); p.re(k & (t < .32) & (m < w * .2), core); return k
def brazier(stone='black', metal='gold'):
    p = new_(14, 44, 14); L(p, [(0, 5.4), (2, 5.4), (3, 3), (4, 2.4), (13, 2), (15, 3)], stone + '2'); L(p, [(7, 3), (9, 3)], metal + '3'); k = L(p, [(15, 3), (17, 5), (20, 6.2), (22, 6.4)], metal + '2', mod=lambda a: 1 + .04 * np.cos(8 * a)); L(p, [(21, 6.8), (22.6, 6.8)], metal + '4'); p.re(k & (sect(p, 8) % 2 == 0) & (p.Y < 21), metal + '3'); L(p, [(22, 5.4), (23, 5)], '*lava'); flame(p, 22.5, 1.1); return p
def coil():
    p = new_(14, 44, 14); L(p, [(0, 6), (2, 6), (3, 4.6)], 'navy2'); L(p, [(2, 5), (3, 5)], 'gold3'); L(p, [(3, 2.4), (24, 2.4)], 'iron1'); R = np.hypot(p.X0, p.Z); h = (p.Y - 3 - (ang(p) + PI) / math.tau * 3) % 3; k = (p.Y >= 4) & (p.Y < 23) & (R < 4.4) & (h < 1.7); p.put(k, 'orange3'); p.re(k & (h < .8), 'orange4'); L(p, [(23, 4.6), (25, 4.6), (26, 2)], 'gold3'); L(p, [(26, 1.6), (29, 1.6)], 'iron3'); T = (np.hypot(R - 4.4, p.Y - 30) < 2.1); p.put(T, 'iron5'); p.re(T & (p.Y < 29.4), 'iron3'); S(p, 0, 31, 0, 2.6, '*cyan'); return p
def pinwheel(c):
    p = new_(14, 38, 14); L(p, [(0, 4), (1.6, 4), (3, 1.4)], 'cream4'); K(p, (0, 1, 0), (0, 20, 0), .9, .9, 'wood3'); u, v = p.X0, p.Y - 23; r = np.hypot(u, v); a = np.arctan2(v, u); k = (r < 9) & (np.abs(p.Z - 1) < 1.4); p.put(k, 'cream5'); p.re(k & (((a / math.tau * 6 + r * .07) % 1) < .5), c + '3'); p.re(k & (r > 7.9), c + '4'); p.put((r < 2.2) & (p.Z >= 0) & (p.Z < 4), 'gold4'); return p
def cloud():
    p = new_(14, 20, 14)
    for x, y, z, r in ((0, 3.4, -5, 4.6), (0, 4.4, 0, 5.6), (0, 3.2, 6, 4.4), (-2, 5, -2, 4), (2, 5, 3, 4)): S(p, x, y, z, r, 'cream5', r * .9)
    k = p.m > 0; p.re(k & (p.Y < 2), 'ice4'); p.re(k & (p.Y < 1), 'ice3'); p.m[p.Y < 0] = 0; return p
def planet(c, ring=True):
    p = new_(14, 30, 14); L(p, [(0, 4), (1, 4), (2, 2)], 'gold3'); L(p, [(2, 1), (9, 1)], 'gold2'); k = S(p, 0, 14, 0, 5.4, c + '3'); b = FZ(p.Y - .25 * p.X0); p.re(k & (b % 4 == 0), c + '4'); p.re(k & (b % 4 == 2), c + '2')
    q = np.hypot(p.X0, p.Z); y = p.Y - 14 - p.X0 * .3; R_ = (np.abs(y) < .7) & (q > 6.2) & (q < 8.8); p.put(R_, 'gold4'); p.re(R_ & (q < 7.2), 'gold2'); return p
def fish(c):
    p = new_(14, 24, 14); K(p, (0, 0, 0), (0, 4, 0), 3, 2, 'ice4'); L(p, [(0, 6), (1.5, 6), (3, 4)], 'cream5'); k = ((p.X0 / 3) ** 2 + ((p.Y - 9) / (5 - np.abs(p.Z - 1) * .05)) ** 2 + ((p.Z - 1) / 9) ** 2 < 1); p.put(k, c + '3'); p.re(k & (p.Y < 7.4), 'cream5'); sc = k & (p.Z > -6) & (p.Z < 4) & ((FZ(p.Z) + FZ(p.Y) * 2) % 4 == 0) & (p.Y > 7.4); p.re(sc, c + '4'); p.re(k & (np.abs(p.Z - 5) < .6), c + '2')
    t = (np.abs(p.X0) < 1.1) & (p.Z < -6) & (p.Z > -13) & (np.abs(p.Y - 9) < 1 + (-6 - p.Z) * .85) & ~((p.Z < -11) & (np.abs(p.Y - 9) < 2)); p.put(t, c + '2'); p.re(t & (FZ(p.Y) % 2 == 0), c + '4'); f = (np.abs(p.X0) < 1.1) & (p.Y > 12.4) & (p.Y < 17 - np.abs(p.Z) * .5) & (np.abs(p.Z) < 5); p.put(f, c + '2'); p.re(f & (FZ(p.Z) % 2 == 0), c + '4')
    for s in (-1, 1): p.put((np.hypot(p.Y - 10, p.Z - 6.6) < 1.5) & (np.abs(p.X0 - s * 2.2) < .9), 'cream5'); p.put((np.hypot(p.Y - 10, p.Z - 7) < .9) & (np.abs(p.X0 - s * 2.8) < .9), 'black0'); K(p, (s * 2.4, 7.6, 2), (s * 4.6, 5.6, -1), 1.2, .7, c + '4')
    p.put((np.abs(p.Y - 8) < .6) & (p.Z > 8.4) & (p.Z < 10) & (np.abs(p.X0) < 1.4), c + '1'); return p
def bananas():
    p = new_(14, 24, 14); L(p, [(0, 5), (1.4, 4.4)], 'leaf3'); S(p, 0, 2, 0, 2.6, 'wood2')
    for a in np.arange(6) / 6 * math.tau: dx, dz = math.sin(a), math.cos(a); M = C(p, ((dx * 1.2, 2, dz * 1.2), (dx * 8, 2.4, dz * 8), (dx * 6.6, 13.5, dz * 6.6)), 1.9, 1.1, 'gold4', 16); p.re(M & (p.Y > 12.4), 'wood1'); p.re(M & (p.Y < 3), 'lime3'); p.re(M & (p.X0 * dx + p.Z * dz > 6.4) & (p.Y < 12), 'gold5')
    return p
def ball(c1, c2, y=0, r=6.4):
    p = new_(14, 34, 14); k = S(p, 0, y + r, 0, r, 'cream5'); s = sect(p, 6, tw=.26); p.re(k & (s % 2 == 0), c1); p.re(k & (s % 6 == 3), c2); L(p, [(y + 2 * r - 1, 1.4), (y + 2 * r + .3, 1.4)], 'gold4'); return p
def drum(c):
    p = new_(14, 34, 14); k = L(p, [(0, 6.4), (12, 5.6)], c); s = sect(p, 12); p.re(k & (s % 2 == 0), 'cream5');
    for y in (0, 11): L(p, [(y, 7), (y + 2, 6.8)], 'gold3')
    for i in range(12): a = i / 12 * math.tau; S(p, math.sin(a) * 6.6, 11.8, math.cos(a) * 6.6, .9, 'gold5')
    b = ball('red3', 'navy3', 13, 5.2); k = (b.m > 0); p.m[k] = b.m[k]; return p
def beacon(c='*lava', tube='red4'):
    p = new_(14, 36, 14); L(p, [(0, 5), (2, 5), (3, 3)], 'iron2'); k = L(p, [(3, 2.6), (14, 2.6)], 'iron4'); p.re(k & (FZ((p.Y + p.X0) / 3) % 2 == 0), 'gold4'); L(p, [(13, 4.4), (15, 4.4)], 'black2'); L(p, [(15, 3.2), (19, 3.2), (21, 2.4), (22, 1)], c)
    for a in range(4): t = a / 4 * math.tau + .78; C(p, ((math.sin(t) * 4, 15, math.cos(t) * 4), (math.sin(t) * 4.6, 22, math.cos(t) * 4.6), (0, 23.5, 0)), .7, .7, 'iron5')
    L(p, [(18, 4), (19, 4)], 'iron5'); p.re((np.hypot(p.X0, p.Z) < 3.2) & (p.Y >= 15) & (p.Y < 22), c); return p
def urn(c='sand', t='aqua'):
    p = new_(14, 30, 14); k = L(p, [(0, 3.4), (1.5, 3.4), (3, 2.6), (6, 5), (10, 6.2), (13, 5.6), (16, 3), (18, 3), (19, 4.4), (20.5, 4.4)], c + '3'); p.re(k & (p.Y > 8) & (p.Y < 12) & (np.abs(p.Y - 10 - 1.2 * np.sign(np.sin(ang(p) * 10))) < .9), t + '3'); p.re(k & ((np.abs(p.Y - 7.5) < .6) | (np.abs(p.Y - 12.6) < .6)), 'gold4'); p.re(k & (p.Y > 18.8), 'gold3')
    for s in (-1, 1): C(p, ((s * 3, 18, 0), (s * 8.4, 17, 0), (s * 5.4, 11.6, 0)), .9, .9, 'gold3')
    L(p, [(19.6, 3), (20.6, 3)], 'black1'); return p
def coral(c):
    p = new_(14, 32, 14); mossy = L(p, [(0, 5.6), (2, 5), (3, 3)], 'sand2')
    for pts, r in ((((0, 2, 0), (0, 9, 0), (.5, 20, 0)), 1.7), (((0, 7, 0), (-5, 9, 1), (-5.4, 17, 1.4)), 1.4), (((0, 9, 0), (5, 11, -1), (5, 18, -2)), 1.4), (((.3, 13, 0), (2, 16, 4), (2.4, 22, 3.6)), 1.2), (((-4.6, 12, 1), (-7, 13, -1), (-7, 17, -2)), 1.1), (((4.4, 13, -1.4), (7, 14, 2), (7.2, 17, 2.4)), 1.1)): C(p, pts, r, r * .8, c + '3'); e = pts[2]; S(p, e[0], e[1], e[2], r * 1.15, c + '5')
    return p
def orb(c='aqua', g_='*cyan'):
    p = new_(14, 32, 14); L(p, [(0, 5), (1.6, 5), (3, 2.6), (9, 2), (10, 3.4), (11, 3.4)], 'navy3')
    for a in range(5): t = a / 5 * math.tau; C(p, ((math.sin(t) * 2.6, 9, math.cos(t) * 2.6), (math.sin(t) * 6.4, 13, math.cos(t) * 6.4), (math.sin(t) * 5, 21, math.cos(t) * 5)), 1, .6, c + '3')
    k = S(p, 0, 16.4, 0, 4.8, c + '5'); S(p, 0, 16.4, 0, 4.8, g_); p.re((((p.X0 + 1.6) ** 2 + (p.Y - 18.6) ** 2 + (p.Z - 3) ** 2) < 3.4) & (p.m >= 2000), 'cream5'); return p
def heartp(c, pole='cream5'):
    p = new_(14, 34, 14); L(p, [(0, 4.6), (1.5, 4.6), (3, 1.6)], 'gold3'); k = L(p, [(3, 1), (12, 1)], pole); p.re(k & (FZ(p.Y + p.X0) % 4 < 2), c + '4'); h = np.zeros(p.m.shape, bool)
    u, v = np.abs(p.X0), p.Y - 19; h = (np.abs(p.Z) < 2.1) & ((np.hypot(u - 3, v - 2) < 3.8) | ((v <= 2.6) & (v > -7) & (u < 6.2 * (v + 7.2) / 9.6))); p.put(h, c + '3'); p.re(h & (np.abs(p.Z) > 1.1) & (np.hypot(u - 3, v - 2) < 3), c + '4'); p.re(h & (np.hypot(p.X0 + 3.4, v - 3) < 1.3), 'cream5'); return p
def starp(c='gold'):
    p = new_(14, 34, 14); L(p, [(0, 4.6), (1.5, 4.6), (3, 1.6)], 'gold3'); L(p, [(3, 1), (12, 1)], 'cream5'); r = np.hypot(p.X0, p.Y - 19); a = np.arctan2(p.X0, p.Y - 19); m = np.abs(((a / math.tau * 5) % 1) - .5) * 2; R = 3.6 + 4.8 * m ** 1.4; k = (r < R) & (np.abs(p.Z) < 2.6 - r * .18); p.put(k, c + '4'); p.re(k & (np.abs(p.Z) > 1.2), c + '5'); p.re(k & (r > R - 1.2), c + '3'); return p
def apple():
    p = new_(14, 26, 14); k = L(p, [(0, 3), (1, 4.6), (5, 6.4), (9, 6.6), (12, 5.4), (13, 3.6)], 'red3', mod=lambda a: 1 + .04 * np.cos(5 * a)); p.m[(np.hypot(p.X0, p.Z) < 2) & (p.Y > 11.4) & k] = 0; p.re(k & ((p.X0 - 3.6) ** 2 + (p.Y - 9) ** 2 + (p.Z - 4.6) ** 2 < 5), 'red5'); p.re(k & (p.Y < 2), 'red2'); C(p, ((0, 11, 0), (0, 14, 0), (1.6, 16, 0)), .8, .8, 'wood2'); C(p, ((.6, 14.4, 0), (4, 17, 1), (6, 13.6, 2)), 1.3, .6, ('leaf3', 'leaf4')); return p
def basket():
    p = new_(14, 28, 14); k = L(p, [(0, 5.4), (8, 6.6)], 'wood3'); p.re(k & ((FZ(p.Y / 2) + sect(p, 16)) % 2 == 0), 'sand3'); L(p, [(7.4, 7.2), (9, 7.2)], 'wood2'); C(p, ((-6.4, 8, 0), (0, 24, 0), (6.4, 8, 0)), 1, 1, ('wood2', 'sand3'), 20); k = L(p, [(8.4, 6), (9.8, 5.6)], 'cream5'); p.re(k & ((FZ((p.X0 + 20) / 2) + FZ((p.Z + 20) / 2)) % 2 == 0), 'red4')
    for x, z, c in ((-2.4, 2, 'red3'), (2.6, 1, 'leaf3'), (0, -2.6, 'gold3')): S(p, x, 10.6, z, 2.4, c)
    return p
def sandtower():
    p = new_(14, 34, 14); k = L(p, [(0, 7), (1, 6.6), (14, 5.2)], 'sand3'); p.re(k & (FZ(p.Y) % 5 == 0), 'sand2'); L(p, [(14, 6.6), (17, 6.6)], 'sand4'); t = L(p, [(17, 6.6), (20, 6.6)], 'sand4'); p.m[t & ((sect(p, 12) % 2 == 0) | (np.hypot(p.X0, p.Z) < 4.4))] = 0; w = (np.abs(p.X0) < 1.4) & (p.Y > 5) & (p.Y < 10 - np.abs(p.X0)) & (np.abs(p.Z) > 4.6); p.re(w, 'wood1'); w2 = (np.abs(p.Z) < 1.4) & (p.Y > 5) & (p.Y < 10 - np.abs(p.Z)) & (np.abs(p.X0) > 4.6); p.re(w2, 'wood1'); C(p, ((5, 3, 4), (6, 2, 6), (7, .6, 7)), 1.6, 1, 'pink4'); return p
def seashell(c='pink'):
    p = new_(14, 24, 14); L(p, [(0, 6), (1.4, 5.6)], 'sand3'); r = np.hypot(p.X0, p.Y - 2); a = np.arctan2(p.X0, p.Y - 2); k = (r < 10.5 + .7 * np.cos(a * 12)) & (p.Y > 1.4) & (np.abs(p.Z) < 3.4 - r * .2) & (np.abs(a) < 1.35); p.put(k, c + '4'); p.re(k & (np.cos(a * 12) < -.2), c + '3'); p.re(k & (FZ(r) % 4 == 0), c + '5'); S(p, 0, 2.2, 2.4, 2, 'cream5'); return p
def minelamp():
    p = new_(14, 36, 14); B(p, -2, 2, 0, 26, -2, 2, 'wood2'); p.re(B(p, -2, 2, 0, 26, -2, 2, 'wood2') & (FZ(p.X0 + p.Y * .1) % 3 == 0), 'wood1'); L(p, [(0, 5.6), (2, 5), (3, 2)], 'stone2'); B(p, -1, 1, 24, 26, -2, 8, 'wood3'); K(p, (0, 24, 6.4), (0, 21, 6.4), .6, .6, 'iron2'); L(p, [(19.4, 1.4), (20.4, 3.6), (21.4, 1.2)], 'iron2', 0, 6.4); L(p, [(13, 2.9), (19.4, 2.9)], '*gold', 0, 6.4); L(p, [(11.6, 3.6), (13.2, 3.6)], 'iron2', 0, 6.4)
    for s in range(4): t = s / 4 * math.tau + .78; K(p, (math.sin(t) * 3.1, 12.6, 6.4 + math.cos(t) * 3.1), (math.sin(t) * 3.1, 20, 6.4 + math.cos(t) * 3.1), .6, .6, 'iron3')
    return p
def picket():
    p = new_(14, 26, 14)
    for z in (-10, -4, 2, 8): B(p, -1.1, 1.1, 0, 15, z - 1.9, z + 1.9, 'cream5'); p.put((np.abs(p.X0) < 1.1) & (p.Y >= 15) & (p.Y < 18 - np.abs(p.Z - z)) & (np.abs(p.Z - z) < 2), 'cream5')
    for y in (4, 10): B(p, -2.2, -1, y, y + 2, -14, 14, 'cream4'); B(p, 1, 2.2, y, y + 2, -14, 14, 'cream4')
    return p
def haybale():
    p = new_(14, 24, 14); k = LX(p, [(-6, 6.6), (-5, 7.6), (5, 7.6), (6, 6.6)], 'gold3', 7.4); r = np.hypot(p.Y - 7.4, p.Z); a = np.arctan2(p.Y - 7.4, p.Z); p.re(k & (np.abs(p.X0) > 5) & (((r + a / math.tau * 2) % 2) < .9), 'gold2'); p.re(k & (np.abs(p.X0) <= 5) & ((FZ(a * 9) + FZ(p.X0) * 2) % 5 == 0), 'gold4'); p.re(k & (np.abs(np.abs(p.X0) - 2.6) < .7), 'wood3'); return p
def tyre():
    p = new_(14, 30, 14); r = np.hypot(p.Y - 11, p.Z); k = (r < 11) & (np.abs(p.X0) < 5.4 - np.clip(r - 9, 0, 2) * .8); p.put(k, 'black1'); a = np.arctan2(p.Y - 11, p.Z); p.m[k & (r > 10) & (FZ((a + PI) / math.tau * 22 + np.abs(p.X0) * .35) % 2 == 0)] = 0; f = np.abs(p.X0) > 4; p.re(k & (np.abs(r - 8.6) < .6) & f, 'cream5'); rim = (r < 6.6) & (np.abs(p.X0) < 5); p.put(rim, 'iron4'); sp = FZ((a + PI) / math.tau * 10) % 2 == 0; p.m[rim & (r > 2.4) & (r < 5.6) & sp] = 0; p.put((r < 6) & (np.abs(p.X0) < 3), 'iron2'); p.put((r < 2) & (np.abs(p.X0) < 6), 'red3'); return p
def pine():
    p = new_(14, 34, 14); L(p, [(0, 1.6), (5, 1.4)], 'wood2')
    for y, r, h, c in ((4, 7, 9, 'leaf1'), (9, 6, 9, 'leaf2'), (14, 4.8, 8, 'leaf2'), (19, 3.4, 7, 'leaf3')): k = L(p, [(y, r), (y + 1, r), (y + h, .6)], c, mod=lambda a: 1 + .12 * np.cos(7 * a)); p.re(k & (p.Y < y + 1), 'leaf3')
    return p
def logseat():
    p = new_(14, 16, 14); r = np.hypot(p.X0, p.Y - 4.6); k = (r < 4.8) & (np.abs(p.Z) < 11); p.put(k, 'wood2'); a = np.arctan2(p.X0, p.Y - 4.6); p.re(k & (FZ(a * 6 + np.sin(p.Z * .5)) % 2 == 0), 'wood1'); e = k & (np.abs(p.Z) > 10); p.re(e, 'sand4'); p.re(e & (FZ(r) % 2 == 0), 'sand2'); p.re(k & (p.Y > 8) & (np.abs(p.Z - 3) < 3), 'leaf3'); K(p, (3.4, 5, 5), (7, 7, 6), 1.3, 1, 'wood2'); return p
def valve():
    p = new_(14, 32, 14); L(p, [(0, 5.4), (2, 5.4), (3, 4), (11, 4), (12, 5.2), (14, 5.2)], 'leaf3'); L(p, [(4, 4.6), (5, 4.6)], 'leaf2'); L(p, [(14, 1.4), (20, 1.4)], 'iron4'); r = np.hypot(p.X0, p.Z); T = np.hypot(r - 6.2, p.Y - 20) < 1.4; p.put(T, 'red3'); a = ang(p); sp = (r < 6.2) & (np.abs(p.Y - 20) < 1) & (np.abs(((a + PI) % (math.tau / 5)) - math.tau / 10) * r < 1.1); p.put(sp, 'red2'); S(p, 0, 20.4, 0, 2, 'gold4'); return p
def cactusp():
    p = new_(14, 34, 14); k = L(p, [(0, 4.4), (2, 4.6), (16, 4.4), (19, 3.4), (21, 1.4)], 'leaf3', mod=lambda a: .9 + .1 * np.abs(np.cos(5 * a))); M = C(p, ((3, 8, 0), (9, 8, 0), (8.4, 15, 0)), 2, 1.8, 'leaf3') | C(p, ((-3, 11, 0), (-9, 11, 0), (-8, 17, 0)), 2, 1.8, 'leaf3'); p.re(k & (np.abs(np.cos(5 * ang(p))) < .4), 'leaf2'); p.re((k | M) & ((FZ(p.Y) % 3 == 0) & (np.abs(np.cos(5 * ang(p))) > .94)), 'cream5')
    for i in range(5): t = i / 5 * math.tau; S(p, math.sin(t) * 2.2, 21.4, math.cos(t) * 2.2, 1.6, 'pink4')
    S(p, 0, 22, 0, 1.3, 'gold4'); L(p, [(0, 6), (1, 5.4)], 'sand3'); return p
def arcade_(c):
    p = new_(14, 34, 14); k = B(p, -6, 6, 0, 8, -7, 7, 'black1'); p.re(k & (p.Y > 6), 'black3'); p.re(k & (np.abs(p.Y - 3) < 1) & ((np.abs(p.X0) > 5) | (np.abs(p.Z) > 6)), c); L(p, [(8, 3), (9, 2)], 'iron3', 0, -3); L(p, [(9, 1), (15, 1)], 'iron5', 0, -3); S(p, 0, 17.6, -3, 3.6, c); p.re((p.X0 + 1.4) ** 2 + (p.Y - 19.4) ** 2 + (p.Z + 1) ** 2 < 2.4, 'cream5')
    for x, cc in ((-3, '*lava'), (3, '*cyan')): L(p, [(8, 2), (9.4, 2), (10, 1.4)], cc, x, 4)
    return p
def lolly(c):
    p = new_(14, 36, 14); L(p, [(0, 5), (1.4, 4.6), (2.4, 2)], 'cream5'); K(p, (0, 1, 0), (0, 14, 0), .9, .9, 'cream5'); r = np.hypot(p.X0, p.Y - 21); a = np.arctan2(p.X0, p.Y - 21); k = (r < 7.6) & (np.abs(p.Z) < 2.4 - np.clip(r - 6, 0, 2) * .6); p.put(k, 'cream5'); p.re(k & (((r / 2.2 + a / math.tau * 2) % 1) < .5), c + '3');
    for s in (-1, 1): C(p, ((0, 13.4, 1.4), (s * 4, 16, 2), (s * 3.6, 12, 2)), .9, .8, c + '4')
    S(p, 0, 13.4, 1.6, 1.2, c + '4'); return p
def cupcake(c):
    p = new_(14, 30, 14); k = L(p, [(0, 4.4), (7, 6)], c + '2', mod=lambda a: 1 + .05 * np.cos(14 * a)); p.re(k & (np.cos(14 * ang(p)) > 0), c + '4')
    for i, (y, r) in enumerate(((7, 6.4), (9.4, 5.4), (11.8, 4.2), (14, 2.8))): T = (p.Y >= y) & (p.Y < y + 3) & (np.hypot(p.X0, p.Z) < r * np.sqrt(np.clip(1 - ((p.Y - y - 1.3) / 1.9) ** 2, 0, 1)) + .01); p.put(T, 'cream5' if i % 2 else 'pink5')
    S(p, 0, 17.6, 0, 2, 'red3')
    for i in range(9): t = i * 2.4; S(p, math.sin(t) * (5.6 - i * .35), 9 + i * .7, math.cos(t) * (5.6 - i * .35), .8, ('aqua3', 'gold4', 'purple3')[i % 3])
    return p
def lotus():
    p = new_(14, 20, 14); q = np.hypot(p.X0, p.Z); a = ang(p); k = (p.Y < 1.6) & (q < 9) & ~((np.abs(a - .8) < .22) & (q > 1)); p.put(k, 'leaf3'); p.re(k & (np.abs(np.sin(a * 5)) * q < .7), 'leaf4'); p.re(k & (q > 8), 'leaf2')
    for n, R, h, c in ((8, 5.4, 6, 'pink3'), (8, 3.8, 8, 'pink4'), (5, 2, 9, 'pink5')):
        for i in range(n): t = (i + (.5 if c == 'pink4' else 0)) / n * math.tau; C(p, ((math.sin(t) * 1, 1.4, math.cos(t) * 1), (math.sin(t) * R * 1.2, 3, math.cos(t) * R * 1.2), (math.sin(t) * R, h, math.cos(t) * R)), 1.5, .6, c, 8)
    S(p, 0, 4, 0, 1.8, 'gold4'); return p
def fries():
    p = new_(14, 32, 14); t = (p.Y / 11); k = (p.Y < 11) & (np.abs(p.X0) < 3.6 + t * 1.6) & (np.abs(p.Z) < 4.6 + t * 1.4) & ~((p.Y > 8 - (np.abs(p.Z) < 4) * 0 + 0) & (np.abs(p.X0) > 3) & (p.Y > 11 - np.clip(4 - np.abs(p.Z), 0, 4) * .9)); p.put(k, 'red3'); p.re(k & (np.abs(p.X0) > 3.4) & (np.hypot(p.Z, p.Y - 5.6) < 2.4), 'gold4')
    for i, (x, z, h) in enumerate(((-2, -3, 19), (0, -3.4, 22), (2.4, -2.6, 18), (-2.6, 0, 22), (0, .4, 24), (2.6, .4, 20), (-2, 3.4, 18), (.6, 3.4, 21), (2.8, 3.2, 17), (-.6, -1.4, 20), (1.2, 1.8, 22))): q = (np.abs(p.X0 - x - (p.Y - 11) * .03 * (x)) < .95) & (np.abs(p.Z - z - (p.Y - 11) * .03 * z) < .95) & (p.Y >= 9) & (p.Y < h); p.put(q, 'gold4' if i % 2 else 'gold3'); p.re(q & (p.Y > h - 1), 'gold5')
    return p
def bamboo():
    p = new_(14, 40, 14)
    for x, z, h, r_ in ((-1.6, -3, 22, 2.1), (2.2, 2, 28, 2.3)):
        k = L(p, [(0, r_), (h, r_)], 'leaf3', x, z); p.re(k & (FZ(p.Y) % 7 == 6), 'leaf1'); p.re(k & (FZ(p.Y) % 7 == 0), 'leaf4'); L(p, [(h - .6, r_ - .8), (h + .2, r_ - .8)], 'lime4', x, z)
        for j, q in ((.5, 1), (.85, -1)): y = h * j; C(p, ((x, y, z), (x + q * 4, y + 4, z + 4 * q), (x + q * 5, y - 1, z + 8 * q)), 1.5, .5, ('leaf4', 'leaf3'), 10)
    L(p, [(0, 5.6), (1.4, 5)], 'leaf2'); return p
def barrel(c='wood'):
    p = new_(14, 30, 14); k = L(p, [(0, 4.8), (4, 6), (8, 6.4), (12, 6), (16, 4.8)], c + '3'); p.re(k & (np.abs(((ang(p) / math.tau * 14) % 1) - .5) > .4), c + '1');
    for y in (2, 12): L(p, [(y, np.interp(y, [0, 4, 8, 12, 16], [4.8, 6, 6.4, 6, 4.8]) + .7), (y + 2, np.interp(y + 2, [0, 4, 8, 12, 16], [4.8, 6, 6.4, 6, 4.8]) + .7)], 'iron2')
    t = L(p, [(15, 4), (16.4, 4)], c + '4'); p.re(t & (FZ(p.X0) % 3 == 0), c + '2'); S(p, 6.2, 8, 0, 1.2, 'gold3'); return p
def bucket():
    p = new_(14, 32, 14); k = L(p, [(0, 4.6), (13, 6.6)], 'red3'); p.re(k & (sect(p, 14) % 2 == 0), 'cream5'); L(p, [(12, 7), (13.6, 7)], 'red4')
    rng = [(0, 0, 15), (-3.6, 1, 14.6), (3.4, -1, 14.8), (0, 3.8, 14.6), (-1, -3.8, 14.8), (2.8, 3, 16), (-2.8, -2, 17), (.4, .4, 18.4), (3.8, 2, 14)]
    for i, (x, z, y) in enumerate(rng): S(p, x, y, z, 2.5, 'cream5'); S(p, x + .9, y + .9, z + .9, 1.5, 'gold5' if i % 2 else 'cream4')
    return p
def slime(c):
    p = new_(14, 24, 14); k = L(p, [(0, 7.2), (1, 7.4), (5, 7), (9, 5.6), (12, 3.2), (13.6, 1)], c + '3'); p.re(k & (p.Y > 10), c + '4'); p.re(k & (p.Y < 1), c + '2'); f = p.Z > 2
    for s in (-1, 1): p.re(k & f & (np.abs(p.X0 - s * 3) < 1.1) & (p.Y >= 4) & (p.Y < 8), 'black0'); p.re(k & f & (np.abs(p.X0 - s * 3 - .5) < .6) & (np.abs(p.Y - 7.4) < .6), 'cream5')
    p.re(k & f & (np.abs(p.X0) < 1.1) & (np.abs(p.Y - 4.4) < .6), 'black0'); p.re(k & ((p.X0 + 3) ** 2 + (p.Y - 11) ** 2 + (p.Z) ** 2 < 4), c + '5'); return p
def neonbar(c, h=(14, 22, 18, 26)):
    p = new_(14, 40, 14); B(p, -5, 5, 0, 3, -13, 13, 'black1'); B(p, -5.4, 5.4, 2, 3, -13.4, 13.4, c)
    for i, hh in enumerate(h):
        z = -9 + i * 6; B(p, -3, 3, 3, hh, z - 2, z + 2, 'black2'); k = (np.abs(p.X0) < 3) & (np.abs(p.Z - z) < 2) & (p.Y >= 4) & (p.Y < hh - 1) & (FZ(p.Y) % 3 != 0); p.put(k & ((np.abs(p.X0) > 1.9) | (np.abs(p.Z - z) > .9)), c)
    return p
def siren():
    p = new_(14, 34, 14); L(p, [(0, 6), (2, 6), (3, 4)], 'iron2'); L(p, [(3, 3), (9, 3)], 'iron4'); k = L(p, [(9, 5.6), (12, 5.6)], 'black2'); p.re(k & (sect(p, 12) % 2 == 0), 'gold4'); L(p, [(12, 4.2), (16, 4.2), (18.4, 3), (19.6, 1)], '*lava'); L(p, [(12, 4.8), (13, 4.8)], 'iron4'); B(p, -.8, .8, 12, 20.6, -4.8, 4.8, 'iron4'); B(p, -4.8, 4.8, 18.8, 20.4, -.8, .8, 'iron4'); return p
def basalt():
    p = new_(14, 34, 14)
    for x, z, h, r in ((0, 0, 20, 3.4), (-4.6, 3, 14, 2.8), (4.6, -3, 12, 2.8), (3, 5, 9, 2.6), (-4, -4.6, 10, 2.6)):
        dx, dz = p.X0 - x, p.Z - z; a = np.arctan2(dx, dz); m = (a + PI) % (math.tau / 6) - math.tau / 12; k = (p.Y < h) & (np.hypot(dx, dz) * np.cos(m) < r); p.put(k, 'black2'); f = FZ((a + PI) / math.tau * 6) % 3; p.re(k & (f == 0), 'black3'); p.re(k & (f == 2), 'black1'); p.re(k & (p.Y > h - 1), 'stone2'); p.re(k & (FZ(p.Y) == int(h * .45)) , '*lava')
    L(p, [(0, 7), (1, 6.6)], '*lava'); return p
def egg(c):
    p = new_(14, 28, 14); k = L(p, [(2, 3), (4, 5), (8, 6), (12, 5.4), (16, 3.8), (19, 1.8), (20, .6)], 'cream5')
    for i in range(12): t, y = i * 2.4, 5 + (i * 5) % 12; R = np.interp(y, [2, 4, 8, 12, 16, 19], [3, 5, 6, 5.4, 3.8, 1.8]); p.re(k & ((p.X0 - math.sin(t) * R) ** 2 + (p.Y - y) ** 2 + (p.Z - math.cos(t) * R) ** 2 < (1.6 + i % 3 * .5) ** 2), c + '3')
    r = np.hypot(p.X0, p.Z); T = np.hypot(r - 6, p.Y - 2.2) < 2.3; p.put(T, 'wood2'); p.re(T & ((FZ(ang(p) * 8 + p.Y * 1.4)) % 2 == 0), 'wood3'); return p
def webpost():
    p = new_(14, 36, 14)
    for z in (-11, 11): k = L(p, [(0, 3), (1, 3), (2, 1.8), (20, 1.5)], 'black2', 0, z); p.re(k & (FZ(p.Y) % 6 == 0), 'purple3'); L(p, [(20, 2.6), (21, 3), (23, 2.6), (25.6, .6)], 'purple3', 0, z); L(p, [(20, 2.8), (21, 2.8)], '*mag', 0, z)
    u, v = p.Z, p.Y - 11; a = np.arctan2(u, v); r = np.hypot(u, v); R = r * (1 - .1 * np.abs(np.cos(a * 4))); k = (np.abs(p.X0) < .8) & (np.abs(u) < 10) & (np.abs(v) < 8) & ((np.abs(np.sin(a * 4)) * r < .9) | (np.abs(R - 3) < .55) | (np.abs(R - 5.8) < .55) | (np.abs(R - 8.6) < .55)); p.put(k, 'cream5'); k = S(p, 0, 11, 0, 2.2, 'black1', 2.2, 2.6); p.re(k & (p.Z > 1), '*mag'); return p
def spoke():
    p = new_(14, 30, 14); r = np.hypot(p.Y - 11, p.Z); a = np.arctan2(p.Y - 11, p.Z); m = np.abs(((a + PI) % (math.tau / 8)) - math.tau / 16) * r; p.put((r < 9) & (np.abs(p.X0) < 1.2) & (m < 1.0), 'red3'); k = (r < 11) & (r > 8.2) & (np.abs(p.X0) < 2.4); p.put(k, 'iron4'); p.re(k & (r < 9.2), 'iron2'); p.put((r < 3) & (np.abs(p.X0) < 3), 'gold3'); p.put((r < 1.4) & (np.abs(p.X0) < 4), 'gold5'); return p
def lantern(c='red'):
    p = new_(14, 40, 14); B(p, -5, 5, 0, 2, -5, 5, 'black2'); B(p, -1.6, 1.6, 2, 28, -1.6, 1.6, 'wood2'); B(p, -1, 1, 26, 28, -1.6, 8.4, 'wood3'); K(p, (0, 26, 7), (0, 23.6, 7), .6, .6, 'gold3'); L(p, [(22.4, 2.6), (23.8, 2.6)], 'black1', 0, 7); k = L(p, [(10, 2.6), (12, 4.6), (16, 5.6), (20, 4.8), (22.4, 2.8)], c + '3', 0, 7); p.re(k & (FZ(p.Y) % 2 == 0), c + '4'); L(p, [(8.8, 2.6), (10.2, 2.6)], 'black1', 0, 7); K(p, (0, 8.6, 7), (0, 4.6, 7), .9, .5, 'gold4'); return p
def finial():
    p = new_(14, 34, 14); B(p, -5, 5, 0, 8, -5, 5, 'cream5'); B(p, -6, 6, 7, 9, -6, 6, 'gold3'); B(p, -5.6, 5.6, 0, 2, -5.6, 5.6, 'gold3'); L(p, [(9, 3), (10, 2), (11, 4), (14, 4.4), (16, 3), (17, 1.6)], 'gold4'); L(p, [(12, 4.8), (13, 4.8)], 'gold2'); k = (np.abs(p.X0) + np.abs(p.Z) + np.abs(p.Y - 20) * .8 < 3.6); p.put(k, 'red3'); p.re(k & (p.X0 - p.Z > 0), 'red4'); return p
def candles():
    p = new_(14, 36, 14); B(p, -6, 6, 0, 10, -6, 6, 'stone2'); B(p, -7, 7, 9, 11, -7, 7, 'stone3'); B(p, -6.6, 6.6, 0, 2, -6.6, 6.6, 'stone1')
    for x, z, h in ((-2.6, -2, 19), (2.6, -1, 16), (0, 3.4, 14)): k = L(p, [(11, 2.2), (h, 1.9)], 'cream5', x, z); L(p, [(11, 3), (12, 2.4)], 'cream4', x, z); K(p, (x + 1.8, h - 1, z), (x + 2, h - 4, z), .7, .6, 'cream4'); L(p, [(h, .5), (h + 1.4, 1.3), (h + 3, .9), (h + 5, .2)], '*lime', x, z)
    return p
def wave():
    p = new_(14, 24, 14); t = (p.Z + 13) / 26; h = 4 + 10 * np.sin(np.clip(t, 0, 1) * PI) ** 1.2; k = (np.abs(p.X0) < 5) & (p.Y < h) & (np.abs(p.Z) < 13); p.put(k, 'aqua3'); p.re(k & (FZ(p.Y + p.Z * .4) % 4 == 0), 'aqua2'); r = np.hypot(p.Z - 3, p.Y - 11); cr = (np.abs(p.X0) < 5) & (r < 5.4) & (r > 2.6) & (p.Y > 8); p.put(cr, 'aqua4'); p.re(cr & (r > 4.2), 'cream5'); p.put((np.abs(p.X0) < 5) & (np.abs(p.Y - h) < 1) & (np.abs(p.Z) < 13) & (p.Z < 2), 'cream5')
    for x, y, z in ((-3, 12, 8), (2, 10, 9), (3, 15, 6)): S(p, x, y, z, 1.4, 'cream5')
    return p
def gearp(c='gold'):
    p = new_(14, 32, 14); B(p, -5, 5, 0, 3, -8, 8, 'wood2'); r = np.hypot(p.Y - 13, p.Z); a = np.arctan2(p.Y - 13, p.Z); k = (r < 9 + 2 * (np.cos(a * 10) > 0)) & (np.abs(p.X0) < 2.4); p.put(k, c + '3'); p.re(k & (r > 7.2) & (r < 8.2), c + '2'); p.m[k & (r < 6.4) & (r > 3.4) & (np.cos(a * 5) > -.2)] = 0; p.put((r < 2.6) & (np.abs(p.X0) < 3.6), 'red3'); p.put((r < 1.2) & (np.abs(p.X0) < 4.4), 'gold5'); return p
def alien():
    p = new_(14, 40, 14); L(p, [(0, 5), (2, 5), (3, 3.4), (7, 3)], 'iron4'); L(p, [(6, 4), (7.4, 4)], 'purple3'); L(p, [(7, 1.8), (12, 1.8)], 'lime2'); k = L(p, [(11, 2), (13, 3.6), (17, 5.8), (21, 6.6), (25, 5.6), (27, 3)], 'lime3'); p.re(k & (p.Y > 24), 'lime4')
    for s in (-1, 1): u, v = (p.X0 - s * 2.9) * .85 + (p.Y - 18) * s * -.5, -(p.X0 - s * 2.9) * s * -.5 + (p.Y - 18) * .85; e = k & (p.Z > 1) & ((u / 2.1) ** 2 + (v / 3) ** 2 < 1); p.re(e, 'black0'); p.re(e & (np.abs(p.X0 - s * 2.4) < .7) & (np.abs(p.Y - 19.4) < .7), 'cream5'); C(p, ((s * 2, 26, 0), (s * 3, 30, 0), (s * 5, 31.4, 1)), .7, .6, 'lime2'); S(p, s * 5, 32, 1, 1.5, '*mag')
    p.re(k & (p.Z > 2) & (np.abs(p.X0) < 1.4) & (np.abs(p.Y - 13.6) < .6), 'lime1'); return p
def rune(c, hi, lo):
    p = new_(14, 40, 14); B(p, -5.4, 5.4, 0, 3, -5.4, 5.4, 'black1'); B(p, -6, 6, 2, 3, -6, 6, 'gold3'); L(p, [(3, 2.6), (8, 2), (11, 4), (12, 4.4)], 'black2'); L(p, [(11, 5), (12.4, 5)], 'gold3')
    d = np.abs(p.X0) + np.abs(p.Z); t = np.abs(p.Y - 21); k = d < 5.6 * (1 - t / 8); p.put(k, c); p.re(k & (p.X0 * 1 > 0) & (p.Z > 0), hi); p.re(k & (p.X0 < 0) & (p.Z < 0), lo); p.re(k & (p.Y > 21) & (p.X0 < 0) & (p.Z > 0), hi); return p
def honeypot():
    p = new_(14, 30, 14); k = L(p, [(0, 4.6), (2, 6), (6, 7), (10, 6.4), (13, 4.8), (14, 4.8)], 'orange2'); L(p, [(13, 5.8), (15.4, 5.8)], 'orange3'); p.re(k & (np.abs(p.Y - 7) < 2.4) & (np.abs(np.sin(ang(p) * 2)) < .5), 'cream4'); L(p, [(14.6, 5), (16.2, 4.4)], 'gold4')
    for a, l in ((.4, 8), (1.5, 11), (2.7, 7), (4, 10), (5.3, 8)): x, z = math.sin(a) * 5.9, math.cos(a) * 5.9; K(p, (x, 15, z), (x * 1.12, 15 - l, z * 1.12), 1.3, 1.5, 'gold4')
    K(p, (1, 15, 0), (5, 25, 1), .8, .8, 'wood3'); S(p, 1, 16.4, 0, 2.6, 'wood3'); return p
def hexwall():
    p = new_(14, 26, 14);
    for z, y in ((-9, 7), (0, 7), (9, 7), (-4.5, 14.6), (4.5, 14.6)):
        u, v = np.abs(p.Z - z), np.abs(p.Y - y); h = np.maximum(u * .866 + v * .5, v); k = (h < 4.9) & (np.abs(p.X0) < 4); p.put(k, 'orange3'); p.re(k & (h > 4), 'gold4'); p.put((h < 3.4) & (np.abs(p.X0) < 4.6), 'orange4'); f = (h < 3.4) & (np.abs(p.X0) < 5) & (y < 10) & (z == 0); p.put(f, 'orange2')
    return p
def parcel(c='sand'):
    p = new_(14, 30, 14); k = B(p, -6, 6, 0, 11, -7, 7, c + '3'); p.re(k & (np.abs(p.X0) < 1.4) & (p.Y > 10), c + '5'); p.re(k & (np.abs(p.X0) < 1.4) & (np.abs(p.Z) > 6) & (p.Y > 7), c + '5'); p.re(k & (p.Y > 10) & (np.abs(p.X0) < .6), c + '2'); p.re(k & (p.X0 > 5) & (np.abs(p.Z - 2) < 3) & (np.abs(p.Y - 6) < 2.4), 'cream5'); p.re(k & (p.X0 > 5) & (np.abs(p.Z - 2) < 2) & ((np.abs(p.Y - 7) < .6) | (np.abs(p.Y - 5) < .6)), 'black2'); k = B(p, -4, 4, 11, 18, -4, 5, c + '4'); p.re(k & (np.abs(p.Z) < 1.2), 'red3'); p.re(k & (np.abs(p.X0) < 1.2), 'red3')
    for s in (-1, 1): C(p, ((0, 18, 0), (s * 4, 21.6, 0), (s * 3.6, 18, 0)), .8, .8, 'red3')
    return p
def stump():
    p = new_(14, 26, 14); k = L(p, [(0, 7), (2, 5.8), (12, 5.2)], 'wood2', mod=lambda a: 1 + .07 * np.cos(6 * a)); p.re(k & (np.cos(ang(p) * 12) > .3), 'wood1'); t = L(p, [(12, 5), (13, 4.8)], 'sand4'); q = np.hypot(p.X0, p.Z); p.re(t & (FZ(q) % 2 == 0), 'sand2'); K(p, (3, 13, 2), (9, 22, 4), 1, .9, 'wood3'); h = (np.abs(p.Z - 2) < 1.2) & (p.X0 > .4) & (p.X0 < 6) & (p.Y > 12) & (p.Y < 17 - np.abs(p.X0 - 3) * .4); p.put(h, 'iron4'); p.re(h & (p.X0 < 2), 'iron5'); K(p, (3, 14, 2), (6.4, 22, 2), 1, .9, 'wood3'); p.m[(p.Z > 3.4) & (p.Y > 14) & (p.X0 > 3)] = 0; return p
def weight():
    p = new_(14, 24, 14); B(p, -5, 5, 0, 3, -9, 9, 'black2'); K(p, (0, 8, -9), (0, 8, 9), 1.1, 1.1, 'iron5')
    for z, r, c in ((-9, 4.4, 'black1'), (-6.6, 5.8, 'red3'), (-4.4, 5.8, 'black2'), (9, 4.4, 'black1'), (6.6, 5.8, 'red3'), (4.4, 5.8, 'black2')): k = (np.abs(p.Z - z) < 1.1) & (np.hypot(p.X0, p.Y - 8) < r); p.put(k, c); p.re(k & (np.hypot(p.X0, p.Y - 8) < r * .45), 'iron3')
    B(p, -1.4, 1.4, 3, 7, -4, -2, 'iron2'); B(p, -1.4, 1.4, 3, 7, 2, 4, 'iron2'); return p
def stonelamp():
    p = new_(14, 34, 14); B(p, -5.4, 5.4, 0, 2, -5.4, 5.4, 'stone1'); L(p, [(2, 3), (9, 2.4)], 'stone2'); B(p, -5, 5, 9, 11, -5, 5, 'stone3'); B(p, -3, 3, 11, 17, -3, 3, '*gold')
    for x in (-3.5, 3.5):
        for z in (-3.5, 3.5): B(p, x - 1, x + 1, 11, 17, z - 1, z + 1, 'stone2')
    for i in range(4): B(p, -6.4 + i * 1.6, 6.4 - i * 1.6, 17 + i, 18 + i, -6.4 + i * 1.6, 6.4 - i * 1.6, 'stone3' if i else 'stone2'); p.re((p.Y >= 18) & (p.X0 < -1) & (p.Z > -4), 'leaf3')
    S(p, 0, 22, 0, 1.6, 'stone4'); return p
def sunstone():
    p = new_(14, 34, 14); B(p, -5, 5, 0, 8, -5, 5, 'wood2'); B(p, -6, 6, 7, 9, -6, 6, 'gold3'); r = np.hypot(p.X0, p.Y - 18); a = np.arctan2(p.X0, p.Y - 18); k = (r < 5.6) & (np.abs(p.Z) < 2.4); p.put(k, 'gold4'); p.re(k & (r < 3), 'orange3'); ry = (r >= 5.6) & (r < 9 - 3 * np.abs(((a / math.tau * 12) % 1) - .5) * 2) & (np.abs(p.Z) < 1.6); p.put(ry, 'gold3'); p.put((r < 1.6) & (np.abs(p.Z) < 3.4), 'orange5'); return p
def flamebowl(): return brazier('red', 'gold')
def gemspike(c='aqua'):
    p = new_(14, 36, 14); B(p, -5, 5, 0, 7, -5, 5, 'navy1'); B(p, -6, 6, 6, 8, -6, 6, 'gold3'); M = C(p, ((0, 8, -1), (0, 20, -7), (0, 29, 5)), 4, .7, c + '3', 18); p.re(M & (FZ(p.Y - p.Z * .5) % 4 == 0), c + '4'); p.re(M & (p.Y > 25), 'gold5'); L(p, [(8, 5), (9.4, 4.6)], 'gold4'); return p
def pearl():
    p = new_(14, 30, 14); B(p, -5, 5, 0, 6, -5, 5, 'navy1'); B(p, -6, 6, 5, 7, -6, 6, 'gold3'); r = np.hypot(p.X0, p.Z); a = ang(p); k = (p.Y >= 7) & (p.Y < 10 + r * .45) & (r < 6.6 + .6 * np.cos(a * 10)) & (r > (p.Y - 8.4) * 1.5); p.put(k, 'pink3'); p.re(k & (np.cos(a * 10) > .2), 'pink5'); S(p, 0, 12.6, 0, 3.8, 'cream5'); p.re((p.X0 + 1.4) ** 2 + (p.Y - 14.4) ** 2 + (p.Z - 2) ** 2 < 2.4, 'ice5'); return p
def anchor_(): return barrel()
def monitor(c):
    p = new_(14, 28, 14); B(p, -5, 5, 0, 2, -5, 5, 'black2'); B(p, -2, 2, 2, 5, -2, 2, 'iron2'); k = B(p, -6, 6, 5, 18, -7, 7, 'cream4'); p.re(k & (p.Y < 7), 'cream3'); s = (np.abs(p.X0) > 5) & (p.Y > 7.4) & (p.Y < 16.6) & (np.abs(p.Z) < 5.6); p.put(s, 'navy1'); h = FZ((p.Z + 20) * 1.7 + FZ(p.Y) * 5) % 4; p.put(s & (FZ(p.Y) % 3 == 0) & (h < 2), c); p.put((np.abs(p.X0) > 5) & (np.abs(p.X0) < 6.6) & (np.hypot(p.Y - 6, p.Z - 5) < .9), '*lime'); K(p, (0, 18, 1), (-1, 22, 5), .6, .6, 'iron4'); K(p, (0, 18, -1), (1, 22, -5), .6, .6, 'iron4'); return p
def vase(): return urn('cream', 'red')
def leafpile():
    p = new_(14, 14, 14); k = L(p, [(0, 8), (2, 6.6), (4, 4), (5.4, 1)], 'orange3', mod=lambda a: 1 + .12 * np.cos(5 * a)); rr = np.random.default_rng(3)
    for i in range(26): t, q = rr.random() * 6.28, rr.random() ** .6 * 7; y = np.interp(q, [0, 4, 8], [5.2, 4, .8]); S(p, math.sin(t) * q, y, math.cos(t) * q, 1.5, ('orange3', 'red3', 'gold3', 'orange2', 'gold4')[i % 5], .8)
    return p
def hoop(c):
    """glowing neon hoop on a stand"""
    p = new_(14, 34, 14); B(p, -4, 4, 0, 3, -6, 6, 'black1'); B(p, -4.6, 4.6, 2, 3, -6.6, 6.6, c); r_ = np.hypot(p.X0 * 1.0, p.Y - 14); q = np.hypot(p.Z, p.Y - 14); k = (np.abs(q - 9) < 1.3) & (np.abs(p.X0) < 1.3); p.put(k, c); k2 = (np.abs(q - 5) < .9) & (np.abs(p.X0) < .9); p.put(k2, 'cream5'); B(p, -1.2, 1.2, 3, 10, -1, 1, 'black2'); return p
def vane(c): return pinwheel(c)
def candles_red():
    p = candles(); k = p.m == p.slot('*lime'); p.m[k] = p.slot('*lava'); return p
def brazier_soul():
    p = new_(14, 44, 14); q = brazier('black', 'iron'); p.m = q.m; p.m[(p.Y >= 22)] = 0; L(p, [(22, 5.4), (23, 5)], '*cyan'); flame(p, 22.5, 1.1, ('aqua2', 'aqua3', 'aqua5'), '*cyan'); return p
def lilyrock(): return mossrock('stone', .95)

# ------------------------------------------------------------------ which prop goes where
ZS = (54, 31, 8, -15); Z6 = (57, 38, 20, 2, -16); Z4 = (53, 29, 5, -18)
def curb(g, c, t, h=10, x0=19, x1=30): g.put(g.box(x0, x1, 6, h, -30, 66), c); g.put(g.box(x0 - 1 if x0 > 18 else x0, x1 + 1, h, h + 2, -30, 66), t)
def row(add, zs, props, y, m=None, x=24.5):
    for i, z in enumerate(zs): add(props[i % len(props)], x, y, z, m)
SWAY, BOB, SPX, SPZ, SPY = ('rockZ', 5, 3), ('bob', .25, 4), ('spinX', -160, 1), ('spinZ', 180, 1), ('spinY', 60, 1)
def R(c, t, zs, props, h=8, m=None, cb=True, x=24.5):
    def f(g, add):
        if cb: curb(g, c, t, h)
        row(add, zs, [q() if callable(q) else q for q in props], (h + 2) if cb else 6, m, x)
    return f
def RX(f, extra):
    def h(g, add):
        f(g, add); g.put(g.box(30, 48, 0, 4, -14, 34), 'leaf1'); g.put(g.box(30, 48, 4, 6, -14, 34), 'leaf2')
        for q, x, y, z in extra: add(q(), x, y, z)
    return h
RAILS = {
 'Lumber': R('wood1', 'wood3', Z4, [stump, logseat]), 'IronGym': R('black1', 'red3', Z4, [weight]), 'Cobble': R('stone1', 'stone3', Z4, [stonelamp, lambda: mossrock('stone', .9)]), 'Boxcar': R('wood3', 'sand3', ZS, [parcel]),
 'Haystack': R('wood2', 'gold3', ZS, [haybale]), 'Picnic': R('leaf2', 'cream5', Z6, [apple, basket]), 'Sandcastle': R('sand2', 'sand4', ZS, [sandtower, lambda: starp('orange')]),
 'Bloom': R('leaf1', 'leaf3', Z6, [lambda: toadstool('red'), lambda: tulip('pink'), lambda: tulip('gold')], m=None), 'Mineshaft': R('stone1', 'stone2', ZS, [minelamp, lambda: crystal('aqua4', 'aqua5', 'aqua3', (14, 10, 8)), lambda: crystal('pink4', 'pink5', 'pink3', (13, 9, 8))]),
 'Barn': RX(R('leaf2', 'leaf3', (52, 25, -2), [picket], 7), [(haybale, 37, 6, -2)]), 'Tire': R('black2', 'gold3', (52, 27, 2, -20), [tyre], 7, SPX), 'Campfire': RX(R('leaf1', 'leaf2', Z4, [logseat, pine]), [(lambda: brazier('stone', 'wood'), 41, 6, 24), (pine, 41, 6, 4)]), 'Pipeworks': R('leaf2', 'leaf3', Z4, [valve]),
 'Cactus': R('red2', 'sand4', Z4, [cactusp]), 'Arcade': R('purple1', 'pink3', ZS, [lambda: arcade_('red3'), lambda: arcade_('gold4'), lambda: arcade_('leaf3'), lambda: arcade_('aqua3')]),
 'Sugar': R('pink3', 'cream5', ZS, [lambda: lolly('pink'), lambda: cupcake('aqua'), lambda: lolly('purple'), lambda: cupcake('gold')]), 'Tidal': R('aqua2', 'cream5', ZS, [lambda: coral('orange'), pearl, lambda: coral('purple')]),
 'Frog': R('leaf1', 'leaf3', ZS, [lotus]), 'Burger': R('red2', 'cream5', ZS, [fries]), 'Panda': R('wood2', 'leaf2', ZS, [bamboo]), 'Pirate': R('wood1', 'wood3', ZS, [barrel]), 'Popcorn': R('red3', 'cream5', ZS, [bucket]),
 'Jelly': R('purple2', 'leaf3', ZS, [lambda: slime('lime'), lambda: slime('aqua'), lambda: slime('pink')], m=BOB), 'Frost': R('ice3', 'cream5', ZS, [lambda: crystal('ice4', 'ice5', 'ice3', (20, 14, 11), 'cream5')]),
 'Neon': R('black1', 'black2', ZS, [lambda: hoop('*cyan'), lambda: hoop('*mag')], 6), 'Mecha': R('iron2', 'iron4', Z4, [siren]), 'Volcano': R('black1', 'black2', ZS, [basalt]), 'Dino': R('leaf2', 'wood2', ZS, [lambda: egg('leaf'), lambda: egg('orange'), lambda: egg('aqua')], m=('rockZ', 4, 5)),
 'Spider': R('black1', 'purple2', ZS, [lambda: orb('purple', '*mag')], 7), 'Train': R('wood1', 'red2', (52, 28, 4, -20), [spoke], 7, SPX), 'Samurai': R('black1', 'black3', Z4, [lantern]),
 'Royal': R('cream4', 'gold3', ZS, [finial], 10), 'Phantom': R('black1', 'purple2', Z4, [candles]), 'Shark': R('aqua2', 'cream5', (50, 20, -10), [wave], 7), 'Clockwork': R('wood1', 'wood3', Z4, [lambda: gearp('gold'), lambda: gearp('iron')], m=None), 'Lion': R('red2', 'gold3', ZS, [sunstone], 10), 'Golem': R('stone1', 'stone3', ZS, [lambda: crystal('aqua4', 'aqua5', 'aqua3', (18, 13, 10)), lambda: mossrock('stone', 1)]), 'Ufo': R('purple2', 'iron4', Z4, [alien], m=SWAY),
 'Kraken': R('navy1', 'gold3', ZS, [pearl]), 'Phoenix': R('red2', 'gold3', ZS, [flamebowl]), 'Hydra': R('aqua1', 'gold3', ZS, [gemspike]),
 'Singularity': R('black1', 'gold3', ZS, [lambda: rune('purple3', 'purple4', 'purple2'), lambda: rune('*mag', 'pink4', 'pink3'), lambda: rune('aqua4', 'aqua5', 'aqua3')]), 'Prism': R('purple1', 'cream5', ZS, [lambda c=c: crystal(c + '4', c + '5', c + '3', (22, 14, 11), 'cream4') for c in ('red', 'orange', 'gold', 'leaf', 'aqua')]), 'Glitch': R('black1', 'black3', ZS, [lambda: rune('*cyan', 'cream5', 'navy3'), lambda: rune('*mag', 'cream5', 'purple2')]),
 'Bee': R('wood2', 'gold3', (52, 28, 4, -20), [hexwall, honeypot]), 'Penguin': R('ice3', 'cream5', Z4, [lambda: fish('orange'), lambda: fish('aqua')]), 'Elephant': R('red1', 'gold3', ZS, [lambda: drum('red3'), lambda: drum('navy3')]), 'Gorilla': R('wood1', 'leaf2', ZS, [bananas]), 'Rocket': R('iron2', 'gold4', Z4, [beacon]),
 'Cobra': R('sand2', 'gold3', ZS, [urn]), 'Angler': R('navy1', 'aqua2', ZS, [orb, lambda: coral('pink')]), 'Unicorn': R('purple3', 'cream5', Z6, [lambda: heartp('pink'), starp, lambda: heartp('purple')], m=SWAY), 'Dragon': R('black1', 'purple2', ZS, [lambda: crystal('purple4', 'purple5', 'purple2', (24, 16, 12), 'black2'), lambda: crystal('*violet', 'purple5', 'purple3', (18, 13, 10), 'black2')]),
 'StarWhale': R('navy1', 'gold3', Z4, [lambda: planet('orange'), lambda: planet('aqua'), lambda: planet('pink')], m=SPY),
 'Spring': R('wood1', 'leaf3', Z6, [lambda c=c: tulip(c) for c in ('pink', 'gold', 'purple', 'red', 'orange', 'pink')], 7, SWAY), 'Summer': R('sand2', 'aqua3', (50, 22, -6), [melon], 7), 'Autumn': R('wood1', 'orange2', ZS, [pumpkin, lambda: toadstool('red', .9), lambda: pumpkin(.8), leafpile], 7), 'Winter': R('ice3', 'cream5', Z6, [lambda: gift('red', 'gold4'), cane, lambda: gift('leaf', 'red4'), cane, lambda: gift('purple', 'gold4'), cane]),
 'Glacier': R('ice2', 'ice4', ZS, [lambda: crystal('ice4', 'ice5', 'ice3', (24, 16, 12), 'ice4'), lambda: crystal('aqua4', 'aqua5', 'aqua3', (18, 12, 10), 'ice4')]), 'Boulder': R('stone1', 'leaf2', ZS, [lambda: mossrock('stone', 1.05), lambda: crystal('purple4', 'purple5', 'purple3', (16, 11, 9))]), 'Cascade': R('stone1', 'aqua3', ZS, [lambda: mossrock('stone', 1), lotus]), 'Cyclone': R('ice3', 'cream5', Z4, [cloud, lambda: pinwheel('aqua'), cloud, lambda: pinwheel('pink')], 7), 'Inferno': R('black1', 'red2', Z4, [brazier]), 'Thunder': R('navy1', 'gold3', Z4, [coil]),
}
def apply(name, g):
    """removes the old side pieces (everything above the deck beside the belt) and returns [(prop, x, y, z, motion)]"""
    g.cut((g.X >= 18) & (g.X < (60 if name in ('Barn', 'Campfire', 'Tire', 'Pipeworks') else 37)) & (g.Y >= 6) & (g.Z > -8) & (g.Z < 76) & (g.Y < 60) & ~(g.X > 37) | (g.X >= 30) & (g.X < 60) & (g.Z > (-26 if name in ('Barn', 'Campfire', 'Tire') else 99)) & (g.Y >= 6) & (g.Y < 34) & (g.Z < 76)); g.cut((g.X >= 17) & (g.X < 32) & (g.Y >= 8) & (g.Z > -27) & (g.Z < 62)); g.cut((name == 'Tire') & (g.X >= 34) & (g.Z > -27)); g.cut((g.X >= 18) & (g.X < 32) & (g.Y >= 6) & (g.Z > -27) & (g.Z < 76) & (g.Y < 60) & ~((g.X >= 31) & (g.Z < -10))); out = []
    RAILS[name](g, lambda p, x, y, z, m=None: out.append((p, x, y, z, m))); return out
def keep(row): return not (16 <= abs(row[2][0]) < 32 and row[2][2] > -29) and row[0] not in ('Flame1', 'Bucket') and not (row[0] == 'Flame' and row[2][0] == 40)
