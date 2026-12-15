"""Face baker for stud-model. stud_mult.py (stud-creature) monkey-patches `bake_region`, so callers must look it up
as `fruits.bake_region` at call time, never `from fruits import bake_region`.

bake_region(reg, PPS, rim_px, stud, y_range) -> (img HxWx3 float 0..1, u0, v0)
  reg      dict: W, H (px), y0 (world y at pixel-space origin), Uy, Vy (world y change per stud along U / V),
           u0, v0 (face origin in studs, for continuous mark tiling), pal ((top, bottom), rim) as 0..255 RGB
  stud     TxTx4 float RGBA tile; one tile = T / PPS studs
  y_range  (ymin, ymax) of the whole model: the top->bottom gradient runs over it
"""
import numpy as np


def bake_region(reg, PPS, rim_px, stud, y_range):
    W, H = reg["W"], reg["H"]
    (top, bot), rim = reg["pal"]
    top, bot, rim = (np.array(c, float) / 255 for c in (top, bot, rim))
    cu = (np.arange(W) + 0.5) / PPS
    cv = (np.arange(H) + 0.5) / PPS
    y = reg["y0"] + cu[None, :] * reg["Uy"] + cv[:, None] * reg["Vy"]
    t = np.clip((y - y_range[0]) / max(1e-6, y_range[1] - y_range[0]), 0, 1)
    img = bot + (top - bot) * t[..., None]
    # distance (px) to the face border -> soft rim + thin dark edge line
    wpx, hpx = reg["w"] * PPS, reg["h"] * PPS
    du = np.minimum(np.arange(W) + 0.5, wpx - np.arange(W) - 0.5)
    dv = np.minimum(np.arange(H) + 0.5, hpx - np.arange(H) - 0.5)
    d = np.minimum(du[None, :], dv[:, None])
    rimf = (np.clip(1 - d / rim_px, 0, 1) ** 1.6 * 0.7)[..., None]
    img = img + (rim - img) * rimf
    edge = (np.clip(1.6 - d, 0, 1) * 0.55)[..., None]
    img = img + (bot * 0.45 - img) * edge
    # stud marks, plain alpha-over (stud_mult swaps this for a tinted multiply)
    T = stud.shape[0]
    su = np.floor((np.arange(W) + 0.5) + reg["u0"] * PPS).astype(int) % T
    sv = np.floor((np.arange(H) + 0.5) + reg["v0"] * PPS).astype(int) % T
    s = stud[sv[:, None], su[None, :]]
    a = s[..., 3:4]
    img = img * (1 - a) + s[..., :3] * a
    return np.clip(img, 0, 1), reg["u0"], reg["v0"]
