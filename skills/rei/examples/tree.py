"""Stylised broadleaf tree: layered canopy, thick trunk, and a simple root flare."""

def build(sk):
    rgb = sk.rgb
    pal = {
        'bark': rgb(112, 69, 38),
        'bark_dark': rgb(77, 48, 30),
        'leaf': rgb(52, 142, 59),
        'leaf_light': rgb(83, 174, 65),
        'leaf_shadow': rgb(35, 102, 48),
    }
    d = sk.StudAsset('OakTree', pal)

    # Root flare and trunk: the trunk reaches into the lowest canopy mass.
    d.box((3.0, 3.0, 1.0), (0, 0, 0.5), col='bark_dark')
    d.box((2.1, 2.1, 5.0), (0, 0, 3.0), col='bark')
    d.box((1.8, 1.8, 4.7), (0.1, 0, 7.2), col='bark')
    d.box((1.45, 1.45, 3.6), (-0.1, 0.05, 10.8), col='bark_dark')

    # Branches penetrate both trunk and foliage so they look structural.
    d.seg((0, -0.1, 6.5), (2.4, -0.2, 8.8), (0.75, 0.75), col='bark', taper=(0.7, 0.7))
    d.seg((0.1, 0.2, 7.2), (-2.4, 0.25, 9.0), (0.7, 0.7), col='bark_dark', taper=(0.7, 0.7))
    d.seg((0, 0.2, 8.2), (0.3, 1.8, 10.0), (0.65, 0.65), col='bark', taper=(0.65, 0.65))

    # Broad, overlapping foliage masses: irregular enough to avoid a single cube silhouette.
    d.box((8.2, 6.4, 4.0), (0, 0, 9.2), col='leaf')
    d.box((6.7, 5.6, 4.1), (0.1, 0.1, 11.7), col='leaf_light', taper=(0.9, 0.9))
    d.box((4.8, 4.3, 3.7), (-0.1, 0.15, 14.0), col='leaf')
    d.box((2.9, 2.9, 3.0), (0.1, 0.1, 16.0), col='leaf_light', taper=(0.75, 0.75))
    # A few shadow panels add depth without turning foliage into tiny noise.
    d.box((2.3, 0.25, 1.4), (2.7, -2.7, 9.0), col='leaf_shadow')
    d.box((1.8, 0.25, 1.2), (-2.4, -2.2, 11.2), col='leaf_shadow')
    d.box((1.9, 0.25, 1.1), (2.0, 2.4, 12.0), col='leaf_shadow')
    return d
