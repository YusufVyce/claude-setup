"""Multiply-blend stud marks (call apply() from a recipe).
The stud-model baker overlays marks; on white / very light palettes the overlay vanishes. This patch bakes the
face without marks, then multiplies the mark in with a tint, so marks read on any colour."""
import numpy as np
import fruits as _F


def apply(tint=(0.80, 0.80, 1.0)):
    tint = np.array(tint, float)
    orig = getattr(_F, "_orig_bake_region", _F.bake_region)
    _F._orig_bake_region = orig

    def bake_region(reg, PPS, rim_px, stud, y_range):
        img, u0, v0 = orig(reg, PPS, rim_px, stud * np.array([1, 1, 1, 0.0]), y_range)
        H, W = img.shape[:2]
        T = stud.shape[0]
        su = np.floor((np.arange(W) + 0.5) + u0 * PPS).astype(int) % T
        sv = np.floor((np.arange(H) + 0.5) + v0 * PPS).astype(int) % T
        s = stud[sv[:, None], su[None, :]]
        sa = s[..., 3:4]
        return np.clip(img * (1 - sa * (1 - s[..., :3] * tint)), 0, 1), u0, v0

    _F.bake_region = bake_region


def turn(faces, Rm, pivot):
    """Rotate recipe faces (from box/loft/prism) by matrix Rm about pivot."""
    p0 = np.array(pivot, float)
    return [([p0 + Rm @ (np.asarray(p, float) - p0) for p in pts], Rm @ np.asarray(n, float), pal)
            for pts, n, pal in faces]


def load_rig(recipe_file, rig_name):
    """Import the sibling <name>_rig.py (pure python) so the recipe shares its PIVOTS."""
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(recipe_file)), rig_name)
    spec = importlib.util.spec_from_file_location("rigcfg", p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
