"""Chicken rig + animations (pure python, read by the recipe AND by Blender).
Recipe space: studs, origin bottom centre, front = -Z, creature's LEFT = -x.
Track units: rot in degrees (X pitch: + = front up / foot forward; Y yaw; Z roll: + swings a part at +x outward),
loc (x, up, back) in studs. Frames at FPS; first and last key equal -> seamless loop."""
FPS = 30
PIVOTS = {
    "Body":  (0.0, 1.05, 0.35),
    "Head":  (0.0, 2.75, -0.85),
    "WingL": (-1.25, 2.75, -0.35),
    "WingR": (1.25, 2.75, -0.35),
    "Tail":  (0.0, 2.55, 1.75),
    "LegL":  (-0.55, 1.1, 0.45),
    "LegR":  (0.55, 1.1, 0.45),
}
PARENT = {"Body": "Root", "Head": "Body", "WingL": "Body", "WingR": "Body", "Tail": "Body",
          "LegL": "Root", "LegR": "Root"}


def flap(n, step, open_deg, closed_deg, side):
    """wing flap keys every `step` frames; side +1 for a wing at +x, -1 at -x"""
    keys, f, up = [], 0, True
    while f <= n:
        keys.append((f, (0 if up else -10, 0, side * (open_deg if up else closed_deg))))
        f += step; up = not up
    return keys


ANIMS = {
    # 2 s: breathing, look left / right, two quick pecks, tail flick, wing ruffle
    "Idle": {"frames": 60, "tracks": {
        "Body": {"rot": [(0, (0, 0, 0)), (15, (-2, 0, 0)), (30, (0, 0, 0)), (45, (-2, 0, 0)), (60, (0, 0, 0))],
                 "loc": [(0, (0, 0, 0)), (15, (0, 0.04, 0)), (30, (0, 0, 0)), (45, (0, 0.04, 0)), (60, (0, 0, 0))]},
        "Head": {"rot": [(0, (0, 0, 0)), (8, (4, 22, 4)), (18, (4, 22, 4)), (24, (0, 0, 0)),
                         (28, (-32, 0, 0)), (31, (-8, 0, 0)), (34, (-30, 0, 0)), (38, (0, 0, 0)),
                         (44, (4, -24, -4)), (54, (4, -24, -4)), (60, (0, 0, 0))],
                 "loc": [(0, (0, 0, 0)), (28, (0, -0.05, -0.12)), (31, (0, 0, -0.04)), (34, (0, -0.05, -0.12)),
                         (38, (0, 0, 0)), (60, (0, 0, 0))]},
        "Tail": {"rot": [(0, (0, 0, 0)), (10, (0, 0, 0)), (13, (0, 10, 0)), (16, (0, -10, 0)), (19, (0, 6, 0)),
                         (23, (0, 0, 0)), (60, (0, 0, 0))]},
        "WingR": {"rot": [(0, (0, 0, 0)), (40, (0, 0, 0)), (43, (0, 0, 18)), (46, (0, 0, 2)), (49, (0, 0, 14)),
                          (53, (0, 0, 0)), (60, (0, 0, 0))]},
        "WingL": {"rot": [(0, (0, 0, 0)), (40, (0, 0, 0)), (43, (0, 0, -18)), (46, (0, 0, -2)), (49, (0, 0, -14)),
                          (53, (0, 0, 0)), (60, (0, 0, 0))]},
    }},
    # 0.67 s, two steps: chasing - leaned forward, neck lunging with snapping pecks, frantic flaps, bouncing gait
    "Run": {"frames": 20, "tracks": {
        "Root": {"loc": [(0, (0, 0, 0)), (3, (0, 0.35, 0)), (5, (0, 0.4, 0)), (8, (0, 0.15, 0)), (10, (0, 0, 0)),
                         (13, (0, 0.35, 0)), (15, (0, 0.4, 0)), (18, (0, 0.15, 0)), (20, (0, 0, 0))]},
        "Body": {"rot": [(0, (-22, 0, 6)), (5, (-18, 0, 0)), (10, (-22, 0, -6)), (15, (-18, 0, 0)), (20, (-22, 0, 6))]},
        "Head": {"rot": [(0, (14, 0, -4)), (3, (-6, 0, 0)), (5, (10, 0, 0)), (10, (14, 0, 4)), (13, (-6, 0, 0)),
                         (15, (10, 0, 0)), (20, (14, 0, -4))],
                 "loc": [(0, (0, 0, -0.12)), (3, (0, -0.08, -0.45)), (5, (0, 0, -0.2)), (10, (0, 0, -0.12)),
                         (13, (0, -0.08, -0.45)), (15, (0, 0, -0.2)), (20, (0, 0, -0.12))]},
        "WingR": {"rot": flap(20, 2.5, 75, 20, +1)},
        "WingL": {"rot": flap(20, 2.5, 75, 20, -1)},
        "Tail": {"rot": [(0, (20, 8, 0)), (5, (28, 0, 0)), (10, (20, -8, 0)), (15, (28, 0, 0)), (20, (20, 8, 0))]},
        "LegR": {"rot": [(0, (55, 0, 0)), (5, (5, 0, 0)), (10, (-50, 0, 0)), (15, (10, 0, 0)), (20, (55, 0, 0))]},
        "LegL": {"rot": [(0, (-50, 0, 0)), (5, (10, 0, 0)), (10, (55, 0, 0)), (15, (5, 0, 0)), (20, (-50, 0, 0))]},
    }},
}
VIEWS = {"Idle": ["front"], "Run": ["side", "head"]}
