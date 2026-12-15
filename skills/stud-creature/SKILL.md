---
name: stud-creature
description: Make Roblox-ready RIGGED and ANIMATED studded block creatures / animals / pets / mobs (chicken, dog, cat, pig, cow, sheep, bunny, frog, monster...) in the stud-model look - chunky boxes with baked colour gradient, rim, edge line and the user's L-shaped stud marks on every face - with a bone rig (one rigid bone per part), keyframed Idle + Run (chasing / attacking / fleeing...) or any other loops, exported as FBX (rig file + one FBX per animation for the Animation Editor) plus .blend, and preview stills/GIFs lit like the user's open Roblox place (Lighting read from Studio). Python recipe + headless Blender, no manual modelling. Use when the user asks "tavuk/köpek gibi hayvan yap", "rigli animasyonlu stud model", "idle ve run animasyonu", "insanı kovalar gibi koşsun", "bu tavuk gibi bir X yap", "aynı tarzda pet/mob", or wants a new animal/animation in the Chicken/Dog style. Static props -> stud-model; smooth organic cartoon animals -> cartoon-model-skill; R15/R6 humanoid animation -> roblox-anim-rig.
---

# stud-creature

Built on top of **stud-model** (`~/.claude/skills/stud-model`, its baker is reused unchanged). One command takes
a recipe + a rig file to a finished, checked creature:

```
py "%USERPROFILE%/.claude/skills/stud-creature/scripts/build.py" <name>_recipe.py <name>_rig.py --name <Name> ^
   --export "C:/Users/kage/Desktop/VoxelAssets/output/<Name>" --work work/<Name> [--stills] [--lighting lighting.json] [--stud stud.png]
```

Output in `--export` (only files starting with `<Name>` are replaced, others are kept):

| File | Use |
|---|---|
| `<Name>.fbx` | rig + skinned mesh, texture embedded -> Studio **3D Importer** |
| `<Name>_<Anim>.fbx` | one take each -> Animation Editor > Import > **From FBX Animation**, publish with Looping |
| `<Name>.blend` | editable scene (actions kept with fake users) |
| `preview/<Name>_preview.png`, `preview/<Name>_<Anim>_<view>.gif` | lit previews to show the user |
| `source/<Name>/` | recipe, rig, lighting used (re-runnable) |

Contact sheets for checking land in `<work>/preview/sheet_<Anim>_<view>.png` - **Read them before handing over.**

## Files

| File | Purpose |
|---|---|
| `scripts/build.py` | orchestrator: stud prep -> stud-model bake -> rig/animate -> render -> GIFs |
| `scripts/stud_mult.py` | `apply(tint)` multiply-blend stud marks (overlay vanishes on white/light palettes); `turn(faces, R, pivot)` rotate a part; `load_rig(__file__, "x_rig.py")` share PIVOTS |
| `scripts/rig_animate.py` | Blender: join pieces, one bone per piece, key `ANIMS`, export rig + per-anim FBX + .blend |
| `scripts/render_preview.py` | Blender EEVEE: Roblox-lighting mapping, studded grass ground, auto-framed camera views |
| `scripts/make_gifs.py` | ColorCorrection grade + GIFs + contact sheets |
| `luau/read_lighting.luau` | run via `execute_luau` in the user's place -> lighting.json |
| `assets/stud_L.png` | the user's stud mark (from `Desktop/VoxelAssets/output/Fruits/studTexture.png`); RGB marks are auto-converted to RGBA |
| `assets/lighting_default.json` | Lighting of the user's place (RoosyDev's Place) |
| `examples/chicken/`, `examples/dog/` | finished creatures - copy the closest one as the start point |

## Workflow

1. **Design from the closest example.** Copy `examples/<x>/` to the working folder, rename both files and the
   `load_rig(__file__, "<x>_rig.py")` line. Biped -> chicken, quadruped -> dog.
2. **Recipe** (`<name>_recipe.py`, stud-model rules): units = studs, origin = bottom centre, **front = -Z,
   creature's LEFT = -x**. One dict entry per moving part (`Body, Head, Tail, LegL...`); details that never move
   on their own (beak, eyes, comb, collar, tongue) go into the part they ride on. Make parts overlap ~0.1 stud
   at joints so rotation never opens gaps. Keep sizes chunky (marks are 0.8 stud). Palettes `((top, bottom), rim)`;
   rims soft/near-white (strong yellow rims look like outlines). Call `stud_mult.apply(tint)` - tint lavender
   `(0.8,0.8,1)` for white, warm `(0.72,0.62,0.62)` for orange/brown coats.
3. **Rig** (`<name>_rig.py`, pure python - also read by Blender, so no numpy/PIL imports):
   - `PIVOTS = {part: (x, y, z)}` joint point in recipe space (hip top, neck base, shoulder, tail root, ear top).
   - `PARENT = {part: parent}` (`Root` exists automatically; legs on Root so body bob doesn't stretch them).
   - `ANIMS = {"Idle": {"frames": 60, "tracks": {bone: {"rot": [(frame, (x, y, z) deg)], "loc": [(frame, (x, up, back))]}}}}`
     First and last key equal -> seamless loop. Untouched bones are keyed at rest automatically.
   - `VIEWS = {"Idle": ["front"], "Run": ["side", "head"]}` (also `back`); optional `CAM_DIST`, `FPS` (30).
   - **Axis signs** (every bone points up, roll 0): rot **X +** = front tips up / a leg's foot swings **forward**
     / a tail pointing up-back leans further **back**; **Y** = yaw (wag, look around); **Z +** = a part hanging at
     **+x swings outward** (use - for the -x / LEFT side). loc Y = up, loc Z **-** = forward.
4. **Fast look:** `--stills` renders only front/back stills (~20 s). Read `preview/<Name>_preview.png`, fix shape
   / colours. Then the full run (renders every frame, ~1-3 min) and Read the contact sheets: check feet don't
   sink, tail/ears move the intended direction, no gaps at joints.
5. **Hand over**: send the preview PNG + GIFs with SendUserFile, list the export folder, explain the Studio
   import (below). Don't touch Studio unless asked.

## Animation recipes that worked

- **Idle (2 s, 60 f):** breathing bob on Body (loc up 0.035-0.04 + pitch -1.5..-2), head looks left/right
  (yaw +/-20, hold 10 f), a quick action beat (peck x2 / head tilt roll -14 / ear twitch), tail flick or
  continuous wag (yaw +/-28 every 3.75 f for dogs).
- **Run "chasing a player":** whole-body lean toward the target (Body pitch -18..-22 for bipeds), head lunges
  forward (loc Z -0.3..-0.45) with snapping pecks or locked low (pitch -14), Root bounce (loc up 0.35-0.55 on the
  push-off frame), limbs +/-50..60 deg; bipeds alternate legs over 20 f, quadrupeds gallop over 16 f (fronts reach
  together slightly offset, backs half a cycle later), ears blown back (pitch -55, roll outward), tail streams
  back and wags, wings flap fast (`flap()` helper in the chicken rig: every 2.5 f, open 75 / closed 20).
- Other loops (Attack, Flee, Hop, Eat) are just more `ANIMS` entries - each becomes `<Name>_<Anim>.fbx`.

## Lighting (match the user's place)

Read it from the open place with `luau/read_lighting.luau` (`execute_luau`, Edit datamodel) and save the JSON
as `lighting.json` -> `--lighting`. Mapping (tuned after the user said the first version was "çok ışık yansıyor,
model aşırı gözüküyor"): sun = 1.35 x Brightness, colour 30% toward ColorShift_Top, ambient = 70% OutdoorAmbient
at strength 0.5, small fill light from the camera, exposure -0.15, roughness 0.8 / specular 0.2, post grade =
full ColorCorrection saturation, only 30% of its brightness, +8% contrast. Don't push brightness up for white
models - shape must read from the shading.

## Studio import (tell the user)

1. 3D Importer -> `<Name>.fbx` (rig). The importer may turn the model 180 deg; rotate the model so its face
   points along the LookVector you use (front was exported as -Z).
2. Animation Editor on the rig -> Import -> From FBX Animation -> `<Name>_Idle.fbx` / `<Name>_Run.fbx`
   (bone names match: Root, Body, Head, ...). Set Looping, publish, use the ids from an
   `AnimationController`/`Animator`; Run speed can follow move speed (`track:AdjustSpeed`).

## Gotchas

- Raw stud-model FBX imports as an empty model in Roblox; the rig FBX here is written by Blender, so fine.
- `stud_mult` is found through PYTHONPATH set by `build.py`; run recipes through `build.py`, not bare stud_model.py.
- `.blend` from `rig_animate.py` has no lights; `render_preview.py` adds them only for the render (not saved).
- Blender path auto-detected (`C:\Program Files\Blender Foundation\*\blender.exe`, tested 5.2). Python `py` with
  numpy + Pillow.
