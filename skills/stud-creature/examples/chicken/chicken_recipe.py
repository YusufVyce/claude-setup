"""Blocky studded chicken (stud-creature example). Pieces = rigid parts, one bone each (see chicken_rig.py)."""
from stud_model import box, R
import stud_mult
stud_mult.apply(tint=(0.80, 0.80, 1.0))            # lavender-grey marks that read on white feathers
PIV = stud_mult.load_rig(__file__, "chicken_rig.py").PIVOTS

PALETTES = {
    "ck_white": (((252, 252, 255), (196, 198, 232)), (255, 255, 255)),
    "ck_wing":  (((246, 246, 255), (186, 188, 226)), (255, 255, 255)),
    "ck_red":   (((240, 24, 30), (160, 0, 20)), (255, 120, 100)),
    "ck_beak":  (((245, 205, 140), (212, 150, 80)), (255, 236, 190)),
    "ck_leg":   (((255, 170, 40), (215, 105, 10)), (255, 220, 140)),
    "ck_eye":   (((30, 30, 40), (10, 10, 16)), (90, 90, 110)),
}


def chicken():
    body = box((2.4, 1.9, 3.0), (0, 1.95, 0.35), "ck_white")
    body += box((2.0, 0.5, 2.4), (0, 1.0, 0.45), "ck_white")
    body += box((1.5, 0.8, 0.8), (0, 2.75, -0.85), "ck_white")
    head = box((1.5, 1.7, 1.5), (0, 3.55, -1.15), "ck_white")
    head += box((0.8, 0.55, 0.75), (0, 3.45, -2.22), "ck_beak")
    head += box((0.42, 0.6, 0.3), (0, 2.95, -2.02), "ck_red")
    head += box((0.42, 0.5, 0.5), (0, 4.6, -1.65), "ck_red")
    head += box((0.42, 0.7, 0.5), (0, 4.7, -1.15), "ck_red")
    head += box((0.42, 0.45, 0.45), (0, 4.55, -0.68), "ck_red")
    for s in (1, -1):
        head += box((0.12, 0.42, 0.36), (s * 0.78, 3.82, -1.55), "ck_eye")
    parts = {"Body": body, "Head": head}
    for name, s in (("WingL", -1), ("WingR", 1)):
        w = box((0.4, 1.25, 2.1), (s * 1.38, 2.15, 0.45), "ck_wing")
        w += box((0.36, 0.55, 1.4), (s * 1.38, 1.3, 0.7), "ck_wing")
        w += box((0.36, 0.6, 0.7), (s * 1.38, 2.35, 1.75), "ck_wing")
        parts[name] = w
    tail = box((1.5, 1.3, 0.7), (0, 3.0, 2.05), "ck_white")
    tail += box((0.9, 0.8, 0.5), (0, 3.95, 2.25), "ck_white")
    parts["Tail"] = stud_mult.turn(tail, R(pitch=20), PIV["Tail"])
    for name, s in (("LegL", -1), ("LegR", 1)):
        parts[name] = (box((0.32, 1.05, 0.32), (s * 0.55, 0.6, 0.45), "ck_leg")
                       + box((0.75, 0.16, 0.95), (s * 0.55, 0.08, 0.15), "ck_leg"))
    return parts


MODELS = {"Chicken": chicken}
JOINTS = {"Chicken": PIV}
