"""py make_gifs.py <preview_dir> <export_dir> <Name> <lighting.json>
Applies the place's ColorCorrection (saturation full, brightness damped, small contrast so the model pops) and
writes <Name>_preview.png (front + back) and <Name>_<anim>_<view>.gif into export_dir/preview/."""
import glob, json, os, re, sys
from PIL import Image, ImageEnhance

PREV, DST, NAME, LIGHT = sys.argv[1:5]
L = json.load(open(LIGHT))
cc = L.get("ColorCorrection", {})
SAT = 1 + cc.get("Saturation", 0)
BRI = 1 + 0.3 * cc.get("Brightness", 0)
CON = 1.08 + cc.get("Contrast", 0)
OUT = os.path.join(DST, "preview"); os.makedirs(OUT, exist_ok=True)


def grade(p):
    im = Image.open(p).convert("RGB")
    im = ImageEnhance.Brightness(im).enhance(BRI)
    im = ImageEnhance.Contrast(im).enhance(CON)
    return ImageEnhance.Color(im).enhance(SAT)


a, b = grade(os.path.join(PREV, "still_front_000.png")), grade(os.path.join(PREV, "still_back_000.png"))
s = Image.new("RGB", (a.width * 2, a.height)); s.paste(a, (0, 0)); s.paste(b, (a.width, 0))
s.save(os.path.join(OUT, f"{NAME}_preview.png"))
tags = sorted({re.sub(r"_\d{3}\.png$", "", os.path.basename(f)) for f in glob.glob(os.path.join(PREV, "*_[0-9][0-9][0-9].png"))})
for t in tags:
    if t.startswith("still_"):
        continue
    fr = [grade(f).quantize(192) for f in sorted(glob.glob(os.path.join(PREV, t + "_[0-9][0-9][0-9].png")))]
    fr[0].save(os.path.join(OUT, f"{NAME}_{t}.gif"), save_all=True, append_images=fr[1:], duration=33, loop=0)
    # contact sheet (5 evenly spaced frames) for a quick visual check
    pick = [fr[int(i * len(fr) / 5)] for i in range(5)]
    sh = Image.new("RGB", (a.width * 5, a.height))
    for k, f in enumerate(pick): sh.paste(f.convert("RGB"), (k * a.width, 0))
    sh.save(os.path.join(PREV, f"sheet_{t}.png"))
print("GIFS", sorted(os.listdir(OUT)))
