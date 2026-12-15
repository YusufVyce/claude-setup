# Sixth wave: ten dark showpieces. Plain dark hall + glowing trim (coarse), and one big fine-grid sculpture per design (ts_props grid, 0.3 stud steps).
from ts_v2 import *
import ts_props as TP
from ts_props import L, LX, S, K, C, B, ang, VG
A = {}
def big_(hw=40, h=96, d=34): return VG(hw, h, -d, d, PAL.names, list(G.GLOW))
def hall(a, b, trim, glow, ro, hw=60, h=112, w=34, top=44):
    """dark plinth, glowing edge lines, front corner posts, portal block behind the belt"""
    g = big(a, b, trim, stud=glow, ro=ro, hw=hw, h=h); pads(g, a, b, 44, -70, -6); bx(g, 18, w, 6, top, -66, -28, b); bx(g, 0, w, 34, top, -66, -28, b); bx(g, 8, w - 6, 8, 34, -68, -66, a); bx(g, 10, w - 8, 12, 14, -69, -67, glow); bx(g, 10, w - 8, 28, 30, -69, -67, glow)
    for y in (12, 28): g.re(g.box(0, w, y, y + 2, -67, -27) & (g.X > 20), a)
    bx(g, 0, w + 2, top, top + 2, -68, -26, trim); bx(g, 0, w + 4, top + 2, top + 4, -70, -24, b); bx(g, 20, 22, 8, 36, -28, -26, glow); bx(g, 0, 22, 36, 38, -28, -26, glow); bx(g, w - 4, w - 2, 8, top, -28, -26, trim); g.re(g.box(0, 60, 2, 4, -70, 74) & (g.m > 0) & ((FZ(g.Z + 120) % 14 < 5) & (g.X > 29)), glow); throat(g, (a, b), glow, -28, 4); return g
def pylon(c, t, gl):
    p = TP.new_(14, 34, 14); B(p, -5.4, 5.4, 0, 3, -5.4, 5.4, c + '1'); k = B(p, -4, 4, 3, 16, -4, 4, c + '2'); p.re(k & ((np.abs(p.X0) > 3) & (np.abs(p.Z) > 3)), t); B(p, -5, 5, 15, 17, -5, 5, t); d = np.minimum(np.abs(p.X0), np.abs(p.Z)); p.re(k & (d + np.abs(p.Y - 9.5) < 4.4), gl); s = np.abs(p.X0) + np.abs(p.Z); p.put((p.Y >= 17) & (s < 4.4 * (1 - (p.Y - 17) / 9)) & (p.Y < 26), c + '3'); p.re((p.Y >= 21) & (p.Y < 26) & (s < 4.4), gl); return p
def soulrock(c, cols, core):
    p = TP.mossrock(c, .8, False); k = p.m > 0; p.re(k & (p.Y > 3) & (p.m == p.slot('leaf3')), c + '4'); p.re(k & (p.m == p.slot('leaf4')), c + '5'); TP.flame(p, 5, .95, cols, core); return p
def chainpost(c, gl):
    p = TP.new_(14, 34, 14)
    for z in (-11, 11): L(p, [(0, 3.4), (1.4, 3.2), (3, 1.8), (18, 1.6)], c + '2', 0, z); L(p, [(18, 2.6), (20, 2.6), (24, .5)], c + '3', 0, z); L(p, [(16, 2.2), (17.4, 2.2)], gl, 0, z)
    for i in range(7): t = (i + .5) / 7; z = -10 + 20 * t; y = 15 - 7 * math.sin(t * PI); q = np.hypot((p.Z - z) / 2.1, (p.Y - y) / 1.5) if i % 2 else np.hypot((p.Z - z) / 2.1, (p.X0) / 1.5); k = (np.abs(q - 1) < .38) & (np.abs(p.X0 if i % 2 else p.Y - y) < .9); p.put(k, 'iron4')
    return p
def tomb(gl):
    p = TP.new_(14, 34, 14); B(p, -6, 6, 0, 3, -5, 5, 'stone1'); k = (np.abs(p.Z) < 5) & (np.abs(p.X0) < 2.4) & (p.Y >= 3) & (p.Y < 16) | (np.hypot(p.Z, p.Y - 16) < 5) & (np.abs(p.X0) < 2.4); p.put(k, 'stone3'); p.re(k & ((np.hypot(p.Z, np.maximum(p.Y - 16, 0)) > 3.9)), 'stone2'); p.re(k & (np.abs(p.X0) > 1.2) & ((np.abs(p.Y - 13) < .6) & (np.abs(p.Z) < 2.6) | (np.abs(p.Y - 10) < .6) & (np.abs(p.Z) < 2)), gl); K(p, (2, 4, 4), (2, 12, 2.4), .6, .6, 'black1'); S(p, 3.4, 2.6, -4, 2, 'leaf1'); return p
def fuel(gl):
    p = TP.new_(14, 34, 14); L(p, [(0, 5.6), (2, 5.6)], 'iron2'); L(p, [(2, 4.4), (4, 4.6), (18, 4.6), (20, 4.4)], 'iron3'); L(p, [(5, 4.9), (17, 4.9)], gl)
    for i in range(6): t = i / 6 * math.tau; K(p, (math.sin(t) * 4.8, 3, math.cos(t) * 4.8), (math.sin(t) * 4.8, 19, math.cos(t) * 4.8), .9, .9, 'iron4')
    L(p, [(10, 5.6), (12, 5.6)], 'gold3'); L(p, [(19, 5.4), (21, 5.4), (23, 2.4), (25, 2.4)], 'iron2'); return p
def spikes(c, gl):
    p = TP.new_(14, 36, 14); L(p, [(0, 6.4), (1.6, 6)], c + '1')
    for a, h, l in ((.2, 24, 2), (1.7, 17, 6), (3.1, 20, 4), (4.6, 15, 6), (5.5, 12, 6)): M = C(p, ((math.sin(a) * 2, 1, math.cos(a) * 2), (math.sin(a) * (l + 3), h * .5, math.cos(a) * (l + 3)), (math.sin(a) * l, h, math.cos(a) * l)), 2.2, .4, c + '2', 12); p.re(M & (p.Y > h * .72) & (np.hypot(p.X0 - math.sin(a) * l, p.Z - math.cos(a) * l) < 3), gl)
    return p
def crack(c, g_): return lambda z, X: [(((np.abs(((z + FZ(3 * np.sin(z * .4))) % 36) - 18) - X * 1.3) ** 2 < 3) & (X < 12), c), ((z * 7 + X * 5) % 53 == 0, g_), (X >= 15, c)]

# ------------------------------------------------------------------ sculptures
def skull(gl='*cyan', bone='cream'):
    p = big_(34, 72, 30); b4, b3, b5 = bone + '4', bone + '3', bone + '5'; S(p, 0, 42, -3, 25, b4, 23, 24); S(p, 0, 24, 4, 21, b4, 13, 17); K(p, (-13, 18, 12), (13, 18, 12), 7, 7, b4); L(p, [(6, 12), (10, 13.4), (18, 15)], b4, 0, 4, 1, 1)
    for s in (-1, 1): K(p, (s * 17, 26, 14), (s * 23, 25, -4), 5, 4, b3); K(p, (s * 4, 37, 21), (s * 19, 39, 15), 3.6, 3, b5)
    k = p.m > 0; p.m[k & (np.abs(p.X0) > 22.5) & (np.abs(p.Y - 37) < 8) & (p.Z > -8) & (p.Z < 10)] = 0
    for s in (-1, 1): e = (((p.X0 - s * 10.5) / 7.6) ** 2 + ((p.Y - 29 + (p.X0 * s - 10) * .25) / 6.6) ** 2 < 1) & (p.Z > 8); p.m[e] = 0; p.put((((p.X0 - s * 10.5) / 8.6) ** 2 + ((p.Y - 29) / 7.6) ** 2 < 1) & (p.Z > 5) & (p.Z < 9), 'black0'); p.put((np.hypot(p.X0 - s * 10, p.Y - 28.6) < 3.6) & (p.Z > 8) & (p.Z < 11), gl)
    n = (p.Y > 18) & (p.Y < 27) & (np.abs(p.X0) < (27 - p.Y) * .55) & (np.abs(p.X0) > .7) & (p.Z > 10); p.m[n] = 0; p.put((p.Y > 17) & (p.Y < 27) & (np.abs(p.X0) < 5) & (p.Z > 6) & (p.Z < 11), 'black0')
    q = np.hypot(p.X0, p.Z - 4); a_ = np.arctan2(p.X0, p.Z - 4); t_ = (q < 14.6) & (q > 10) & (p.Y >= 0) & (p.Y < 10) & (p.Z > 2); p.put(t_, b5); gap = t_ & (np.abs(((a_ + .16) % .32) - .16) > .115); p.re(gap, 'black0'); p.re(t_ & (p.Y > 8), b4); p.re(t_ & gap & (p.Y > 6), 'wood1')
    p.re((p.m == p.slot(b4)) & (p.Y < 20) & (FZ(p.X0 * .5 + p.Y) % 9 == 0), b3); c = (np.abs(p.X0 - 6 - 3 * np.sin(p.Y * .5)) < .9) & (p.Y > 44) & (p.Z > 0); p.re(c, 'wood1'); c = (np.abs(p.X0 + 9 + 2 * np.sin(p.Y * .7)) < .9) & (p.Y > 50) & (p.Z > -4); p.re(c, 'wood1'); return p
def flat_flames(p, pts, cols, core):
    for x, y, z, s in pts: q = TP.new_(14, 40, 14); TP.flame(q, 0, s, cols, core); put_at(p, q, x, y, z)
def put_at(p, q, x, y, z):
    i = np.argwhere(q.m > 0)
    for a, b, c in i:
        X, Y, Z = a - q.hw + p.hw + int(x), b + int(y), c + q.z0 - p.z0 + int(z)
        if 0 <= X < p.m.shape[0] and 0 <= Y < p.m.shape[1] and 0 <= Z < p.m.shape[2]: p.m[X, Y, Z] = q.m[a, b, c]
def helm(gl='*lava'):
    p = big_(36, 74, 30); k = L(p, [(0, 18), (6, 21), (20, 23), (34, 22.5), (44, 18), (51, 10), (54, 3)], 'iron2', sz=1.05); p.m[k & (p.Z > 4) & (p.Y < 8) & (np.abs(p.X0) < 9)] = 0
    f = (p.m > 0) & (p.Z > 2); p.re(f & (np.abs(p.X0) < 11 + (p.Y > 30) * 6) & (p.Y < 34), 'iron3'); sl = (np.abs(p.Y - 28 - np.abs(p.X0) * .22) < 2.6) & (np.abs(p.X0) > 2.2) & (np.abs(p.X0) < 17) & (p.Z > 2); p.m[sl & (p.Z > 12)] = 0; p.put((np.abs(p.Y - 28 - np.abs(p.X0) * .22) < 2.4) & (np.abs(p.X0) < 17) & (p.Z > 12 - np.abs(p.X0) * .4) & (p.Z < 17 - np.abs(p.X0) * .42), gl)
    for x in (4, 8, 12): r_ = (np.abs(np.abs(p.X0) - x) < .9) & (p.Y > 10) & (p.Y < 21) & (p.Z > 8); p.re(r_, 'black0')
    K(p, (0, 8, 23), (0, 52, 12), 2, 2, 'gold3');
    for s in (-1, 1): K(p, (s * 2, 34, 22), (s * 19, 40, 10), 2, 1.6, 'gold3'); C(p, ((s * 20, 38, 0), (s * 36, 44, -2), (s * 30, 70, 4)), 5, 1, ('black2', 'black3'), 18); K(p, (s * 18, 36, 2), (s * 23, 39, 0), 5.6, 5, 'gold3'); K(p, (s * 20, 4, 8), (s * 22, 22, 6), 2.2, 2, 'gold2')
    cr = (np.abs(p.X0) < 1.6) & (np.hypot(p.Z + 2, p.Y - 34) < 28) & (np.hypot(p.Z + 2, p.Y - 34) > 18) & (p.Y > 36); p.put(cr, 'red2'); p.re(cr & (FZ(np.arctan2(p.Y - 34, p.Z + 2) * 9) % 2 == 0), 'red3'); L(p, [(0, 20), (3, 21.4)], 'gold3', sz=1.05); p.m[(p.Y < 4) & (np.abs(p.X0) < 9) & (p.Z > 4)] = 0; return p
def axe(gl='*lava'):
    p = big_(38, 92, 12); k = (np.abs(p.X0) < 2.6) & (np.abs(p.Z) < 2.6) & (p.Y < 84); p.put(k, 'wood1'); p.re(k & (FZ((p.Y + p.X0 + p.Z) / 3) % 3 == 0), 'wood2')
    for y in (4, 30, 46): L(p, [(y, 4.4), (y + 3, 4.4)], 'gold3')
    q = np.abs(p.X0); r_ = np.hypot(q - 4, p.Y - 66); e = np.hypot(q - 2, p.Y - 66); bl = (q > 2) & (q < 34) & (np.abs(p.Y - 66) < 6 + q * .62) & (e < 33) & (np.hypot(q - 14, p.Y - 92 - 0) > 15) & (np.hypot(q - 14, p.Y - 40) > 15) & (np.abs(p.Z) < 3.4 - e * .06); p.put(bl, 'iron3'); p.re(bl & (e > 28), 'iron5'); p.re(bl & (e > 31), gl); ru = bl & (np.abs(e - 20) < 1.2); p.re(ru, 'iron1'); p.re(bl & (np.abs(e - 24) < 1.4) & (FZ(np.arctan2(p.Y - 66, q) * 16) % 3 == 0), gl); L(p, [(56, 5.4), (60, 6), (72, 6), (76, 5.4)], 'gold2'); s_ = np.abs(p.X0) + np.abs(p.Y - 66); p.put((s_ < 6) & (np.abs(p.Z) < 7), gl); p.re((s_ > 4.6) & (s_ < 6) & (np.abs(p.Z) > 5), 'gold4'); L(p, [(82, 3.4), (84, 3.4), (90, .6)], 'iron5'); return p
def hourglass(gl='*gold'):
    p = big_(30, 84, 30); q = np.hypot(p.X0, p.Z)
    for y in (0, 70): L(p, [(y, 24), (y + 3, 25), (y + 5, 25), (y + 8, 23)], 'black2'); L(p, [(y + 3, 26), (y + 5, 26)], 'gold3'); k = (q < 25) & (q > 21) & (p.Y >= y + 5) & (p.Y < y + 8); p.re(k & (FZ((ang(p) + PI) * 5) % 2 == 0), 'gold4')
    for i in range(4): t = i / 4 * math.tau + .78; x, z = math.sin(t) * 20, math.cos(t) * 20; k = L(p, [(8, 2.4), (14, 3), (39, 1.8), (64, 3), (70, 2.4)], 'gold3', x, z); p.re(k & (FZ(p.Y) % 8 < 2), 'gold1')
    r_ = np.interp(p.Y, [8, 14, 26, 36, 39, 42, 52, 64, 70], [12, 17, 15, 5, 2.4, 5, 15, 17, 12]); gl_ = (q < r_) & (p.Y >= 8) & (p.Y < 70); p.put(gl_, 'ice4'); p.re(gl_ & (np.abs(np.sin(ang(p) * 2)) > .96), 'ice5'); sand = gl_ & (((p.Y < 24 - q * .55)) | ((p.Y > 40) & (p.Y < 58 - 4 * (q < 6)))); p.re(sand, gl); p.put((q < 1.4) & (p.Y > 20) & (p.Y < 44), gl); p.re(gl_ & (p.Y < 24) & (q > r_ - 1) & (FZ(p.Y) % 6 == 0), 'gold5'); return p
def ringbig(c, gl, R=30, t=3):
    p = big_(38, 14, 38); q = np.hypot(p.X0, p.Z); k = (np.abs(q - R) < t) & (np.abs(p.Y - 6) < 2.2); p.put(k, c); p.re(k & (np.abs(p.Y - 6) < .9) & (q > R + t - 1.4), gl); a = FZ((ang(p) + PI) / math.tau * 24) % 4 == 0; p.put((np.abs(q - R) < t + 1) & (np.abs(p.Y - 6) < 3) & a, 'iron4'); return p
def core(gl='*lime'):
    p = big_(34, 70, 34); q = np.sqrt(p.X0 ** 2 + (p.Y - 32) ** 2 + p.Z ** 2); p.put(q < 17, gl); lat = (q < 19.4) & ((np.abs(np.abs(p.Y - 32) - 9) < 1.4) | (np.abs(np.sin(ang(p) * 3)) * np.hypot(p.X0, p.Z) < 1.6)); p.put(lat, 'iron2'); p.re(lat & (q > 18.4), 'iron4')
    for s in (-1, 1): L(p, [(0, 22), (4, 22), (8, 14), (14, 10), (16, 10)], 'iron3') if s < 0 else L(p, [(48, 10), (50, 10), (56, 14), (60, 20), (64, 20), (68, 8)], 'iron3')
    L(p, [(3, 23), (5, 23)], 'gold3'); L(p, [(60, 21), (62, 21)], 'gold3')
    for i in range(3): t = i / 3 * math.tau; x, z = math.sin(t) * 24, math.cos(t) * 24; C(p, ((x * .8, 3, z * .8), (x * 1.25, 32, z * 1.25), (x * .7, 62, z * .7)), 3.4, 3, 'iron2', 20); C(p, ((x * .86, 6, z * .86), (x * 1.31, 32, z * 1.31), (x * .78, 59, z * .78)), 1.2, 1.2, gl, 20)
    return p
def moon(gl='*lava'):
    p = big_(38, 80, 14); r_ = np.hypot(p.X0, p.Y - 38); cut = np.hypot(p.X0 - 13, p.Y - 44) < 27; k = (r_ < 35) & ~cut & (np.abs(p.Z) < 6 - r_ * .08); p.put(k, 'red3'); p.re(k & (r_ > 32.5), gl); p.re(k & (np.hypot(p.X0 - 13, p.Y - 44) < 29), 'red4')
    for x, y, s in ((-22, 34, 5), (-16, 18, 4), (-24, 50, 3), (-6, 10, 3.4), (8, 8, 3)): d = np.hypot(p.X0 - x, p.Y - y); p.re(k & (d < s), 'red1'); p.re(k & (d < s) & (d > s - 1.4), 'red2')
    return p
def spire(h, r, c='black', gl='*lava'):
    p = big_(14, 90, 14); k = L(p, [(0, r + 1.4), (3, r + 1), (h, r)], c + '2'); p.re(k & (FZ(p.Y) % 6 == 0), c + '1'); w = (np.abs(p.X0) < 1.1) | (np.abs(p.Z) < 1.1); p.re(k & w & (((p.Y - 8) % 14) < 6) & (p.Y < h - 6), gl); L(p, [(h - 2, r + 1.6), (h, r + 2.4), (h + 2, r + 2.4)], c + '3'); k = L(p, [(h + 2, r + 1.2), (h + 8, r * .7), (h + 22, .4)], 'red1'); p.re(k & (sect8(p) % 2 == 0), 'red2'); return p
def sect8(p): return FZ((ang(p) + PI) / math.tau * 8)
def reaper(gl='*cyan'):
    p = big_(42, 96, 30); cl, cd = 'black2', 'black1'
    k = L(p, [(0, 34), (10, 33), (26, 29), (40, 22), (50, 17)], cl, 0, -4, 1, .62, lambda a: 1 + .035 * np.cos(a * 18)); p.re(k & (np.cos(ang(p, 0, -4) * 18) < -.2), cd); p.m[(np.abs(p.X0) < 19) & (p.Y < 30) & (p.Z > -14)] = 0
    for s in (-1, 1): S(p, s * 22, 44, -2, 12, cl, 9, 12); C(p, ((s * 24, 42, 2), (s * 38, 34, 10), (s * 30, 24, 18)), 7, 5, (cl, cd), 14)
    h = S(p, 0, 64, -4, 19, cl, 22, 18); C(p, ((0, 84, -6), (0, 94, -14), (0, 86, -22)), 5, 1.4, cl, 10); o = (((p.X0) / 13) ** 2 + ((p.Y - 61) / 15) ** 2 < 1) & (p.Z > 2); rim = (((p.X0) / 15.4) ** 2 + ((p.Y - 61) / 17.4) ** 2 < 1) & ~(((p.X0) / 13) ** 2 + ((p.Y - 61) / 15) ** 2 < 1) & (p.Z > 2) & (p.Z < 15); p.put(rim, 'black3'); p.m[o] = 0; p.put((((p.X0) / 13) ** 2 + ((p.Y - 61) / 15) ** 2 < 1) & (p.Z > -2) & (p.Z < 2.5), 'black0')
    f = S(p, 0, 60, 1, 9, 'cream4', 11, 7) ; p.m[(p.Y < 50) & f] = 0
    for s in (-1, 1): e = (((p.X0 - s * 4) / 2.8) ** 2 + ((p.Y - 61) / 2.6) ** 2 < 1) & (p.Z > 3) & (p.Z < 9); p.put(e, 'black0'); p.put((np.hypot(p.X0 - s * 4, p.Y - 61) < 1.7) & (p.Z > 3) & (p.Z < 9) & (p.m > 0), gl)
    p.re((np.abs(p.X0) < 1.4) & (p.Y > 54) & (p.Y < 57.4) & (p.Z > 4), 'black0'); p.re((p.Y < 53) & (p.Y > 50) & (p.Z > 2) & (np.abs(p.X0) < 5) & (FZ(p.X0 + 20) % 2 == 0), 'black0')
    B(p, 12, 13, 0, 1, 0, 1, cd); pole = K(p, (31, 4, 20), (31, 88, 20), 1.5, 1.5, 'wood2'); p.re(pole & (FZ(p.Y) % 9 < 2), 'iron4'); a = np.hypot(p.X0 - 8, p.Y - 62); bl = (np.abs(p.Z - 20) < 1.4) & (a < 33 - np.clip(8 - (p.X0 + 8), 0, 40) * .0) & (np.hypot(p.X0 - 10, p.Y - 54) > 33) & (p.X0 < 33) & (p.Y > 70); p.put(bl, 'iron4'); p.re(bl & (np.hypot(p.X0 - 10, p.Y - 54) < 35), gl); K(p, (28, 82, 20), (34, 86, 20), 3, 3, 'iron2')
    for (x, y) in ((31, 24), (31, 28)): S(p, x, y, 20, 3.4, 'cream4', 1.8, 3.4)
    for i in range(3): K(p, (-28 - i * 2.4, 22, 18), (-29 - i * 2.6, 14, 22), 1.2, .8, 'cream4')
    return p
def anvil():
    p = big_(38, 50, 20); B(p, -16, 16, 0, 6, -12, 12, 'iron1'); L(p, [(6, 12), (12, 9), (20, 9), (24, 13)], 'iron2', sx=1.15, sz=.9); k = B(p, -22, 22, 24, 36, -11, 11, 'iron3'); p.re(k & (p.Y > 34), 'iron5'); p.re(k & (p.Y < 26), 'iron2'); K(p, (20, 31, 0), (36, 34, 0), 8, 1.2, 'iron3'); B(p, -28, -20, 28, 36, -9, 9, 'iron3'); r_ = (p.Z > 9.6) & (np.abs(p.Y - 30) < 3) & (np.abs(((p.X0 + 40) % 9) - 4.5) + np.abs(p.Y - 30) < 3); p.re(r_ & (np.abs(p.X0) < 20), '*cyan'); k = B(p, -10, 8, 36, 39, -3, 3, '*cyan'); return p
def hammer():
    p = big_(26, 56, 16); K(p, (0, 12, 0), (0, 52, 0), 2.2, 2, 'wood1'); p.re((p.m > 0) & (FZ(p.Y) % 7 < 2) & (p.Y > 24), 'gold3'); k = B(p, -15, 15, 0, 18, -8, 8, 'iron2'); p.re(k & (np.abs(p.X0) > 12), 'iron4'); p.re(k & (np.abs(np.abs(p.X0) - 9) < 1.2), 'gold3'); p.re(k & (np.abs(p.X0) + np.abs(p.Y - 9) < 6) & (np.abs(p.Z) > 6), '*cyan'); S(p, 0, 53, 0, 3.2, 'gold3'); return p
def rift():
    p = big_(26, 78, 10); w = 17 * np.sin(np.clip(p.Y / 76, 0, 1) * PI) ** .8 + 2.2 * np.sin(p.Y * .55) + 1.4 * np.sin(p.Y * 1.3 + 1); q = np.abs(p.X0 + 2 * np.sin(p.Y * .3)); k = (q < w) & (np.abs(p.Z) < 2) & (p.Y > 2) & (p.Y < 75); p.put(k, '*lava'); p.re(k & (q < w * .66), '*gold'); p.re(k & (q < w * .36), 'black0'); p.re(k & (q < w * .36) & ((FZ(p.Y * .5 + q) % 7) == 0), '*lava'); e = (q >= w) & (q < w + 2.2) & (np.abs(p.Z) < 3) & (p.Y > 1) & (p.Y < 76); p.put(e, 'black2'); return p
def claw(h=88, c='black', gl='*lava', lean=1):
    p = big_(30, 96, 14); M = C(p, ((20, 0, 0), (34 * lean, h * .5, -2), (6, h, 4)), 8, 1.2, (c + '2', c + '1'), 26); p.re(M & (FZ(p.Y * .5) % 7 == 0), c + '3'); M2 = C(p, ((20, 4, 6.5), (33 * lean, h * .5, 3.6), (8, h * .94, 4.6)), 1.5, .9, gl, 26)
    L(p, [(0, 9), (4, 8.4), (8, 6)], c + '1', 19, 0)
    return p
def eyeball():
    p = big_(30, 60, 30); q = np.sqrt(p.X0 ** 2 + (p.Y - 28) ** 2 + p.Z ** 2); k = q < 25; p.put(k, 'black2'); a = np.arctan2(p.Y - 28, p.X0); r_ = np.hypot(p.X0, p.Y - 28); f = k & (p.Z > 0); p.re(f & (r_ < 19), 'purple3'); p.re(f & (r_ < 19) & (np.cos(a * 14) > .3) & (r_ > 8), '*violet'); p.re(f & (np.abs(r_ - 18.4) < 1.4), '*mag'); p.re(f & (r_ < 9), '*violet'); p.re(f & (np.abs(p.X0) < 3.4 * (1 - (p.Y - 28) ** 2 / 230)) & (np.abs(p.Y - 28) < 14), 'black0'); p.re(f & (np.hypot(p.X0 + 8, p.Y - 37) < 2.6), 'cream5'); v = k & ~(f & (r_ < 20)) & ((np.abs(np.sin(a * 5 + q * 0 + np.sin(p.Z * .4))) < .09)); p.re(v, '*violet'); p.re(k & ~(f & (r_ < 20)) & (FZ(p.Y * .5 + p.Z * .5) % 5 == 0) & ~v, 'black3'); return p

# ------------------------------------------------------------------ the ten
def cryptskull():
    g = hall('black0', 'stone1', 'cream3', '*cyan', ('cream3', 'black1', '*cyan')); g.bricks(g.box(18, 34, 6, 44, -66, -28), 10, 8, ('stone1', 'stone2', 'stone1', 'black2'), False)
    for x in (4, 9, 14, 20): bx(g, x, x + 3, 28 - (x % 2) * 2, 36, -28, -24, 'cream4')
    return fin(g, 'Cryptskull')
def reaper_(): g = hall('black0', 'black1', 'iron3', '*cyan', ('iron3', 'black1', '*cyan'), w=26, top=40); return fin(g, 'Reaper')
def dreadknight():
    g = hall('black0', 'black2', 'gold3', '*lava', ('gold3', 'black1', '*lava'))
    return fin(g, 'Dreadknight')
def cr_(g, x, h, z, c): k = (np.maximum(np.abs(g.X - x - 4), np.abs(g.Z - z)) < 5 * (1 - (g.Y - 46) / (h + 8))) & (g.Y >= 46) & (g.Y < 46 + h); g.put(k, c)
def executioner(): g = hall('black0', 'wood1', 'iron3', '*lava', ('iron3', 'wood1', '*lava'), w=32); g.re(g.box(18, 32, 6, 44, -66, -28) & (FZ(g.Z + 80) % 7 == 0), 'wood0'); return fin(g, 'Executioner')
def chronos(): g = hall('navy0', 'navy1', 'gold3', '*gold', ('gold3', 'navy1', '*gold')); X, Y = Y2(g); front(g, (np.abs(np.hypot(X - 27, Y - 22) - 5) < 1.2), 'gold3', 0, 2, -60, -20); return fin(g, 'Chronos')
def reactor():
    g = hall('black1', 'iron1', 'gold3', '*lime', ('iron3', 'black1', '*lime')); bx(g, 0, 34, 40, 44, -27, -25, 'black1'); g.re(g.box(0, 34, 40, 44, -27, -25) & (FZ((g.X + g.Y) / 4) % 2 == 0), 'gold4')
    return fin(g, 'Reactor')
def bloodmoon(): g = hall('black0', 'black1', 'red2', '*lava', ('red2', 'black1', '*lava')); g.bricks(g.box(18, 34, 6, 44, -66, -28), 8, 8, ('black1', 'black2', 'black1', 'red0'), False); return fin(g, 'Bloodmoon')
def soulforge():
    g = hall('black0', 'stone1', 'iron4', '*cyan', ('iron3', 'black1', '*cyan')); g.bricks(g.box(18, 34, 6, 44, -66, -28), 10, 8, ('stone1', 'stone2', 'black2', 'stone1'), False)
    return fin(g, 'Soulforge')
def hellrift(): g = hall('black0', 'black1', 'red1', '*lava', ('red2', 'black1', '*lava'), hw=64); g.re(g.box(18, 34, 6, 44, -66, -28) & (((FZ(g.X * 3) + FZ(g.Y * 2) + FZ(g.Z)) % 23) < 2), '*lava'); return fin(g, 'Hellrift')
def voideye(): g = hall('black0', 'black1', 'purple2', '*violet', ('purple2', 'black1', '*violet'), hw=64); return fin(g, 'Voideye')

def bel(n, a, b, s, pat, pitch=12): return belt(n, a, b, s, pat, pitch)
def cryptskull_belt(): return bel('Cryptskull', 'black1', 'black1', 'black0', crack('*cyan', 'cream3'))
def reaper_belt(): return bel('Reaper', 'black1', 'black1', 'black0', lambda z, X: [((np.abs(np.hypot((z % 36) - 10, X) - 12) < 1.6) & ((z % 36) > 12) & (X < 13), '*cyan'), (X >= 15, 'iron3')])
def dreadknight_belt(): return bel('Dreadknight', 'black2', 'black2', 'black1', lambda z, X: chev(z, X, '*lava', 'gold3', 24, 4, 11) + [(X >= 14, 'gold3'), ((X >= 14) & (z % 6 < 2), 'black1')])
def executioner_belt(): return bel('Executioner', 'wood1', 'wood1', 'black1', lambda z, X: [((X % 6 == 0), 'wood0'), (X >= 15, 'iron3')] + chev(z, X, '*lava', 'black0', 24, 3, 10))
def chronos_belt(): return bel('Chronos', 'navy1', 'navy1', 'navy0', lambda z, X: [(np.abs(np.hypot((z % 36) - 18, X) - 12) < 1.1, 'gold3'), ((np.abs(np.hypot((z % 36) - 18, X) - 9.4) < .9) & (z % 3 == 0), '*gold'), (np.abs((z % 36) - 18) + X < 4, '*gold'), (X >= 15, 'gold3')])
def reactor_belt(): return bel('Reactor', 'iron1', 'iron1', 'black1', lambda z, X: [((X >= 14) & ((z + X) // 4 % 2 == 0), 'gold4'), ((X == 5) | ((z % 24 == 0) & (X < 12)) | ((X == 11) & (z % 24 < 12)), '*lime')] + chev(z, X, '*lime', None, 24, 3, 5))
def bloodmoon_belt(): return bel('Bloodmoon', 'red1', 'red1', 'red0', lambda z, X: [((np.hypot((z % 36) - 18, X) < 11) & (np.hypot((z % 36) - 23, X) > 9.4), '*lava'), (X >= 14, 'black1'), ((X >= 14) & (z % 6 < 2), 'red3')])
def soulforge_belt(): return bel('Soulforge', 'stone1', 'stone1', 'stone0', lambda z, X: [(X >= 15, 'iron4'), ((np.abs((z % 18) - 9) + X < 6), '*cyan'), ((np.abs((z % 18) - 9) + X < 3), 'stone0')])
def hellrift_belt(): return bel('Hellrift', 'black1', 'black1', 'black0', crack('*lava', '*gold'))
def voideye_belt(): return bel('Voideye', 'black1', 'black1', 'black0', lambda z, X: [((np.abs(np.hypot(((z % 48) - 24) * .6, X * 1.3) - 11) < 1.2), '*violet'), (np.hypot(((z % 48) - 24) * .6, X * 1.3) < 5, '*mag'), ((X < 2) & (np.abs((z % 48) - 24) < 8), 'black0'), (X >= 15, '*violet')])

# ------------------------------------------------------------------ side props + sculptures (x 0 = centred)
def rail(c, t, props, cen, zs=(52, 30, 8, -14), h=8):
    def f(g, add):
        TP.curb(g, c, t, h); ps = [q() for q in props]
        for i, z in enumerate(zs): add(ps[i % len(ps)], 24.5, h + 2, z)
        for q, x, y, z, m in cen: add(q(), x, y, z, m)
    return f
SF = (('aqua2', 'aqua3', 'aqua5'), '*cyan')
TP.RAILS.update({
 'Cryptskull': rail('black1', 'cream3', [lambda: pylon('black', 'cream3', '*cyan'), lambda: soulrock('stone', *SF)], [(skull, 0, 42, -44, ('rockX', 3, 3, 10)), (lambda: spikes('black', '*cyan'), 39, 6, -30, None)]),
 'Reaper': rail('black1', 'iron3', [lambda: tomb('*cyan'), lambda: soulrock('stone', *SF)], [(reaper, 0, 6, -48, None)]),
 'Dreadknight': rail('black1', 'gold3', [lambda: pylon('iron', 'gold3', '*lava'), lambda: TP.brazier('black', 'gold')], [(helm, 0, 46, -46, ('rockY', 5, 2, 6))]),
 'Executioner': rail('wood0', 'iron3', [lambda: chainpost('iron', '*lava'), lambda: pylon('wood', 'iron4', '*lava')], [(axe, 0, 30, -46, ('rockZ', 5, 3, 10))], (48, 20, -8)),
 'Chronos': rail('navy1', 'gold3', [lambda: TP.gearp('gold'), lambda: pylon('navy', 'gold3', '*gold')], [(hourglass, 0, 46, -46, ('rockZ', 4, 2, 4)), (lambda: ringbig('gold3', '*gold', 33, 2), 0, 79, -46, ('spinY', 40, 1, 6))]),
 'Reactor': rail('iron1', 'gold4', [lambda: fuel('*lime'), lambda: pylon('iron', 'gold3', '*lime')], [(core, 0, 46, -46, None), (lambda: ringbig('iron3', '*lime', 31, 2.4), 0, 72, -46, ('spinY', 90, 1, 6))]),
 'Bloodmoon': rail('black1', 'red2', [lambda: spikes('black', '*lava'), lambda: TP.candles_red()], [(moon, 0, 44, -60, ('bob', .4, 2, 30)), (lambda: spire(44, 6), 30, 46, -38, None), (lambda: spire(26, 5), 40, 6, -22, None)]),
 'Soulforge': rail('stone1', 'iron4', [lambda: TP.brazier_soul(), lambda: pylon('iron', 'iron4', '*cyan')], [(anvil, 0, 46, -42, None), (hammer, -4, 86, -42, ('bob', 1.2, 6, 10))]),
 'Hellrift': rail('black1', 'red2', [lambda: spikes('black', '*lava'), lambda: TP.brazier('black', 'iron')], [(rift, 0, 46, -50, ('bob', .25, 4, 30)), (lambda: claw(92, 'black', '*lava'), 12, 22, -48, 'mirror'), (lambda: spikes('black', '*lava'), 40, 6, -24, None)]),
 'Voideye': rail('black1', 'purple2', [lambda: TP.crystal('purple3', 'purple5', 'purple1', (22, 14, 11), 'black2'), lambda: pylon('black', 'purple3', '*violet')], [(eyeball, 0, 45, -46, ('rockY', 14, 2, 28)), (lambda: claw(76, 'black', '*violet'), 10, 30, -46, 'mirror'), (lambda: spikes('black', '*violet'), 40, 6, -24, None)]),
})
SIXTH = [('Reactor', 'Legendary', reactor), ('Bloodmoon', 'Legendary', bloodmoon), ('Chronos', 'Legendary', chronos), ('Executioner', 'Legendary', executioner), ('Soulforge', 'Mythic', soulforge), ('Dreadknight', 'Mythic', dreadknight), ('Cryptskull', 'Mythic', cryptskull), ('Reaper', 'Mythic', reaper_), ('Hellrift', 'Secret', hellrift), ('Voideye', 'Secret', voideye)]
