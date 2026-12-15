# blender -b --factory-startup --python build.py [-- only=A,B | norender] -> treadmill_set.blend: every moving part is its own mesh with
# the pivot at its hinge, parented to a root empty, with a 96-frame looping Run action. Also: textures/, belts/<Name>.png (seamless), animdata.json
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, bmesh, numpy as np
from mathutils import Vector, Euler
import ts_kit as TK
TK.fin = lambda g, name, light=True: (g, name)
BELTS = {}
_belt = TK.belt
def belt(name, a, b, seam, pat, pitch=4): BELTS[name] = (a, b, seam, pat, pitch); return _belt(name, a, b, seam, pat, pitch)
TK.belt = belt
_roller = TK.roller
def roller(g, c, rib, hub): g.roller = (c, rib, hub)                 # built as its own part
TK.roller = roller
_chassis = TK.chassis
def chassis(g, a, b, trim, *r, **k): g.theme = (a, b, trim); return _chassis(g, a, b, trim, *r, **k)
TK.chassis = chassis
FZ = lambda a: np.floor(a).astype(int)
def floaters(name, g):
    """block-level connectivity: reports pieces that touch nothing"""
    p = [(-d) % 2 for d in g.m.shape]; o = np.pad(g.m > 0, ((0, 0), (0, p[1]), (0, p[2]))); n = [d // 2 for d in o.shape]; o = o.reshape(n[0], 2, n[1], 2, n[2], 2).sum((1, 3, 5)) >= 3
    lab = np.where(o, np.arange(1, o.size + 1).reshape(o.shape), 0)
    while True:
        q = np.pad(lab, 1); m = lab.copy()
        for ax in range(3): m = np.maximum(m, np.maximum(np.roll(q, 1, ax), np.roll(q, -1, ax))[1:-1, 1:-1, 1:-1])
        m = np.where(o, m, 0)
        if (m == lab).all(): break
        lab = m
    u, c = np.unique(lab[lab > 0], return_counts=True); main = u[c.argmax()]
    for a, k in zip(u, c):
        if a != main and name not in ('Glitch', 'Singularity', 'Popcorn', 'Pipeworks', 'Volcano', 'Neon', 'Sugar', 'Phantom') and k <= 64:  # stray bits: remove
            kk = np.kron(lab == a, np.ones((2, 2, 2), bool))[:, :, :g.m.shape[2]]; g.m[kk] = 0; print('REMOVED', name, int(k)); continue
        if a != main: w = np.argwhere(lab == a).mean(0) * 2; print('FLOAT', name, int(k), 'at x %d y %d z %d' % (w[0] - g.hw, w[1], w[2] + g.z0))
def rearwall(g):
    """closes the back of the tunnel with a framed panel (only where nothing solid stands behind it)"""
    a, b, t = g.theme; o = g.m > 0; nz = o.shape[2]; first = np.where(o.any(2), np.argmax(o, 2), nz) + g.z0; X, Y = g.X[:, :, 0], g.Y[:, :, 0]
    core = (X < 22) & (Y >= 6) & (Y < 40) & (first >= -56) & (first < -20)
    if core.sum() < 120: return
    h = int(min(40, Y[core].max() + 1)); w = int(min(22, X[core].max() + 1)); zb = int(first[core].min()); zb -= zb % 2; R = (g.X < w) & (g.Y >= 6) & (g.Y < h) & (first[:, :, None] >= zb - 1) & (g.Z >= zb - 2) & ((g.Z < zb + 2) | (((g.X >= 18) | (g.Y >= 34)) & (g.Z < zb + 10)))
    R &= first[:, :, None] < -20; n = R & (g.m == 0); g.m[n] = g.slot(b if b[0] != '*' else a); f = n & ((g.X >= w - 4) | (g.Y >= h - 4) | (g.Y < 10)) & (g.Z < zb); g.m[f] = g.slot(t if t[0] != '*' else a)
    f2 = R & ((g.X >= w - 4) | (g.Y >= h - 4) | (g.Y < 10)) & (g.Z >= zb - 4) & (g.Z < zb - 2); g.m[n & (g.Z < zb) & ~f & (FZ(g.Y) % 8 < 2)] = g.slot(a)
def lids(g, parts, lo):
    """closed-eye covers, one mesh per part that carries eyes; hidden except while blinking, moves with that part"""
    out = []; full = g.m.copy()
    for p in parts: full = np.where(full > 0, full, p[1])
    for host in [None] + list(parts):
        hm = g.m if host is None else host[1]; L = np.zeros_like(g.m); n = 0
        for m, t, M in getattr(g, 'eyes', []):
            own = M & (hm > 0)
            if own.sum() < M.sum() * .2: continue
            mm = m & own.any(2)
            if host is not None and host[0][-2:] in ('_L', '_R'): mm = mm & ((g.X0[:, :, 0] > 0) == (host[0][-1] == 'R'))
            if mm.sum() < 8: continue
            d = np.pad(mm, 3); ring = np.zeros_like(d)
            for a in (-3, 3): ring |= np.roll(d, a, 0)
            ring = ring[3:-3, 3:-3] & ~m; col = full[ring][:, max(0, t - 9):t + 6]; col = col[(col > 0) & (col < 2000)]
            if not len(col): continue
            c = np.bincount(col).argmax(); k = np.arange(g.m.shape[2])[None, None]; L[mm[:, :, None] & (k > t) & (k <= t + 2)] = c; ys = np.where(mm.any(0))[0]; y0, y1 = ys.min(), ys.max(); Yi = np.arange(g.m.shape[1])[None, :, None]; ln = y0 + (y1 - y0) * .3; L[(L == c) & (np.abs(Yi - ln) < 1.1) & mm[:, :, None] & (np.arange(g.m.shape[0])[:, None, None] >= 0)] = g.slot('black0'); n += 1
        if n: out.append((('_Lids' if host is None else host[0] + '_Lids'), L, lo) + (((0, 0, 0), 'none', 0, 1, 0, 1, 3) if host is None else host[3:9] + (3,)))
    return out
import ts_more as TM
for f in ('fin', 'belt', 'roller'): setattr(TM, f, getattr(TK, f))
import vb, ts_anim
import ts_third as T3
for f in ('fin', 'belt', 'roller'): setattr(T3, f, getattr(TK, f))
ts_anim.A.update(T3.A)
import ts_v2 as V2
for f in ('fin', 'belt', 'roller'): setattr(V2, f, getattr(TK, f))
ts_anim.A.update(V2.A)
import ts_v4 as V4
for f in ('fin', 'belt', 'roller'): setattr(V4, f, getattr(TK, f))
ts_anim.A.update(V4.A)
import ts_v5 as V5, ts_props as TP, ts_v6 as V6, ts_v7 as V7
for f in ('fin', 'belt', 'roller'): setattr(V6, f, getattr(TK, f)); setattr(V7, f, getattr(TK, f))
for f in ('fin', 'belt', 'roller'): setattr(V5, f, getattr(TK, f))
ts_anim.A.update(V5.A)
try: import designs as DS
except ModuleNotFoundError as e_:
    if e_.name != 'designs': raise
    DS = None
if DS:
    for f in ('fin', 'belt', 'roller'): setattr(DS, f, getattr(TK, f))
    ts_anim.A.update(DS.A); TP.RAILS.update(getattr(DS, 'RAILS', {}))
F = TK.G
from pro_lib import clean, KM, r2b
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
only = next((a[5:].split(',') for a in ARGS if a.startswith('only=')), None)
PREV, TEX, BEL = [os.path.join(HERE, d) for d in ('previews', 'textures', 'belts')]
for d in (PREV, TEX, BEL): os.makedirs(d, exist_ok=True)
clean(); F.MATS.clear(); SC = bpy.context.scene; SC.name = 'TreadmillSet'; SC.frame_start, SC.frame_end = 1, 96; SC.render.fps = 24
KIT = bpy.data.collections.new('Kit'); SC.collection.children.link(KIT); MAP = bpy.data.collections.new('Map'); SC.collection.children.link(MAP); SUB = bpy.data.collections.new('Props'); MAP.children.link(SUB); RIG = bpy.data.collections.new('Rig'); SC.collection.children.link(RIG)
BK = vb.Bake(F.PAL.ramps, F.PAL.names, F.GLOW); BK1 = vb.Bake(F.PAL.ramps, F.PAL.names, F.GLOW, B=1); C = .3; SIZE = 1024; FZ = lambda a: np.floor(a).astype(int)
GM = {}
def glowmat(k): return F.materials()[k]
def image(name, img, folder, pack=True):
    im = bpy.data.images.new(name, img.shape[1], img.shape[0], alpha=False); px = np.ones((img.shape[0], img.shape[1], 4), np.float32); px[..., :3] = img; im.pixels.foreach_set(px.ravel()); im.filepath_raw = os.path.join(folder, name + '.png'); im.file_format = 'PNG'; im.save(); im.pack(); return im
def mat(name, im, scroll=False):
    m = bpy.data.materials.new(name + '_Mat'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Closest'; nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .15
    if scroll:
        uv = nt.nodes.new('ShaderNodeUVMap'); mp = nt.nodes.new('ShaderNodeMapping'); nt.links.new(uv.outputs[0], mp.inputs['Vector']); nt.links.new(mp.outputs[0], t.inputs['Vector'])
        l = mp.inputs['Location']; l.default_value = (0, 0, 0); l.keyframe_insert('default_value', frame=1); l.default_value = (0, scroll, 0); l.keyframe_insert('default_value', frame=97)
        for fc in curves(nt):
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    return m
def curves(idb):
    act = idb.animation_data.action
    try: return list(act.fcurves)
    except AttributeError: return [fc for ly in act.layers for st in ly.strips for cb in st.channelbags for fc in cb.fcurves]
def mesh(name, quads, uvs, material, piv=(0, 0, 0)):
    V, Fc = [], []; p = np.array(piv, float)
    for vs, n in quads: b = len(V); V += [tuple(KM @ (Vector(np.array(v) - p) * C)) for v in vs]; e1 = np.subtract(vs[1], vs[0]); e2 = np.subtract(vs[3], vs[0]); Fc.append((b, b + 1, b + 2, b + 3) if np.dot(np.cross(e1, e2), n) > 0 else (b, b + 3, b + 2, b + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc); u = me.uv_layers.new(name='UVMap')
    for q in me.polygons:
        for l in q.loop_indices: u.data[l].uv = uvs[me.loops[l].vertex_index] if uvs else (.5 / 16, .5)
    me.materials.append(material); ob = bpy.data.objects.new(name, me); KIT.objects.link(ob); me.calc_loop_triangles(); return me, len(me.loop_triangles)
def belt_tile(name):
    """seamless tile: the smallest true period of the pattern, else the best-matching length up to 96 cells"""
    a, b, seam, pat, pitch = BELTS[name]; N = 480; zi, X = np.meshgrid(np.arange(N), np.arange(-18, 18), indexing='ij'); X = np.where(X < 0, -X - 1, X); sl = lambda c: (2000 + list(F.GLOW).index(c[1:])) if c[0] == '*' else F.PAL.names.index(c[:-1]) * 8 + int(c[-1]) + 1
    g = np.full((N, 36), sl(a)); g[(zi // pitch) % 2 == 0] = sl(b); g[zi % pitch == 0] = sl(seam)
    for k, col in pat(zi, X): g[k] = sl(col)
    best = min(range(12, 145, 2), key=lambda T: ((g[:N - T] != g[T:]).mean() > 0, (g[:N - T] != g[T:]).mean(), T)); tile = g[:best]; miss = float((g[:N - best] != g[best:]).mean())
    rgb = BK.lut[tile].copy(); rgb[tile < 2000] *= 1.1; PX = 8 if best <= 96 else 6; im = np.repeat(np.repeat(np.clip(rgb, 0, 1), PX, 0), PX, 1); r = np.arange(im.shape[0])[:, None] % (2 * PX); c = np.arange(im.shape[1])[None] % (2 * PX); im = im * np.where((r == 0) | (c == 0), .94, 1)[..., None]
    return im, best, miss
STAT, POS, DATA = {}, {}, {}
ORDER = {r: i for i, r in enumerate(('Common', 'Uncommon', 'Rare', 'Epic', 'Legendary', 'Mythic', 'Secret'))}
def looks(n): n = n.replace('_Lids', '').replace('_', ''); return n in ('Head', 'HeadMid') 
def key(ob, motion, amp, speed, phase, side, pname=''):
    """96-frame loop (4 s). Speeds snap to whole cycles so the loop is seamless."""
    rest = ob.location.copy(); ob.rotation_mode = 'XYZ'; cyc = max(1, round(speed * 4 / math.tau)); spin = round(abs(amp) * 4 / 360) * (1 if amp > 0 else -1) or 1
    for f in range(1, 98, 4 if motion[:4] != 'spin' else 96):
        t = (f - 1) / 96; s = math.sin(math.tau * cyc * t + phase); r = [0, 0, 0]; dy = 0
        if motion.startswith('spin'): r['XYZ'.index(motion[4])] = spin * 360 * t * (side if motion[4] != 'X' else 1)
        elif motion.startswith('rock'): r['XYZ'.index(motion[4])] = amp * s * (side if motion[4] != 'X' else 1)
        elif motion == 'bob': dy = amp * (.5 + .5 * s)
        elif motion == 'chomp': r[0] = amp * (.5 + .5 * s)              # positive X turn (Roblox) lifts the front (-Z is back of the pivot: front is +Z) -> see sign below
        elif motion == 'flap': r[2] = amp * s * side
        elif motion == 'jitter': h = lambda n: ((math.sin((int(t * 24) + phase) * 12.9898 + n * 78.233) * 43758.5453) % 1) * 2 - 1; jx, jz, dy = amp * .3 * h(1), amp * .3 * h(2), amp * .3 * h(3)
        if looks(pname): w = math.tau * t; r[1] += 5 * math.tanh(2.2 * math.sin(w)) ; r[0] += 1.6 * math.sin(2 * w + 1)
        x, y, z = [math.radians(v) for v in r]
        if motion == 'chomp': x = -x
        R = Euler((x, y, z)).to_matrix(); ob.rotation_euler = (KM @ R @ KM.inverted()).to_euler('XYZ') if not motion.startswith('spin') else Euler([(-x, 0, 0), (0, 0, y), (0, z, 0)]['XYZ'.index(motion[4])])
        ob.location = rest + (Vector((-jx, jz, dy)) if motion == 'jitter' else Vector((0, 0, dy))); ob.keyframe_insert('rotation_euler', frame=f); ob.keyframe_insert('location', frame=f)
    ob.animation_data.action.name = ob.name + '_Run'
    for fc in curves(ob):
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        fc.modifiers.new('CYCLES')
ALL = sorted(DS.SET if DS else [(n, r, getattr(V2, n.lower(), f)) for n, r, f in TK.SET + TM.MORE + T3.THIRD], key=lambda t: ORDER[t[1]]) + ([] if DS else V4.FOURTH + V5.FIFTH + V6.SIXTH + V7.SEVENTH)
for i, (name, rar, fn) in enumerate(ALL):
    if only and name not in only: continue
    x, z = (i % 8) * 50 - 175, (i // 8) * 80 - 200; POS[name] = (x, z); g, _ = fn(); fine = TP.apply(name, g) if name in TP.RAILS else []; rearwall(g) if name in ('Cobble', 'Boxcar', 'Pipeworks', 'Arcade', 'Tidal', 'Popcorn', 'Mecha', 'Train', 'Samurai', 'Royal', 'Clockwork', 'Prism', 'Glitch', 'Singularity', 'Golem') else None; g.add(g.box(0, 26, 6, 44, -54, -50), 'black1') if name == 'Neon' else None; floaters(name, g); g.tags = getattr(g, 'tags', {}); bf = getattr(DS, name.lower() + '_belt', None) or getattr(TK, name.lower() + '_belt', None) or getattr(TM, name.lower() + '_belt', None) or getattr(T3, name.lower() + '_belt', None) or getattr(V4, name.lower() + '_belt', None) or getattr(V5, name.lower() + '_belt', None) or getattr(V6, name.lower() + '_belt', None) or getattr(V7, name.lower() + '_belt'); gb, _ = bf(); lo = (-g.hw, 0, g.z0)
    parts = []                                                      # (name, grid, lo, pivot, motion, amp, speed, phase, side, thr)
    for pn, mk, pv, mo, am, sp, ph, mir in [q for q in ts_anim.A.get(name, []) if name not in TP.RAILS or TP.keep(q)]:
        m = mk(g) & (g.m > 0)
        for sd, sfx in (((-1, '_L'), (1, '_R')) if mir else ((1, ''),)):
            mm = m & ((g.X0 > 0) == (sd > 0)) if mir else m
            if mm.sum() < 8: print('EMPTY PART', name, pn + sfx, int(mm.sum())); continue
            pgm = np.where(mm, g.m, 0); parts.append((pn + sfx, pgm, lo, (pv[0] * (sd if mir else 1), pv[1], pv[2]), mo, am, sp, ph, sd if mir else 1, 3))
        g.m[m] = 0
    parts += lids(g, parts, lo)
    rg = TK.new(20, 14, 60, 76); c, rib, hub = g.roller; q = np.hypot(rg.Y - 6, rg.Z - 68); a = np.arctan2(rg.Y - 6, rg.Z - 68); st = FZ((a + math.pi) / math.tau * 8) % 2
    rg.put((q < 5.4) & (rg.X < 17), c); rg.re((q < 5.4) & (rg.X < 17) & (st == 0) & (q > 3), rib); rg.put((q < 3) & (rg.X >= 17) & (rg.X < 19), hub); parts.append(('Roller', rg.m, (-20, 0, 60), (0, 6, 68), 'spinX', 360, 1, 0, 1, 3))
    g.cut((g.X < 18) & (g.Y >= 6) & (g.Y < 8) & (g.Z >= -32) & (g.Z < 64)); g.cut((g.X < 18) & (g.Y >= 2) & (g.Y < 12) & (g.Z >= 62) & (g.Z < 74))
    allp = [('', g.m, lo, (0, 0, 0), None, 0, 0, 0, 1, 3)] + parts; baked = [(p, *BK.bake(p[1], p[2], thr=p[9], ground=p[0] == '')) for p in allp]
    cache = {}
    for fi, (pg, fx_, fy, fz, mo) in enumerate(fine):                 # fine props: own 1-cell grid, baked once, placed on both sides
        if id(pg) not in cache: cache[id(pg)] = BK1.bake(np.pad(pg.m, ((2, 2), (0, 2), (2, 2))), (-pg.hw - 2, 0, pg.z0 - 2), thr=1, ground=fy < 12)
        fr, fgl = cache[id(pg)]
        for sd in ((1,) if fx_ <= 0 else (-1, 1)):
            flip = mo == 'mirror' and sd < 0; o_ = (sd * fx_, fy, fz); mv = lambda vs: [tuple((-v[a] if flip and a == 0 else v[a]) + o_[a] for a in range(3)) for v in vs]; fn_ = lambda n: (-n[0], n[1], n[2]) if flip else n; R2 = [(mv(vs), fn_(n), c_) for vs, n, c_ in fr]; G2 = {k_: [(mv(vs), fn_(n)) for vs, n in q] for k_, q in fgl.items()}
            if mo and mo != 'mirror': baked.append((('Prop%d_%s' % (fi + 1, 'LR'[sd > 0] if fx_ > 0 else 'C'), None, lo, (o_[0], fy + (mo[3] if len(mo) > 3 else 11 if mo[0] == 'spinX' else 0), fz), mo[0], mo[1], mo[2], fi * 1.3, sd if mo[0] in ('rockZ', 'spinZ') else 1, 1), R2, G2))
            else:
                baked[0][1].extend(R2)
                for k_, q in G2.items(): baked[0][2].setdefault(k_, []).extend(q)
    R = [r for b in baked for r in b[1]]; img, pos, px, npat = BK.atlas(R, SIZE); M = mat(name, image(name, img, TEX)); k = 0; tot = big = 0; root = bpy.data.objects.new(name + '_Root', None); root.empty_display_size = 2; root.location = r2b((x, 0, z)); RIG.objects.link(root); rows = []
    for p, rects, glow in baked:
        nm, pv = name + p[0].replace('_', ''), p[3]; Q, UV = [], []; obs = []
        for vs, n, c_ in rects:
            X_, Y_, W, H = pos[k]; k += 1; one = W <= px and H <= px; u0, u1, v0, v1 = (X_ / SIZE, (X_ + W) / SIZE, Y_ / SIZE, (Y_ + H) / SIZE) if not one else ((X_ + W / 2) / SIZE,) * 2 + ((Y_ + H / 2) / SIZE,) * 2
            Q.append((vs, n)); UV += [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]
        at = r2b((pv[0] * C, pv[1] * C, pv[2] * C))
        if Q: me, t = mesh(nm, Q, UV, M, pv); tot += t; big = max(big, t); obs.append(bpy.data.objects.new(nm, me))
        for gk, gq in glow.items(): me, t = mesh('%s_Glow_%s' % (nm, gk), gq, None, glowmat(gk), pv); tot += t; obs.append(bpy.data.objects.new(me.name, me))
        for j, ob in enumerate(obs):
            SUB.objects.link(ob); ob.parent = root; ob.location = at
            if p[4]: key(ob, p[4], p[5], p[6], p[7], p[8], p[0])
            if p[0].endswith('_Lids'): ob.hide_render = True; ob['lids'] = 1
        if p[4]: rows.append({'part': nm, 'pivot': [round(v * C, 3) for v in pv], 'motion': p[4], 'amp': p[5], 'speed': p[6], 'phase': p[7], 'side': p[8]}); rows[-1].update({'blink': True} if p[0].endswith('_Lids') else {}); rows[-1].update({'look': 5} if looks(p[0]) else {})
    # belt: one box, top face uses the seamless tile
    tile, T, miss = belt_tile(name); im = image(name + '_Belt', tile, BEL); Ls, Le = -32, 64; bm_ = mat(name + '_Belt', im, scroll=round(6 / (T * C)) or 1); X_ = 17.9
    Q = [([(-X_, 8, Ls), (-X_, 8, Le), (X_, 8, Le), (X_, 8, Ls)], (0, 1, 0)), ([(-X_, 6.1, Le), (X_, 6.1, Le), (X_, 8, Le), (-X_, 8, Le)], (0, 0, 1)), ([(-X_, 6.1, Ls), (-X_, 8, Ls), (X_, 8, Ls), (X_, 6.1, Ls)], (0, 0, -1))]; V0, V1 = 0, (Le - Ls) / T; UV = [(0, V0), (0, V1), (1, V1), (1, V0), (0, 0), (1, 0), (1, .02), (0, .02), (0, 0), (0, .02), (1, .02), (1, 0)]
    me, t = mesh(name + 'Belt', Q, UV, bm_); tot += t; ob = bpy.data.objects.new(name + 'Belt', me); SUB.objects.link(ob); ob.parent = root
    DATA[name] = {'rarity': rar, 'parts': rows, 'belt': {'tileStuds': round(T * C, 3), 'size': [round(2 * X_ * C, 2), .57, (Le - Ls) * C], 'center': [0, round((6.1 + 8) / 2 * C, 3), (Ls + Le) / 2 * C], 'image': name + '_Belt.png'}}
    STAT[name] = {'rarity': rar, 'tris': tot, 'largest_mesh': big, 'moving_parts': len(rows) + 1}; print('TM', name, rar, tot, 'parts', len(rows) + 1, 'tile', T, 'miss %.3f' % miss, flush=True)
bpy.context.view_layer.layer_collection.children['Kit'].exclude = True
if not only: json.dump(STAT, open(os.path.join(HERE, 'stats.json'), 'w'), indent=1); json.dump(DATA, open(os.path.join(HERE, 'animdata.json'), 'w'), indent=1)
g_ = bpy.data.meshes.new('Studio'); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=900); bm.to_mesh(g_); bm.free(); go = bpy.data.objects.new('Studio', g_); go.location.z = -.02; SC.collection.objects.link(go)
m = bpy.data.materials.new('Floor'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.16, .2, .28, 1); b.inputs['Roughness'].default_value = .9; g_.materials.append(m)
w = bpy.data.worlds.new('W'); SC.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .58, .75, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
def light(loc, aim, e, c, s):
    L = bpy.data.lights.new('L', 'SUN'); L.energy = e; L.color = c; L.angle = math.radians(s); ob = bpy.data.objects.new('L', L); SC.collection.objects.link(ob); ob.location = r2b(loc); ob.rotation_euler = (r2b(aim) - ob.location).to_track_quat('-Z', 'Y').to_euler()
light((50, 60, 60), (0, 0, 0), 2.2, (1, .95, .88), 3); light((-50, 40, 20), (0, 0, 0), .7, (.75, .85, 1), 6)
SC.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'treadmill_set.blend' if not only else 'part.blend'))
if 'norender' not in ARGS:
    SC.render.engine = 'BLENDER_EEVEE'; SC.eevee.taa_render_samples = 8; SC.view_settings.view_transform = 'AgX'; SC.view_settings.look = 'AgX - Medium High Contrast'; SC.view_settings.exposure = .55
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); SC.collection.objects.link(cam); SC.camera = cam; cam.data.lens = 46; SC.render.resolution_x = SC.render.resolution_y = int(os.environ.get('RES', 360)); fr = os.path.join(PREV, 'frames'); os.makedirs(fr, exist_ok=True)
    for n, (x, z) in POS.items():
        for o in SUB.objects: o.hide_render = o.parent.name != n + '_Root' or bool(o.get('lids'))
        cam.location = r2b((x + 32, 27, z + 50)); cam.rotation_euler = (r2b((x, 11.5, z - 1)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        for f in range(0, 24, int(os.environ.get('STEP', 1))): SC.frame_set(1 + f * 4); SC.render.filepath = os.path.join(fr, '%s_%02d.png' % (n, f)); bpy.ops.render.render(write_still=True)
print('BUILD_OK')
