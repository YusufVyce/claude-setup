# our own white VFX textures -> textures_vfx/*.png (tinted in Roblox). wisp / smoke = 4x4 flipbooks (256 px cells)
import os, numpy as np
from PIL import Image, ImageFilter
os.makedirs('textures_vfx', exist_ok=True); rng = np.random.default_rng(5)
def save(n, a): a = np.clip(a, 0, 1); im = np.full((*a.shape, 4), 255, np.uint8); im[..., 3] = (a * 255).astype(np.uint8); Image.fromarray(im).save('textures_vfx/%s.png' % n)
def g(n=256): v = (np.arange(n) + .5) / n * 2 - 1; return np.meshgrid(v, v)
X, Y = g(); R = np.hypot(X, Y); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
save('glow', np.clip(1 - R, 0, 1) ** 2.2); save('dot', sm(.5, .22, R) + .45 * np.clip(1 - R, 0, 1) ** 2)
save('star', np.clip(1 - R, 0, 1) ** 1 * np.clip(.045 / (np.abs(X * Y) * 6 + .02) - .16, 0, 1) + np.clip(1 - R * 2.4, 0, 1) ** 2)
save('bubble', sm(.95, .86, R) * sm(.62, .9, R) * .9 + sm(.95, .86, R) * .12 + sm(.2, .08, np.hypot(X + .34, Y + .36)))
D = np.abs(X) * 2.1 + np.abs(Y); save('shard', sm(1, .92, D) * (.55 + .45 * (X < 0)) )
save('streak', np.clip(1 - np.abs(X) * 7, 0, 1) ** 1.3 * np.clip(1 - np.abs(Y), 0, 1) ** .8)
save('pixel', (np.maximum(np.abs(X), np.abs(Y)) < .72) * .85 + sm(.8, .6, np.maximum(np.abs(X), np.abs(Y))) * .15)
b = np.zeros((256, 256)); x = 128.; px = []
for y in range(8, 248):
    if y % 22 == 8: t = 128 + rng.uniform(-58, 58); x0 = x
    x = x + (t - x) / max(1, 22 - (y - 8) % 22); px.append((y, x))
for y, x in px: b[y] = np.maximum(b[y], np.clip(1 - np.abs(np.arange(256) - x) / (6 * (1 - abs(y - 128) / 150) + 1.5), 0, 1))
bl = np.asarray(Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12))) / 255; save('bolt', b + bl * .9)
def tile(seed, w, h, k):  # tiling value noise
    q = np.random.default_rng(seed).random((h, w)).astype(np.float32); q = np.tile(q, (3, 3)); im = Image.fromarray(q).resize((w * 3 * k, h * 3 * k), Image.BICUBIC); return np.asarray(im)[h * k:2 * h * k, w * k:2 * w * k]
N1, N2, N3 = tile(1, 4, 4, 64), tile(2, 8, 8, 32), tile(3, 16, 16, 16)
wi, smk = np.zeros((1024, 1024)), np.zeros((1024, 1024))
for f in range(16):
    r, c = divmod(f, 4); t = f / 16; sh = lambda N, v: np.roll(N, -int(256 * t * v), 0)
    n = sh(N1, 1) * .5 + sh(N2, 2) * .32 + sh(N3, 2) * .18; h = (1 - Y) / 2  # 0 bottom, 1 top
    xx = X + (sh(N1, 1) - .5) * .9 * h; wd = .8 * np.sin(np.pi * np.clip(h * .92 + .06, 0, 1) ** .62) * (1 - .55 * h); body = 1 - np.abs(xx) / (wd + .02)
    v = sm(-.05, 1.0, body - (n - .42) * 1.7 * (h + .25) - t ** 2 * .45) * sm(0, .5, h) * sm(1, .8, h) * sm(1, .8, np.abs(X)); wi[r * 256:r * 256 + 256, c * 256:c * 256 + 256] = v
    e = sm(.95, .25, R * (1 + .0 * t) + (n - .5) * .9) * (1 - t * .55); hole = sm(-.15, .35, n - t * .55); smk[r * 256:r * 256 + 256, c * 256:c * 256 + 256] = e * hole * sm(1, .75, R)
save('wisp', wi); save('smoke', smk)
