# Second pass: animals as whole creatures (readable face, body, legs, tail) and cleaner builds. A function here replaces the older one.
# Rules: every form touches another form, faces are painted on flat plates, nothing is left open at the back.
from ts_kit import *
from ts_more import steprail, throat, E
from ts_third import bx, sup, base, cheeks, fronteeth, wheelx
from ts_anim import tag, box
A = {}
def ell(g, cx, cy, cz, rx, ry, rz, c, p=2.5, ymin=0, D=None):
    X = np.abs(g.X - cx) if D is None else D
    k = ((X / rx) ** p + (np.abs(g.Y - cy) / ry) ** p + (np.abs(g.Z - cz) / rz) ** p <= 1) & (g.Y >= ymin); g.put(k, c); return k
def seg(g, a, b, r0, r1, c, sym=True):
    """tapered capsule a -> b (connected by construction)"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; X = g.X if sym else g.X0
    t = np.clip(((X - a[0]) * d[0] + (g.Y - a[1]) * d[1] + (g.Z - a[2]) * d[2]) / max(1e-6, d @ d), 0, 1)
    q = np.sqrt((X - a[0] - t * d[0]) ** 2 + (g.Y - a[1] - t * d[1]) ** 2 + (g.Z - a[2] - t * d[2]) ** 2); k = q <= r0 + (r1 - r0) * t
    if c is not None: g.put(k, c)
    return k
def path(g, pts, r0, r1, cols, n=12, sym=True):
    """smooth limb through 3 points, colour bands by segment"""
    P = [np.array(p, float) for p in pts]; pt = lambda t: (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; M = np.zeros(g.m.shape, bool)
    for i in range(n): M |= seg(g, pt(i / n), pt((i + 1) / n), r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, cols[i % len(cols)], sym)
    return M
def front(g, m2, c, out=0, depth=2, z0=-99, z1=40, flat=True):
    """paints (and optionally raises) a 2D mask on the frontmost surface; flat = one even plate"""
    occ = (g.m > 0) & (g.Z > z0) & (g.Z < z1); nz = occ.shape[2]; any_ = occ.any(2); idx = nz - 1 - np.argmax(occ[:, :, ::-1], 2); m = m2 & any_; k = np.arange(nz)[None, None]
    if not m.any(): return np.zeros(g.m.shape, bool)
    if flat: t = int(idx[m].max()); lo = np.minimum(idx, t) - depth; t += out; top = np.full(idx.shape, t + 1 - t % 2)
    else: lo, top = idx - depth, idx + out
    M = m[:, :, None] & (k > lo[:, :, None]) & (k <= top[:, :, None]); g.put(M, c); return M
def disc2(g, x, y, rx, ry=None, p=2.0, D=None): X = np.abs(g.X[:, :, 0] - x) if D is None else D[:, :, 0]; return (X / rx) ** p + (np.abs(g.Y[:, :, 0] - y) / (ry or rx)) ** p <= 1
def eye(g, x, y, rx, ry, iris='black0', white='cream5', lid=None, pupil='black0', look=0, z0=-99, z1=40, slit=False, rim='black0'):
    """eye set INTO the face: one even plane at the face's own depth (never a block standing out), dark rim, centred round pupil, sparkle"""
    if slit and iris != pupil: white = iris
    X, Y = g.X[:, :, 0], g.Y[:, :, 0]; x, y = 2 * round(x / 2), 2 * round(y / 2); rx, ry = max(5.2, rx), max(5.2, ry); occ = (g.m > 0) & (g.Z > z0) & (g.Z < z1); nz = occ.shape[2]; idx = np.where(occ.any(2), nz - 1 - np.argmax(occ[:, :, ::-1], 2), -1)
    m = disc2(g, x, y, rx + 1.2, ry + 1.2, 2.4) & (idx >= 0); t = int(np.percentile(idx[m], 55)); t += 1 - t % 2; k = np.arange(nz)[None, None]
    g.m[m[:, :, None] & (k > t) & (k < t + 14) & (g.Z < z1)] = 0; M = m[:, :, None] & (k > np.minimum(idx, t)[:, :, None] - 4) & (k <= t)
    def p(q, c): g.put(q[:, :, None] & M, c)
    p(m, rim); p(disc2(g, x, y, rx, ry, 2.4), white); ax = x - look
    if iris != pupil and not slit: p(disc2(g, ax, y - .5, rx * .76, ry * .78, 2.2), iris)
    if slit: p((np.abs(X - ax) < 1.6 - 0.12 * np.abs(Y - y)) & (np.abs(Y - y) < ry), pupil)
    else: p(disc2(g, ax, y - .5, rx * (.46 if iris != pupil else .68), ry * (.5 if iris != pupil else .74), 2.2), pupil)
    sx, sy = ax + rx * .28, y + ry * .34; sr = max(1.1, rx * .24); p((np.abs(X - sx) < sr) & (np.abs(Y - sy) < sr), 'cream5') if not slit else None
    g.eyes = getattr(g, 'eyes', []) + [(m & ~(Y > y + ry * .3 + (X - x) * .4) if lid else m.copy(), t, M)]
    if lid: L = m & (Y > y + ry * .3 + (X - x) * .4); g.put(L[:, :, None] & (k > t - 2) & (k <= t + 2), lid); M = M | (L[:, :, None] & (k > t - 2) & (k <= t + 2))
    return M
def noteye(g, m, z0, z1):
    """registers a hand-made eye for the blink lid"""
    o = (g.m > 0) & (g.Z > z0) & (g.Z < z1); idx = np.where(o.any(2), o.shape[2] - 1 - np.argmax(o[:, :, ::-1], 2), -1); m = m & (idx >= 0); t = int(np.percentile(idx[m], 60)); t += 1 - t % 2; k = np.arange(o.shape[2])[None, None]; g.eyes = getattr(g, 'eyes', []) + [(m, t, m[:, :, None] & (k > t - 4) & (k <= t))]
def pads(g, c, t, x1=46, z0=-64, z1=-6): g.put(g.box(30, x1, 0, 4, z0, z1), c); g.put(g.box(30, x1, 4, 6, z0, z1), t)
def torso(g, c, belly=None, rx=30, ry=30, rz=26, cz=-72, cy=32, p=2.8):
    """front legs / chest arch over the tunnel + a full body behind it"""
    b = ell(g, 0, cy, cz, rx, ry, rz, c, p, 2); k = (g.X < 30) & (g.Y >= 6) & (g.Y < 44) & (g.Z >= -60) & (g.Z < -28) & ~((g.X > 26) & (g.Y > 40)); g.put(k, c)
    if belly: g.re(k & (g.X < 23) & (g.Z >= -30), belly)
    return b | k
def paw(g, x, z, c, claw='cream5', r=8, line='wood1'):
    k = ell(g, x, 6, z, r, 8, r + 3, c, 3, 6); f = g.Z > z + r * .4
    for i in (-1, 0, 1): g.put((np.abs(g.X - x - i * r * .55) < 1.1) & (g.Y >= 6) & (g.Y < 9) & (g.Z >= z + r) & (g.Z < z + r + 5), claw)
    for i in (-.28, .28): g.re(k & f & (np.abs(g.X - x - i * r) < .8) & (g.Y < 12), line)
    return k
def big(*a, hw=52, h=104, z0=-104, **k): return base(*a, hw=hw, h=h, z0=z0, **k)
def Y2(g): return g.X[:, :, 0], g.Y[:, :, 0]

# ================================================================== ANIMALS
def lion():
    g = big('wood2', 'gold2', 'red3', stud='gold4', ro=('red3', 'wood1', 'gold4')); w, h = steprail(g, 'gold2', 'red3', 10, 4, 24); g.re(w & (FZ((g.Y + g.Z + 60) / 4) % 2 == 0), 'gold3'); pads(g, 'wood2', 'gold2'); torso(g, 'gold3', 'sand4')
    q = np.hypot(g.X0, g.Y - 60); a = np.arctan2(g.X0, g.Y - 60); st = FZ((a + PI) / math.tau * 26) % 2
    for R, z0, z1, c in ((40, -58, -42, ('wood3', 'wood2')), (34, -42, -34, ('orange2', 'orange1')), (29, -34, -28, ('orange3', 'orange2'))): k = (q < R - st * 3) & (g.Z >= z0) & (g.Z < z1) & (g.Y > 20); g.put(k, c[0]); g.re(k & (st == 1), c[1])
    hd = ell(g, 0, 60, -30, 25, 23, 17, 'gold3', 3.2); ell(g, 22, 80, -34, 8, 8, 5, 'gold3', 2.4); front(g, disc2(g, 22, 80, 4.4), 'pink4', 0, 2)
    X, Y = Y2(g); eye(g, 12, 66, 5, 6, 'leaf3', look=1); front(g, (np.abs(X - 12) < 6) & (np.abs(Y - 75 - (X - 12) * -.25) < 1.6), 'wood1', 2)
    ell(g, 7, 51, -15, 10, 9, 8, 'cream5', 2.6); ell(g, 0, 42, -18, 8, 5, 7, 'cream4', 2.6); bx(g, 0, 4, 58, 66, -20, -10, 'gold3'); g.put((g.X < 7.4 - (60 - g.Y) * .9) & (g.Y >= 53) & (g.Y < 60) & (g.Z >= -14) & (g.Z < -6), 'wood1'); front(g, (X < 1) & (Y > 44) & (Y < 53), 'wood1', 0, 2, flat=False)
    for x, y in ((7, 50), (11, 48), (11, 53)): front(g, (np.abs(X - x) < 1.1) & (np.abs(Y - y) < 1.1), 'wood2', 0, 2, flat=False)
    for x in (3,): g.put((np.abs(g.X - 8) < 1.2) & (g.Y >= 38) & (g.Y < 45) & (np.abs(g.Z + 10) < 1.2), 'cream5')
    paw(g, 38, -20, 'gold3'); tl = path(g, ((8, 20, -92), (44, 10, -96), (46, 50, -88)), 3.4, 2.6, ('gold3',), sym=False); tf = ell(g, 0, 56, -88, 6, 9, 6, 'wood3', 2.2, D=np.abs(g.X0 - 46)); g.tags['Tail'] = tl | tf; throat(g, ('red1', 'wood1'), '*gold', -28, 4)
    g.tags['Head'] = (g.Y >= 36) & (g.Z > -60) & (q < 42); return fin(g, 'Lion')
A['Lion'] = [('Head', tag('Head'), (0, 46, -46), 'rockZ', 3, 3, 0, False), ('Tail', tag('Tail'), (8, 20, -90), 'rockY', 8, 3, 1, False)]

def panda():
    g = big('leaf1', 'leaf2', 'cream5', stud='leaf4', ro=('leaf3', 'leaf1', 'cream5'))
    for i, z in enumerate(range(60, -30, -10)): H = (26, 20, 32, 24, 28)[i % 5]; k = (octy(g, 23, z) < 3) & (g.Y >= 6) & (g.Y < H); g.put(k, 'leaf3'); g.re(k & (FZ(g.Y) % 8 < 2), 'leaf4'); g.put((g.X >= 24) & (g.X < 30) & (np.abs(g.Z - z) < 2.1) & (np.abs(g.Y - H + 5 + (g.X - 24) * .5) < 2.1), 'leaf4')
    bx(g, 22, 24, 12, 14, -30, 62, 'sand3'); pads(g, 'leaf1', 'leaf2'); t = torso(g, 'black1'); g.re(t & (g.Z < -62), 'cream5'); g.re(t & (g.Z < -84), 'cream4')
    ell(g, 0, 64, -38, 31, 25, 18, 'cream5', 3); ell(g, 26, 88, -40, 10, 10, 6, 'black1', 2.3); front(g, disc2(g, 26, 88, 5), 'black3', 0, 2); X, Y = Y2(g)
    u, v = (X - 14) * .55 - (Y - 63) * .83, (X - 14) * .83 + (Y - 63) * .55; front(g, (u / 10.5) ** 2 + (v / 7.5) ** 2 <= 1, 'black1', 0, 3); eye(g, 13, 65, 4.6, 5, 'wood2')
    ell(g, 0, 52, -20, 13, 9, 8, 'cream4', 2.6); g.put((g.X < 6) & (g.Y >= 54) & (g.Y < 60) & ~((g.X > 4) & (g.Y < 56)) & (g.Z >= -18) & (g.Z < -10), 'black0'); front(g, (X < 1) & (Y > 48) & (Y < 54), 'black1', 0, 2, flat=False); front(g, (np.abs(Y - 48 - (X - 5) * .5) < 1.2) & (X < 6), 'black1', 0, 2, flat=False); front(g, disc2(g, 24, 53, 4, 2.6), 'pink4', 0, 2, flat=False)
    seg(g, (31, 34, -40), (40, 12, -24), 9, 8, 'black1'); paw(g, 40, -20, 'black1', 'iron3', 9, 'black3'); ell(g, 0, 22, -98, 7, 7, 6, 'cream5', 2.4); throat(g, ('pink1', 'black2'), '*lime', -28, 4); g.tags['Head'] = (g.Y >= 44) & (g.Z > -62); return fin(g, 'Panda')
A['Panda'] = [('Head', tag('Head'), (0, 46, -42), 'rockZ', 5, 3, 0, False)]

def frog():
    g = big('wood1', 'leaf2', 'leaf4', stud='gold3', ro=('leaf3', 'leaf1', 'gold3'), hw=56)
    for i, z in enumerate((54, 32, 10, -12)): k = (np.hypot(g.X - 24, g.Z - z) < 9) & (g.X >= 19) & (g.Y >= 6) & (g.Y < 10 + (i % 2) * 2); g.put(k, 'leaf3'); g.re(k & (np.abs(g.Z - z) < 1) & (g.X > 24), 'leaf1'); ell(g, 24, 12 + (i % 2) * 2, z, 4, 4, 4, 'pink4', 2.2); bx(g, 23, 25, 14, 18 + (i % 2) * 2, z - 1, z + 1, 'gold4')
    pads(g, 'wood1', 'leaf2', 52); bd = ell(g, 0, 34, -64, 38, 30, 36, 'leaf3', 2.6, 4); hd = ell(g, 0, 40, -46, 42, 24, 22, 'leaf3', 2.8, 6); g.put(g.box(18, 34, 6, 38, -60, -28), 'leaf3')
    f = (bd | hd) & (g.Y < 24); g.re(f, 'lime4'); g.re((bd | hd) & (np.abs(g.Y - 26) < 1.6) & (g.Z > -60) & (g.X > 20), 'leaf1')
    for x, y, r in ((14, 60, 5), (30, 56, 4), (0, 58, 4)): g.re((bd | hd) & (np.hypot(g.X - x, g.Z + 62 + (y - 58)) < r) & (g.Y > 46), 'leaf2')
    X, Y = Y2(g); ell(g, 25, 66, -42, 14, 14, 13, 'leaf4', 2.3); front(g, disc2(g, 25, 67, 10.5), 'gold5', 2); front(g, disc2(g, 25, 67, 10.5) & ~disc2(g, 25, 67, 8.6), 'gold3', 0); front(g, disc2(g, 25, 67, 7, 3.6, 2.4), 'black0', 0); front(g, (np.abs(X - 29) < 1.2) & (np.abs(Y - 70) < 1.2), 'cream5', 0); noteye(g, disc2(g, 25, 67, 10.6), -70, 10); front(g, disc2(g, 25, 70, 12.5) & (Y > 75), 'leaf2', 2)
    front(g, disc2(g, 6, 54, 1.8), 'leaf1', 0, 2, flat=False); front(g, disc2(g, 35, 34, 4.4, 3), 'pink4', 0, 2, flat=False)
    ell(g, 44, 22, -70, 10, 18, 18, 'leaf3', 2.6, 4); g.re((g.X > 44) & (np.hypot(g.Y - 24, g.Z + 70) < 6) & (g.m > 0), 'leaf2'); seg(g, (46, 10, -70), (46, 8, -44), 5, 5, 'leaf2'); seg(g, (36, 22, -40), (44, 8, -22), 6, 5, 'leaf3')
    for dx, dz in ((-7, 0), (0, 4), (7, 0)): seg(g, (44, 8, -22), (44 + dx, 8, -10 + dz), 2.4, 2.4, 'leaf3'); ell(g, 44 + dx, 8, -8 + dz, 3.4, 3, 3.4, 'gold4', 2.4, 6)
    throat(g, ('pink1', 'pink2'), None, -24, 4); rim = (np.maximum(g.X / 18, (g.Y - 6) / 28) < 1.14) & (np.maximum(g.X / 18, (g.Y - 6) / 28) >= 1) & (g.Y >= 6) & (g.Z > -34) & (g.m > 0); g.re(rim, 'pink3'); g.tags['Eyes'] = (g.Y >= 56) & (np.hypot(g.X - 25, g.Y - 67) < 15) & (g.Z > -60); return fin(g, 'Frog')
A['Frog'] = [('Eyes', tag('Eyes'), (25, 58, -44), 'bob', .5, 4, 0, True)]

def dino():
    g = big('wood1', 'sand2', 'leaf3', stud='gold3', ro=('wood3', 'wood1', 'leaf3'), h=108)
    for i, z in enumerate((54, 34, 14, -8)): k = (np.hypot(g.X - 24, g.Z - z) < 8) & (g.X >= 19) & (g.Y >= 6) & (g.Y < 10); g.put(k, 'wood3'); e_ = ell(g, 24, 14, z, 5.4, 9, 5.4, 'cream5', 2.3, 8); g.re(e_ & (FZ(g.Y / 3 + g.Z / 3) % 3 == 0) & (FZ(g.X + g.Z + 80) % 4 < 2), ('leaf3', 'orange3')[i % 2])
    pads(g, 'wood1', 'sand2'); t = torso(g, 'leaf3', 'sand4'); ell(g, 0, 50, -60, 24, 24, 18, 'leaf3', 2.6); g.re((g.Y > 24) & (g.Z < -62) & (FZ(g.Z) % 10 < 4) & (g.X > 10) & (g.m > 0) & (g.Y < 64) & (g.Y > 36), 'leaf1')
    cr = ell(g, 0, 78, -48, 25, 19, 20, 'leaf3', 3); sn = ell(g, 0, 70, -22, 20, 12, 22, 'leaf3', 3.4); jw = ell(g, 0, 56, -26, 17, 6, 20, 'leaf2', 3.2); g.put((g.X < 16) & (g.Y >= 58) & (g.Y < 64) & (g.Z > -44) & (g.Z < -8), 'red2'); g.re(jw & (g.Y < 53), 'sand4')
    TT = np.zeros(g.m.shape, bool)
    for x in (4, 12): TT |= g.put((np.abs(g.X - x) < 2.6) & (g.Y >= 58) & (g.Y < 64) & (g.Z >= -8) & (g.Z < -4) & (np.abs(g.X - x) < (g.Y - 57) * .6), 'cream5')
    for z in (-12, -20, -28): TT |= g.put((g.X >= 16) & (g.X < 20) & (np.abs(g.Z - z) < (g.Y - 57) * .5) & (g.Y >= 58) & (g.Y < 64), 'cream5')
    X, Y = Y2(g); front(g, disc2(g, 7, 78, 2.2), 'leaf0', 0, 2, flat=False); ell(g, 20, 90, -38, 8, 9, 8, 'leaf4', 2.4); eye(g, 20, 90, 5, 5.4, 'gold4', slit=True, z0=-60, z1=-16); g.put((np.abs(g.X - 20) < 8) & (np.abs(g.Y - 97 - (g.X - 20) * .3) < 2.1) & (g.Z > -46) & (g.Z < -26), 'leaf1')
    for y, z, s in ((96, -50, 8), (88, -66, 8), (74, -76, 9), (62, -86, 9), (48, -96, 8)): g.put((g.X < 2.1) & (np.abs(g.Z - z) < s * (1 - (g.Y - y + 8) / 18)) & (g.Y >= y - 14) & (g.Y < y + 8), 'orange3')
    seg(g, (27, 40, -32), (35, 32, -24), 5, 4, 'leaf3'); seg(g, (35, 32, -24), (33, 26, -14), 4, 3.4, 'leaf3')
    for d in (-2, 2): seg(g, (33 + d, 25, -13), (33 + d, 21, -9), 1.6, 1.2, 'cream5')
    ell(g, 36, 22, -54, 10, 18, 14, 'leaf3', 2.6, 4); paw(g, 39, -24, 'leaf3', 'cream5', 9, 'leaf1'); seg(g, (38, 12, -50), (39, 10, -28), 7, 7, 'leaf3'); throat(g, ('red1', 'wood1'), '*gold', -28, 4); g.tags['Head'] = ((g.Y >= 64) & (g.Z > -70) & ~((g.X < 3) & (g.Z < -60))) | TT; return fin(g, 'Dino')
A['Dino'] = [('Head', tag('Head'), (0, 64, -50), 'chomp', 6, 4, 0, False)]

def spider():
    g = big('black0', 'black1', 'purple2', stud='*mag', ro=('purple2', 'black1', '*mag'), hw=60, h=100)
    for z in (62, 40, 18, -4): g.put(g.box(20, 26, 6, 26, z - 3, z + 3), 'black2'); g.put(g.box(19, 27, 24, 28, z - 4, z + 4), 'purple2')
    for z in (51, 29, 7): u, v = g.Z - z, g.Y - 15; w_ = (g.X >= 22) & (g.X < 24) & (np.abs(u) < 9) & (g.Y >= 6) & (g.Y < 24); r_ = np.maximum(np.abs(u), np.abs(v)); g.put(w_ & ((r_ % 4 < 1.4) | (np.abs(np.abs(u) - np.abs(v)) < 1.2)), 'cream4')
    t = (g.X < 30) & (g.Y >= 6) & (g.Y < 42) & (g.Z >= -58) & (g.Z < -28); g.put(t, 'black1'); ab = ell(g, 0, 58, -72, 34, 31, 30, 'black2', 2.4, 4); g.re(ab & (FZ((g.Y + 4) / 8) % 3 == 0), 'purple1'); hg = (g.X < np.abs(g.Y - 62) * .7 + 2) & (np.abs(g.Y - 62) < 13); g.re(ab & hg & (g.Z < -84), 'red3')
    top = (g.X < np.abs(g.Z + 74) * .7 + 2) & (np.abs(g.Z + 74) < 13) & (g.Y > 80); g.re(ab & top, 'red3'); hd = ell(g, 0, 48, -34, 24, 18, 16, 'purple2', 2.6, 30); g.re(hd & (g.Y < 38), 'black2'); X, Y = Y2(g)
    for x, y, r in ((7.5, 52, 6), (18, 54, 4), (5, 62, 3), (13, 62, 2.4)): front(g, disc2(g, x, y, r), '*mag', 2); front(g, disc2(g, x, y, r * .5), 'black0', 0); front(g, (np.abs(X - x - r * .4) < 1.1) & (np.abs(Y - y - r * .45) < 1.1), 'cream5', 0) if r > 3 else None
    seg(g, (8, 40, -22), (9, 33, -16), 5, 4.4, 'purple3'); fg = seg(g, (9, 32, -16), (7, 24, -14), 2.6, 1.6, 'cream5'); g.tags['Fang'] = fg
    for i, (z0, kx, ky, kz, fx, fz) in enumerate(((-34, 40, 62, -14, 50, 14), (-40, 44, 72, -34, 56, -22), (-48, 44, 72, -62, 56, -60), (-54, 40, 64, -84, 50, -96))):
        M = seg(g, (24, 40, z0), (kx, ky, kz), 4, 3.4, 'black2') | seg(g, (kx, ky, kz), (fx - 2, 30, (kz + fz) / 2), 3.4, 3, 'purple2') | seg(g, (fx - 2, 30, (kz + fz) / 2), (fx, 2, fz), 3, 2.2, 'black2'); ell(g, kx, ky, kz, 4, 4, 4, 'purple3', 2); M |= (np.abs(g.X - kx) < 5) & (np.abs(g.Y - ky) < 5) & (np.abs(g.Z - kz) < 5) & (g.m > 0); g.tags['L%d' % i] = M & (g.X > 30)
    throat(g, ('purple1', 'black1'), '*mag', -28, 4); return fin(g, 'Spider')
A['Spider'] = [('Leg%d' % (i + 1), tag('L%d' % i), (26, 44, z), 'rockZ', 4, 5, i * 1.6, True) for i, z in enumerate((-34, -40, -48, -54))] + [('Fang', tag('Fang'), (9, 34, -16), 'rockZ', 8, 6, 0, True)]

def phoenix():
    g = big('wood1', 'red2', 'gold3', stud='gold4', ro=('gold3', 'red1', 'gold4'), hw=64, h=118); w, h = steprail(g, 'red2', 'gold3', 12, 4, 24); g.re(w & (FZ((g.Y + g.Z + 60) / 4) % 3 == 0), 'red3'); pads(g, 'wood1', 'red2')
    bd = ell(g, 0, 38, -66, 27, 32, 30, 'red2', 2.5, 4); g.put(g.box(18, 28, 6, 40, -58, -28), 'red2'); ch = ell(g, 0, 50, -42, 28, 26, 16, 'red3', 2.6, 30); row = FZ(g.Y / 6); u = (g.X0 + 60 + (row % 2) * 4) % 8; sc = ch & (g.Z > -44); g.re(sc & (g.Y % 6 < 2) & (np.abs(u - 4) < 3), 'orange3'); g.re(sc & (g.Y % 6 >= 4) & (np.abs(u - 4) > 2.6), 'red1')
    nk = seg(g, (0, 62, -46), (0, 84, -40), 15, 13, 'red3'); hd = ell(g, 0, 88, -36, 17, 16, 16, 'red3', 2.5); g.re(hd & (g.Z > -28) & (g.X > 4) & (np.abs(g.Y - 91) < 8), 'orange3'); X, Y = Y2(g)
    bk = seg(g, (0, 86, -22), (0, 82, -10), 7, 5, 'gold4') | seg(g, (0, 82, -10), (0, 72, -8), 4.4, 2, 'gold3'); g.re(bk & (g.Y < 81) & (g.Z > -22) & (g.Y > 79), 'wood1'); g.re(bk & (np.abs(g.X - 3) < 1.1) & (np.abs(g.Y - 87) < 1.1) & (g.Z > -18), 'wood1'); eye(g, 11, 92, 4.4, 4.8, 'gold4', lid='red1', z0=-60, z1=-18)
    for x, y, z, c in ((0, 114, -52, '*gold'), (9, 110, -54, 'orange4'), (17, 102, -54, 'gold4')): seg(g, (x * .4, 98, -40), (x, y, z), 4, 2, 'orange3'); ell(g, x, y, z, 3.4, 4, 3.4, c, 2.2)
    W = np.zeros(g.m.shape, bool); x = g.X; n = FZ((x - 22) / 6); tp = 46 + (x - 22) * .95 - np.maximum(0, x - 46) * .5
    for ly, (z0, z1, L, cs) in enumerate(((-58, -52, 46, ('orange3', 'gold3')), (-52, -46, 30, ('red3', 'orange2')), (-46, -42, 16, ('red2', 'red3')))):
        bt = tp - L + n * (3.2 if ly == 0 else 1.6) - 2 * np.abs(((x - 22) % 6) - 3) * -1 + 2; k = (x >= 22) & (x < 64 - ly * 6) & (g.Y < tp - ly * 1) & (g.Y > bt) & (g.Z >= z0) & (g.Z < z1) & (g.Y > 8); g.put(k, cs[0]); g.re(k & (n % 2 == 0), cs[1]); W |= k
        if ly == 0: g.re(k & (g.Y < bt + 8), '*gold')
    seg(g, (22, 50, -48), (58, 82, -48), 6, 4, 'red3'); W |= (seg(g, (22, 50, -48), (58, 82, -48), 6, 4, None) & (g.X >= 24)); g.tags['Wing'] = W & (g.X >= 24)
    for x0, c in ((0, 'gold4'), (12, 'orange3'), (22, 'red3')): path(g, ((x0 * .4, 40, -88), (x0, 44, -100), (x0 * 1.5, 14, -102)), 4, 3, (c, 'gold3') if x0 == 0 else (c,)); ell(g, x0 * 1.5, 13, -101, 5, 7, 3, '*gold', 2.2)
    seg(g, (30, 24, -40), (37, 10, -28), 6, 4, 'gold3')
    for dx, dz in ((-6, 10), (0, 13), (6, 10)): seg(g, (37, 9, -28), (37 + dx, 8, -28 + dz), 3, 2.6, 'gold4'); g.put((np.abs(g.X - 37 - dx) < 1.2) & (g.Y >= 6) & (g.Y < 9) & (g.Z >= -28 + dz) & (g.Z < -23 + dz), 'black1')
    throat(g, ('red1', 'orange1'), '*lava', -28, 4); g.tags['Head'] = (g.Y >= 76) & (g.X < 24) & (g.Z > -62); return fin(g, 'Phoenix')
A['Phoenix'] = [('Wing', tag('Wing'), (24, 52, -48), 'flap', 12, 4, 0, True), ('Head', tag('Head'), (0, 76, -42), 'rockX', 5, 4, 0, False)]

def shark():
    g = big('sand2', 'aqua3', 'cream5', stud='cream5', ro=('aqua3', 'navy2', 'cream5'), hw=60, h=106, z0=-116); zi = g.Z; hh = 12 + 4 * np.sin(zi * .2); w = (g.X >= 20) & (g.X < 28) & (g.Z >= -30) & (g.Z < 66) & (g.Y >= 6) & (g.Y < hh); g.put(w, 'aqua3'); g.re(w & (g.Y > hh - 3), 'cream5'); g.re(w & (g.Y < 9), 'aqua2')
    pads(g, 'sand2', 'aqua3', 44); bd = ell(g, 0, 40, -60, 35, 32, 38, 'ice2', 2.5, 4); sn = ell(g, 0, 60, -26, 25, 14, 24, 'ice2', 2.5); cheek = g.put(g.box(18, 32, 6, 30, -60, -32), 'ice2'); body = bd | sn | (g.box(18, 32, 6, 30, -60, -32)); g.re(body & (g.Y < 28), 'cream5'); g.re(sn & (g.Y < 52), 'cream5')
    ring = (g.X / 27) ** 2.4 + (np.abs(g.Y - 14) / 33) ** 2.4; g.re(body & (ring < 1) & (g.Z > -40), 'red2'); g.cut((ring < .72) & (g.Z > -46) & (g.Z < -20) & (g.Y >= 6) & (g.Y < 48)); g.put((g.X < 24) & (g.Y >= 42) & (g.Y < 48) & (g.Z > -40) & (g.Z < -22), 'red2'); g.put(g.box(20, 26, 6, 10, -38, -22), 'red2')
    for x, y0, L in ((4, 43, 9), (12, 43, 9), (20, 42, 8)): t = (y0 - g.Y) / L; g.put((np.abs(g.X - x) < 3.2 * (1 - t) + .3) & (t >= 0) & (t < 1) & (g.Z >= -26) & (g.Z < -22), 'cream5')
    for z in (-26, -33): t = (g.Y - 9) / 8; g.put((np.abs(g.X - 22) < 2.8 * (1 - t) + .3) & (np.abs(g.Z - z) < 2.8 * (1 - t) + .3) & (t >= 0) & (t < 1), 'cream5')
    X, Y = Y2(g); ey = ell(g, 24, 59, -28, 5, 5, 5, 'black0', 2.3); g.re(ey & (np.abs(g.Y - 61) < 1.2) & (np.abs(g.Z + 25) < 1.2), 'cream5'); g.put((np.abs(g.X - 22) < 6) & (np.abs(g.Y - 65) < 2.1) & (g.Z > -40) & (g.Z < -20), 'ice1'); front(g, disc2(g, 7, 62, 1.6), 'ice0', 0, 2, flat=False)
    for z in (-58, -64, -70): g.re(body & (np.abs(g.Z - z) < 1.2) & (np.abs(g.Y - 42 + (z + 64) * .3) < 10) & (g.X > 24), 'ice0')
    g.put((g.X < 3) & (g.Y >= 62) & (g.Y < 102) & (g.Z > -84 + (g.Y - 62) * .12) & (g.Z < -46 - (g.Y - 62) * .82), 'ice1'); yl = 24 - (g.X - 30) * .45; g.put((g.X >= 28) & (g.X < 58) & (np.abs(g.Y - yl) < 2.6) & (g.Z < -44 - (g.X - 28) * .7) & (g.Z > -72 - (g.X - 28) * .25) & (g.Y >= 2), 'ice1')
    ell(g, 0, 42, -94, 11, 13, 16, 'ice2', 2.2); dy = np.abs(g.Y - 46); tl = (g.X < 3) & (dy < 34) & (g.Z > -112 - dy * .0) & (g.Z > -106 - dy * .22 + 0) & (g.Z < -92 - dy * .42 + 8) & (g.Z < -90); g.put(tl, 'ice1'); g.tags['Tail'] = ((g.Z < -92) & (g.m > 0) & (g.Y > 8)); throat(g, ('red1', 'pink1'), '*cyan', -42, 2); return fin(g, 'Shark')
A['Shark'] = [('Tail', tag('Tail'), (0, 44, -92), 'rockY', 10, 4, 0, False)]

def kraken():
    g = big('navy0', 'navy1', 'gold3', stud='aqua4', ro=('gold3', 'navy2', 'aqua4'), hw=62, h=114, b0='navy0'); w, h = steprail(g, 'wood1', 'gold3', 10, 4, 24); g.re(w & (FZ(g.Y) % 4 == 0), 'wood0'); g.put(g.box(18, 30, 6, 44, -62, -28), 'purple2'); g.put(g.box(0, 30, 34, 44, -62, -28), 'purple2')
    man = ell(g, 0, 74, -54, 34, 40, 30, 'purple3', 2.5, 32); g.re(man & (g.Y > 94), 'purple4'); g.re(man & (g.Y < 46), 'purple2'); back_ = ell(g, 0, 26, -70, 30, 22, 22, 'purple2', 2.6, 2)
    for x, y, r in ((0, 100, 4), (14, 96, 3.4), (24, 84, 3), (8, 86, 2.6)): front(g, disc2(g, x, y, r), 'aqua4', 0, 2, flat=False); front(g, disc2(g, x, y, r * .5), '*cyan', 0, 2, flat=False)
    X, Y = Y2(g); ell(g, 16, 62, -34, 12, 12, 12, 'purple4', 2.4); eye(g, 16, 62, 9, 9.4, 'gold4', look=1.5, lid='purple1', slit=True); front(g, (np.abs(Y - 46 + X * .14) < 1.6) & (X < 12), 'purple0', 0, 2, flat=False)
    for i, P_ in enumerate((((26, 10, -30), (46, 2, -14), (38, 14, 12)), ((28, 10, -40), (60, 2, 0), (44, 24, 40)), ((28, 24, -50), (58, 18, -40), (56, 70, -30)), ((28, 14, -62), (60, 6, -78), (54, 44, -96)))):
        M = path(g, P_, 7.4, 3, ('purple3', 'purple4'), 14); e = np.array(P_[2], float); M |= path(g, (e, e + np.array((0, 12, 4)), e + np.array((-7, 10, 4))), 3, 2.2, ('purple4',), 6); P = [np.array(p, float) for p in P_]
        for q in range(2, 13): t = q / 13; c = (1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2]; g.re(M & (np.hypot(g.Y - c[1], g.Z - c[2]) < 1.8) & (g.X < c[0] - 1), 'pink4')
        g.tags['T%d' % i] = M & (g.X > 31)
    throat(g, ('purple1', 'pink2'), '*cyan', -28, 4); return fin(g, 'Kraken')
A['Kraken'] = [('T%d' % (i + 1), tag('T%d' % i), p, 'rockY' if i < 2 else 'rockZ', 5, 3 + i % 2, i * 1.5, True) for i, p in enumerate(((31, 8, -26), (33, 8, -32), (32, 22, -48), (32, 12, -66)))]

def hydra():
    g = big('navy1', 'aqua2', 'gold3', stud='*lime', ro=('gold3', 'aqua1', '*lime'), hw=60, h=118); w, h = steprail(g, 'aqua2', 'gold3', 10, 4, 24); g.re(w & (FZ((g.Z + 60) / 4 + g.Y / 4) % 2 == 0), 'aqua3'); pads(g, 'navy1', 'aqua2'); t = torso(g, 'aqua2', 'sand4'); g.re(t & (FZ(g.Y / 4) % 2 == 0) & ((FZ(g.X0 + 64) + FZ(g.Y / 4) % 4) % 6 == 0) & (g.Z < -62), 'aqua3')
    for i, (x, y, z, P_) in enumerate(((0, 98, -46, ((0, 36, -62), (0, 62, -88), (0, 92, -56))), (40, 70, -40, ((22, 34, -58), (50, 34, -72), (40, 64, -48))))):
        nk = path(g, P_, 12 if i == 0 else 10, 9, ('aqua3', 'aqua2')); D = np.abs(g.X - x); D2 = D[:, :, 0]; Y = g.Y[:, :, 0]; by = (FZ(Y / 4) % 2 == 0)
        front(g, (D2 < 5) & (Y > 44) & (Y < y - 8) & by, 'sand4', 0, 2, -90, -20, flat=False); front(g, (D2 < 5) & (Y > 44) & (Y < y - 8) & ~by, 'sand3', 0, 2, -90, -20, flat=False) if i == 0 else None
        hd = ell(g, x, y, z, 13, 12, 13, 'aqua3', 2.8, D=D); sn = ell(g, x, y - 3, z + 16, 10, 7, 12, 'aqua3', 3, D=D); jw = ell(g, x, y - 13, z + 12, 9, 4, 13, 'aqua2', 2.8, D=D); mo = (D < 8) & (g.Y >= y - 11) & (g.Y < y - 7) & (g.Z > z) & (g.Z < z + 24); g.put(mo, 'red2'); H = hd | sn | jw | mo
        for dz in (8, 14, 20): k = (np.abs(D - 8) < 1.3) & (np.abs(g.Z - z - dz) < 1.3) & (g.Y >= y - 12) & (g.Y < y - 7); g.put(k, 'cream5'); H |= k
        for dx in (4,): k = (np.abs(D - dx) < 1.3) & (g.Z >= z + 24) & (g.Z < z + 28) & (g.Y >= y - 12) & (g.Y < y - 6); g.put(k, 'cream5'); H |= k
        for a, b in (((6, y + 8, z - 4), (10, y + 18, z - 14)),): d = np.array(b, float) - np.array(a, float); tt = np.clip(((D - a[0]) * d[0] + (g.Y - a[1]) * d[1] + (g.Z - a[2]) * d[2]) / (d @ d), 0, 1); k = np.sqrt((D - a[0] - tt * d[0]) ** 2 + (g.Y - a[1] - tt * d[1]) ** 2 + (g.Z - a[2] - tt * d[2]) ** 2) < 3.4 - tt * 1.6; g.put(k, 'gold3'); g.re(k & (tt > .6), 'gold5'); H |= k
        e2 = (D2 - 8) ** 2 / 16 + (Y - y - 4) ** 2 / 14 <= 1; H |= front(g, e2, '*lime', 2, 2, z - 20, z + 14); H |= front(g, (np.abs(D2 - 8) < 1.1) & (np.abs(Y - y - 4) < 3), 'black0', 0, 2, z - 20, z + 16); k = (np.abs(D - 8) < 5) & (np.abs(g.Y - y - 8.5 - (D - 8) * .35) < 1.8) & (g.Z > z + 2) & (g.Z < z + 14); g.put(k, 'aqua1'); H |= k
        noteye(g, (D2 - 8) ** 2 / 20 + (Y - y - 4) ** 2 / 18 <= 1, z - 20, z + 16)
        front(g, (np.abs(D2 - 4) < 1.2) & (np.abs(Y - y + 1) < 1.2), 'aqua0', 0, 2, z, z + 40, flat=False)
        for s in range(4): k = (D < 1.2) & (np.abs(g.Y - y - 10 + s * 7) < 4 - s * .3) & (g.Z > z - 18 - s * 3) & (g.Z < z - 9) & (s < 2); g.put(k, 'gold3'); H |= k
        g.tags['H%d' % i] = H & (g.Y > y - 18)
    paw(g, 39, -22, 'aqua3', 'gold4', 8, 'aqua1'); seg(g, (28, 26, -42), (38, 10, -26), 8, 7, 'aqua3'); tl = path(g, ((0, 22, -92), (30, 6, -100), (48, 22, -90)), 6, 2.4, ('aqua3', 'aqua2'), sym=False); g.tags['Tail'] = tl & (g.Z < -92); throat(g, ('navy1', 'aqua1'), '*lime', -28, 4); return fin(g, 'Hydra')
A['Hydra'] = [('HeadMid', tag('H0'), (0, 90, -54), 'rockX', 5, 4, 0, False), ('HeadSide', tag('H1'), (40, 62, -46), 'rockX', 6, 4, 2, True)]

def frost():
    g = big('navy1', 'ice3', 'cream5', stud='*cyan', ro=('ice4', 'navy1', '*cyan'), hw=52, h=108)
    for i, z in enumerate((56, 36, 16, -6)): k = (g.X >= 19) & (g.X < 29) & (np.abs(g.Z - z) < 9) & (g.Y >= 6) & (g.Y < 12); g.put(k, 'cream5'); t = (g.Y - 12) / (14 + i % 2 * 5); g.put((np.maximum(np.abs(g.X - 24), np.abs(g.Z - z)) < 4.4 * (1 - t)) & (t >= 0) & (t < 1), 'ice4' if i % 2 else '*cyan')
    bx(g, 20, 28, 6, 10, -30, 66, 'ice3'); pads(g, 'navy1', 'ice3'); t = torso(g, 'ice3', 'cream5'); g.re(t & (g.Y > 46) & (g.Z < -60), 'ice2'); ruff = np.hypot(g.X0, (g.Y - 56) * .9); st = FZ((np.arctan2(g.X0, g.Y - 56) + PI) / math.tau * 22) % 2; k = (ruff < 35 - st * 3) & (g.Z >= -56) & (g.Z < -42) & (g.Y > 26); g.put(k, 'cream5'); g.re(k & (st == 1), 'ice4')
    hd = ell(g, 0, 64, -36, 26, 22, 18, 'ice3', 3); X, Y = Y2(g); g.re(hd & (g.Y < 58) & (g.X > 12), 'cream5'); sn = ell(g, 0, 56, -18, 12, 9, 16, 'cream5', 2.8); g.re(sn & (g.Y > 61) & (g.X < 6), 'ice3'); ell(g, 0, 47, -20, 9, 4, 11, 'cream4', 2.8); g.put((g.X < 5) & (g.Y >= 58) & (g.Y < 64) & (g.Z >= -8) & (g.Z < 0), 'navy0'); g.put((g.X < 9) & (g.Y >= 49) & (g.Y < 51) & (g.Z > -22) & (g.Z < -4), 'navy0')
    for x in (3, 8): g.put((np.abs(g.X - x) < 1.2) & (g.Y >= 46) & (g.Y < 50) & (g.Z >= -8) & (g.Z < -4), 'cream5')
    eye(g, 15, 67, 5.4, 4.6, '*cyan', lid='navy2', pupil='navy0', z1=-14); front(g, (X < 2.4) & (Y > 70) & (Y < 86), 'navy2', 0, 2, flat=False)
    for zc, c, s in ((-40, 'ice3', 0), (-36, 'pink4', 3)): tt = (g.Y - 80) / 22; g.put((np.abs(g.X - 18 - tt * 4) < (9 - s) * (1 - tt)) & (tt >= 0) & (tt < 1 - s * .06) & (g.Z >= zc - 4) & (g.Z < zc + 2), c)
    paw(g, 39, -20, 'ice4', 'navy1', 8, 'ice1'); seg(g, (28, 28, -40), (39, 10, -24), 8, 7, 'ice3'); tl = path(g, ((6, 26, -92), (40, 14, -100), (44, 54, -88)), 6, 8, ('ice3',), sym=False); ti = ell(g, 0, 60, -88, 8, 9, 8, 'cream5', 2.3, D=np.abs(g.X0 - 44)); g.tags['Tail'] = tl | ti; throat(g, ('navy1', 'ice1'), '*cyan', -28, 4); g.tags['Head'] = (g.Y >= 42) & (g.Z > -42); return fin(g, 'Frost')
A['Frost'] = [('Head', tag('Head'), (0, 46, -42), 'rockX', 4, 3, 0, False), ('Tail', tag('Tail'), (6, 26, -90), 'rockY', 10, 4, 0, False)]

# ================================================================== OTHER CHARACTERS
def golem():
    g = big('stone0', 'stone1', 'leaf2', stud='*cyan', ro=('stone3', 'stone1', '*cyan'), hw=60); w, h = steprail(g, 'stone2', 'leaf2', 12, 4, 28); g.bricks(w, 8, 4, ('stone2', 'stone1', 'stone3'), False); pads(g, 'stone0', 'stone1', 56)
    for x0, x1, y0, y1, z0, z1 in ((18, 34, 6, 38, -62, -28), (0, 38, 34, 58, -64, -28), (36, 52, 40, 62, -60, -34), (0, 24, 58, 88, -58, -26)): k = bx(g, x0, x1, y0, y1, z0, z1, 'stone2'); g.bricks(k, 10, 8, ('stone2', 'stone3', 'stone2', 'stone1'), False)
    bx(g, 0, 26, 78, 82, -60, -22, 'stone1'); bx(g, 4, 18, 70, 77, -28, -25, 'black0'); bx(g, 6, 16, 71, 76, -27, -23, '*cyan'); bx(g, 0, 4, 64, 72, -28, -20, 'stone3'); bx(g, 4, 14, 60, 64, -28, -24, 'stone0')
    for x in (6, 11): bx(g, x - 1, x + 1, 62, 64, -25, -22, 'cream4')
    bx(g, 0, 26, 88, 90, -60, -26, 'leaf3'); bx(g, 14, 24, 84, 90, -27, -23, 'leaf3'); bx(g, 35, 53, 62, 64, -61, -33, 'leaf3'); bx(g, 46, 54, 56, 64, -56, -44, 'leaf2'); ell(g, 14, 92, -40, 4, 4, 4, 'pink4', 2.2); ell(g, 14, 96, -40, 1.8, 2, 1.8, 'gold4', 2); g.put((g.X + np.abs(g.Y - 48) < 8) & (g.Z > -30) & (g.Z < -26), '*cyan')
    k = bx(g, 40, 52, 18, 42, -48, -30, 'stone2'); g.bricks(k, 8, 8, ('stone2', 'stone1', 'stone3'), False); f = bx(g, 38, 56, 6, 22, -34, -10, 'stone3'); g.bricks(f, 8, 8, ('stone3', 'stone2', 'stone4'), False); bx(g, 38, 54, 24, 28, -50, -28, '*cyan'); g.tags['Arm'] = (g.X >= 38) & (g.Y >= 6) & (g.Y < 40) & (g.Z >= -50) & (g.Z < -8); throat(g, ('stone0', 'stone1'), '*cyan', -30, 3); return fin(g, 'Golem')
A['Golem'] = [('Arm', tag('Arm'), (46, 40, -40), 'bob', .4, 3, 0, True)]

def jelly():
    g = big('purple1', 'purple2', 'leaf3', stud='*lime', ro=('leaf3', 'purple1', 'leaf4'))
    for i, z in enumerate((56, 38, 20, 2, -16)): c = ('lime', 'aqua', 'pink')[i % 3]; k = ell(g, 24, 10, z, 7, 9, 7, c + '3', 2.6, 6); g.re(k & (g.Y > 15), c + '4'); X, Y = Y2(g); front(g, disc2(g, 24, 13, 4.6, 1.2) & (np.abs(X - 24) > 1.6), 'black0', 0, 2, z - 10, z + 10)
    pads(g, 'purple1', 'purple2', 44); b = ell(g, 0, 30, -60, 42, 54, 36, 'lime3', 2.4, 6); g.re(b & (g.Y > 58), 'lime4'); g.re(b & (g.Y < 16), 'lime2')
    for x, r in ((34, 7), (42, 5), (24, 5)): ell(g, x, 6, -30 - (x - 24) * .6, r, 6, r, 'lime2', 2.4, 6)
    for x, y, r in ((30, 60, 3), (24, 72, 2.4), (34, 40, 2.6), (10, 76, 2.4)): front(g, disc2(g, x, y, r), 'lime5', 0, 2, flat=False)
    X, Y = Y2(g); eye(g, 15, 60, 7, 8, 'black0'); front(g, (np.hypot(X, (Y - 52) * 1.2) < 10) & (Y < 52), 'black0', 0, 2, flat=False); front(g, (np.hypot(X, (Y - 46) * 1.2) < 6) & (Y < 48), 'pink3', 0, 2, flat=False); front(g, disc2(g, 27, 48, 4.4, 2.8), 'pink4', 0, 2, flat=False); g.re(b & (np.hypot((g.X0 + 20) * 1.2, g.Y - 72) < 4.4) & (g.Z > -60), 'cream5')
    q = np.hypot(g.X0, g.Z + 60); cr = (q < 16) & (g.Y >= 78) & (g.Y < 88 + np.abs(((np.arctan2(g.X0, g.Z + 60) + PI) / math.tau * 8) % 1 - .5) * 16) & ((q > 11) | (g.Y < 84)); g.put(cr, 'gold3'); g.put((q < 17) & (g.Y >= 78) & (g.Y < 82), 'gold4'); g.put((g.X < 2.6) & (np.abs(g.Y - 86) < 2.6) & (g.Z > -46) & (g.Z < -42), 'red3'); g.tags['Crown'] = (q < 18) & (g.Y >= 78) & (g.m > 0) & ((g.m == g.slot('gold3')) | (g.m == g.slot('gold4')) | (g.m == g.slot('red3'))); throat(g, ('leaf1', 'lime1'), '*lime', -26, 4); return fin(g, 'Jelly')
A['Jelly'] = [('Crown', tag('Crown'), (0, 78, -60), 'bob', .6, 5, 0, False)]

def cactus():
    g = big('sand1', 'sand2', 'sand3', stud='leaf3', ro=('sand4', 'red2', 'leaf3'), hw=60, h=108); w, h = steprail(g, 'sand3', 'red3', 8, 2, 30); g.re(w & (E(g.Y) % 3 == 0), 'red2')
    for i, z in enumerate((54, 26, -2)): k = (octy(g, 24, z) < 4.4) & (g.Y >= 6) & (g.Y < 24 + i * 3); g.put(k, 'leaf3'); ell(g, 24, 26 + i * 3, z, 4.4, 4, 4.4, 'leaf3', 2.4); ell(g, 24, 31 + i * 3, z, 3, 2.4, 3, 'pink4', 2.2)
    c = ell(g, 0, 48, -56, 32, 48, 28, 'leaf3', 3, 6); ar = seg(g, (30, 38, -56), (48, 38, -56), 8, 8, 'leaf3') | seg(g, (48, 38, -56), (48, 62, -56), 8, 8, 'leaf3'); g.re((c | ar) & ((FZ(g.X + 2) % 8) < 2), 'leaf2'); sp = (c | ar) & (FZ(g.X + 2) % 8 == 4) & (FZ(g.Y) % 8 < 2); g.re(sp, 'cream5'); X, Y = Y2(g)
    eye(g, 13, 58, 6, 7, 'black0'); front(g, (np.hypot(X, (Y - 50) * 1.2) < 8) & (Y < 50), 'black0', 0, 2, flat=False); front(g, disc2(g, 24, 48, 4.4, 2.8), 'pink4', 0, 2, flat=False); fl = np.hypot(g.X0, g.Z + 56); a = np.arctan2(g.X0, g.Z + 56)
    k = (fl < 9 + 7 * np.abs(np.cos(a * 3))) & (g.Y >= 94) & (g.Y < 98); g.put(k, 'pink3'); g.put((fl < 8 + 3 * np.abs(np.sin(a * 3))) & (g.Y >= 98) & (g.Y < 100), 'pink4'); g.put((fl < 4) & (g.Y >= 98) & (g.Y < 102), 'gold4'); g.tags['Flower'] = (fl < 18) & (g.Y >= 94); g.tags['Arm'] = (g.X >= 40) & (g.Y >= 28); throat(g, ('leaf1', 'sand2'), '*gold', -30, 4); return fin(g, 'Cactus')
A['Cactus'] = [('Arm', tag('Arm'), (40, 38, -56), 'rockZ', 7, 4, 0, True), ('Flower', tag('Flower'), (0, 95, -56), 'spinY', 60, 1, 0, False)]

def irongym():
    g = base('black2', 'iron2', 'red3', w=28, stud='iron5', b0='black1', ro=('iron3', 'black1', 'red3')); bx(g, 19, 27, 6, 14, -30, 66, 'black3'); bx(g, 19, 22, 14, 16, -28, 62, 'red3'); g.re(g.box(26, 27, 6, 14, -30, 66) & (FZ(g.Z + 60) % 10 < 2), 'iron3')
    bx(g, 0, 28, 6, 20, -54, -30, 'black3'); bx(g, 0, 24, 20, 24, -50, -32, 'black2'); g.re(g.box(0, 28, 10, 12, -31, -29), 'red3'); g.re(g.box(0, 20, 12, 18, -55, -53) & (FZ(g.X0 + 60) % 4 < 2), 'iron3')
    bx(g, 20, 26, 14, 58, -44, -36, 'iron3'); g.re(g.box(20, 26, 14, 58, -37, -36) & (FZ(g.Y) % 8 < 4), 'iron5'); bx(g, 20, 26, 30, 36, -40, -4, 'black2'); bx(g, 20, 26, 30, 36, -4, 8, 'red3'); bx(g, 20, 26, 14, 32, -2, 4, 'iron3'); bx(g, 0, 26, 40, 44, -42, -38, 'iron3')
    bx(g, 0, 28, 52, 80, -48, -38, 'iron2'); bx(g, 0, 28, 52, 80, -38, -36, 'red3'); bx(g, 0, 24, 56, 76, -38, -35, 'black1'); bar = FZ((g.X0 + 24) / 6); hh = 58 + (bar * 5 % 7) * 2.2; g.put((g.X < 20) & (FZ(g.X0 + 24) % 6 < 4) & (g.Y >= 58) & (g.Y < hh) & (g.Z >= -36) & (g.Z < -34), '*lime'); g.put((g.X < 20) & (g.Y >= 72) & (g.Y < 74) & (g.Z >= -36) & (g.Z < -34), '*cyan'); bx(g, 0, 4, 46, 52, -40, -34, '*lava'); g.re(g.box(0, 22, 58, 74, -49, -47) & (FZ(g.Y) % 4 < 2), 'black2'); return fin(g, 'IronGym')
A['IronGym'] = []

def sandcastle():
    g = big('sand2', 'sand3', 'sand4', stud='aqua4', ro=('aqua3', 'sand2', 'red3')); w, h = steprail(g, 'sand3', 'sand4', 10, 2, 26); g.re(w & ((FZ(g.Z) + 60) % 8 < 1), 'sand2'); pads(g, 'sand2', 'sand3', 46, -24, 4)
    for z in (56, 18): k = (octy(g, 23, z) < 7) & (g.Y >= 6) & (g.Y < 24); g.put(k, 'sand3'); g.put((octy(g, 23, z) < 8) & (g.Y >= 20) & (g.Y < 24), 'sand4'); g.put((octy(g, 23, z) < 8) & (g.Y >= 24) & (g.Y < 28) & ((FZ(g.X / 4) + FZ(g.Z / 4)) % 2 == 0), 'sand4')
    bx(g, 0, 32, 6, 46, -66, -30, 'sand3'); g.bricks(g.box(0, 32, 6, 46, -66, -30), 12, 6, ('sand3', 'sand3', 'sand2', 'sand3'), False); bx(g, 0, 34, 44, 48, -68, -28, 'sand4'); g.put(g.box(0, 34, 48, 52, -68, -28) & ((g.X > 30) | (g.Z > -32) | (g.Z < -64)) & ((FZ((g.X0 + 64) / 4) + FZ((g.Z + 104) / 4)) % 2 == 0), 'sand4')
    for x, H, r, y0 in ((30, 64, 10, 6), (0, 80, 13, 46)):
        o = octy(g, x, -46); k = (o < r) & (g.Y >= y0) & (g.Y < H); g.put(k, 'sand3'); g.re(k & (E(g.Y) % 6 == 0), 'sand2'); g.put((o < r + 2) & (g.Y >= H - 4) & (g.Y < H), 'sand4'); g.put((o < r + 2) & (o > r - 3) & (g.Y >= H) & (g.Y < H + 4) & ((E(g.X0 + 60) + E(g.Z + 70)) % 4 < 2), 'sand4')
        front(g, (np.abs(g.X[:, :, 0] - x) < 3) & (np.abs(g.Y[:, :, 0] - H + 14) < 5), 'wood1', 0, 2, flat=False)
    bk = (octy(g, 38, -10) < 5 + (g.Y - 6) * .14) & (g.Y >= 6) & (g.Y < 20); g.put(bk, 'red3'); g.re(bk & (g.Y >= 17), 'red4'); g.put((octy(g, 38, -10) < 5.4) & (g.Y >= 18) & (g.Y < 22), 'sand4'); bx(g, 0, 2, 80, 90, -48, -44, 'wood3'); st = np.hypot(g.X0, g.Y - 94); a = np.arctan2(g.X0, g.Y - 94); s = (st < 4 + 6 * np.abs(np.cos(a * 2.5)) ** 2) & (np.abs(g.Z + 46) < 2.1); g.put(s, 'orange4'); g.put((st < 3) & (np.abs(g.Z + 46) < 2.1), 'gold4'); g.tags['Star'] = (st < 11) & (np.abs(g.Z + 46) < 3) & (g.Y > 84); throat(g, ('sand2', 'wood2'), '*gold', -30, 3); return fin(g, 'Sandcastle')
A['Sandcastle'] = [('Star', tag('Star'), (0, 94, -46), 'spinY', 60, 1, 0, False)]

def campfire():
    g = big('leaf0', 'wood1', 'leaf2', stud='stone4', ro=('wood3', 'wood1', 'sand4')); pads(g, 'leaf0', 'leaf2', 50, -4, 40)
    for z in (54, 32, 10, -12): k = (np.hypot(g.Y - 10, g.X - 24) < 4.6) & (np.abs(g.Z - z) < 10); g.put(k, 'wood3'); g.re(k & (np.abs(g.Z - z) > 8), 'sand4'); g.re(k & (E(g.Y) % 2 == 0) & (np.abs(g.Z - z) < 8), 'wood2')
    t = (g.Y - 6) / 60; tent = (t >= 0) & (t < 1) & (g.X < 38 * (1 - t)) & (g.Z >= -70) & (g.Z < -28); g.put(tent, 'orange2'); g.re(tent & (E(g.Z) % 6 < 3), 'orange3'); g.re(tent & (g.X > 38 * (1 - t) - 4) & (g.Z > -32), 'cream5'); g.re(tent & (g.Z < -68), 'orange1'); bx(g, 0, 2, 62, 68, -72, -26, 'wood3'); throat(g, ('wood1', 'orange1'), '*gold', -30, 3)
    q = np.hypot(g.X - 40, g.Z - 18); g.put((q < 9) & (q > 5) & (g.Y >= 6) & (g.Y < 10) & (FZ(np.arctan2(g.X - 40, g.Z - 18) * 2) % 2 == 0), 'stone3'); g.put((q < 8) & (g.Y >= 6) & (g.Y < 8), 'stone2'); fl = np.zeros(g.m.shape, bool)
    for y, r, c in ((8, 4, '*lava'), (12, 3, '*gold'), (16, 2, '*gold')): fl |= bx(g, 40 - r, 40 + r, y, y + 4, 18 - r, 18 + r, c)
    for z in (36, 0):
        for s in range(3): g.put((octy(g, 40, z) < 7 - s * 2) & (g.Y >= 6 + s * 7) & (g.Y < 14 + s * 7), 'leaf%d' % (2 + s % 2))
        bx(g, 39, 41, 6, 10, z - 1, z + 1, 'wood2')
    g.tags['Flame'] = fl; return fin(g, 'Campfire')
A['Campfire'] = [('Flame', tag('Flame'), (40, 8, 18), 'bob', .4, 7, 0, True)]

def ufo():
    g = big('black1', 'iron2', 'purple3', stud='*lime', ro=('iron4', 'purple2', '*lime'), hw=56, h=108); w, h = steprail(g, 'iron4', 'purple3', 10, 2, 30); g.re(w & ((FZ(g.Z) + 60) % 10 < 5) & (np.abs(g.Y - 9) < 1.2), '*lime')
    for z in (50, 12):
        hb = 12 + int(np.clip((62 - z) // 30, 0, 5)) * 2; k = ell(g, 23, hb + 6, z, 5, 7, 4, 'iron4', 2.6, hb); k |= ell(g, 23, hb + 18, z, 8, 8, 7, 'lime3', 2.3); X, Y = Y2(g); k |= front(g, ((np.abs(X - 23) - 4) ** 2 / 8 + (Y - hb - 18) ** 2 / 16 <= 1), 'black0', 2, 2, z - 10, z + 12); front(g, (np.abs(np.abs(X - 23) - 4.6) < .9) & (np.abs(Y - hb - 20) < 1), 'cream5', 0, 2, z - 10, z + 14); k |= bx(g, 22, 24, hb + 25, hb + 30, z - 1, z + 1, 'lime2'); k |= bx(g, 21, 25, hb + 29, hb + 33, z - 2, z + 2, '*mag'); g.tags['Alien%d' % z] = k
    bx(g, 18, 30, 6, 40, -58, -30, 'iron2'); bx(g, 0, 30, 34, 44, -58, -30, 'iron2'); g.re(g.box(18, 30, 6, 40, -58, -30) & (FZ(g.Y) % 10 < 2), 'purple3'); bx(g, 18, 22, 8, 38, -30, -28, '*lime'); bx(g, 0, 22, 36, 40, -30, -28, '*lime'); ell(g, 0, 26, -62, 26, 22, 10, 'iron2', 4, 6)
    q = np.hypot(g.X0, g.Z + 46); S0 = np.zeros(g.m.shape, bool); th = np.arctan2(g.Z + 46, g.X0)
    for y, r, c in ((46, 22, 'iron2'), (48, 34, 'iron3'), (50, 42, 'iron4'), (52, 48, 'purple3'), (54, 48, 'iron4'), (56, 42, 'iron5'), (58, 34, 'iron4'), (60, 26, 'iron3')): m = (q < r) & (g.Y >= y) & (g.Y < y + 2); g.put(m, c); S0 |= m
    g.put((q > 44) & (q < 50) & (g.Y >= 52) & (g.Y < 54) & (FZ((th + PI) / math.tau * 24) % 2 == 0) & S0, '*lime'); dm = (np.hypot(q, (g.Y - 60) * 1.1) < 20) & (g.Y >= 60); g.put(dm, 'aqua4'); g.re(dm & (g.Y < 64), 'iron5'); g.re(dm & (np.hypot(g.X0 + 8, g.Y - 72) < 3.4) & (g.Z > -46), 'cream5'); g.put((g.X < 12 ) & (g.Y >= 42) & (g.Y < 48) & (np.abs(g.Z + 46) < 12), 'iron2'); g.tags['Saucer'] = S0 | dm; throat(g, ('purple1', 'black1'), '*lime', -30, 4); return fin(g, 'Ufo')
A['Ufo'] = [('Saucer', tag('Saucer'), (0, 46, -46), 'bob', .6, 3, 0, False)] + [('Alien%d' % (i + 1), tag('Alien%d' % z), (23, 14, z), 'rockZ', 6, 4, i * 2, True) for i, z in enumerate((50, 12))]
