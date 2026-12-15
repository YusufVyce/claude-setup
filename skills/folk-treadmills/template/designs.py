# New treadmills go here. With this file next to build.py only these are built (delete it to build the 84 examples).
# Cells of 0.3 stud, x mirrored, +Z = entry end, -Z = head end. Keep |x| < 18 clear above the belt.
from ts_kit import *
from ts_more import steprail, throat, E
from ts_third import bx, sup, disc, wheelx, eyes, teeth, fronteeth, base, cheeks
from ts_anim import box, cz, up, tag
from ts_v2 import ell, seg, path, front, eye, pads, torso, paw, big, disc2, Y2
A = {}

def toadstool():
    g = base('wood1', 'leaf2', 'leaf4', stud='leaf4', ro=('wood3', 'wood1', 'gold3'))
    w, h = steprail(g, 'wood2', 'leaf3', 10, 4, 24); g.re(w & (FZ(g.Y) % 6 < 2), 'wood1')
    for i, z in enumerate(range(56, -24, -20)): sup(g, 23, 20 + i * 4, z, 4, 4, 4, 'red3' if i % 2 else 'gold3', 2.6)
    cheeks(g, 'cream4', 30, 46); bx(g, 0, 30, 34, 46, -54, -26, 'cream4'); g.re(g.shell(g.box(0, 30, 6, 46, -54, -26)) & (FZ(g.X) % 6 < 2), 'cream3')
    eyes(g, 14, 40, -24, 4, 4, 'cream5')
    cap = (np.abs(g.X / 40) ** 2.4 + np.abs((g.Y - 46) / 34) ** 2.4 + np.abs((g.Z + 40) / 22) ** 2.4 <= 1) & (g.Y >= 46); g.put(cap, 'red3'); g.re(cap & (g.Y < 50), 'red2')
    for x, y in ((0, 68), (20, 58), (30, 52)): g.re(cap & (np.hypot(g.X - x, g.Y - y) < 6) & (g.Z > -40), 'cream5')
    g.tags['Cap'] = cap; throat(g, ('wood1', 'wood2'), '*lime', -28, 4); return fin(g, 'Toadstool')
def toadstool_belt(): return belt('Toadstool', 'leaf2', 'leaf2', 'leaf1', lambda z, X: [((z * 5 + X * 3) % 12 < 2, 'leaf3')] + chev(z, X, 'cream5', None, 24, 3, 9), 6)
# part, mask, hinge (cells), motion, amp, speed, phase, mirrored
A['Toadstool'] = [('Cap', tag('Cap'), (0, 46, -40), 'bob', .5, 4, 0, False)]

SET = [('Toadstool', 'Rare', toadstool)]
