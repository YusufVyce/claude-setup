"""Stylised wooden crate with corner braces and visible plank seams."""

def build(sk):
    rgb = sk.rgb
    pal = {
        'wood': rgb(154, 98, 51),
        'wood_light': rgb(190, 133, 75),
        'wood_dark': rgb(92, 57, 35),
        'iron': rgb(69, 72, 76),
    }
    d = sk.StudAsset('WoodenCrate', pal)

    # Solid core and base. Accent strips slightly overlap the core and are nudged by the checker if needed.
    d.box((4.0, 4.0, 3.8), (0, 0, 2.0), col='wood')
    d.box((4.15, 4.15, 0.45), (0, 0, 0.225), col='wood_dark')

    # Front/back plank strips. Slight projection makes each board readable in the render.
    for x in (-1.25, 0.0, 1.25):
        d.box((1.15, 0.12, 3.15), (x, -2.02, 2.25), col='wood_light' if x == 0 else 'wood')
        d.box((1.15, 0.12, 3.15), (x, 2.02, 2.25), col='wood_light' if x == 0 else 'wood')
    for y in (-1.25, 0.0, 1.25):
        d.box((0.12, 1.15, 3.15), (2.02, y, 2.25), col='wood')
        d.box((0.12, 1.15, 3.15), (-2.02, y, 2.25), col='wood_light' if y == 0 else 'wood')

    # Corner braces and upper rim.
    for x in (-2.0, 2.0):
        for y in (-2.0, 2.0):
            d.box((0.45, 0.45, 3.7), (x, y, 2.05), col='wood_dark')
    d.box((4.35, 0.35, 0.35), (0, -2.05, 3.85), col='wood_dark')
    d.box((4.35, 0.35, 0.35), (0, 2.05, 3.85), col='wood_dark')
    d.box((0.35, 4.0, 0.35), (-2.05, 0, 3.85), col='wood_dark')
    d.box((0.35, 4.0, 0.35), (2.05, 0, 3.85), col='wood_dark')

    # Simple hardware is visible but not dominant.
    for x in (-1.72, 1.72):
        for y in (-2.12, 2.12):
            d.box((0.12, 0.08, 0.12), (x, (1 if y > 0 else -1) * 2.22, 3.85), col='iron')
    return d
