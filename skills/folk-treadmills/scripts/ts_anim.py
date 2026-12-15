# Moving parts per treadmill: (part, mask(g), pivot cells, motion, amp, speed, phase, mirror)
# motion: spinX/spinY/spinZ (amp = deg per second at run speed 1), rockX/rockY/rockZ (amp deg), bob (amp studs), chomp (jaw opens amp deg about X),
# flap (mirrored roll about Z). mirror=True splits into _L / _R at x = 0 and mirrors the pivot (and roll / yaw directions).
import numpy as np, math
def box(x0, x1, y0, y1, z0, z1): return lambda g: (g.X >= x0) & (g.X < x1) & (g.Y >= y0) & (g.Y < y1) & (g.Z >= z0) & (g.Z < z1)
def cz(cx, cy, r, z0, z1): return lambda g: (np.hypot(g.X - cx, g.Y - cy) < r) & (g.Z >= z0) & (g.Z < z1)          # disc facing z (mirrored by |x|)
def cx_(x0, x1, cy, z, r): return lambda g: (g.X >= x0) & (g.X < x1) & (np.hypot(g.Y - cy, g.Z - z) < r)
def up(y, z1=10, x=99): return lambda g: (g.Y >= y) & (g.Z < z1) & (g.X < x) & (g.Z < z1)
def tag(n): return lambda g: g.tags[n]
def near(zs, i, x0, x1, cy, r):                                  # overlapping gears: each cell belongs to the closest axle
    def f(g):
        d = np.stack([np.abs(g.Z - z) for z in zs]); return (g.X >= x0) & (g.X < x1) & (g.Y >= 6) & (np.hypot(g.Y - cy, g.Z - zs[i]) < r) & (d.argmin(0) == i) & (g.Y >= 10 if False else True)
    return f
A = {
 'Lumber': [('Saw', tag('Saw'), (0, 58, -40), 'spinZ', 260, 1, 0, False)],
 'IronGym': [('Screen', box(0, 28, 46, 74, -60, -34), (0, 46, -42), 'rockX', 2, 5, 0, False), ('Grips', box(18, 28, 28, 34, -20, 16), (0, 30, -24), 'rockX', 1.6, 6, 0, False)],
 'Cobble': [('Lintel', up(44, -30, 30), (0, 44, -42), 'bob', .25, 7, 0, False)],
 'Boxcar': [('TopBox', up(54, -20, 40), (0, 54, -40), 'bob', .5, 6, 0, False)],
 'Bloom': [('Flower', lambda g: (np.hypot(g.X0, g.Y - 56) < 21) & (g.Z >= -38) & (g.Z < -26) & (g.Y >= 34), (0, 56, -36), 'rockZ', 14, 2.4, 0, False)] + [('Shroom%d' % (k + 1), box(14, 34, 24, 34, 48 - k * 30 - 9, 48 - k * 30 + 9), (23, 24, 48 - k * 30), 'bob', .35, 6, k * 2.1, True) for k in range(3)],
 'Mineshaft': [('Lantern%d' % (k + 1), box(12, 22, 18, 28, z - 4, z + 4), (17, 28, z), 'rockZ', 16, 3.2, k * 1.4, True) for k, z in enumerate((46, 4))],
 'Barn': [('Hay', box(0, 8, 44, 48, -40, -30), (0, 44, -34), 'bob', .3, 7, 0, False), ('SiloCap', box(28, 44, 50, 60, -52, -36), (36, 50, -44), 'bob', .4, 5, 0, True)],
 'Tire': [('Hub', cz(0, 34, 19, -48, -40), (0, 34, -45), 'spinZ', 300, 1, 0, False)] + [('Wheel%d' % (k + 1), lambda g, z=z: (g.X >= 18) & (g.X < 28) & (np.hypot(g.Y - 18, g.Z - z) < 10.2) & (g.Y >= 8), (23, 18, z), 'spinX', -220, 1, 0, True) for k, z in enumerate((54, 34, 14, -6))],
 'Sugar': [('Swirl', cz(36, 62, 9, -24, -16), (36, 62, -20), 'spinZ', 180, 1, 0, True), ('Cream', up(70, -20, 14), (0, 70, -38), 'bob', .5, 5, 0, False)],
 'Tidal': [('Pearl', lambda g: np.sqrt(g.X0 ** 2 + (g.Y - 45) ** 2 + (g.Z + 36) ** 2) < 9, (0, 45, -36), 'bob', .5, 3, 0, False)],
 'Frog': [('Head', up(36, 0), (0, 36, -56), 'chomp', 12, 4, 0, False)],
 'Burger': [('Bun', up(46, 0), (0, 46, -58), 'chomp', 14, 4, 0, False)],
 'Frost': [('Head', up(36, 10), (0, 36, -52), 'chomp', 11, 4, 0, False)],
 'Neon': [('Orb%d' % (k + 1), box(16, 30, h, h + 18, z - 7, z + 7), (23, h, z), 'bob', .6, 3, k * 2, True) for k, (z, h) in enumerate(((60, 32), (22, 40)))] + [('Orb%d_spin' % 9, lambda g: np.zeros_like(g.X, bool), (0, 0, 0), 'bob', 0, 1, 0, False)][:0],
 'Mecha': [('Head', up(44, -18, 40), (0, 44, -50), 'chomp', 8, 5, 0, False), ('Piston%d' % 1, box(26, 36, 24, 34, 52, 64), (31, 24, 58), 'bob', .9, 8, 0, True), ('Piston%d' % 2, box(26, 36, 24, 34, 14, 26), (31, 24, 20), 'bob', .9, 8, 3.14, True)],
 'Volcano': [('Smoke', up(72, 0), (0, 72, -42), 'bob', .9, 2.2, 0, False)],
 'Royal': [('Gate', lambda g: (g.X < 18) & (g.Y >= 22) & (g.Y < 40) & (np.abs(g.Z + 41) < 1.1), (0, 22, -41), 'bob', .9, 2, 0, False), ('Crown', lambda g: (np.hypot(g.X0, g.Z + 40) < 18) & (g.Y >= 56) & (g.X < 18), (0, 56, -40), 'spinY', 40, 1, 0, False)],
 'Phantom': [('Head', lambda g: (g.Y >= 36) & (g.Z < -4) & (g.X < 36) & ~((g.X >= 26) & (np.abs(g.Z + 46) < 2.5) & (g.Y >= 38) & (g.X >= 30)), (0, 36, -58), 'chomp', 10, 3.4, 0, False), ('Wing', lambda g: (g.X >= 30) & (np.abs(g.Z + 46) < 3) & (g.Y >= 38), (30, 46, -46), 'flap', 26, 5, 0, True)],
 'Shark': [('Head', up(36, 10, 34), (0, 36, -54), 'chomp', 10, 4, 0, False), ('Fin%d' % 1, box(26, 36, 12, 40, 28, 62), (30, 12, 44), 'rockX', 9, 3, 0, True), ('Fin%d' % 2, box(26, 36, 12, 40, -10, 24), (30, 12, 6), 'rockX', 9, 3, 1.6, True)],
 'Clockwork': [('Gear%d' % (k + 1), tag(('x', 23, z)), (23, 18, z), 'spinX', (-120, 120)[k % 2], 1, 0, True) for k, z in enumerate((52, 32, 12, -8))] + [('BigGear', lambda g: g.tags[('z', 34, -40)] | g.tags[('z', -34, -40)], (34, 46, -40), 'spinZ', 70, 1, 0, True), ('Roof', up(78, -20, 30), (0, 78, -42), 'bob', .15, 8, 0, False)],
 'Kraken': [('Tentacle%d' % (i + 1), tag('T%d' % i), p, 'rock' + ax, am, 2.2, i * 1.3, True) for i, (p, ax, am) in enumerate((((26, 8, -30), 'Y', 7), ((24, 8, -36), 'Y', 6), ((28, 20, -44), 'Z', 8), ((27, 8, -26), 'Y', 5)))] + [('Mantle', lambda g: (g.Y >= 36) & (g.Z < -8) & (g.X < 32) & ~g.tags['T2'], (0, 36, -56), 'chomp', 6, 3, 0, False)],
 'Phoenix': [('Wing', lambda g: (g.X >= 24) & (g.Z < -42) & (g.Z >= -52) & (g.Y >= 8), (24, 34, -46), 'flap', 20, 4, 0, True), ('Head', lambda g: (g.Y >= 56) & (g.X < 22) & (g.Z < 0) & (g.Z >= -60), (0, 56, -44), 'rockX', 5, 4, 0, False)],
 'Singularity': [('Disc', lambda g: (np.hypot(g.X0, g.Z + 40) >= 15) & (np.hypot(g.X0, g.Z + 40) < 43) & (g.Y >= 58) & (g.Y < 62) & ~((np.abs(np.hypot(g.X0, g.Y - 60) - 30) < 3) & (np.abs(g.Z + 40) < 5) & (np.abs(g.Y - 60) > 4)), (0, 60, -40), 'spinY', 60, 1, 0, False), ('Ring', lambda g: (np.abs(np.hypot(g.X0, g.Y - 60) - 30) < 4) & (np.abs(g.Z + 40) < 6) & (g.Y >= 64), (0, 60, -40), 'rockZ', 14, 1.6, 0, False),
                 ('Core', lambda g: (np.sqrt(g.X0 ** 2 + (g.Y - 60) ** 2 + (g.Z + 40) ** 2) < 20) & (g.Y >= 44), (0, 60, -40), 'bob', .4, 2, 0, False), ('Obelisk', lambda g: (g.X >= 34) & (g.Y >= 34) & (g.Z < -30) & ~((g.Y >= 58) & (g.Y < 62)), (42, 60, -45), 'bob', .9, 1.8, 0, True)] + [('Gem%d' % (k + 1), (lambda g, k=k: (g.X >= 16) & (g.X < 30) & (g.Y >= 15 + k * 3 + (k % 2)) & (g.Z >= 66 - k * 16 - 14) & (g.Z < 66 - k * 16) & (g.Y < 40 + k * 3) & (g.Z > -36)), (23, 21 + k * 3, 66 - k * 16 - 7), 'spinY', 90, 1, 0, True) for k in range(6)],
 'Prism': [('Spire', lambda g: (g.Y >= 56) & (g.X < 10) & (g.Z < -30) & (g.Z >= -52) & (np.hypot(g.X0, g.Y - 26) >= 52), (0, 78, -42), 'bob', .6, 2, 0, False), ('Shard', box(34, 50, 54, 76, -50, -34), (41, 64, -42), 'bob', 1.0, 2.2, 0, True)],
}
