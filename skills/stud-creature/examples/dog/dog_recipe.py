"""Blocky studded dog (stud-creature example). Shiba-ish orange coat, cream muzzle/chest/paws, floppy ears,
red collar, tongue out. Pieces = rigid parts, one bone each (see dog_rig.py)."""
from stud_model import box, R
import stud_mult
stud_mult.apply(tint=(0.72, 0.62, 0.62))           # warm brown marks on the coat
PIV = stud_mult.load_rig(__file__, "dog_rig.py").PIVOTS

PALETTES = {
    "dg_coat":   (((250, 172, 84), (212, 112, 52)), (255, 228, 196)),
    "dg_dark":   (((168, 96, 52), (118, 62, 34)), (220, 170, 130)),
    "dg_cream":  (((255, 244, 222), (232, 206, 170)), (255, 255, 245)),
    "dg_nose":   (((48, 36, 36), (18, 12, 12)), (110, 90, 90)),
    "dg_collar": (((236, 34, 48), (150, 10, 30)), (255, 130, 120)),
    "dg_tag":    (((255, 214, 40), (232, 140, 0)), (255, 250, 170)),
    "dg_tongue": (((255, 120, 150), (220, 60, 100)), (255, 200, 210)),
}


def dog():
    body = box((1.9, 1.5, 3.8), (0, 2.05, 0.2), "dg_coat")
    body += box((1.5, 0.35, 3.0), (0, 1.15, 0.3), "dg_cream")            # belly
    body += box((1.4, 1.0, 0.2), (0, 1.95, -1.75), "dg_cream")           # chest patch
    body += box((2.05, 0.4, 0.8), (0, 2.6, -1.35), "dg_collar")
    body += box((0.35, 0.35, 0.12), (0, 2.25, -1.8), "dg_tag")
    head = box((1.7, 1.6, 1.6), (0, 3.35, -2.05), "dg_coat")
    head += box((1.05, 0.75, 0.9), (0, 2.95, -3.25), "dg_cream")         # muzzle
    head += box((0.42, 0.32, 0.22), (0, 3.25, -3.72), "dg_nose")
    head += box((0.38, 0.1, 0.45), (0.15, 2.52, -3.35), "dg_tongue")
    head += box((0.38, 0.1, 0.35), (0.15, 2.4, -3.48), "dg_tongue")       # hangs down
    for s in (1, -1):
        head += box((0.3, 0.36, 0.1), (s * 0.42, 3.6, -2.88), "dg_nose")   # eyes
        head += box((0.5, 0.18, 0.08), (s * 0.42, 3.92, -2.86), "dg_dark") # brows
    parts = {"Body": body, "Head": head}
    for name, s in (("EarL", -1), ("EarR", 1)):
        e = box((0.28, 1.1, 0.75), (s * 0.99, 3.4, -1.95), "dg_dark")
        e += box((0.3, 0.3, 0.55), (s * 0.95, 3.85, -1.95), "dg_dark")
        parts[name] = e
    tail = box((0.38, 0.38, 1.3), (0, 2.55, 2.55), "dg_coat")
    tail += box((0.4, 0.4, 0.45), (0, 2.55, 3.35), "dg_cream")
    parts["Tail"] = stud_mult.turn(tail, R(pitch=-40), PIV["Tail"])     # tail up and back
    for name, s, z in (("LegFL", -1, -1.05), ("LegFR", 1, -1.05), ("LegBL", -1, 1.35), ("LegBR", 1, 1.35)):
        parts[name] = (box((0.55, 1.15, 0.55), (s * 0.6, 0.85, z), "dg_coat")
                       + box((0.62, 0.35, 0.72), (s * 0.6, 0.175, z - 0.06), "dg_cream"))
    return parts


MODELS = {"Dog": dog}
JOINTS = {"Dog": PIV}
