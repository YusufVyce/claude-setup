"""Dog rig + animations (pure python). Recipe space: studs, origin bottom centre, front = -Z, LEFT = -x.
rot deg: X pitch (+ = front up / foot forward), Y yaw, Z roll (+ swings a part at +x outward); loc (x, up, back)."""
FPS = 30
PIVOTS = {
    "Body":  (0.0, 1.3, 0.2),
    "Head":  (0.0, 2.75, -1.45),
    "EarL":  (-0.85, 3.85, -1.95),
    "EarR":  (0.85, 3.85, -1.95),
    "Tail":  (0.0, 2.55, 1.95),
    "LegFL": (-0.6, 1.35, -1.05),
    "LegFR": (0.6, 1.35, -1.05),
    "LegBL": (-0.6, 1.35, 1.35),
    "LegBR": (0.6, 1.35, 1.35),
}
PARENT = {"Body": "Root", "Head": "Body", "EarL": "Head", "EarR": "Head", "Tail": "Body",
          "LegFL": "Root", "LegFR": "Root", "LegBL": "Root", "LegBR": "Root"}


def cycle(n, step, a, b, axis=1, extra=(0, 0, 0)):
    """alternate rotation a/b on one axis every `step` frames (wag, pant...)"""
    keys, f, k = [], 0, 0
    while f <= n + 1e-6:
        v = list(extra); v[axis] += a if k % 2 == 0 else b
        keys.append((round(f, 2), tuple(v))); f += step; k += 1
    if keys[-1][0] != n:
        keys.append((n, keys[0][1]))
    return keys


ANIMS = {
    # 2 s: happy idle - panting breath, fast tail wag, head tilt to one side and back, ear twitch
    "Idle": {"frames": 60, "tracks": {
        "Body": {"rot": cycle(60, 7.5, 0, -1.5),
                 "loc": [(f, (0, 0.035 if i % 2 else 0, 0)) for i, f in enumerate(range(0, 61, 15))]},
        "Head": {"rot": [(0, (0, 0, 0)), (10, (6, 0, 0)), (18, (6, 0, -14)), (32, (6, 0, -14)), (38, (0, 0, 0)),
                         (44, (-6, 18, 0)), (52, (-6, 18, 0)), (60, (0, 0, 0))],
                 "loc": cycle(60, 3.75, 0, 0.03, axis=1)},
        "Tail": {"rot": cycle(60, 3.75, 28, -28, axis=1, extra=(10, 0, 0))},
        "EarL": {"rot": [(0, (0, 0, 0)), (20, (0, 0, 0)), (22, (0, 0, -22)), (25, (0, 0, -4)), (28, (0, 0, 0)), (60, (0, 0, 0))]},
        "EarR": {"rot": [(0, (0, 0, 0)), (46, (0, 0, 0)), (48, (0, 0, 22)), (51, (0, 0, 4)), (54, (0, 0, 0)), (60, (0, 0, 0))]},
    }},
    # 0.53 s gallop, chasing: body rocks, head low and forward locked on target, ears blown back, tail streaming
    "Run": {"frames": 16, "tracks": {
        "Root": {"loc": [(0, (0, 0.1, 0)), (4, (0, 0.55, 0)), (8, (0, 0.15, 0)), (11, (0, 0.05, 0)), (16, (0, 0.1, 0))]},
        "Body": {"rot": [(0, (8, 0, 0)), (4, (0, 0, 0)), (8, (-12, 0, 0)), (12, (-2, 0, 0)), (16, (8, 0, 0))],
                 "loc": [(0, (0, 0, 0)), (4, (0, 0, -0.1)), (8, (0, 0, 0.1)), (16, (0, 0, 0))]},
        "Head": {"rot": [(0, (-14, 0, 0)), (4, (-4, 0, 0)), (8, (-16, 0, 0)), (12, (-8, 0, 0)), (16, (-14, 0, 0))],
                 "loc": [(0, (0, -0.1, -0.2)), (4, (0, -0.05, -0.1)), (8, (0, -0.15, -0.3)), (16, (0, -0.1, -0.2))]},
        "EarL": {"rot": [(0, (-55, 0, -20)), (4, (-35, 0, -10)), (8, (-60, 0, -25)), (12, (-40, 0, -12)), (16, (-55, 0, -20))]},
        "EarR": {"rot": [(0, (-55, 0, 20)), (4, (-35, 0, 10)), (8, (-60, 0, 25)), (12, (-40, 0, 12)), (16, (-55, 0, 20))]},
        "Tail": {"rot": [(0, (45, 14, 0)), (4, (32, -14, 0)), (8, (50, 14, 0)), (12, (32, -14, 0)), (16, (45, 14, 0))]},
        # rotary gallop: fronts reach together (slightly offset), backs push off half a cycle later
        "LegFL": {"rot": [(0, (-45, 0, 0)), (4, (-10, 0, 0)), (8, (55, 0, 0)), (12, (20, 0, 0)), (16, (-45, 0, 0))]},
        "LegFR": {"rot": [(0, (-30, 0, 0)), (5, (5, 0, 0)), (9, (60, 0, 0)), (13, (10, 0, 0)), (16, (-30, 0, 0))]},
        "LegBL": {"rot": [(0, (50, 0, 0)), (4, (10, 0, 0)), (8, (-50, 0, 0)), (12, (-15, 0, 0)), (16, (50, 0, 0))]},
        "LegBR": {"rot": [(0, (40, 0, 0)), (5, (-5, 0, 0)), (9, (-55, 0, 0)), (13, (0, 0, 0)), (16, (40, 0, 0))]},
    }},
}
VIEWS = {"Idle": ["front"], "Run": ["side", "head"]}
CAM_DIST = 1.75
