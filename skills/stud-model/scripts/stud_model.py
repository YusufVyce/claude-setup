"""stud-model: chunky studded block models from a Python recipe -> <Name>.fbx + <Name>.png (baked atlas).

    py stud_model.py <recipe.py> --out <dir> [--stud stud_rgba.png] [--only Name] [--pps 40]

Recipe module provides:
    PALETTES = {key: ((top_rgb, bottom_rgb), rim_rgb)}          0..255
    MODELS   = {Name: fn() -> {piece: faces}}                    faces = box(...) + box(...) ...
Recipe space: studs, origin bottom centre, +y up, front = -z, creature's LEFT = -x.
Each face is (pts[4], normal, palette_key) with pts = top-left, top-right, bottom-right, bottom-left seen from
outside, so stud marks stand upright. Blender is run headless to write the FBX: one mesh per piece, named
<Name>_<piece>, recipe (x, y, z) -> blender (x, -z, y), all pieces sharing one material with the atlas.
"""
import argparse, glob, importlib.util, json, math, os, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
STUD_TILE_STUDS = 3.2   # the 4x4-mark stud tile covers 3.2 studs (one mark per 0.8 stud)


def R(pitch=0.0, yaw=0.0, roll=0.0):
    """Rotation matrix, degrees. pitch about x (+ tips the front (-z) up), yaw about y, roll about z."""
    p, y, r = (math.radians(v) for v in (pitch, yaw, roll))
    Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz


def box(size, center, pal):
    """Axis-aligned box -> 6 faces. size (sx, sy, sz), center (x, y, z) in studs."""
    s = np.array(size, float) / 2
    c = np.array(center, float)
    faces = []
    for ax in range(3):
        for sg in (1, -1):
            n = np.zeros(3); n[ax] = sg
            if ax == 1:                       # top / bottom: image-down runs toward the front on top
                V = np.array([0, 0, -1.0]) if sg > 0 else np.array([0, 0, 1.0])
            else:                             # sides: image-down = world down
                V = np.array([0, -1.0, 0])
            U = np.cross(n, V)
            fc = c + n * s
            w = abs(U) @ (s * 2)
            h = abs(V) @ (s * 2)
            p0 = fc - U * w / 2 - V * h / 2
            pts = [p0, p0 + U * w, p0 + U * w + V * h, p0 + V * h]
            faces.append((pts, n, pal))
    return faces


def load_recipe(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(path))[0], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def load_stud(path, pps):
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    T = max(4, int(round(STUD_TILE_STUDS * pps)))
    im = im.resize((T, T), Image.LANCZOS)
    return np.asarray(im, float) / 255


def bake(name, parts, palettes, stud, pps, rim_px, out):
    import fruits
    from PIL import Image
    allp = [p for faces in parts.values() for f in faces for p in f[0]]
    y_range = (min(p[1] for p in allp), max(p[1] for p in allp))
    regs = []
    for piece, faces in parts.items():
        for pts, n, pal in faces:
            p0, p1, _, p3 = (np.asarray(p, float) for p in pts)
            Uv, Vv = p1 - p0, p3 - p0
            w, h = np.linalg.norm(Uv), np.linalg.norm(Vv)
            if w < 1e-6 or h < 1e-6:
                continue
            Uu, Vu = Uv / w, Vv / h
            reg = dict(piece=piece, pts=pts, pal=palettes[pal], w=w, h=h,
                       W=max(1, math.ceil(w * pps)), H=max(1, math.ceil(h * pps)),
                       y0=p0[1], Uy=Uu[1], Vy=Vu[1], u0=float(p0 @ Uu), v0=float(p0 @ Vu))
            regs.append(reg)
    # shelf-pack, 2 px gutter
    G = 2
    area = sum((r["W"] + 2 * G) * (r["H"] + 2 * G) for r in regs)
    AW = 256
    while AW * AW < area * 1.35:
        AW *= 2
    x = y = shelf = 0
    for r in sorted(regs, key=lambda r: -r["H"]):
        if x + r["W"] + 2 * G > AW:
            x, y, shelf = 0, y + shelf, 0
        r["ax"], r["ay"] = x + G, y + G
        x += r["W"] + 2 * G
        shelf = max(shelf, r["H"] + 2 * G)
    AH = 1 << max(8, math.ceil(math.log2(y + shelf)))
    atlas = np.zeros((AH, AW, 3))
    for r in regs:
        img, _, _ = fruits.bake_region(r, pps, rim_px, stud, y_range)
        img = np.pad(img, ((G, G), (G, G), (0, 0)), mode="edge")
        atlas[r["ay"] - G:r["ay"] + r["H"] + G, r["ax"] - G:r["ax"] + r["W"] + G] = img
    png = os.path.join(out, name + ".png")
    Image.fromarray((atlas * 255).round().astype(np.uint8), "RGB").save(png)
    # geometry: per piece quads (blender winding p0, p3, p2, p1 = CCW from outside) + UVs
    geo = {}
    for r in regs:
        g = geo.setdefault(r["piece"], {"verts": [], "faces": [], "uvs": []})
        p0, p1, p2, p3 = r["pts"]
        ax, ay, wp, hp = r["ax"], r["ay"], r["w"] * pps, r["h"] * pps
        uv = {0: (ax, ay), 1: (ax + wp, ay), 2: (ax + wp, ay + hp), 3: (ax, ay + hp)}
        k = len(g["verts"])
        for i in (0, 3, 2, 1):
            p = np.asarray(r["pts"][i], float)
            g["verts"].append([p[0], -p[2], p[1]])                # recipe -> blender
            u, v = uv[i]
            g["uvs"].append([u / AW, 1 - v / AH])
        g["faces"].append([k, k + 1, k + 2, k + 3])
    print(f"pieces {len(geo)} faces {len(regs)} atlas {AW}x{AH} px")
    return png, geo


def blender():
    for p in sorted(glob.glob(r"C:\Program Files\Blender Foundation\*\blender.exe"), reverse=True):
        return p
    return shutil.which("blender")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe")
    ap.add_argument("--out", required=True)
    ap.add_argument("--stud", default=os.path.join(os.path.dirname(SKILL), "stud-creature", "assets", "stud_L_rgba.png"))
    ap.add_argument("--only", default=None)
    ap.add_argument("--pps", type=int, default=40, help="texture pixels per stud")
    ap.add_argument("--rim", type=float, default=6, help="rim width in px")
    a = ap.parse_args()
    sys.path.insert(0, HERE)
    rec = load_recipe(a.recipe)
    os.makedirs(a.out, exist_ok=True)
    stud = load_stud(a.stud, a.pps)
    names = [a.only] if a.only else list(rec.MODELS)
    B = blender(); assert B, "Blender not found"
    for name in names:
        parts = rec.MODELS[name]()
        png, geo = bake(name, parts, rec.PALETTES, stud, a.pps, a.rim, a.out)
        gj = os.path.join(a.out, name + "_geo.json")
        json.dump({"name": name, "png": png, "pieces": geo, "fbx": os.path.join(a.out, name + ".fbx")}, open(gj, "w"))
        p = subprocess.run([B, "-b", "--factory-startup", "--python", os.path.join(HERE, "write_fbx.py"), "--", gj],
                           capture_output=True, text=True, errors="replace")
        if p.returncode or "Traceback" in p.stdout + p.stderr or "EXPORTED" not in p.stdout:
            print((p.stdout + p.stderr)[-3000:]); sys.exit(1)
        print("EXPORTED", os.path.join(a.out, name + ".fbx"))


if __name__ == "__main__":
    main()
