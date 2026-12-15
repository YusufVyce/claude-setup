# Treadmill VFX: one different effect per treadmill

See `images/vfx_1.jpg` to `vfx_5.jpg` (all 84) and `images/vfx_textures.png` (own textures: `scripts/fxtex.py`, `scripts/fxtex2.py`, files in `assets/textures_vfx/`).
Source of every effect: `scripts/ts_fx.py` (`EMIT`). Player: `roblox_src/TreadmillVFX.client.lua`. Ready data: `roblox_src/vfx_ready/`.

## Method
1. No two treadmills share a signature: pick a texture that names the theme (chips, coins, webs, bats, gears) AND a motion that fits it. Auras and particles only, nothing on the floor.
2. Budget by rarity: Common 1 idea, Uncommon 2, Rare a full theme + light, Epic 3 ideas, Legendary aura + signature + accent, Mythic a storm (bolts, helix, comets), Secret everything moves.
3. Builders: `solid` lit thing, `mix` several colours of it, `dots`, `stars`, `streak`, `smoke`, `flames`, `bolts`, `waves` (expanding ring / sound arcs), `still` (locked rays, swirl, sunray, flare), `glow`.
4. Motion: direction (`dir`), gravity (`acc`), `inward`, timed `burst=(count, period)` (period 1, 2 or 4 s), `helix` (particles dropped by a circling, bobbing carrier), `comet` (trail).
5. Emit in FRONT of the prop (z about -8, not -13) or it stays hidden inside it; lit things need about 1.5-2 studs to read; helixes need spread 180 and random speed, never a neat ring.

## Out of the model, never a cloud in one spot
`fx_points.py` samples exposed surface points (position, outward normal, moving part, glowing or not) into fxpoints.json -> TreadmillPoints.lua. Layers with `src` (any / head / headtop / top / side / glow) spray: every frame the outlet jumps to another point and emits along its normal, moving parts included. Fixed outlets (`src` '') are only for real openings: chimney, mouth, horn, saw.
Size caps are in `CAP` at the end of ts_fx.py (dots < 1 stud, solids about 1.3-2, smoke and flames <= 4.4, big locked cards <= 18 and at least 60% transparent). Judge in a live Play capture: additive cards wash the model out and anything near the camera looks huge. Rates drop to 35% when the camera is within 10 studs.

## Optional side shapes (off by default)
`SIDE_FX = True` in ts_fx.py adds floating Neon shapes (`fxkit.py`, 35 voxel shapes; upload as ReplicatedStorage.TreadmillFXKit) and aura strips beside the lane, themed by `THEME`. They can look detached from the model, so they ship switched off and TreadmillFloaters.lua is empty.

## Preview and install
`fx_points.py`, `fx_render.py` (dusk frames + depth), `py fx_comp.py sheet [A,B]` / `py fx_comp.py gif`, `py mkdata.py` (TreadmillData, TreadmillEffects, TreadmillPoints; each must stay under 199k characters). ModuleScripts in ReplicatedStorage, textures uploaded and pasted into `VFXImages`.
Built within 350 studs (`NEAR` / `FAR` in TreadmillVFX), half rate past 150, thinned on low graphics, follows Running / RunSpeed; `Burst` attribute = extra particles + light pulse.
If a model stays grey in Play its atlas image failed ("content representation is being generated"): re-upload that atlas.
