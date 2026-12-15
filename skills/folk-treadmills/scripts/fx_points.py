# blender -b treadmill_set.blend --python fx_points.py -> fxpoints.json : exposed surface points of every treadmill (where its VFX comes out)
# row = [x, y, z, normal 0-5 (+x -x +y -y +z -z), part ('' = body), glow 0/1]; studs, treadmill space at rest
import bpy, json, random, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
OUT = {}; NRM = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)); bpy.context.scene.frame_set(1)
b2r = lambda v: Vector((-v[0], v[2], v[1])); r2b = lambda v: Vector((-v[0], v[2], v[1]))
for root in [o for o in bpy.data.objects if o.name.endswith('_Root')]:
    name = root.name.split('_Root')[0]; rg = random.Random(name); V, F, T, NF = [], [], [], []
    for o in root.children:
        if o.type != 'MESH' or o.name.split('.')[0].endswith(('Belt', 'Roller', 'Lids')): continue
        pn = o.name.split('.')[0].split('_Glow_')[0][len(name):]; gl = '_Glow_' in o.name; off = root.matrix_world.inverted() @ o.matrix_world; b = len(V); V += [off @ v.co for v in o.data.vertices]
        for f in o.data.polygons: F.append([b + i for i in f.vertices]); T.append((pn, gl, f.area)); NF.append(f.normal.copy())
    bvh = BVHTree.FromPolygons(V, F); cand = []
    W = [t[2] * (3 if t[1] else 1) for t in T]
    for fi in rg.choices(range(len(F)), W, k=2600):
        vs = [V[i] for i in F[fi]]; u, v = rg.random(), rg.random(); p = vs[0].lerp(vs[1], u).lerp(vs[3].lerp(vs[2], u), v); n = NF[fi]; P, N = b2r(p), b2r(n); k = max(range(6), key=lambda i: N.dot(Vector(NRM[i])))
        if k == 3 or P.y < 2 or P.y < 2.2 and P.z > -8: continue
        if abs(P.x) < 5.6 and P.y < 10.6 and P.z > -17: continue                # tunnel and belt lane
        if bvh.ray_cast(p + n * .05, n, 5)[0] is not None: continue             # must face open air
        cand.append((P, k, T[fi][0], T[fi][1]))
    sel, parts = [], sorted({c[2] for c in cand})
    def take(pool, m):
        """farthest-point pick = even cover of the silhouette"""
        pool = pool[:]; r = []
        while pool and len(r) < m:
            c = max(pool[:400], key=lambda c: min([(c[0] - q[0]).length for q in r + sel] or [rg.random()])); r.append(c); pool.remove(c)
        sel.extend(r)
    for pn in parts:
        if pn: take([c for c in cand if c[2] == pn], 6)
    take([c for c in cand if c[3]], 10); take([c for c in cand if c[0].z < -7 and c[2] == ''], 44); take([c for c in cand if c[0].z >= -7 and c[2] == ''], 16)
    OUT[name] = [[round(P.x, 1), round(P.y, 1), round(P.z, 1), k, pn, int(g)] for P, k, pn, g in sel]
json.dump(OUT, open('fxpoints.json', 'w')); print('PTS_OK', len(OUT), sum(map(len, OUT.values())))
