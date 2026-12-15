"""stud-creature: studded block creature -> rigged, animated Roblox FBX + lit previews, in one command.

    py build.py <recipe.py> <rig.py> --name Chicken --export <folder> [--stud stud.png] [--lighting lighting.json]
                [--work <dir>] [--stills] [--no-render]

1. stud texture: an RGB mark image (white background) is turned into RGBA automatically
2. stud-model bakes the recipe -> <work>/<Name>.fbx + .png (PYTHONPATH includes this folder: recipes may
   `import stud_mult` for multiply-blend marks and turn()/load_rig())
3. Blender: rig_animate.py -> <export>/<Name>.fbx, <Name>_<Anim>.fbx, <Name>.blend
4. Blender: render_preview.py with the Roblox place lighting -> PNG frames
5. make_gifs.py -> <export>/preview/*.gif + <Name>_preview.png ; sources copied to <export>/source/<Name>/
"""
import argparse, glob, json, os, shutil, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
STUD_MODEL = os.path.join(os.path.expanduser("~"), ".claude", "skills", "stud-model", "scripts", "stud_model.py")


def blender():
    for p in sorted(glob.glob(r"C:\Program Files\Blender Foundation\*\blender.exe"), reverse=True):
        return p
    return shutil.which("blender")


def prep_stud(src, dst):
    im = Image.open(src)
    if im.mode == "RGBA" and np.asarray(im)[..., 3].min() < 250:
        shutil.copy(src, dst); return
    a = np.asarray(im.convert("RGB"), float)
    lum = a.mean(2)
    lo = lum.min()
    alpha = np.clip((255 - lum) / max(1, 255 - lo), 0, 1) * 0.9
    Image.fromarray(np.dstack([a, alpha * 255]).astype(np.uint8), "RGBA").save(dst)


def run(cmd, env=None, quiet=False):
    p = subprocess.run(cmd, env=env, capture_output=True, text=True, errors="replace")
    keep = [l for l in (p.stdout + p.stderr).splitlines()
            if any(k in l for k in ("ANIM", "EXPORTED", "DONE", "Error", "Traceback", "assert", "pieces", "GIFS", "File \""))]
    if not quiet or p.returncode:
        print("\n".join(keep))
    if p.returncode or any("Traceback" in l for l in keep):
        print((p.stdout + p.stderr)[-3000:]); sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe"); ap.add_argument("rig")
    ap.add_argument("--name", required=True)
    ap.add_argument("--export", required=True)
    ap.add_argument("--stud", default=os.path.join(SKILL, "assets", "stud_L.png"))
    ap.add_argument("--lighting", default=os.path.join(SKILL, "assets", "lighting_default.json"))
    ap.add_argument("--work", default=None)
    ap.add_argument("--stills", action="store_true", help="render only the two stills (fast look)")
    ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args()
    work = os.path.abspath(a.work or os.path.join("stud_creature_work", a.name))
    os.makedirs(work, exist_ok=True)
    stud = os.path.join(work, "stud_rgba.png")
    prep_stud(a.stud, stud)

    env = dict(os.environ)
    env["PYTHONPATH"] = HERE + os.pathsep + os.path.dirname(STUD_MODEL) + os.pathsep + env.get("PYTHONPATH", "")
    run([sys.executable, STUD_MODEL, a.recipe, "--out", work, "--stud", stud, "--only", a.name], env)

    B = blender(); assert B, "Blender not found"
    run([B, "-b", "--factory-startup", "--python", os.path.join(HERE, "rig_animate.py"), "--",
         work, a.name, os.path.abspath(a.rig), os.path.abspath(a.export)])
    src_dir = os.path.join(a.export, "source", a.name); os.makedirs(src_dir, exist_ok=True)
    for f in (a.recipe, a.rig, a.lighting):
        shutil.copy(f, src_dir)
    if a.no_render:
        return
    prev = os.path.join(work, "preview")
    shutil.rmtree(prev, ignore_errors=True)
    cmd = [B, "-b", os.path.join(a.export, a.name + ".blend"), "--python", os.path.join(HERE, "render_preview.py"),
           "--", prev, os.path.abspath(a.rig), os.path.abspath(a.lighting), stud]
    run(cmd + (["stills"] if a.stills else []))
    run([sys.executable, os.path.join(HERE, "make_gifs.py"), prev, a.export, a.name, a.lighting])
    print("PREVIEW sheets:", sorted(glob.glob(os.path.join(prev, "sheet_*.png"))))
    print("OUT", os.path.abspath(a.export))


if __name__ == "__main__":
    main()
