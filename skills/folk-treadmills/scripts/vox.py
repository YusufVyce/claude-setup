# Voxel converter: any kit Prop (pro_lib MB meshes) -> greedy-meshed voxel Prop on the same palette. Surface sampling, outside
# flood fill (no hidden inner faces), one cell size per prop, 4 value steps, tops a step lighter and undersides darker.
import numpy as np, math
from collections import defaultdict
NCOL = 16
STEPS = np.array([.14, .3, .46, .62, .78, .92])
def dirs(): return [((1, 0, 0), 0), ((-1, 0, 0), 0), ((0, 1, 0), 1), ((0, -1, 0), 1), ((0, 0, 1), 2), ((0, 0, -1), 2)]
def cells_of(mb, G):
    """{(x,y,z): weighted votes {key}} where key = column * 8 + value step"""
    V = np.array(mb.V, float); pts, keys, wts = [], [], []
    for f, uv in zip(mb.F, mb.UV):
        col = min(NCOL - 1, int(uv[0][0] * NCOL)); P0 = V[f[0]]
        for i in range(1, len(f) - 1):
            a, b, c = P0, V[f[i]], V[f[i + 1]]; va, vb, vc = uv[0][1], uv[i][1], uv[i + 1][1]
            L = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); n = max(1, int(math.ceil(L / (G * .6))))
            I, J = np.meshgrid(np.arange(n + 1), np.arange(n + 1), indexing='ij'); m = I + J <= n; s = I[m] / n; t = J[m] / n
            p = a + np.outer(s, b - a) + np.outer(t, c - a); v = va + s * (vb - va) + t * (vc - va)
            nr = np.cross(b - a, c - a); ar = np.linalg.norm(nr)
            if ar > 1e-9: p = p - nr / ar * G * .12                   # sample just under the surface so faces sit on the grid
            pts.append(p); keys.append(col * 8 + np.argmin(np.abs(v[:, None] - STEPS[None]), 1)); wts.append(np.full(len(p), ar / len(p) + 1e-6))
    if not pts: return None
    return np.floor(np.concatenate(pts) / G + 1e-6).astype(int), np.concatenate(keys), np.concatenate(wts)
def build_grid(layers, G):
    """layers = [(tag, mb, priority)]. Returns grid int32 (0 empty, else tagindex * 256 + key + 1), origin cell"""
    data = [(i, cells_of(mb, G), pr) for i, (tag, mb, pr) in enumerate(layers)]; data = [d for d in data if d[1] is not None]
    lo = np.min([d[1][0].min(0) for d in data], 0); hi = np.max([d[1][0].max(0) for d in data], 0); shape = hi - lo + 1
    codes, w, cell = [], [], []
    for i, (c, k, wt), pr in data:
        c = c - lo; cell.append(c[:, 0] * shape[1] * shape[2] + c[:, 1] * shape[2] + c[:, 2]); codes.append(i * 256 + k + 1); w.append(wt * pr)
    cell, codes, w = np.concatenate(cell), np.concatenate(codes), np.concatenate(w)
    comb = cell.astype(np.int64) * 65536 + codes; u, inv = np.unique(comb, return_inverse=True); tot = np.bincount(inv, w)
    cu = u // 65536; order = np.lexsort((tot, cu)); last = np.r_[cu[order][1:] != cu[order][:-1], True]
    g = np.zeros(int(np.prod(shape)), np.int32); sel = order[last]; g[cu[sel]] = (u[sel] % 65536).astype(np.int32)
    return g.reshape(shape), lo
def outside(occ):
    o = np.pad(occ, 1); out = np.zeros_like(o); out[0] = out[-1] = True; out[:, 0] = out[:, -1] = True; out[:, :, 0] = out[:, :, -1] = True
    free = ~o
    while True:
        n = out.copy()
        n[1:] |= out[:-1]; n[:-1] |= out[1:]; n[:, 1:] |= out[:, :-1]; n[:, :-1] |= out[:, 1:]; n[:, :, 1:] |= out[:, :, :-1]; n[:, :, :-1] |= out[:, :, 1:]
        n &= free
        if (n == out).all(): return out
        out = n
def greedy(m):
    """yield (i, j, i2, j2, key) rectangles of a 2D int array"""
    U, W = m.shape
    for i in range(U):
        row = m[i]; nzc = np.flatnonzero(row)
        if not len(nzc): continue
        j = int(nzc[0])
        while j < W:
            k = m[i, j]
            if k == 0: j += 1; continue
            j2 = j
            while j2 + 1 < W and m[i, j2 + 1] == k: j2 += 1
            i2 = i
            while i2 + 1 < U and (m[i2 + 1, j:j2 + 1] == k).all(): i2 += 1
            m[i:i2 + 1, j:j2 + 1] = 0; yield i, j, i2, j2, int(k); j = j2 + 1
def quads(g, lo, G, out=None, ground=False, faced=True):
    """[(verts, code, normal)]: exposed faces (against `out`, padded outside mask, or against empty cells)"""
    occ = g > 0; free = out if out is not None else np.pad(~occ, 1, constant_values=True); res = []; nx, ny, nz = g.shape
    for n, ax in dirs():
        nb = free[1 + n[0]:1 + n[0] + nx, 1 + n[1]:1 + n[1] + ny, 1 + n[2]:1 + n[2] + nz]; key = np.where(occ & nb, g, 0)
        if ground and n == (0, -1, 0): key[:, 0, :] = 0
        u_ax, v_ax = [a for a in (0, 1, 2) if a != ax]
        for s in range(g.shape[ax]):
            sl = [slice(None)] * 3; sl[ax] = s; m = key[tuple(sl)].copy()
            if not m.any(): continue
            for i, j, i2, j2, k in greedy(m):
                pl = s + (1 if sum(n) > 0 else 0); vs = []
                for uu, vv in ((i, j), (i2 + 1, j), (i2 + 1, j2 + 1), (i, j2 + 1)):
                    c = [0, 0, 0]; c[ax] = pl; c[u_ax] = uu; c[v_ax] = vv; vs.append(tuple((lo[a] + c[a]) * (G[a] if isinstance(G, (tuple, list)) else G) for a in range(3)))
                e1, e2 = np.subtract(vs[1], vs[0]), np.subtract(vs[3], vs[0])
                if np.dot(np.cross(e1, e2), n) < 0: vs = [vs[0], vs[3], vs[2], vs[1]]
                res.append((vs, k, n))
    return res
def uv_of(key, n):
    col, st = key // 8, key % 8; st = st + (1 if n[1] > 0 else -1 if n[1] < 0 else 0); return ((col + .5) / NCOL, float(STEPS[max(0, min(len(STEPS) - 1, st))]))
def emit(mb, vs, uv):
    b = len(mb.V); mb.V.extend(vs); mb.F.append((b, b + 1, b + 2, b + 3)); mb.UV.append([uv] * 4); mb.SM.append(False)
def voxel_prop(P, G, MB, ground=True, flat=False):
    """returns P with its meshes replaced by voxels. flat = collapse value steps to 3 (fewer triangles)"""
    layers = [('solid', P.solid, 1.0)] + [(k, m, 1.6) for k, m in P.glow.items()]; layers = [l for l in layers if l[1].F]
    g, lo = build_grid(layers, G)
    if flat:
        base = g - 1; tag, k = base // 256, base % 256; st = k % 8; st = np.select([st <= 1, st <= 3], [1, 3], 4); g = np.where(g > 0, tag * 256 + (k // 8) * 8 + st + 1, 0)
    if ground and -3 <= lo[1] < 0: g = g[:, -lo[1]:, :]; lo = lo * np.array([1, 0, 1])          # nothing below the floor
    out = outside(g > 0); P.solid = MB(); P.glow = {}
    for vs, code, n in quads(g, lo, G, out, ground and lo[1] <= 0):
        tag = layers[(code - 1) // 256][0]; key = (code - 1) % 256
        if tag == 'solid': emit(P.solid, vs, uv_of(key, n))
        else: emit(P.glow.setdefault(tag, MB()), vs, (.5 / NCOL, .5))
    return P
