# Floating glow shapes (voxel, one Neon colour each). blender -b --factory-startup --python fxkit.py -> fxkit.blend (objects FX_<Name>, about 4 studs, pivot at the centre)
import bpy, sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitlib, vox
from pro_lib import KM
from mathutils import Vector
N, C = 20, .2
x, y, z = np.meshgrid(*[np.arange(N) - N / 2 + .5] * 3, indexing='ij'); r = np.hypot(x, y); a = np.arctan2(x, y); R3 = np.sqrt(x * x + y * y + z * z); PI = math.pi
th = lambda t: np.abs(z) < t
def cap(p, q, w0, w1): p, q = np.array(p, float), np.array(q, float); d = q - p; t = np.clip(((x - p[0]) * d[0] + (y - p[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(x - p[0] - t * d[0], y - p[1] - t * d[1]) < w0 + (w1 - w0) * t
def poly(pts):
    o = np.zeros(x.shape, bool); n = len(pts)
    for i in range(n): (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % n]; o ^= ((ya > y) != (yb > y)) & (x < (xb - xa) * (y - ya) / (yb - ya + 1e-9) + xa)
    return o
arm = lambda n: np.abs(((a + PI) % (math.tau / n)) - math.tau / n / 2)
along = lambda n: (r * np.cos(arm(n)), r * np.sin(arm(n)))
five = np.abs(((a / math.tau * 5) % 1) - .5) * 2
S = {
 'Ring': (np.abs(r - 7.6) < 1.1) & th(1.1) & ~((np.abs(((a + PI) % (PI / 2)) - PI / 4) < .1)),
 'Portal': ((np.abs(r - 8.4) < .9) | ((((r / 3.2 + a / math.tau) % 1) < .34) & (r < 7.6) & (r > .8)) | (r < 1.6)) & th(1.1),
 'Diamond': (np.abs(x) + np.abs(z) < 4.6 * (1 - np.abs(y) / 9)),
 'Bolt': (poly([(1, 9), (-5, -1), (-1, -1), (-3, -9), (5, 2), (1, 2), (5, 9)])) & th(1.6),
 'Flame': ((r * 0 + np.hypot(x - 1.2 * np.sin(y * .35), z)) < np.where(y < -3, 5.4 - (y + 3) ** 2 * .07, 5.4 * np.clip((9 - y) / 12, 0, 1) ** 1.1)) & (y > -9),
 'Star': (r < 4 + 5.4 * five ** 1.5) & (np.abs(z) < 2.6 - r * .2),
 'Swirl': (((r / 3.4 + a / math.tau) % 1) < .42) & (r < 8.6) & th(1.1),
 'Leaf': (((x * x) / (4.6 * np.clip(1 - (y / 9) ** 2, .001, 1)) ** 2 < 1) & (np.abs(y) < 9) & th(1.1) & ~((np.abs(x) < .6) & (y > -5) & (y < 6))) | ((np.abs(x) < .6) & (y < -6) & th(.6)),
 'Petal': ((x / (5.4 * np.clip((y + 9) / 11, 0, 1) ** .7 + .01)) ** 2 < 1) & (y > -9) & (y < 7 - np.abs(np.abs(x) - 2.6) * .8) & (np.abs(z - (y * y) * .025 + 1) < 1.1),
 'Snow': (((along(6)[1] < 1.0) & (along(6)[0] < 9)) | ((np.abs(along(6)[1] - (along(6)[0] - 4.4) * .9) < .9) & (along(6)[0] > 4) & (along(6)[0] < 7)) | (r < 2)) & th(1.1),
 'Drop': (np.hypot(x, z) < np.where(y < -2, np.sqrt(np.clip(30 - (y + 3) ** 2, 0, 99)), 5.2 * np.clip((9 - y) / 11, 0, 1) ** 1.2)),
 'Coin': (r < 7.4) & th(1.6) & ~((np.abs(r - 5.4) < .6) & (np.abs(z) > .6)),
 'Heart': ((np.hypot(np.abs(x) - 3.4, y - 2.4) < 4.4) | ((y <= 3) & (y > -8.4) & (np.abs(x) < 7.2 * (y + 8.4) / 11))) & th(2.1),
 'Gear': (r < 7 + 2 * (np.cos(a * 8) > 0)) & (r > 3) & th(1.6),
 'Note': (np.hypot(x + 3, y + 6) < 3) & th(1.6) | (np.abs(x + .6) < .9) & (y > -6) & (y < 8) & th(1.1) | cap((-.4, 8), (5, 4), 1.2, .9) & th(1.1),
 'Feather': (((x - y * .25) / (3.2 * np.clip(1 - ((y - 1) / 8.5) ** 2, .001, 1))) ** 2 < 1) & (np.abs(y - 1) < 8.4) & th(1.1) & ~((np.abs(y - x * .7 - 3) < .6) & (x > 1.5)) | cap((-2.6, -9), (0, 0), .7, .7) & th(.7),
 'Hex': (np.abs(np.maximum(np.abs(x) * .866 + np.abs(y) * .5, np.abs(y)) - 6.4) < 1.2) & th(1.4) | (np.maximum(np.abs(x) * .866 + np.abs(y) * .5, np.abs(y)) < 2.6) & th(1.4),
 'Web': (((along(8)[1] < .8) & (r < 9)) | (np.abs(along(8)[0] - 4.4) < .7) | (np.abs(along(8)[0] - 8) < .7)) & (r < 9.4) & th(.9),
 'Bubble': ((np.abs(r - 6.8) < 1) | (np.hypot(x + 2.8, y - 2.8) < 1.5)) & th(1.1),
 'Planet': (R3 < 5) | ((np.abs(y - x * .3) < .9) & (np.hypot(x, z) > 6.4) & (np.hypot(x, z) < 9.4)),
 'Kernel': sum((np.sqrt((x - p) ** 2 + (y - q) ** 2 + (z - s) ** 2) < w).astype(int) for p, q, s, w in ((-3, 1, 1, 3.6), (3, 2, -1, 3.6), (0, -3, 0, 3.8), (3, -3, 2, 3), (-3, -3, -1, 3), (0, 5, 0, 3.2))) > 0,
 'Pumpkin': (np.hypot(x, z) < 6.6 * (.88 + .12 * np.abs(np.cos(np.arctan2(x, z) * 4))) * np.sqrt(np.clip(1 - ((y + 1) / 6) ** 2, 0, 1))) & ~((z > 2) & (((np.abs(np.abs(x) - 2.6) < 1.3) & (np.abs(y - .8) < 1.3)) | ((np.abs(x) < 3.4) & (np.abs(y + 3) < .8)))) | (np.hypot(x, z) < 1.2) & (y > 4) & (y < 8),
 'Puff': sum((np.sqrt((x - p) ** 2 + (y - q) ** 2 + (z - s) ** 2) < w).astype(int) for p, q, s, w in ((-5, -1, 0, 3.8), (0, 1, 0, 5), (5, -1, 0, 3.8), (2, -2, 2, 3.6))) > 0,
 'Shard': (np.abs(x) * 1.0 + np.abs(z) < 4 * np.clip((9 - np.abs(y)) / 6, 0, 1)) | (np.abs(x - 5) + np.abs(z) < 2.6 * np.clip((5 - np.abs(y + 3)) / 4, 0, 1)) | (np.abs(x + 5) + np.abs(z) < 2 * np.clip((4 - np.abs(y + 4)) / 3, 0, 1)),
 'Moon': (r < 8) & (np.hypot(x - 3.6, y - 1.4) > 6.6) & th(1.8),
 'Fish': (((x + 1) / 6) ** 2 + (y / 3.6) ** 2 + (z / 2.4) ** 2 < 1) & ~((np.hypot(x + 4, y - .8) < .9) & (np.abs(z) > .8)) | (x > 3.4) & (x < 8.6) & (np.abs(y) < (x - 3) * .9) & th(.9) & ~((x > 7) & (np.abs(y) < 1.6)),
 'Candy': (R3 < 4.4) & ~(((np.arctan2(x, y) + z * .2) % 1.2 < .25) & (R3 > 3.6)) | (np.abs(x) > 4) & (np.abs(x) < 8.4) & (np.abs(y) < (np.abs(x) - 3) * .8) & th(1.1),
 'Butterfly': ((np.hypot(np.abs(x) - 4.6, y - 3) < 4) | (np.hypot(np.abs(x) - 3.6, y + 4) < 3)) & th(.9) & ~(np.hypot(np.abs(x) - 4.8, y - 3) < 1.4) | (np.abs(x) < .9) & (np.abs(y) < 6) & th(1.2),
 'Bat': (np.abs(x) < 9.4) & (y < 4 - np.abs(np.abs(x) - 5) * .5) & (y > -1.6 + np.abs(np.sin(x * .8)) * 2.2 - np.abs(x) * .08) & th(.9) | (np.hypot(x, y) < 2.4) & th(1.4) | ((np.abs(np.abs(x) - 1.4) < .7) & (y > 1) & (y < 5) & th(.9)),
 'Frame': (np.maximum(np.maximum(np.abs(x), np.abs(y)), np.abs(z)) < 6) & (((np.abs(x) > 4.4).astype(int) + (np.abs(y) > 4.4) + (np.abs(z) > 4.4)) >= 2),
 'Paw': ((np.hypot(x / 1.2, y + 3.4) < 3.8) | (np.hypot(np.abs(x) - 5.6, y - .6) < 1.9) | (np.hypot(np.abs(x) - 2.2, y - 4.4) < 1.9)) & th(1.6),
 'Wave': ((np.abs(y - 3 * np.sin(x * .55)) < 1.5) & (np.abs(x) < 9) & th(1.4)),
 'Arc': sum(((np.abs(np.hypot(x, y + 8) - q) < .9) & (np.abs(np.arctan2(x, y + 8)) < .75) & th(1)).astype(int) for q in (5, 9.5, 14)) > 0,
 'Sun': ((r < 4.6) | ((r < 9) & (r > 5.6) & (np.cos(a * 8) > .35))) & th(1.6),
 'Slash': (np.abs(np.hypot(x, y + 4) - 8 + np.abs(np.arctan2(x, y + 4)) * .9) < 1.8 - np.abs(np.arctan2(x, y + 4)) * 1.2) & (np.abs(np.arctan2(x, y + 4)) < 1.5) & th(1),
}
def mesh(name, m):
    m = np.pad(m, 2); V, F = [], []; nx = m.shape
    for n, ax in vox.dirs():
        nb = np.roll(m, [-v for v in n], (0, 1, 2)); face = m & ~nb; u_ax, v_ax = [q for q in (0, 1, 2) if q != ax]; sg = sum(n)
        for k in range(nx[ax]):
            sl = [slice(None)] * 3; sl[ax] = k; f = face[tuple(sl)].astype(np.int32)
            if not f.any(): continue
            for i, j, i2, j2, _ in vox.greedy(f):
                vs = []
                for uu, vv in ((i, j), (i2 + 1, j), (i2 + 1, j2 + 1), (i, j2 + 1)): q = [0, 0, 0]; q[ax] = k + (1 if sg > 0 else 0); q[u_ax] = uu; q[v_ax] = vv; vs.append([q[b] - nx[b] / 2 for b in range(3)])
                e1, e2 = np.subtract(vs[1], vs[0]), np.subtract(vs[3], vs[0]); b = len(V); V += [tuple(KM @ (Vector(v) * C)) for v in vs]; F.append((b, b + 1, b + 2, b + 3) if np.dot(np.cross(e1, e2), n) > 0 else (b, b + 3, b + 2, b + 1))
    me = bpy.data.meshes.new('FX_' + name); me.from_pydata(V, [], F); ob = bpy.data.objects.new('FX_' + name, me); bpy.context.scene.collection.objects.link(ob); return len(F) * 2
if __name__ == '__main__':
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    t = {n: mesh(n, m) for n, m in S.items()}; print('FXKIT', len(t), max(t.items(), key=lambda q: q[1]), sum(t.values()))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fxkit.blend'))
    SC = bpy.context.scene
    for i, o in enumerate(sorted(SC.objects, key=lambda o: o.name)): o.location = (-(i % 9) * 4.6, 0, -(i // 9) * 4.6); mt = bpy.data.materials.new('m'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.2, .7, 1, 1); o.data.materials.append(mt)
    cd = bpy.data.cameras.new('c'); c = bpy.data.objects.new('c', cd); SC.collection.objects.link(c); SC.camera = c; cd.type = 'ORTHO'; cd.ortho_scale = 42; c.location = (-15, 50, -2); c.location = (-18.4 + 10, 50, -6.9 + 14); c.rotation_euler = (Vector((-18.4, 0, -6.9)) - c.location).to_track_quat('-Z', 'Y').to_euler()
    L = bpy.data.lights.new('l', 'SUN'); L.energy = 3; l = bpy.data.objects.new('l', L); SC.collection.objects.link(l); l.rotation_euler = (math.radians(-60), 0, math.radians(20)); SC.world = bpy.data.worlds.new('w'); SC.render.engine = 'BLENDER_EEVEE'; SC.render.resolution_x, SC.render.resolution_y = 1300, 640; SC.view_settings.view_transform = 'Standard'; SC.render.filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'previews', 'fxkit.png'); bpy.ops.render.render(write_still=True)
