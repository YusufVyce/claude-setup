# Native voxel design library. Everything is painted on a cell grid with exact X mirror (coordinates use |x|), so patterns are
# calculated, not sampled: brick courses with recessed joints, shingle scales, rivet pitch, ring courses, Bayer dithering.
# Space: cells; +Y up, front = -Z (Roblox); x mirrored about 0. Slot = palette column * 8 + value step (0-5) + 1; glow = 2000 + i.
import numpy as np, math
import vox
class VG:
    def __init__(s, hw, h, z0, z1, names, glows):
        s.hw, s.h, s.z0, s.z1 = hw, h, z0, z1; s.names = list(names); s.glows = list(glows)
        s.m = np.zeros((2 * hw, h, z1 - z0), np.int32)
        x = np.arange(2 * hw) - hw + .5; s.X0, s.Y, s.Z = np.meshgrid(x, np.arange(h) + .5, np.arange(z0, z1) + .5, indexing='ij'); s.X = np.abs(s.X0)
    def slot(s, c):
        """'gold3' = column gold value 3; '*lava' = glow"""
        if isinstance(c, (int, np.integer)): return int(c)
        if c.startswith('*'): return 2000 + s.glows.index(c[1:])
        return s.names.index(c[:-1]) * 8 + int(c[-1]) + 1
    def put(s, mask, c): s.m[mask] = s.slot(c); return mask
    def add(s, mask, c): k = mask & (s.m == 0); s.m[k] = s.slot(c); return k
    def re(s, mask, c): k = mask & (s.m > 0); s.m[k] = s.slot(c); return k
    def cut(s, mask): s.m[mask] = 0
    # ---- shapes (masks)
    def box(s, x0, x1, y0, y1, z0, z1): return (s.X >= x0) & (s.X < x1) & (s.Y >= y0) & (s.Y < y1) & (s.Z >= z0) & (s.Z < z1)
    def sup(s, c, r, p=4.0): return (np.abs((s.X - c[0]) / r[0]) ** p + np.abs((s.Y - c[1]) / r[1]) ** p + np.abs((s.Z - c[2]) / r[2]) ** p) <= 1
    def octy(s, cx, cz, r, y0, y1):
        dx, dz = np.abs(s.X - cx), np.abs(s.Z - cz); return (np.maximum(np.maximum(dx, dz), (dx + dz) * .7071) < r) & (s.Y >= y0) & (s.Y < y1)
    def rad(s, cx=0, cz=0): return np.hypot(s.X - cx, s.Z - cz)
    def tube(s, pts, r0, r1, body, ridge=None, pitch=4, up=None):
        """curved tapered horn; ridge = slot of the raised rings every `pitch` cells"""
        P = np.array(pts, float); seg = []
        for i in range(60):
            t = i / 59; seg.append((1 - t) ** 2 * P[0] + 2 * t * (1 - t) * P[1] + t * t * P[2])
        seg = np.array(seg); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(seg, axis=0), axis=1))]
        last = -9
        for q, l in zip(seg, L):                          # stamped octagonal blocks on whole cells, radius in half-cell steps: clean courses
            if l - last < min(pitch * .5, max(1.2, (r0 + (r1 - r0) * l / L[-1]) * 1.3)) and l < L[-1]: continue
            last = l; f = l / L[-1]; n_ = getattr(s, '_n', 0); s._n = n_ + 1; ring = ridge is not None and n_ % 2 == 0 and f < .9; r = max(1, round(r0 + (r1 - r0) * f)) + (0 if ring else -.0); c_ = 0; c = np.round(q); R = int(r) + 2
            ix = np.s_[:, max(0, int(c[1] - R)):int(c[1] + R) + 2, max(0, int(c[2] - s.z0 - R)):int(c[2] - s.z0 + R) + 2]
            dx, dy, dz = np.abs(s.X[ix] - c[0]), np.abs(s.Y[ix] - c[1]), np.abs(s.Z[ix] - c[2]); k = (np.maximum(dx, np.maximum(dy, dz)) <= r) & ((dx <= r - 1) | (dy <= r - 1)) & ((dx <= r - 1) | (dz <= r - 1)) & ((dy <= r - 1) | (dz <= r - 1)) if r > 2 else (np.maximum(dx, np.maximum(dy, dz)) <= r)
            col = ridge if ring else (body if isinstance(body, str) else body[min(len(body) - 1, int(f * len(body)))]); sub = s.m[ix]; sub[k] = s.slot(col)
    # ---- surface + patterns
    def shell(s, mask=None):
        o = s.m > 0; p = np.pad(o, 1); inner = p[2:, 1:-1, 1:-1] & p[:-2, 1:-1, 1:-1] & p[1:-1, 2:, 1:-1] & p[1:-1, :-2, 1:-1] & p[1:-1, 1:-1, 2:] & p[1:-1, 1:-1, :-2]
        r = o & ~inner; return r & mask if mask is not None else r
    def facing(s):
        """0 = x face, 1 = y face, 2 = z face for shell cells (dominant exposed axis)"""
        o = s.m > 0; p = np.pad(o, 1); ex = ~p[2:, 1:-1, 1:-1] | ~p[:-2, 1:-1, 1:-1]; ez = ~p[1:-1, 1:-1, 2:] | ~p[1:-1, 1:-1, :-2]; ey = ~p[1:-1, 2:, 1:-1] | ~p[1:-1, :-2, 1:-1]
        return np.where(ex, 0, np.where(ez, 2, np.where(ey, 1, 3)))
    def along(s): return np.where(s.facing() == 0, s.Z, s.X)
    def bricks(s, mask, L=8, H=4, cols=('stone2', 'stone3', 'obsid2'), recess=True):
        """running-bond courses: joints offset half a brick per course, colour by a fixed (course, brick) hash, joints cut 1 cell deep"""
        sh = s.shell(mask); u = np.floor(s.along()).astype(int); row = np.floor(s.Y / H).astype(int); off = (row % 2) * (L // 2); b = np.floor_divide(u + off, L)
        h = (row * 7 + b * 3 + (row * b) % 5) % len(cols)
        for i, c in enumerate(cols): s.re(sh & (h == i), c)
        j = sh & (((u + off) % L == 0) | (np.floor(s.Y).astype(int) % H == 0))
        if recess: s.m[j] = 0
        return j
    def scales(s, mask, W=6, H=4, lo='scale1', mid='scale3', hi='scale4'):
        """shingles: rows offset half a scale; dark outline, rounded lower lip, light tip"""
        sh = s.shell(mask); u = np.floor(s.along()).astype(int); v = np.floor(s.Y).astype(int); row = v // H; off = (row % 2) * (W // 2); a = (u + off) % W; b = v % H
        c = np.abs(a - (W - 1) / 2); s.re(sh, mid); s.re(sh & (b == H - 1), lo); s.re(sh & (b == 0) & (c > W / 2 - 1.6), lo); s.re(sh & (c > W / 2 - .9) & (b <= 1), lo); s.re(sh & (b == 1) & (c < 1), hi)
    def rivets(s, mask, axis, pitch, phase, c, size=1):
        k = np.floor({'x': s.X, 'y': s.Y, 'z': s.Z}[axis]).astype(int); s.re(s.shell(mask) & ((k - phase) % pitch < size), c)
    def ramp(s, mask, col, y0, y1, v0, v1):
        """value by height in whole steps (banded, merges well)"""
        t = np.clip((s.Y - y0) / max(1, y1 - y0), 0, .999); st = np.floor(v0 + t * (v1 - v0 + 1)).astype(int)
        base = s.names.index(col) * 8 + 1; k = mask & (s.m > 0); s.m[k] = (base + st)[k]
    # ---- mesh: top +1, underside -1, rim light on the top row of vertical faces, contact shadow above ledges
    def mesh(s, P, MB, G, light=True, split=None):
        g = s.m; out = vox.outside(g > 0); occ = np.pad(g > 0, 1); hv = np.zeros_like(g)
        if light:
            up = ~occ[1:-1, 2:, 1:-1]; hv = np.where(up, 1, 0)
        lo = np.array([-s.hw, 0, s.z0]); gg = np.where(g > 0, g + hv * 4000, 0)
        for vs, k, n in vox.quads(gg, lo, G, out, True):
            rim = k >= 4000; k = k % 4000
            if k >= 2000: vox.emit(P.glow.setdefault(s.glows[k - 2000], MB()), vs, (.5 / 16, .5)); continue
            col, st = (k - 1) // 8 + 0, (k - 1) % 8; st += 1 if n[1] > 0 else -1 if n[1] < 0 else (1 if rim else 0)
            vox.emit(P.solid, vs, ((col + .5) / 16, float(vox.STEPS[max(0, min(5, st))])))
        return P
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
def bayer(a, b): return BAYER[np.floor(a).astype(int) % 4, np.floor(b).astype(int) % 4]
