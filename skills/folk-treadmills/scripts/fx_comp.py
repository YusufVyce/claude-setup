# py fx_comp.py [step] : draws the ts_fx particles over previews/fxbase (Roblox blend rule, per-pixel depth test) -> previews/vfx.png + vfx.gif
import json, math, random, sys, os, numpy as np
from PIL import Image
import ts_fx
B = 'previews/fxbase/'; C = json.load(open(B + 'cams.json')); N = [n for n in ts_fx.EMIT if n in C]; N = N[:6] + N[6:]; LOOP = 4.0; BS = 12; step = 1
T, SH = {}, {}
for k in os.listdir('textures_vfx'): a_ = np.asarray(Image.open('textures_vfx/' + k)).astype(np.float32) / 255; T[k[:-4]], SH[k[:-4]] = a_[..., 3], a_[..., 0] ** 2.2
DIRS = {'Top': (0, 1, 0), 'Bottom': (0, -1, 0), 'Right': (1, 0, 0), 'Left': (-1, 0, 0), 'Front': (0, 0, -1), 'Back': (0, 0, 1)}
NR = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
def cone(dr, e, th):
    n = np.array(DIRS[dr] if isinstance(dr, str) else dr, float); u = np.array((0, 0, 1.) if abs(n[2]) < .5 else (1., 0, 0)); v = np.cross(n, u); return n * math.cos(e) + (u * math.cos(th) + v * math.sin(th)) * math.sin(e)
hx = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
def lerp(ks, t):
    for a, b in zip(ks, ks[1:]):
        if a[0] <= t <= b[0]: return a[1] + (b[1] - a[1]) * (t - a[0]) / max(1e-6, b[0] - a[0])
    return ks[-1][1]
def col(cs, t): f = t * (len(cs) - 1); i = min(len(cs) - 2, int(f)); return hx(cs[i]) * (1 - f + i) + hx(cs[i + 1]) * (f - i)
def sprite(buf, dep, cam, p, sx, sy, ang, tex, frame, c, op, le, z):
    q = cam @ np.array([-(p[0]), p[2], p[1], 1]); d = -q[2]
    if d < 1: return
    H = buf.shape[0]; k = H * 35 / 36 / d; cx, cy = H / 2 + q[0] * k, H / 2 - q[1] * k; w, h = sx * k / 2, sy * k / 2
    if max(w, h) < .4: return
    r = math.hypot(w, h) + 1; x0, x1, y0, y1 = max(0, int(cx - r)), min(H, int(cx + r) + 1), max(0, int(cy - r)), min(H, int(cy + r) + 1)
    if x0 >= x1 or y0 >= y1: return
    X, Y = np.meshgrid(np.arange(x0, x1) + .5 - cx, np.arange(y0, y1) + .5 - cy); ca, sa = math.cos(ang), math.sin(ang); u, v = (X * ca + Y * sa) / (2 * w) + .5, (-X * sa + Y * ca) / (2 * h) + .5
    ok = (u > 0) & (u < 1) & (v > 0) & (v < 1) & (dep[y0:y1, x0:x1] > d - z); t = T[tex]; s = t.shape[0]; n = 256
    ox, oy = ((frame % 4) * 256, (frame // 4) * 256) if s == 1024 else (0, 0); iy, ix = oy + np.clip((v * n).astype(int), 0, n - 1), ox + np.clip((u * n).astype(int), 0, n - 1); a = t[iy, ix] * ok * op; c = c * SH[tex][iy, ix][..., None]
    R = buf[y0:y1, x0:x1]; R *= (1 - a * (1 - le))[..., None]; R += a[..., None] * c
def frame(n, f):
    f0, f = f, f // BS * BS; im = np.asarray(Image.open(B + '%s_%02d.png' % (n, f)).convert('RGB')).astype(np.float32) / 255; dep = np.load(B + '%s_%02d.npy' % (n, f)).astype(np.float32); buf = im ** 2.2; cm = np.array(C[n]['m']); X0, Z0 = C[n]['x'], C[n]['z']; t = f0 / 24 * LOOP; E = ts_fx.EMIT[n]; Q = []
    def part(L, gen, a, life, p, d=None):
        age = a / life; sp = gen.uniform(*L['speed']); th, e = gen.random() * math.tau, math.radians(L['spread']) * gen.random(); nm = L['dir']
        if L.get('src'): q_ = gen.choice(ts_fx.pick(n, L['src'])); nm = NR[q_[3]]; p = [q_[k] + nm[k] * .4 for k in range(3)]
        d = cone(nm, e, th) if d is None else d; dr = L['drag']; k = (1 - math.exp(-dr * a * .69)) / (dr * .69) if dr else a
        pos = np.array(p) + d * sp * k + .5 * np.array(L['acc']) * a * a; vel = d * sp + np.array(L['acc']) * a; s = lerp(L['size'], age)
        if s <= .02: return
        rot = 0; sy = s * (1 - L['squash'] * .5) if L['squash'] else s
        if L['mode'] == 'cam': rot = math.radians(gen.uniform(-180, 180) * (L['rot'] > 0) + gen.uniform(-L['rot'], L['rot']) * a)
        if L['mode'] == 'vel': c0 = cm[:3, :3] @ np.array([-vel[0], vel[2], vel[1]]); rot = math.atan2(c0[0], c0[1])
        fr = int(a * 14) % 16 if L['tex'] in ('bat', 'butterfly') else int(age * 16) % 16
        Q.append((pos, s, sy, rot, L['tex'], fr, col(L['colors'], age) ** 2.2 * min(1.6, .7 + .3 * L['br']), 1 - lerp(L['trans'], age), L['le'], max(L['z'], 0) + .5 if L['z'] >= 0 else .5))
    for li, L in enumerate(E['layers']):
        bn, bp = L['burst']
        if bn:
            for k in range(round(LOOP / bp)):
                a = (t - k * bp) % LOOP
                for i in range(bn):
                    gen = random.Random(li * 991 + i * 13 + k * 7); life = gen.uniform(*L['life'])
                    if a < life: part(L, gen, a, life, [L['at'][q] + (gen.random() - .5) * L['box'][q] for q in range(3)])
            continue
        life = LOOP / max(1, round(LOOP / ((L['life'][0] + L['life'][1]) / 2))); NN = max(2, round(L['rate'] * life)) if L['rate'] * life > 1.2 else 1; rg = random.Random(li * 7 + 1)
        for i in range(NN):
            ph = i / NN + (rg.random() - .5) / NN; age = (t / life + ph) % 1; gen = random.Random(li * 991 + i * 13); p = [L['at'][k] + (gen.random() - .5) * L['box'][k] for k in range(3)]; d = None
            if L['inward']: g = np.array([gen.gauss(0, 1) for _ in range(3)]); g /= np.linalg.norm(g); p = list(np.array(L['at']) + g * np.array(L['box']) / 2); d = -g
            part(L, gen, age * life, life, p, d)
    for oi, o in enumerate(E.get('orbits', [])):
        turns = round(o['v'] * LOOP / 360) or (1 if o['v'] > 0 else -1); at = lambda a: np.array([math.cos(a) * o['r'], o['y'] + math.sin(a) * math.sin(math.radians(o['tilt'])) * o['r'] + math.sin(a * o['k']) * o['h'], math.sin(a) * o['r'] * .8 + o['z']])
        for m in range(o['n']):
            a0 = t / LOOP * turns * math.tau + m * math.tau / o['n']
            if 'layer' in o:
                L = o['layer']; life = sum(L['life']) / 2; NN = max(1, int(L['rate'] * life))
                for i in range(NN): gen = random.Random(oi * 77 + m * 31 + i * 13); a = (i + .5) / NN * life; part(L, gen, a, life, at(a0 - a / LOOP * turns * math.tau))
                continue
            for j in range(44):
                a1 = a0 - math.copysign(j * .035, turns); k = 1 - j / 44; pos = at(a1)
                Q.append((pos, o['w'] * 1.7 * (.3 + .7 * k), o['w'] * 1.7 * (.3 + .7 * k), 0, 'dot', 0, hx(o['color']) ** 2.2 * 1.2 if j else np.ones(3), .42 * k * k + (.4 if j == 0 else 0), 1, .5))
    Q.sort(key=lambda q: -np.linalg.norm(q[0] - np.array([33, 26, 40])))
    for p, sx, sy, r, tx, fr, c, op, le, z in Q: sprite(buf, dep, cm, (p[0] + X0, p[1], p[2] + Z0), sx, sy, r, tx, fr, c.astype(np.float32), op, le, z)
    g = buf; hot = np.maximum(g - 1, 0); g = np.minimum(g, 1) + hot.mean(-1, keepdims=True) * .4; return Image.fromarray((np.clip(g, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8))
if __name__ == '__main__':  # py fx_comp.py sheet  |  py fx_comp.py gif A,B..
    from concurrent.futures import ProcessPoolExecutor as PP
    if sys.argv[1] == 'sheet':
        NN = sys.argv[2].split(',') if len(sys.argv) > 2 else N
        with PP(6) as ex: I = list(ex.map(frame, NN, [14] * len(NN)))
        w = 6
        for q in range(0, len(NN), 18):
            S = Image.new('RGB', (w * 330, 3 * 330))
            for i, im in enumerate(I[q:q + 18]): S.paste(im.resize((330, 330), Image.LANCZOS), (i % w * 330, i // w * 330))
            S.save('previews/vfx_%d.png' % (q // 18 + 1))
    else:
        NN = N; w = 9; jobs = [(n, f) for f in range(24) for n in NN]
        with PP(6) as ex: I = list(ex.map(frame, *zip(*jobs)))
        sm = []
        for f in range(24):
            S = Image.new('RGB', (w * 180, -(-len(NN) // w) * 180))
            for i, im in enumerate(I[f * len(NN):(f + 1) * len(NN)]): S.paste(im.resize((180, 180), Image.LANCZOS), (i % w * 180, i // w * 180))
            sm.append(S)
        pal = sm[0].quantize(200); sm = [x.quantize(palette=pal, dither=0) for x in sm]; sm[0].save('previews/vfx.gif', save_all=True, append_images=sm[1:], duration=160, loop=0)
