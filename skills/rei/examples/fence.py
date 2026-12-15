"""Rustic fence section: four posts, two continuous-looking rails, and cap blocks."""

def build(sk):
    rgb = sk.rgb
    pal = {
        'wood': rgb(145, 91, 48),
        'wood_light': rgb(176, 119, 66),
        'wood_dark': rgb(89, 57, 36),
        'iron': rgb(58, 61, 65),
    }
    d = sk.StudAsset('RusticFence', pal)

    post_xs = (-6.0, -2.0, 2.0, 6.0)
    for i, x in enumerate(post_xs):
        d.box((0.85, 0.85, 4.4), (x, 0, 2.2), col='wood' if i % 2 == 0 else 'wood_light')
        d.box((1.05, 1.05, 0.35), (x, 0, 4.48), col='wood_dark')

    for x in (-4.0, 0.0, 4.0):
        d.box((4.65, 0.5, 0.65), (x, 0, 3.25), col='wood_light')
        d.box((4.65, 0.5, 0.65), (x, 0, 1.45), col='wood')

    # Small metal nail heads protrude slightly from the front face of each post.
    for x in post_xs:
        for z in (1.45, 3.25):
            d.box((0.12, 0.08, 0.12), (x - 0.2, -0.45, z), col='iron')
            d.box((0.12, 0.08, 0.12), (x + 0.2, -0.45, z), col='iron')
    return d
