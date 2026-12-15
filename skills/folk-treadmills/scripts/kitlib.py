# Speed-game treadmill kit helpers (palette + primitives). Roblox space (X east, Y up, Z south, 1 unit = 1 stud), origin = bottom centre, front = -Z.
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bmesh
from mathutils import Vector, Matrix
import forest_props as G
from pro_lib import Palette, box, cyl, tube, hull, ngon_prism, rock, clamp, lerp, nz

import pro_lib; pro_lib.NCOL, pro_lib.CW = 32, 16  # room for more ramps (bodies use baked atlases)
G.PAL = Palette({
    'wood':   ('#2e1a0e', '#7a4a26', '#c89460'),
    'iron':   ('#20242c', '#5c6672', '#c4ced8'),
    'leaf':   ('#123a16', '#3a8a34', '#a4dc5c'),
    'stone':  ('#2a2a30', '#6c6c74', '#c0bfc4'),
    'pink':   ('#7a1a50', '#e4589c', '#ffc0dc'),
    'cream':  ('#8e8070', '#e8dcc8', '#ffffff'),
    'aqua':   ('#06404e', '#1e9cae', '#98f0ec'),
    'ice':    ('#24507e', '#6cb4e4', '#dcf4ff'),
    'navy':   ('#080e28', '#1e3470', '#5c7cc8'),
    'gold':   ('#7a3a06', '#e09a1e', '#fff0a0'),
    'purple': ('#1a0c36', '#5e30a4', '#b48cf0'),
    'red':    ('#3c0610', '#c0242e', '#ff8a7a'),
    'black':  ('#08080c', '#24252e', '#565a68'),
    'sand':   ('#7a5a34', '#d8b47c', '#fff0cc'),
    'orange': ('#7a2606', '#f07c1c', '#ffd08c'),
    'lime':   ('#2a5a0c', '#84d03a', '#e0ff9c'),
})
G.MATS.clear()
G.GLOW.clear(); G.GLOW.update({'cyan': '#3ce0ff', 'lime': '#8cff3c', 'mag': '#ff4cc0', 'lava': '#ff4418', 'gold': '#ffc83c', 'violet': '#9a5cff', 'white': '#fff6e0'})
G.GLOW_E.clear(); G.GLOW_E.update({k: 1.4 for k in G.GLOW})
Prop, S, at = G.Prop, G.S, G.at
PAL = G.PAL

# ------------------------------------------------------------------ helpers
def V(*a): return Vector(a)
def B(P, size, loc, col, bev=.06, rot=(0, 0, 0), base=.55, up=.25, jit=.03, seed=0):
    P.add(at(box(size, bev), loc, rot), S(col, base=base, up=up, jit=jit, seed=seed))
def CY(P, r, h, loc, col, sides=8, bev=0.0, rot=(0, 0, 0), r2=None, base=.55, up=.25):
    P.add(at(cyl(r, h, sides, bev, r2), loc, rot), S(col, base=base, up=up, jit=0))
def T(P, pts, r, col, sides=6, base=.55, up=.2, cap=True):
    P.add(tube(pts, r, sides, cap, cap), S(col, base=base, up=up, jit=0), smooth=True)

class Sub:
    """a reusable sub-assembly (book, pencil ...) emitted into props with a chain of rotations then a translation"""
    def __init__(self): self.items = []
    def add(self, bm, sh, smooth=False): self.items.append((bm, sh, smooth))
    def gadd(self, bm, key): self.items.append((bm, key, 'glow'))
    def emit(self, P, loc=(0, 0, 0), rots=()):
        for bm, sh, sm in self.items:
            b2 = bm.copy()
            for r in rots: at(b2, (0, 0, 0), r)
            at(b2, loc)
            if sm == 'glow': P.gadd(b2, sh)
            else: P.add(b2, sh, sm)

def lathe(prof, sides=12, closed=False, rot0=0.0):
    """revolve [(r, y)] round Y. closed=True joins the last profile point back to the first"""
    bm = bmesh.new(); rings = []
    for r, y in prof:
        if r < 1e-4: rings.append([bm.verts.new((0, y, 0))])
        else: rings.append([bm.verts.new((math.cos(rot0 + a * math.tau / sides) * r, y, math.sin(rot0 + a * math.tau / sides) * r)) for a in range(sides)])
    pairs = list(zip(rings, rings[1:])) + ([(rings[-1], rings[0])] if closed else [])
    for A, Bb in pairs:
        for a in range(sides):
            b = (a + 1) % sides
            if len(A) == 1 and len(Bb) == 1: break
            try:
                if len(A) == 1: bm.faces.new((A[0], Bb[a], Bb[b]))
                elif len(Bb) == 1: bm.faces.new((A[a], A[b], Bb[0]))
                else: bm.faces.new((A[a], A[b], Bb[b], Bb[a]))
            except ValueError: pass
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    return bm

def prism_x(poly_zy, x0, x1):
    """profile in the Z-Y plane [(z, y)], extruded along X"""
    bm = ngon_prism([(z, y) for z, y in poly_zy], x0, x1)
    for v in bm.verts: v.co = Vector((v.co.y, v.co.z, v.co.x))
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    return bm

def ring_tube(c, R, r, n=16, sides=6, axis='Y'):
    pts = []
    for k in range(n + 1):
        a = k * math.tau / n
        if axis == 'Y': pts.append(c + V(math.cos(a) * R, 0, math.sin(a) * R))
        elif axis == 'X': pts.append(c + V(0, math.cos(a) * R, math.sin(a) * R))
        else: pts.append(c + V(math.cos(a) * R, math.sin(a) * R, 0))
    return tube(pts, r, sides, False, False)

def SF(fn, up=.22):
    """per-face colour from fn(centre, normal) -> (ramp, value)"""
    def f(face):
        c = face.calc_center_median(); col, v = fn(c, face.normal)
        return [(PAL.u(col), clamp(v + up * face.normal.y, .04, .96))] * len(face.loops)
    return f

def coil(P, a, b, R, r, turns, col, sides=5, per=10):
    """helix spring from a to b"""
    a, b = V(*a), V(*b); ax = (b - a); L = ax.length; ax.normalize()
    up = V(0, 1, 0) if abs(ax.y) < .9 else V(1, 0, 0)
    n1 = ax.cross(up).normalized(); n2 = ax.cross(n1)
    n = int(turns * per); pts = []
    for k in range(n + 1):
        t = k / n; ang = t * turns * math.tau
        pts.append(a + ax * (t * L) + (n1 * math.cos(ang) + n2 * math.sin(ang)) * R)
    T(P, pts, r, col, sides, base=.62)

