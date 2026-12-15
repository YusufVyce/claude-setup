# Low-triangle voxel baker. Shape = 2-cell blocks (0.6 stud), colour = 1-cell pixels (0.3 stud) baked into one atlas per model.
# Faces merge into the largest rectangles regardless of colour, so triangles depend on the silhouette only. Baked per pixel:
# facing light, ambient occlusion (5x5 window of the layer in front), convex-edge highlight, block seams. Glow = thin Neon quads.
import numpy as np, math, os
import vox
STEPS = vox.STEPS
def hexa(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
class Bake:
    def __init__(s, ramps, names, glows, B=2, PX=4):
        s.B, s.PX, s.names, s.gnames = B, PX, names, list(glows); s.lut = np.zeros((4000, 3))
        for i, n in enumerate(names):
            d, m, l = [hexa(c) for c in ramps.get(n, ('#ffffff',) * 3)]
            for k, v in enumerate(STEPS): s.lut[i * 8 + k + 1] = d + (m - d) * v * 2 if v < .5 else m + (l - m) * (v - .5) * 2
        for i, (n, c) in enumerate(glows.items()): s.lut[2000 + i] = hexa(c)
    def blocks(s, g, thr):
        B = s.B; p = [(-d) % B for d in g.shape]; assert p[0] == 0; g = np.pad(g, ((0, 0), (0, p[1]), (0, p[2]))); n = tuple(d // B for d in g.shape)
        cnt = (g > 0).reshape(n[0], B, n[1], B, n[2], B).sum((1, 3, 5)); return g, cnt >= thr
    def bake(s, g, lo, size=1024, thr=3, ground=True):
        """returns rects [(verts (cells), normal, uv px rect)], atlas image (H, W, 3), glow {name: [verts]}"""
        B = s.B; g, occ = s.blocks(g, thr)
        lab = vox.outside(occ)                                          # outside air only (padded by 1 block): sealed voids make no faces
        fine = np.kron(occ, np.ones((B, B, B), bool)); pf = np.pad(fine, 4)
        G = np.where(fine, g, 0)
        # fill solid pixels that had no paint with the nearest painted neighbour (6 passes)
        for _ in range(6):
            e = fine & (G == 0)
            if not e.any(): break
            q = np.pad(G, 1); best = np.zeros_like(G)
            for a, b in ((0, 1), (0, -1), (2, 1), (2, -1), (1, -1), (1, 1)):
                best = np.where(best == 0, np.roll(q, b, a)[1:-1, 1:-1, 1:-1], best)
            G[e] = best[e]
        rects = []; glow = {}; nx, ny, nz = occ.shape
        for n, ax in vox.dirs():
            nb = lab[1 + n[0]:1 + n[0] + nx, 1 + n[1]:1 + n[1] + ny, 1 + n[2]:1 + n[2] + nz]; face = occ & nb
            if ground and n == (0, -1, 0): face[:, 0, :] = False
            u_ax, v_ax = [a for a in (0, 1, 2) if a != ax]; sg = sum(n)
            for k in range(occ.shape[ax]):
                sl = [slice(None)] * 3; sl[ax] = k; m = face[tuple(sl)].astype(np.int32)
                if not m.any(): continue
                sol = occ[tuple(sl)]; pc = (k + 1) * B - 1 if sg > 0 else k * B                       # painted cell layer
                def layer(i): t = [slice(None)] * 3; t[ax] = i; return G[tuple(t)]
                col = layer(pc).copy()
                for d in range(1, B): col = np.where(g[tuple(slice(None) if a != ax else pc - sg * d * 0 for a in range(3))] > 0, col, np.where(layer(pc - sg * d) > 0, np.where(layer(pc) > 0, layer(pc), layer(pc - sg * d)), col))
                # a raised painted pixel deeper in the block wins when the outer pixel is empty
                deep = g[tuple(slice(None) if a != ax else pc - sg for a in range(3))]; outer = g[tuple(slice(None) if a != ax else pc for a in range(3))]; col = np.where((outer == 0) & (deep > 0), deep, col)
                t = [slice(4, -4)] * 3; t[ax] = pc + 4 + sg; front = pf[tuple(slice(None) if a != ax else pc + 4 + sg for a in range(3))].astype(float); cs = np.cumsum(np.cumsum(np.pad(front, ((1, 0), (1, 0))), 0), 1); w = 3
                U, W = col.shape; iu = np.arange(U) + 4; iw = np.arange(W) + 4; A = lambda a, b: cs[np.ix_(a, b)]
                ao = (A(iu + w, iw + w) - A(iu - w + 1, iw + w) - A(iu + w, iw - w + 1) + A(iu - w + 1, iw - w + 1)) / (2 * w - 1) ** 2
                here = pf[tuple(slice(None) if a != ax else pc + 4 for a in range(3))]; edge = np.zeros((U, W))
                c = here[4:-4, 4:-4]
                for du, dv in ((1, 0), (-1, 0), (0, 1), (0, -1)): edge = np.maximum(edge, c & ~here[4 + du:U + 4 + du, 4 + dv:W + 4 + dv])
                light = {(0, 1, 0): 1.14, (0, -1, 0): .62}.get(n, .96 if ax == 2 else .90)
                yy = None
                val = light * (1 - .62 * ao) * (1 + .16 * edge)
                if ax != 1:                                              # soft height ramp on walls, darker at the floor
                    ycells = (np.arange(g.shape[1]) + .5); ramp = .88 + .12 * np.clip(ycells / 30, 0, 1); val = val * (ramp[:, None] if u_ax == 1 else ramp[None, :])
                rgb = s.lut[np.clip(col, 0, 3999)] * val[..., None]; isg = col >= 2000; rgb[isg] = s.lut[col[isg]]; rgb = np.clip(rgb, 0, 1)
                for i, j, i2, j2, _ in vox.greedy(m):
                    vs = []; pl = k + (1 if sg > 0 else 0)
                    for uu, vv in ((i, j), (i2 + 1, j), (i2 + 1, j2 + 1), (i, j2 + 1)):
                        q = [0, 0, 0]; q[ax] = pl * B; q[u_ax] = uu * B; q[v_ax] = vv * B; vs.append(tuple(q[a] + lo[a] for a in range(3)))
                    rects.append((vs, n, rgb[i * B:(i2 + 1) * B, j * B:(j2 + 1) * B]))
                gm = np.where(np.kron(face[tuple(sl)], np.ones((B, B), bool)) & isg, col, 0).astype(np.int32)
                if gm.any():
                    for i, j, i2, j2, key in vox.greedy(gm):
                        vs = []; off = (k + (1 if sg > 0 else 0)) * B + sg * .07
                        for uu, vv in ((i, j), (i2 + 1, j), (i2 + 1, j2 + 1), (i, j2 + 1)):
                            q = [0, 0, 0]; q[ax] = off; q[u_ax] = uu; q[v_ax] = vv; vs.append(tuple(q[a] + lo[a] for a in range(3)))
                        glow.setdefault(s.gnames[key - 2000], []).append((vs, n))
        return rects, glow
    def atlas(s, rects, size=1024):
        """shelf-packs unique patterns (identical rectangles share texels); plain one-colour rects share a 2x2 chip. Returns img, [(u0, v0, du, dv)]"""
        pats = {}; keys = []
        for vs, n, c in rects:
            q = np.round(c * 36).astype(np.uint8); one = (q == q[:1, :1]).all(); k = ('c', q[0, 0].tobytes()) if one else (q.shape, q.tobytes()); keys.append(k)
            if k not in pats: pats[k] = c[:1, :1] if one else c
        for PX in (4, 3, 2, 1):
            items = sorted(pats, key=lambda k: (-min(pats[k].shape[:2]), -max(pats[k].shape[:2]))); pos = {}; x = y = h = 1; ok = True
            for k in items:
                a, b = pats[k].shape[:2]; rot = b > a; w_, h_ = (b, a) if not rot else (b, a); W, H = w_ * PX + 2, h_ * PX + 2
                if x + W > size: x = 1; y += h; h = 0
                if y + H > size or W > size: ok = False; break
                pos[k] = (x + 1, y + 1, w_ * PX, h_ * PX); x += W; h = max(h, H)
            if ok: break
        assert ok, 'atlas full'
        img = np.zeros((size, size, 3))
        for k, (x, y, w, h) in pos.items():
            t = np.repeat(np.repeat(pats[k], PX, 0), PX, 1)
            if PX >= 3:
                B = s.B * PX; r = np.arange(h)[:, None] % B; c = np.arange(w)[None] % B; seam = ((r == 0) | (c == 0)) & (w > PX) ; t = t * np.where(seam, .93, 1)[..., None]
            img[y - 1:y + h + 1, x - 1:x + w + 1] = np.pad(t, ((1, 1), (1, 1), (0, 0)), 'edge')
        return img, [pos[k] for k in keys], PX, len(pats)
