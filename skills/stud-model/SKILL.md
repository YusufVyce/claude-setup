---
name: stud-model
description: Bake chunky studded block models (boxes with top->bottom colour gradient, soft rim, dark edge line and L-shaped stud marks) from a Python recipe into an FBX + PNG atlas with headless Blender. Backend for stud-creature; use stud-creature for rigged/animated animals.
---

# stud-model

Rebuilt locally (2026-12-09) to the interface stud-creature expects; the original skill was not available.

```
py "%USERPROFILE%/.claude/skills/stud-model/scripts/stud_model.py" <recipe.py> --out <dir> [--stud stud_rgba.png] [--only Name] [--pps 40]
```

- Recipe: `from stud_model import box, R`; `PALETTES = {key: ((top, bottom), rim)}` (0..255 RGB);
  `MODELS = {Name: fn}` where `fn()` returns `{piece: faces}` and faces are sums of `box(size, center, pal)`.
- Recipe space: studs, origin bottom centre, +y up, front = -z, LEFT = -x. `R(pitch, yaw, roll)` in degrees.
- Output: `<dir>/<Name>.png` atlas and `<dir>/<Name>.fbx` with one mesh per piece named `<Name>_<piece>`.
- `fruits.bake_region` is the per-face baker; stud-creature's `stud_mult.apply()` patches it for multiply marks.
- Stud tile = 3.2 studs (4x4 marks), resampled to `3.2 * pps` px.
