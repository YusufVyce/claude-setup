# second wave of our own VFX textures (white / grey silhouettes, tinted in Roblox) -> textures_vfx/*.png. bat / butterfly = 4x4 looping flipbooks
import math, os, numpy as np
from PIL import Image, ImageDraw
N = 1024; PI = math.pi
def canvas(): return Image.new('L', (N, N), 0), Image.new('L', (N, N), 255)
def P(d, pts, f): d.polygon([(N / 2 + x * N / 2, N / 2 - y * N / 2) for x, y in pts], fill=f)
def EL(d, x, y, rx, ry, f): d.ellipse([N / 2 + (x - rx) * N / 2, N / 2 - (y + ry) * N / 2, N / 2 + (x + rx) * N / 2, N / 2 - (y - ry) * N / 2], fill=f)
def LN(d, pts, w, f): d.line([(N / 2 + x * N / 2, N / 2 - y * N / 2) for x, y in pts], fill=f, width=int(w * N / 2), joint='curve')
def im(a, s, n=256): a, s = [i.resize((n, n), Image.LANCZOS) for i in (a, s)]; return Image.merge('RGBA', (s, s, s, a))
def shape(nm, fn): a, s = canvas(); fn(ImageDraw.Draw(a), ImageDraw.Draw(s)); im(a, s).save('textures_vfx/%s.png' % nm)
def curve(f, n=60): return [f(i / n) for i in range(n + 1)]
def S_(t): return max(0, math.sin(PI * t))
def leaf(a, s):
    P(a, curve(lambda t: (.36 * S_(t) ** .8, -.85 + 1.75 * t)) + curve(lambda t: (-.36 * S_(t) ** .8, .9 - 1.75 * t)), 255); P(s, [(0, -1), (0, 1), (1, 1), (1, -1)], 190); LN(s, [(0, -.9), (0, .8)], .04, 120)
    for y in (-.5, -.2, .1, .4): LN(s, [(0, y), (.26, y + .2)], .03, 140); LN(s, [(0, y), (-.26, y + .2)], .03, 160)
    LN(a, [(0, -.95), (0, -.7)], .06, 255)
def petal(a, s):
    P(a, curve(lambda t: (.55 * S_(t) ** .6 * (.4 + .6 * t), -.8 + 1.5 * t)) + [(.12, .72), (0, .55), (-.12, .72)] + curve(lambda t: (-.55 * S_(t) ** .6 * (1 - .6 * t), .7 - 1.5 * t)), 255); EL(s, .1, -.7, .5, .6, 205)
def snow(a, s):
    for k in range(6):
        c, q = math.cos(k * PI / 3), math.sin(k * PI / 3); r = lambda x, y: (x * c - y * q, x * q + y * c); LN(a, [r(0, 0), r(.9, 0)], .07, 255)
        for d in (.4, .65): LN(a, [r(d, 0), r(d + .2, .2)], .06, 255); LN(a, [r(d, 0), r(d + .2, -.2)], .06, 255)
def feather(a, s):
    P(a, curve(lambda t: (.3 * S_(t) ** .7 + .1 * t, -.6 + 1.5 * t)) + curve(lambda t: (-.22 * S_(t) ** .7 + .1 * (1 - t), .9 - 1.5 * t)), 255); LN(a, [(0, -.95), (.1, .85)], .05, 255); LN(s, [(0, -.95), (.1, .85)], .05, 150)
    P(a, [(.5, .37), (.1, .12), (.5, .27)], 0)
    for i in range(9): y = -.5 + i * .15; LN(s, [(.03, y), (.35, y + .22)], .02, 190); LN(s, [(.03, y), (-.3, y + .22)], .02, 190)
def coin(a, s): EL(a, 0, 0, .85, .85, 255); EL(s, 0, 0, .85, .85, 170); EL(s, 0, 0, .7, .7, 235); EL(s, .03, -.03, .5, .5, 180); EL(s, 0, 0, .46, .46, 255)
def heart(a, s): P(a, [(.052 * 16 * math.sin(t) ** 3, .052 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) + .1) for t in np.linspace(0, 2 * PI, 120)], 255); s.rectangle([0, 0, N, N], fill=215); EL(s, -.35, .4, .18, .14, 255)
def note(a, s): EL(a, -.3, -.6, .3, .22, 255); LN(a, [(-.04, -.6), (-.04, .8)], .1, 255); P(a, [(-.09, .85), (.1, .55), (.5, .35), (.5, .05), (.1, .3), (-.09, .4)], 255)
def gear(a, s):
    P(a, [((.9 if i % 4 < 2 else .68) * math.cos(i / 40 * 2 * PI), (.9 if i % 4 < 2 else .68) * math.sin(i / 40 * 2 * PI)) for i in range(40)], 255); EL(a, 0, 0, .26, .26, 0); EL(s, 0, 0, .95, .95, 190); EL(s, 0, 0, .6, .6, 245); EL(s, 0, 0, .44, .44, 170)
def drop(a, s): EL(a, 0, -.35, .5, .5, 255); P(a, [(-.46, -.18), (0, .95), (.46, -.18)], 255); s.rectangle([0, 0, N, N], fill=205); EL(s, -.18, -.3, .14, .24, 255)
def hexa(a, s):
    h = lambda r: [(r * math.sin(k * PI / 3), r * math.cos(k * PI / 3)) for k in range(6)]; P(a, h(.92), 255); P(s, h(.92), 170); P(s, h(.72), 235); P(s, h(.5), 205); P(s, [(-.45, .1), (-.1, .5), (.05, .42), (-.4, -.05)], 255)
def web(a, s):
    for k in range(8): LN(a, [(0, 0), (.95 * math.cos(k * PI / 4), .95 * math.sin(k * PI / 4))], .03, 255)
    for r in (.28, .52, .76):
        for k in range(8): t0, t1 = k * PI / 4, (k + 1) * PI / 4; m = (t0 + t1) / 2; LN(a, [(r * math.cos(t0), r * math.sin(t0)), (r * .84 * math.cos(m), r * .84 * math.sin(m)), (r * math.cos(t1), r * math.sin(t1))], .03, 255)
def kernel(a, s):
    for x, y, r in ((-.35, .2, .42), (.32, .3, .42), (0, -.2, .45), (.42, -.25, .34), (-.42, -.3, .34), (0, .5, .36)): EL(a, x, y, r, r, 255); EL(s, x, y, r, r, 225); EL(s, x - .06, y + .08, r * .75, r * .75, 255)
    EL(s, 0, -.1, .16, .16, 190)
def sprinkle(a, s): LN(a, [(0, -.6), (0, .6)], .4, 255); EL(a, 0, .6, .2, .2, 255); EL(a, 0, -.6, .2, .2, 255); s.rectangle([0, 0, N, N], fill=215); LN(s, [(-.07, -.5), (-.07, .5)], .08, 255)
def confetti(a, s): P(a, [(-.45, -.7), (.3, -.8), (.45, .7), (-.3, .8)], 255); P(s, [(-1, -1), (1, -1), (1, -.1), (-1, .15)], 190)
def chip(a, s): P(a, [(-.7, -.3), (-.2, -.5), (.75, -.2), (.6, .3), (.0, .45), (-.6, .2)], 255); s.rectangle([0, 0, N, N], fill=220); P(s, [(-.7, -.3), (-.2, -.5), (.75, -.2), (.1, -.1)], 160); LN(s, [(-.5, .05), (.5, .15)], .04, 170)
def straw(a, s): LN(a, curve(lambda t: (-.04 + .25 * t * t, -.9 + 1.8 * t)), .09, 255); s.rectangle([0, 0, N, N], fill=225); LN(s, curve(lambda t: (-.07 + .25 * t * t, -.9 + 1.8 * t)), .03, 255)
def pebble(a, s): P(a, [(-.7, -.2), (-.35, -.65), (.4, -.6), (.75, -.05), (.4, .6), (-.3, .65)], 255); P(s, [(-.7, -.2), (-.35, -.65), (.4, -.6), (.75, -.05), (.1, -.1)], 150); P(s, [(.75, -.05), (.4, .6), (.1, -.1)], 200)
def gem(a, s): P(a, [(-.8, .3), (-.45, .7), (.45, .7), (.8, .3), (0, -.85)], 255); P(s, [(-.8, .3), (-.3, .3), (0, -.85)], 170); P(s, [(.3, .3), (.8, .3), (0, -.85)], 140); P(s, [(-.8, .3), (-.45, .7), (-.3, .3)], 215); P(s, [(.45, .7), (.8, .3), (.3, .3)], 190)
def cube(a, s): P(a, [(0, .9), (.8, .45), (.8, -.45), (0, -.9), (-.8, -.45), (-.8, .45)], 255); P(s, [(-.8, .45), (0, 0), (0, -.9), (-.8, -.45)], 205); P(s, [(.8, .45), (0, 0), (0, -.9), (.8, -.45)], 150)
def scale(a, s): P(a, [(-.6, .7), (.6, .7), (.7, .1), (0, -.9), (-.7, .1)], 255); P(s, [(0, .7), (.6, .7), (.7, .1), (0, -.9)], 170); P(s, [(-.2, .6), (.2, .6), (0, -.5)], 235)
def slash(a, s):
    L = np.linspace(-.2, PI * .95, 60); w = lambda t: .92 * (1 - .36 * max(0, math.sin((t + .2) / (PI * .95 + .2) * PI))); P(a, [(.92 * math.cos(t), .92 * math.sin(t) - .3) for t in L] + [(w(t) * math.cos(t), w(t) * math.sin(t) - .3) for t in L[::-1]], 255)
def arc(a, s):
    for r, w in ((1.3, .12), (.92, .1), (.55, .08)): LN(a, [(r * math.cos(t), r * math.sin(t) - .6) for t in np.linspace(PI * .25, PI * .75, 40)], w, 255)
def seed(a, s): EL(a, 0, 0, .34, .6, 255); P(a, [(-.28, .3), (0, .9), (.28, .3)], 255); s.rectangle([0, 0, N, N], fill=215); EL(s, -.08, .05, .12, .36, 255)
def shellbit(a, s): P(a, [(-.7, .3), (-.45, -.1), (-.2, .2), (0, -.1), (.25, .25), (.5, -.05), (.7, .3), (.45, .75), (-.4, .75)], 255); P(s, [(-.7, .3), (.7, .3), (.4, 0), (-.5, 0)], 190)
for f in (leaf, petal, snow, feather, coin, heart, note, gear, drop, hexa, web, kernel, sprinkle, confetti, chip, straw, pebble, gem, cube, scale, slash, arc, seed, shellbit): shape(f.__name__, f)
v = (np.arange(256) + .5) / 128 - 1; X, Y = np.meshgrid(v, v); R = np.hypot(X, Y); T = np.arctan2(Y, X)
def alpha(nm, a): o = np.full((256, 256, 4), 255, np.uint8); o[..., 3] = (np.clip(a, 0, 1) * 255).astype(np.uint8); Image.fromarray(o).save('textures_vfx/%s.png' % nm)
alpha('ray', np.clip(1 - np.abs(X) / (.1 + .4 * (Y + 1) / 2), 0, 1) ** 1.6 * np.clip((1 - Y) / 1.4, 0, 1) ** .7 * np.clip((Y + 1) * 4, 0, 1))
alpha('flare', np.clip(1 - np.abs(Y) * 9, 0, 1) ** 2 * np.clip(1 - np.abs(X), 0, 1) ** 1.5 + np.clip(1 - R * 3, 0, 1) ** 2)
alpha('swirl', np.clip(np.cos(2 * T + 15 * R ** .6), 0, 1) ** 1.6 * np.clip(1 - R, 0, 1) ** .8 * np.clip(R * 4, 0, 1) * 1.1 + np.clip(1 - R * 3.4, 0, 1) ** 1.6)
alpha('sunray', (np.clip(np.cos(T * 11), 0, 1) ** 2 * .7 + np.clip(np.cos(T * 7 + 1), 0, 1) ** 4 * .5) * np.clip(1 - R, 0, 1) ** 1.2 * np.clip(R * 3 - .5, 0, 1))
alpha('ringp', np.exp(-((R - .78) / .06) ** 2) + np.exp(-((R - .7) / .14) ** 2) * .3)
def sheet(nm, fn):
    S = Image.new('RGBA', (1024, 1024))
    for f in range(16): a, s = canvas(); fn(ImageDraw.Draw(a), ImageDraw.Draw(s), f / 16); S.paste(im(a, s), ((f % 4) * 256, f // 4 * 256))
    S.save('textures_vfx/%s.png' % nm)
def butterfly(a, s, t):
    w = .3 + .7 * abs(math.cos(t * 4 * PI)); s.rectangle([0, 0, N, N], fill=235)
    for q in (-1, 1): EL(a, q * .4 * w, .28, .36 * w, .42, 255); EL(a, q * .32 * w, -.36, .26 * w, .32, 255); EL(s, q * .42 * w, .3, .16 * w, .2, 170); EL(s, q * .32 * w, -.38, .1 * w, .14, 170)
    EL(a, 0, 0, .06, .5, 255); EL(s, 0, 0, .06, .5, 60); LN(a, [(0, .45), (.16, .8)], .03, 255); LN(a, [(0, .45), (-.16, .8)], .03, 255)
def bat(a, s, t):
    f = math.sin(t * 4 * PI) * .3
    for q in (-1, 1): P(a, [(q * .08, .14), (q * .45, .3 + f), (q * .95, .12 + f * 1.5), (q * .74, -.12 + f), (q * .55, .02 + f * .6), (q * .38, -.2 + f * .4), (q * .22, -.04), (q * .06, -.2)], 255)
    EL(a, 0, 0, .13, .24, 255); P(a, [(-.12, .14), (-.09, .42), (0, .22), (.09, .42), (.12, .14)], 255)
sheet('butterfly', butterfly); sheet('bat', bat)
# pixel-art flipbooks (blocky like the models): flame, mist puff, spark pop
def px(nm, fn, G=16):
    Sx = np.zeros((1024, 1024, 4), np.uint8); Sx[..., :3] = 255; yy, xx = np.mgrid[0:G, 0:G]; xx = xx - G / 2 + .5; yy = G - .5 - yy
    for f in range(16): A, Lm = fn(xx, yy, f / 16, G); k = 256 // G; r, c = divmod(f, 4); Sx[r * 256:r * 256 + 256, c * 256:c * 256 + 256, 3] = np.kron(np.clip(A, 0, 1) * 255, np.ones((k, k))).astype(np.uint8); Sx[r * 256:r * 256 + 256, c * 256:c * 256 + 256, :3] = np.kron(np.clip(Lm, 0, 1) * 255, np.ones((k, k))).astype(np.uint8)[..., None]
    Image.fromarray(Sx).save('textures_vfx/%s.png' % nm)
nz = np.random.default_rng(4).random((64, 64))
def pflame(x, y, t, G):
    h = 13.5 * (1 - .75 * t ** 1.6); w = 4.8 * (1 - .55 * t) * np.where(y < 4, .62 + y * .1, np.clip((h - y) / max(1, h - 4), 0, 1) ** .9) ; sway = np.round(1.2 * np.sin(y * .6 - t * 9)); k = (np.abs(x - sway) < w) & (y < h); hole = nz[(y + t * 40).astype(int) % 64, (x + 20).astype(int) % 64] > .55 + .5 * (1 - t); k &= ~(hole & (y > h * .5)); core = (np.abs(x - sway) < w * .55) & (y < h * .6); return k * 1., np.where(core, 1, .72)
def pmist(x, y, t, G):
    R = 3 + 3.6 * t ** .6; k = (np.hypot(x, y - 8) < R); hole = nz[(y + 3).astype(int) % 64, (x + 30 + t * 6).astype(int) % 64] > 1.05 - t * .9; return (k & ~hole) * 1., np.where(np.hypot(x + 1, y - 9) < R * .6, 1, .78)
px('pflame', pflame); px('pmist', pmist)
fs = sorted(os.listdir('textures_vfx')); C = Image.new('RGB', (10 * 130, -(-len(fs) // 10) * 130), (40, 44, 70))
for i, f in enumerate(fs): q = Image.open('textures_vfx/' + f).resize((126, 126)); C.paste(q, (i % 10 * 130, i // 10 * 130), q)
C.save('previews/textures_vfx.png'); print(len(fs))
