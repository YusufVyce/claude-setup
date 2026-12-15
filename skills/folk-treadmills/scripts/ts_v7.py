# Seventh wave: ten more dark showpieces. Every gate has its own silhouette (gate()), plus one fine-grid centrepiece with moving pieces.
from ts_v6 import *
import ts_v6 as V6
H = {}
def gate(a, b, trim, glow, ro, kind, hw=64, h=112, top=44):
    """dark plinth + a portal building whose outline changes with kind; flat top at y = top for the centrepiece"""
    g = big(a, b, trim, stud=glow, ro=ro, hw=hw, h=h); pads(g, a, b, 48, -72, -6); X, Y, Z = g.X, g.Y, g.Z; D = (Z >= -66) & (Z < -28) & (Y >= 6)
    y = np.maximum(Y - 6, 0)
    def out(k):
        if kind == 'slant': return D & (Y < top) & (X < 42 - y * .34 - k)
        if kind == 'step': return D & (Y < top - (k > 0)) & (X < 44 - 6 * FZ(y / 10) - k)
        if kind == 'dome': return D & (Y < top) & ((X / (40 - k)) ** 2.4 + (y / (50 - k)) ** 2.4 < 1)
        if kind == 'hex': return D & (Y < top) & (X < 40 - np.abs(Y - 24) * .62 - k + 4)
        if kind == 'wing': return D & (Y < top) & (X < 26 + np.maximum(y - 10, 0) * .5 - k)
        return D & (Y < top) & (X < 30 - k)
    s = out(0); g.put(s, b); g.re(s & (FZ(Y / 6) % 2 == 0) & (Z < -30), a); f = Z >= -30; g.re(s & f & ~out(4), trim); g.re(s & (Z < -64) & ~out(4), trim)
    if kind == 'keep':
        t = np.hypot(X - 34, Z + 46); k = (t < 11) & (Y >= 6) & (Y < top + 12); g.put(k, b); g.re(k & (FZ(Y / 6) % 2 == 0), a); g.put((t < 13) & (Y >= top + 8) & (Y < top + 14), trim); g.put((t < 13) & (t > 8) & (Y >= top + 14) & (Y < top + 20) & (FZ((np.arctan2(X - 34, Z + 46) + PI) / math.tau * 8) % 2 == 0), b); g.put((t < 12) & (Y >= 6) & (Y < 10), trim); g.re(k & (np.abs(Z + 46) < 2) & (Y > 18) & (Y < 40), glow); g.re(k & (np.abs(X - 34) < 2) & (Y > 18) & (Y < 40), glow)
    if kind == 'ribs':
        for z in (-34, -48, -62): r = np.hypot(X / 1.0, (Y - 6) * .86); k = (np.abs(r - 41) < 4) & (np.abs(Z - z) < 3) & (Y >= 6); g.put(k, trim); g.re(k & (r > 43) & (np.abs(Z - z) < 1.2), glow)
        for q in (0,): g.put((X < 6) & (Y >= top) & (Y < 56) & (Z >= -66) & (Z < -28), trim)
    if kind in ('slant', 'step', 'dome', 'hex', 'wing'): g.re(s & f & ~out(10) & out(8), glow)
    bx(g, 0, 28, top, top + 2, -70, -24, trim); bx(g, 0, 30, top + 2, top + 4, -72, -22, b)
    bx(g, 20, 22, 8, 36, -28, -26, glow); bx(g, 0, 22, 36, 38, -28, -26, glow); g.re(g.box(0, 60, 2, 4, -72, 74) & (g.m > 0) & ((FZ(Z + 120) % 14 < 5) & (X > 29)), glow); throat(g, (a, b), glow, -28, 4); return g
def coarse(p):
    """snaps a big curved sculpture to 2-cell blocks (keeps the colour that fills most of each block): a quarter of the triangles"""
    m = p.m; d = [q // 2 * 2 for q in m.shape]; b = m[:d[0], :d[1], :d[2]].reshape(d[0] // 2, 2, d[1] // 2, 2, d[2] // 2, 2).transpose(0, 2, 4, 1, 3, 5).reshape(d[0] // 2, d[1] // 2, d[2] // 2, 8); cnt = (b[..., :, None] == b[..., None, :]).sum(-1) * (b > 0); v = np.take_along_axis(b, cnt.argmax(-1)[..., None], -1)[..., 0]; v[(b > 0).sum(-1) < 4] = 0; p.m[:] = 0; p.m[:d[0], :d[1], :d[2]] = np.repeat(np.repeat(np.repeat(v, 2, 0), 2, 1), 2, 2); return p
# ------------------------------------------------------------------ side props
def kite(c, t, gl):
    p = TP.new_(14, 34, 14); B(p, -5, 5, 0, 3, -6, 6, c + '1'); B(p, -1, 1, 3, 8, -1, 1, 'iron3'); w = np.where(p.Y > 22, 8, 8 * np.clip((p.Y - 5) / 17, 0, 1) ** .7); k = (np.abs(p.Z) < w) & (p.Y >= 5) & (p.Y < 29 - np.abs(p.Z) * .25) & (np.abs(p.X0) < 2.6 - np.abs(p.Z) * .12); p.put(k, c + '3'); p.re(k & ((np.abs(p.Z) > w - 1.5) | (p.Y > 27 - np.abs(p.Z) * .25)), t); s = np.abs(p.Z) + np.abs(p.Y - 19) * .8; p.re(k & (s < 4.4), t); p.put((s < 3) & (np.abs(p.X0) < 3.4), gl); return p
def minilith(c, gl):
    p = TP.new_(14, 40, 14); L(p, [(0, 6), (2, 5.6), (3, 3.6)], c + '1')
    for y0, y1, r0, r1 in ((5, 13, 4.2, 3.8), (15, 23, 3.8, 3.2), (25, 35, 3.2, .3)): t = (p.Y - y0) / (y1 - y0); m = np.maximum(np.abs(p.X0), np.abs(p.Z)); k = (p.Y >= y0) & (p.Y < y1) & (m < r0 + (r1 - r0) * t); p.put(k, c + '2'); p.re(k & (np.minimum(np.abs(p.X0), np.abs(p.Z)) < .9) & (np.abs(t - .5) < .3), gl)
    K(p, (0, 2, 0), (0, 27, 0), 1.2, 1, gl); return p
def balls():
    p = TP.new_(14, 26, 14); B(p, -8, 8, 0, 2, -8, 8, 'wood1')
    for x, y, z in ((-3.8, 5, -3.8), (3.8, 5, -3.8), (-3.8, 5, 3.8), (3.8, 5, 3.8), (0, 11, 0)): k = S(p, x, y, z, 4, 'black2'); p.re(k & (p.Y > y + 2), 'black4'); p.re(k & (np.abs(p.Y - y) < .6), '*lava') if y == 5 else None
    return p
def keg():
    p = TP.new_(14, 30, 14); k = L(p, [(0, 5), (4, 6), (9, 6.5), (14, 6), (18, 5)], 'wood2'); p.re(k & (TP.sect(p, 10) % 2 == 0), 'wood1')
    for y in (2, 8, 14): L(p, [(y, 6.8), (y + 2, 6.8)], 'iron3')
    C(p, ((0, 18, 0), (1, 22, 0), (4, 23, 2)), .9, .8, 'sand3'); S(p, 4, 24, 2, 1.8, '*lava'); s = np.abs(p.X0) + np.abs(p.Y - 9); p.re((s < 3.6) & (np.abs(p.Z) > 5), '*lava'); s = np.abs(p.Z) + np.abs(p.Y - 9); p.re((s < 3.6) & (np.abs(p.X0) > 5), '*lava'); return p
def flask(gl, c):
    p = TP.new_(14, 34, 14); L(p, [(0, 5.6), (2, 5.6), (3, 3)], 'iron2'); k = L(p, [(3, 3), (5, 5.6), (9, 7), (13, 6), (16, 2.6), (22, 2.2)], 'ice4'); p.re(k & (p.Y < 13), gl); p.re(k & (np.abs(p.Y - 13) < .8), c); p.re(k & (np.cos(ang(p) - .9) > .93) & (p.Y > 6), 'cream5'); L(p, [(21, 3), (23, 3)], 'iron3'); L(p, [(23, 2), (26, 1.8)], 'wood2'); L(p, [(16, 3), (17.4, 3)], 'gold3'); return p
def bigkey():
    p = TP.new_(14, 42, 14); L(p, [(0, 6), (3, 5.6), (4, 3)], 'black2'); K(p, (0, 3, 0), (0, 26, 0), 1.8, 1.8, 'gold3'); q = np.hypot(p.Z, p.Y - 32); k = (np.abs(q - 5) < 1.7) & (np.abs(p.X0) < 2); p.put(k, 'gold4'); p.re(k & (q > 6), 'gold3'); L(p, [(24, 3), (26, 3)], 'gold2'); L(p, [(20, 2.6), (21, 2.6)], 'gold2'); s = np.abs(p.Z) + np.abs(p.Y - 32); p.put((s < 3) & (np.abs(p.X0) < 1.4), '*violet')
    for y, w in ((6, 8), (11, 6)): B(p, -1.5, 1.5, y, y + 3, 0, w, 'gold3'); B(p, -1.5, 1.5, y - 1.5, y, w - 2.4, w, 'gold2')
    return p
def gemstand(c, gl):
    p = TP.new_(14, 36, 14); L(p, [(0, 6), (2, 6), (3, 4)], 'black2'); L(p, [(2, 6.4), (3, 6.4)], 'gold3'); k = L(p, [(3, 3.4), (10, 2.6), (14, 4.6), (16, 5)], 'black2'); p.re(k & (TP.sect(p, 6) % 2 == 0), 'black3'); L(p, [(15, 5.4), (17, 5.4)], 'gold3')
    for i in range(4): t = i / 4 * math.tau + .78; C(p, ((math.sin(t) * 5, 16, math.cos(t) * 5), (math.sin(t) * 7, 21, math.cos(t) * 7), (math.sin(t) * 3.6, 25, math.cos(t) * 3.6)), 1, .6, 'gold3')
    s = np.abs(p.X0) + np.abs(p.Z); k = (s < np.where(p.Y < 24, (p.Y - 17) * .8, (31 - p.Y) * .8)) & (p.Y > 17); p.put(k, c); p.re(k & (p.X0 * p.Z > 0), gl); return p
def twist(c, hi, gl):
    p = TP.new_(14, 38, 14); L(p, [(0, 6), (3, 5.4)], c + '1'); r = np.hypot(p.X0, p.Z); a = ang(p); k = (p.Y >= 3) & (p.Y < 30) & (r < 4.8 * (.45 + .55 * np.abs(np.cos(1.5 * a - p.Y * .16)))); p.put(k, c + '2'); p.re(k & (np.abs(np.cos(1.5 * a - p.Y * .16)) > .9) & (r > 3), hi); L(p, [(29, 4), (31, 4.4)], c + '3'); S(p, 0, 33, 0, 3.2, gl); return p
def orrery(c, gl):
    p = TP.new_(14, 38, 14); L(p, [(0, 5.6), (2, 5.6), (3, 2.4), (9, 1.6), (10, 2.4), (11, 1.4), (13, 1.4)], 'gold2'); S(p, 0, 22, 0, 5, c + '3'); p.re((p.m == p.slot(c + '3')) & (np.abs(p.Y - 22 - p.Z * .4) < 1.2), gl); r = np.hypot(p.Z, p.Y - 22); p.put((np.abs(r - 8.6) < 1) & (np.abs(p.X0) < 1.2), 'gold3'); r = np.hypot(p.Z, p.X0); p.put((np.abs(r - 8) < .9) & (np.abs(p.Y - 22) < 1), 'gold4'); K(p, (0, 12, 0), (0, 14, 0), 1.4, 1.4, 'gold3'); return p
def magmarock(s=1.0):
    p = TP.mossrock('stone', s, False); k = p.m > 0; p.m[k] = p.slot('black2'); p.re(k & (p.X0 - p.Z < -4), 'black3'); p.re(k & (p.X0 - p.Z > 5), 'black1'); p.re(k & ((np.abs(((p.Y + 2 * np.sin(p.Z * .6 + p.X0 * .5)) % 6) - 3) < .7)), '*lava')
    for x, z, h in ((-2, 0, 18), (2, 3, 13), (1, -4, 11)): M = C(p, ((x, 4, z), (x * 1.4, h * .6, z), (x * 2, h, z * 1.4)), 2, .4, 'black3', 10); p.re(M & (p.Y > h * .7), '*lava')
    return p
def phase(i, gl):
    p = TP.new_(14, 42, 14); B(p, -5, 5, 0, 3, -5, 5, 'black1'); k = B(p, -3.4, 3.4, 3, 18, -3.4, 3.4, 'black2'); p.re(k & (np.minimum(np.abs(p.X0), np.abs(p.Z)) < .8) & (p.Y > 5) & (p.Y < 16), gl); B(p, -4.4, 4.4, 17, 19, -4.4, 4.4, 'gold3'); r = np.hypot(p.Z, p.Y - 27); d = (r < 7.6) & (np.abs(p.X0) < 2); p.put(d, 'black2'); cut = np.hypot(p.Z - (3.6, 7, -3.6)[i % 3], p.Y - 27) < 7; p.re(d & ~cut, gl); p.re(d & (r > 6.6), 'gold3'); B(p, -1.6, 1.6, 19, 21, -2, 2, 'gold3'); return p
# ------------------------------------------------------------------ centrepieces
def gauntlet(gl='*violet'):
    p = big_(38, 96, 34); k = L(p, [(0, 21), (4, 21), (8, 16), (26, 13), (34, 16)], 'iron2'); p.re(k & (sect8(p) % 2 == 0), 'iron1'); L(p, [(2, 22.4), (5, 22.4)], 'gold3'); L(p, [(18, 15.4), (21, 15.8)], 'gold3'); L(p, [(30, 17), (33, 18.4)], 'gold3'); S(p, 0, 42, 0, 20, 'iron3', 11, 17); p.re((p.m == p.slot('iron3')) & (p.Y < 38), 'iron2'); s = np.abs(p.X0) + np.abs(p.Y - 41); p.put((s < 5.4) & (p.Z > 10) & (p.Z < 18), gl); p.re((s >= 5.4) & (s < 7.4) & (p.Z > 10), 'gold3')
    for d in (58, 122, 180, 238, 302):
        t = math.radians(d); q = lambda r, y: np.array((math.sin(t) * r, y, math.cos(t) * r)); J = [q(16, 46), q(27, 57), q(29, 70), q(21, 83), q(11, 92)]
        for i in range(4): K(p, J[i], J[i + 1], (5.2, 4.8, 4.2, 3.4)[i], (4.8, 4.2, 3.4, .6)[i], ('iron2', 'iron3', 'iron2', 'black3')[i])
        for i in (1, 2, 3): S(p, *J[i], 5.6 - i * .5, 'gold3'); K(p, J[i], J[i] * np.array((1.16, 1, 1.16)) + np.array((0, 1.5, 0)), 2.6, .6, 'iron5')
    return p
def orbcore(r, c, hi, gl):
    p = big_(r + 4, 2 * r + 6, r + 4); q = np.sqrt(p.X0 ** 2 + (p.Y - r - 2) ** 2 + p.Z ** 2); k = q < r; p.put(k, c); w = np.sin(p.X0 * .38 + 2 * np.sin(p.Y * .3)) + np.sin(p.Z * .33 + p.Y * .28); p.re(k & (w > .5), gl); p.re(k & (w > 1.25), hi); return p
def lith(y0, y1, gl='*cyan', tip=False):
    n = y1 - y0; p = big_(26, n + 4, 26); m = np.maximum(np.abs(p.X0), np.abs(p.Z)); d = np.minimum(np.abs(p.X0), np.abs(p.Z)); w = 21 - (y0 + p.Y) * .13; w = np.where(p.Y > n - 16, w * np.clip((n - p.Y) / 16, 0, 1), w) if tip else w; k = (p.Y < n) & (m < w) & (m + d < w * 1.72); p.put(k, 'black2'); p.re(k & (m + d > w * 1.6), 'black4'); p.re(k & ((p.Y < 2) | ((p.Y > n - 2) & (not tip))), 'black3'); v = (p.Y / n); p.re(k & (np.abs(d + (v - .72) * n * .7) < 1.2) & (d < 11) & (m > w - 2), gl); p.re(k & (np.abs(d + (v - .5) * n * .7) < 1.2) & (d < 7) & (m > w - 2), gl); p.put((m < 5) & (p.Y < 1), gl); return p
def carriage():
    p = big_(40, 60, 34)
    for s in (-1, 1):
        k = (np.abs(p.X0 - s * 20) < 3) & (p.Y < 30 - np.abs(p.Z - 2) * .5) & (p.Z > -30) & (p.Z < 28) & (p.Y >= 0) & ~((np.hypot(p.Z + 16, p.Y - 4) < 5) | (np.hypot(p.Z - 16, p.Y - 4) < 5)); p.put(k, 'wood1'); p.re(k & (np.abs(p.X0) > 21) & (p.Y > 27 - np.abs(p.Z - 2) * .5), 'gold2')
        for z in (-17, 17):
            r = np.hypot(p.Y - 13, p.Z - z); x = s * p.X0; k = (x > 24) & (x < 31) & (r < 13); rim = k & (r > 9.4); p.put(rim, 'iron2'); p.re(rim & (r > 11.8), 'iron4'); a = np.arctan2(p.Y - 13, p.Z - z); p.put(k & (r <= 9.4) & (np.abs(np.sin(a * 4)) * r < 2.4) & (x > 26) & (x < 29), 'wood3'); p.put((x > 23) & (x < 33) & (r < 3.6), 'gold3'); p.re((x > 32) & (r < 2), '*lava')
    B(p, -20, 20, 8, 12, -26, 26, 'wood2'); K(p, (-23, 30, 0), (23, 30, 0), 3, 3, 'gold3'); return p
def barrel_():
    p = big_(26, 44, 46); r = np.hypot(p.X0, p.Y - 20); R = np.interp(p.Z, [-40, -36, -30, -26, 18, 26, 34, 38, 42], [3, 5, 12, 17, 13.4, 13, 16.6, 18, 16]); k = (r < R) & (p.Z > -40) & (p.Z < 42); p.put(k, 'iron1')
    for z in (-24, -8, 8, 24): q = k & (np.abs(p.Z - z) < 2.4); p.put((r < R + 1.6) & (np.abs(p.Z - z) < 2.4), 'gold3'); p.re((r > R) & (np.abs(p.Z - z) < .8) & (r < R + 1.6), 'gold4')
    a = np.arctan2(p.X0, p.Y - 20); p.re(k & (np.abs(np.sin(a * 3)) < .13) & (p.Z > -20) & (p.Z < 22) & (r > R - 2), '*lava'); p.re(k & (p.Z > 34), 'iron3'); p.re(k & (p.Z > 34) & (np.cos(a * 8) > .4) & (r > 14), 'iron4'); bore = (r < 10.4) & (p.Z > 8); p.m[bore] = 0; p.put((r < 10.4) & (p.Z > 6) & (p.Z < 12), '*gold'); p.put((r < 10.4) & (r > 8.8) & (p.Z > 8) & (p.Z < 38), '*lava')
    for i in range(8): t = i / 8 * math.tau; K(p, (math.sin(t) * 17, 20 + math.cos(t) * 17, 36), (math.sin(t) * 20, 20 + math.cos(t) * 20, 44), 2.6, .5, 'iron4')
    S(p, 0, 20, -40, 4, 'gold3'); return p
def cauldron(gl='*lime'):
    p = big_(40, 66, 40); k = L(p, [(6, 10), (9, 20), (16, 28), (26, 31), (36, 29), (42, 25), (44, 25)], 'black2', mod=lambda a: 1 + .012 * np.cos(a * 16)); p.re(k & (np.cos(ang(p) * 8) > .9), 'black3'); k = L(p, [(42, 27), (44, 31), (49, 31.6), (51, 29)], 'iron2'); p.re(k & (p.Y > 48), 'iron4'); r = np.hypot(p.X0, p.Z); p.m[(r < 25) & (p.Y > 40)] = 0; k = L(p, [(40, 25), (47, 25)], 'lime3'); p.re(k & (np.sin(p.X0 * .5 + np.sin(p.Z * .4) * 2) > .2), gl); p.re(k & (np.sin(r * .55 - ang(p) * 2) > .86), 'lime5')
    L(p, [(24, 31.6), (30, 32)], 'gold2'); s = np.abs(((ang(p) + PI) / math.tau * 12) % 1 - .5) < .17; p.re((r > 30.4) & s & (np.abs(p.Y - 27) < 2), gl)
    for d, l in ((20, 20), (-34, 13), (64, 15), (-78, 22), (150, 16), (205, 20)): t = math.radians(d); x, z = math.sin(t), math.cos(t); C(p, ((x * 28, 50, z * 28), (x * 34, 48, z * 34), (x * 32.6, 50 - l, z * 32.6)), 3, 1.8, gl, 14); S(p, x * 32.6, 50 - l - 1, z * 32.6, 2.6, gl)
    for d in (45, 135, 225, 315): t = math.radians(d); x, z = math.sin(t), math.cos(t); C(p, ((x * 22, 14, z * 22), (x * 34, 10, z * 34), (x * 28, 0, z * 28)), 4.6, 3.4, 'iron2', 12); K(p, (x * 28, 1.4, z * 28), (x * 33, 1, z * 33), 3, 1, 'gold3')
    for x, y, z, w in ((-12, 46, 6, 6), (9, 47, -8, 7.4), (6, 46, 12, 4.4), (-8, 46, -13, 4.6)): b = S(p, x, y, z, w, 'lime4'); p.re(b & (p.X0 - x < -w * .25) & (p.Y - y > w * .3), 'lime5'); p.re(b & (p.Y < y + 1), gl)
    for s_ in (-1, 1): q = np.hypot(p.Y - 34, p.Z); p.put((np.abs(q - 7) < 1.8) & (np.abs(p.X0 - s_ * 34) < 2), 'gold3'); S(p, s_ * 32, 41, 0, 4, 'gold2')
    return p
def bubble(r): p = big_(r + 3, 2 * r + 4, r + 3); k = S(p, 0, r + 1, 0, r, 'lime4'); p.re(k & (p.Y < r), '*lime'); p.re(k & (p.X0 < -r * .25) & (p.Y > r * 1.35) & (p.Z > 0), 'lime5'); return p
def lockbody(gl='*violet'):
    p = big_(38, 58, 20); X, Y, Z = np.abs(p.X0), p.Y, p.Z; k = (X < 33) & (Y < 48) & (np.abs(Z) < 14) & ((np.maximum(X - 26, 0) ** 2 + np.maximum(np.maximum(7 - Y, Y - 41), 0) ** 2) < 49); p.put(k, 'black2'); e = (np.hypot(np.maximum(X - 26, 0), np.maximum(np.maximum(7 - Y, Y - 41), 0)) > 3.6); p.re(k & e, 'gold3'); p.re(k & e & (np.abs(Z) < 3), 'black3'); p.re(k & ~e & (np.abs(np.abs(p.X0) - 24) < 1) & (np.abs(Z) > 12), 'gold2')
    for x in (-27, 27):
        for y in (6, 42): S(p, x, y, 14, 3.4, 'gold4'); S(p, x, y, -14, 3.4, 'gold4')
    for x in (-27, 27): S(p, x, 24, 14, 2.6, 'gold4')
    hk = np.hypot(p.X0, Y - 29); pl = (np.hypot(p.X0, Y - 25) < 17) & (np.abs(Z) < 16); p.put(pl, 'black3'); p.re(pl & (np.hypot(p.X0, Y - 25) > 14.6), 'gold4'); key = (hk < 6.4) | (X < 2.2 + np.clip(27 - Y, 0, 20) * .2) & (Y < 27) & (Y > 13); p.re(key & pl, gl); h = (np.abs(Z) > 12) & (np.abs(X + np.abs(Y - 25) - 22) < 1.2) & k & ~pl; p.re(h, gl); return p
def shackle():
    p = big_(30, 46, 10); r = np.hypot(p.X0, p.Y - 16); k = ((np.abs(r - 20) < 5) & (p.Y >= 16) | (np.abs(np.abs(p.X0) - 20) < 5) & (p.Y < 16)) & (np.abs(p.Z) < 5) & ((np.abs(r - 20) ** 2 * (p.Y >= 16) + (np.abs(p.X0) - 20) ** 2 * (p.Y < 16) + p.Z ** 2) < 27); p.put(k, 'iron3'); p.re(k & (p.Z > 2.4), 'iron4'); p.re(k & (np.abs(p.Y - 8) < 1.6), 'gold3'); p.re(k & (p.Y > 16) & (FZ(np.arctan2(p.Y - 16, p.X0) * 5) % 4 == 0), 'iron2'); return p
def chainrun(pts, n, z=0):
    p = big_(60, 60, 20); P = [np.array(q, float) for q in pts]
    for i in range(n):
        t = (i + .5) / n; q = (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; d = 2 * (1 - t) * (P[1] - P[0]) + 2 * t * (P[2] - P[1]); d /= np.linalg.norm(d); u = (p.X0 - q[0]) * d[0] + (p.Y - q[1]) * d[1]; v = (p.X0 - q[0]) * -d[1] + (p.Y - q[1]) * d[0]; w = p.Z - q[2]; a, b = (v, w) if i % 2 else (w, v); p.put((np.abs(np.hypot(u / 4.6, a / 3.2) - 1) < .36) & (np.abs(b) < 1.4), 'iron4' if i % 2 else 'iron3')
    return p
def crown_():
    p = big_(42, 72, 42); r, a = np.hypot(p.X0, p.Z), ang(p); y = p.Y; w = np.abs(((a + PI) / math.tau * 8) % 1 - .5) * 2; R = 27 + FZ(np.clip(y - 14, 0, 60) / 9) * 1.5; y = FZ(p.Y / 2) * 2 + .5; hgt = 14 + 44 * np.clip(1 - w * 1.5, 0, 1) ** 1.15; k = (np.abs(r - R) < 2.6) & (y < hgt); p.put(k, 'black2'); p.re(k & (y > hgt - 5) & (y > 15), 'gold3'); p.re(k & (w < .13) & (y > 18) & (y < 44) & (r > R), '*lava'); L(p, [(0, 30.6), (3, 31)], 'gold3'); L(p, [(11, 31), (14, 30.6)], 'gold3'); p.m[(r < 23.5) & (y < 16)] = 0; p.put((r < 24) & (r > 8) & (y < 2), 'red1')
    for i in range(8):
        t = i / 8 * math.tau; s = math.sin(t), math.cos(t); k = S(p, s[0] * 30, 7, s[1] * 30, 4.2, '*lava' if i % 2 else 'red4'); t2 = t + math.tau / 16; S(p, math.sin(t2) * 30, 7, math.cos(t2) * 30, 2.2, 'gold4'); S(p, s[0] * 34.4, 60, s[1] * 34.4, 2.6, 'red4')
    return p
def gem_(gl='*lava', c='red4', hi='red5', r=15, h=26):
    p = big_(r + 3, 2 * h + 2, r + 3); a = ang(p); f = FZ((a + PI) / math.tau * 8); m = (a + PI) % (math.tau / 8) - math.tau / 16; q = np.hypot(p.X0, p.Z) * np.cos(m); t = np.abs(p.Y - h * 1.2) / h; k = q < r * np.where(p.Y > h * 1.2, np.clip(1 - t * 1.6, 0, 1) + .0, np.clip(1 - t * .85, 0, 1)); p.put(k, c); p.re(k & (f % 2 == 0), gl); p.re(k & (p.Y > h * 1.2) & (f % 2 == 1), hi); p.re(k & (np.abs(p.Y - h * 1.2) < 1), hi); return p
def funnel(y0, y1, R0, R1, c, cr, gl, n=3, tw=.16):
    h = y1 - y0; p = big_(R1 + 6, h + 4, R1 + 6); r, a = np.hypot(p.X0, p.Z), ang(p); t = p.Y / h; R = R0 + (R1 - R0) * t ** 1.5; ph = ((a * n / math.tau - p.Y * tw) % 1); k = (p.Y < h) & (r < R) & (r > R - 5) & (ph < .62); p.put(k, c); p.re(k & (ph < .16), cr); p.re(k & (ph > .52), gl); top = (p.Y > h - 3) & (p.Y < h) & (r < R + 2) & (ph < .8) & (r > R - 6); p.put(top, cr); return p
def eyestorm(): p = big_(12, 92, 12); r = np.hypot(p.X0 - 2.6 * np.sin(p.Y * .3), p.Z - 2.6 * np.cos(p.Y * .37)); k = (r < 3.4) & (p.Y < 58); p.put(k, '*cyan'); p.re(k & (r < 1.6), '*white'); return p
def stormbase(): p = big_(34, 18, 34); r, a = np.hypot(p.X0, p.Z), ang(p); k = (p.Y < 12 - r * .34 + 1.6 * np.cos(a * 5 + r * .35)) & (r < 30); p.put(k, 'navy1'); p.re(k & (np.cos(a * 5 + r * .35) > .55), 'aqua3'); p.re(k & (np.cos(a * 5 + r * .35) > .93), '*cyan'); return p
def hoop(R, t, c, gl, teeth=0, ry=0, rx=0, d0=90):
    n = R + 6; p = big_(n, 2 * n, n); x, y, z = p.X0, p.Y - n, p.Z; cy, sy, cx, sx = math.cos(math.radians(ry)), math.sin(math.radians(ry)), math.cos(math.radians(rx)), math.sin(math.radians(rx)); x, z = x * cy - z * sy, x * sy + z * cy; y, z = y * cx - z * sx, y * sx + z * cx; r = np.hypot(x, y); a = np.arctan2(x, y); k = (np.abs(r - R) < t) & (np.abs(z) < 2.6); p.put(k, c); p.re(k & (np.abs(z) < 1) & (np.abs(a * 7 % 2 - 1) < .6), gl)
    if teeth: p.put((r >= R + t - .5) & (r < R + t + 2.4) & (np.abs(z) < 1.8) & (np.cos(a * teeth) > .35), c)
    for i in range(3): q = math.radians(d0 + 120 * i); p.put((np.abs(x - math.sin(q) * R) + np.abs(y - math.cos(q) * R) + np.abs(z) < 5.6), gl)
    return p
def star_(): p = big_(16, 34, 16); q = np.sqrt(p.X0 ** 2 + (p.Y - 15) ** 2 + p.Z ** 2); k = q < 11.5; p.put(k, '*lava'); p.re(k & (np.sin(p.X0 * .6 + np.sin(p.Y * .5) * 2) + np.sin(p.Z * .6) > .7), '*gold'); s = np.abs(p.X0) + np.abs(p.Y - 15) + np.abs(p.Z); return p
def yoke():
    p = big_(50, 60, 16)
    for s in (-1, 1): K(p, (s * 30, 0, 0), (s * 42, 47, 0), 6, 3.4, 'black2'); K(p, (s * 30, 2, 6), (s * 40, 40, 4), 1.4, .9, 'gold3'); S(p, s * 30, 2, 0, 8, 'gold2', 4); S(p, s * 42, 48, 0, 6, 'gold3'); K(p, (s * 46, 48, 0), (s * 48.6, 48, 0), 3.4, 3.4, '*lava'); K(p, (s * 37, 48, 0), (s * 42, 48, 0), 2.4, 2.4, 'iron4')
    L(p, [(0, 14), (3, 12), (6, 7), (9, 3)], 'black2'); return p
SEED = np.random.default_rng(5).normal(size=(13, 3)); SEED /= np.linalg.norm(SEED, axis=1)[:, None]
def shatter(only=None):
    p = big_(46, 92, 46); c = np.stack([p.X0, p.Y - 44, p.Z], -1)
    for i, s in enumerate(SEED):
        out = 10 if s[1] > .35 else 4; P = c - s * out * (1 if only is None else 1); q = np.sqrt((P ** 2).sum(-1)); U = P / np.maximum(q, .1)[..., None]; D = U @ SEED.T; b = D[..., i]; D = D.copy(); D[..., i] = -9; n = D.max(-1); k = (q < 29 + 1.2 * np.sin(P[..., 0] * .5) * np.sin(P[..., 2] * .5)) & (q > 17) & (b - n > .07); p.put(k, 'black2'); p.re(k & (q > 27.4), ('stone2', 'black3', 'stone1')[i % 3]); p.re(k & (q > 26.6) & (np.sin(P[..., 0] * .4 + i) * np.sin(P[..., 1] * .5) > .45), 'stone3'); p.re(k & (q < 24) & (b - n < .12), '*lava'); p.re(k & (q < 19.6), '*gold')
    return p
def magma(): p = big_(24, 44, 24); q = np.sqrt(p.X0 ** 2 + (p.Y - 21) ** 2 + p.Z ** 2); k = q < 19; p.put(k, '*lava'); w = np.sin(p.X0 * .34 + 2 * np.sin(p.Y * .26)) + np.sin(p.Z * .3); p.re(k & (w > .6), '*gold'); p.re(k & (w < -1), 'black1'); return p
def belt_rocks(R):
    p = big_(R + 8, 26, R + 8); rng = np.random.default_rng(R)
    for i in range(11):
        t = (i + rng.random() * .5) / 11 * math.tau; s = 2.4 + rng.random() * 3.4; x, z, y = math.sin(t) * R, math.cos(t) * R, 12 + rng.random() * 4; M = np.abs(p.X0 - x) + np.abs(p.Y - y) * 1.1 + np.abs(p.Z - z) < s * 1.9; M &= np.maximum(np.maximum(np.abs(p.X0 - x), np.abs(p.Y - y)), np.abs(p.Z - z)) < s; p.put(M, 'stone2' if i % 2 else 'black3'); p.re(M & (p.Y > y + s * .5), 'stone3'); p.re(M & (np.abs(p.X0 - x + p.Z - z) < .8), '*lava')
    return p
def cradle(gl):
    p = big_(40, 34, 30)
    for d in (45, 135, 225, 315): t = math.radians(d); x, z = math.sin(t), math.cos(t); M = C(p, ((x * 18, 0, z * 16), (x * 38, 10, z * 30), (x * 30, 30, z * 22)), 5, 1.2, ('black2', 'black1'), 16); p.re(M & (p.Y > 20), gl)
    L(p, [(0, 22), (3, 22), (5, 14)], 'black1'); L(p, [(2, 23), (4, 23)], 'red2'); return p
def corona():
    p = big_(48, 96, 8); x, y = p.X0, p.Y - 48; r, a = np.hypot(x, y), np.arctan2(y, x); w = np.abs(((a / math.tau * 14) % 1) - .5) * 2; ln = 27 + np.where(FZ(a / math.tau * 14) % 2 == 0, 19, 11) * np.clip(1 - w, 0, 1) ** 1.25; k = (r < ln) & (r > 18) & (np.abs(p.Z) < 2); p.put(k, '*gold'); p.re(k & (r < 27), '*white'); p.re(k & (r > 33), '*lava'); return p
def blacksun():
    p = big_(26, 54, 26); q = np.sqrt(p.X0 ** 2 + (p.Y - 26) ** 2 + (p.Z * 1.25) ** 2); k = q < 23; p.put(k, 'black0'); r = np.hypot(p.X0, p.Y - 26); p.re(k & (r > 20.6) & (p.Z > -4), '*gold'); a = np.arctan2(p.Y - 26, p.X0); sw = np.sin(r * .5 + a * 2); p.re(k & (p.Z > 0) & (r < 18) & (sw > .93), 'purple2'); return p
def horns():
    p = big_(52, 92, 12); r = np.hypot(p.X0, p.Y - 50); a = np.arctan2(p.X0, -(p.Y - 50)); th_ = 7.5 * np.clip(1 - np.abs(a) / 2.2, 0, 1) ** .6; k = (np.abs(r - 45) < th_) & (np.abs(a) < 2.2) & (np.abs(p.Z) < 2 + th_ * .55) & (p.Y >= 0); p.put(k, 'black2'); p.re(k & (np.abs(r - 45) > th_ - 1.6), 'gold3'); p.re(k & (np.abs(r - 45) < 1.1) & (np.abs(a) > .2), '*gold'); L(p, [(0, 18), (3, 18), (6, 12), (9, 10)], 'black1', sz=.6); s = np.abs(p.X0) + np.abs(p.Y - 8); p.put((s < 6) & (np.abs(p.Z) < 8.5), '*gold'); p.re((s >= 4.4) & (s < 6) & (np.abs(p.Z) > 6), 'gold3'); return p
# ------------------------------------------------------------------ the ten
def G_(n, *a, **k): return lambda: fin(gate(*a, **k), n)
NEW7 = {
 'Gauntlet': G_('Gauntlet', 'black0', 'iron1', 'gold3', '*violet', ('gold3', 'black1', '*violet'), 'wing'),
 'Monolith': G_('Monolith', 'black0', 'black2', 'black4', '*cyan', ('black4', 'black1', '*cyan'), 'slant'),
 'Dreadnought': G_('Dreadnought', 'iron1', 'wood1', 'iron3', '*lava', ('iron3', 'wood1', '*lava'), 'keep'),
 'Witchbrew': G_('Witchbrew', 'black0', 'purple1', 'lime2', '*lime', ('lime2', 'black1', '*lime'), 'dome'),
 'Vaultlock': G_('Vaultlock', 'black0', 'black1', 'gold3', '*violet', ('gold3', 'black1', '*violet'), 'hex'),
 'Nightcrown': G_('Nightcrown', 'black0', 'red1', 'gold3', '*lava', ('gold3', 'red1', '*lava'), 'step'),
 'Maelstrom': G_('Maelstrom', 'navy0', 'navy1', 'aqua3', '*cyan', ('aqua3', 'navy1', '*cyan'), 'ribs'),
 'Astrolabe': G_('Astrolabe', 'black0', 'purple1', 'gold2', '*gold', ('gold3', 'purple1', '*lava'), 'dome'),
 'Shatterworld': G_('Shatterworld', 'black0', 'stone1', 'black3', '*lava', ('stone3', 'black1', '*lava'), 'ribs'),
 'Eclipse': G_('Eclipse', 'black0', 'black1', 'gold2', '*gold', ('gold3', 'black1', '*gold'), 'wing')}
dia = lambda z, X, p, r: np.abs((z % p) - p / 2) + X < r
BP = {
 'Gauntlet': ('iron1', 'iron1', 'black1', lambda z, X: [(dia(z, X, 24, 10), 'gold3'), (dia(z, X, 24, 8), '*violet'), (dia(z, X, 24, 4), 'black0'), (X >= 15, 'gold3')]),
 'Monolith': ('black1', 'black1', 'black0', lambda z, X: [(np.abs(X - 7 - 4 * np.sin(z / 36 * math.tau)) < 1.1, '*cyan'), (dia(z, X, 18, 4), '*cyan'), (X >= 15, 'black4')]),
 'Dreadnought': ('wood1', 'wood1', 'black1', lambda z, X: [(X >= 13, 'iron2'), ((X == 14) & (z % 6 < 2), 'iron4')] + chev(z, X, '*lava', '*gold', 24, 4, 10)),
 'Witchbrew': ('purple1', 'purple1', 'black1', lambda z, X: [(np.hypot((z % 24) - 8, X - 8) < 3.4, '*lime'), (np.hypot((z % 24) - 19, X - 3) < 2.4, 'lime4'), (np.hypot((z % 24) - 17, X - 12) < 1.6, '*lime'), (X >= 15 - (np.sin(z / 12 * math.tau) > .2) * 2, 'lime3')]),
 'Vaultlock': ('black2', 'black2', 'black1', lambda z, X: [((np.abs(np.hypot((z % 12) - 6, (X - 10) * 1.5) - 5) < 1.2), 'gold3'), (dia(z, X, 24, 5), '*violet'), (X >= 16, 'gold3')]),
 'Nightcrown': ('red1', 'red1', 'red0', lambda z, X: [((np.abs((z % 24) - 12) < 6 - np.abs(X % 8 - 4) * 1.4) & (X < 12), 'gold3'), (dia(z, X, 12, 2.4), '*lava'), (X >= 14, 'gold3'), ((X >= 14) & (z % 6 < 2), 'red2')]),
 'Maelstrom': ('navy1', 'navy1', 'navy0', lambda z, X: [(np.abs(X - 8 + 6 * np.sin(z / 24 * math.tau)) < 1.6, 'aqua3'), (np.abs(X - 5 + 4 * np.sin(z / 24 * math.tau + 1.4)) < 1, '*cyan'), (X >= 15, 'aqua3')]),
 'Astrolabe': ('purple1', 'purple1', 'black1', lambda z, X: [(np.abs(np.hypot((z % 36) - 18, X) - 12.5) < .9, 'gold3'), (np.abs(np.hypot((z % 36) - 18, X) - 7.5) < .9, '*gold'), (np.hypot((z % 36) - 18, X) < 3, '*lava'), (np.hypot((z % 36) - 18, X - 12.5) < 2, 'gold5'), (X >= 16, 'gold3')]),
 'Shatterworld': ('black1', 'black2', 'black0', lambda z, X: [((np.abs(((z + 2 * X + FZ(3 * np.sin(X * .9))) % 24) - 12) < 1.4), '*lava'), ((np.abs(((z - 3 * X + FZ(2 * np.sin(X * .7))) % 36) - 18) < 1.2) & (X > 4), '*gold'), (X >= 16, 'stone2')]),
 'Eclipse': ('black1', 'black1', 'black0', lambda z, X: [((np.hypot((z % 36) - 18, X) < 12 - 3 * np.abs(np.sin(np.arctan2((z % 36) - 18, X) * 6))), '*gold'), (np.hypot((z % 36) - 18, X) < 8, 'black0'), (X >= 15, 'gold2')])}
def mk_(n): a, b, s, pat = BP[n]; return lambda: belt(n, a, b, s, pat, 12)
for n_ in NEW7: globals()[n_.lower() + '_belt'] = mk_(n_)
FL = (('lime2', 'lime3', 'lime5'), '*lime')
TP.RAILS.update({
 'Gauntlet': rail('iron1', 'gold3', [lambda: kite('iron', 'gold3', '*violet'), lambda: TP.crystal('purple4', 'purple5', 'purple2', (20, 14, 10), 'iron1')], [(gauntlet, 0, 48, -46, None), (lambda: orbcore(14, 'purple4', 'cream5', '*violet'), 0, 96, -46, ('spinY', 40, 1, 14))]),
 'Monolith': rail('black1', 'black4', [lambda: minilith('black', '*cyan')], [(lambda: lith(0, 18), 0, 48, -46, None), (lambda: lith(20, 38), 0, 70, -46, ('bob', .8, 2, 9)), (lambda: lith(40, 74, tip=True), 0, 92, -46, ('bob', 1.2, 2, 10)), (lambda: minilith('black', '*cyan'), 43, 6, -20, None)], (52, 30, 8, -14)),
 'Dreadnought': rail('wood1', 'iron3', [balls, keg], [(carriage, 0, 48, -46, None), (barrel_, 0, 60, -42, ('rockX', 4, 4, 20))]),
 'Witchbrew': rail('purple1', 'lime2', [lambda: flask('*lime', 'lime5'), lambda: soulrock('stone', *FL), lambda: flask('*violet', 'purple5'), lambda: TP.toadstool('purple', 1)], [(lambda: coarse(cauldron()), 0, 48, -46, None), (lambda: bubble(6), 0, 100, -38, ('bob', 1.4, 3, 6)), (lambda: bubble(4), 8, 106, -50, ('bob', 1.8, 2, 6)), (lambda: soulrock('stone', *FL), 41, 6, -22, None)]),
 'Vaultlock': rail('black1', 'gold3', [bigkey, lambda: chainpost('iron', '*violet')], [(lockbody, 0, 48, -46, None), (shackle, 0, 93, -46, ('bob', 1, 3, 10)), (lambda: chainrun(((-2, 44, 0), (10, 22, 4), (16, 2, 10)), 8), 34, 8, -40, 'mirror')]),
 'Nightcrown': rail('red1', 'gold3', [lambda: gemstand('red4', '*lava'), lambda: TP.candles_red()], [(crown_, 0, 48, -46, ('spinY', 24, 1, 10)), (gem_, 0, 66, -46, ('bob', 1.2, 2, 20)), (lambda: gemstand('red4', '*lava'), 42, 6, -22, None)]),
 'Maelstrom': rail('navy1', 'aqua3', [lambda: twist('navy', 'aqua4', '*cyan'), TP.wave], [(stormbase, 0, 56, -47, None), (eyestorm, 0, 60, -47, ('spinY', 200, 1, 10)), (lambda: coarse(funnel(0, 24, 9, 18, 'navy2', 'aqua4', '*cyan', 2, .05)), 0, 66, -47, ('spinY', 150, 1, 10)), (lambda: coarse(funnel(0, 24, 20, 32, 'navy2', 'aqua4', '*cyan', 3, .05)), 0, 90, -47, ('spinY', 100, 1, 10))]),
 'Astrolabe': rail('purple1', 'gold3', [lambda: orrery('purple', '*lava'), lambda: TP.gearp('gold'), lambda: orrery('navy', '*gold')], [(yoke, 0, 48, -46, None), (lambda: hoop(35, 2.6, 'gold3', '*lava', 24), 0, 55, -46, ('spinX', 40, 1, 41)), (lambda: hoop(27, 2.2, 'gold4', '*gold', 0, 60, 0, 30), 0, 63, -46, ('spinY', 70, 1, 33)), (lambda: hoop(19, 2, 'iron4', '*lava', 14, 0, 55, 90), 0, 71, -46, ('spinX', -110, 1, 25)), (star_, 0, 81, -46, None)]),
 'Shatterworld': rail('black1', 'stone2', [lambda: magmarock(1.05), lambda: TP.basalt()], [(lambda: cradle('*lava'), 0, 56, -47, None), (magma, 0, 83, -47, None), (lambda: coarse(shatter()), 0, 60, -47, ('spinY', 14, 1, 44)), (lambda: coarse(belt_rocks(46)), 0, 92, -47, ('spinY', -30, 1, 13)), (lambda: magmarock(1.2), 41, 6, -22, None)]),
 'Eclipse': rail('black1', 'gold3', [lambda: phase(0, '*gold'), lambda: phase(1, '*gold'), lambda: phase(2, '*gold')], [(horns, 0, 48, -46, None), (corona, 0, 50, -48, ('spinZ', 16, 1, 48)), (blacksun, 0, 72, -44, None)]),
})
SEVENTH = [(n, r, NEW7[n]) for n, r in (('Gauntlet', 'Legendary'), ('Monolith', 'Legendary'), ('Dreadnought', 'Legendary'), ('Witchbrew', 'Legendary'), ('Vaultlock', 'Mythic'), ('Nightcrown', 'Mythic'), ('Maelstrom', 'Mythic'), ('Astrolabe', 'Mythic'), ('Shatterworld', 'Secret'), ('Eclipse', 'Secret'))]
