# Geometry API

In an asset file, define `build(sk)` and return a `sk.StudAsset`. `import blockkit as bk` when a reusable helper is useful. Existing examples can still use `sk.Creature`; it is kept as a backward-compatible alias.

Positions are `(x, y, z)` in Roblox studs; rotations are `(x, y, z)` degrees in XYZ Euler order; colour arguments are palette keys. `+Z` is up, the ground is `z = 0`, and the default front view looks from `-Y`.

## studkit

| Call | What it makes |
|---|---|
| `sk.rgb(r, g, b)` | A colour from 0..255 sRGB values. |
| `d = sk.StudAsset(name, palette)` | A new asset. `palette = {'main': sk.rgb(...), ...}`. `sk.Creature` is an alias. |
| `d.glow` / `d.smooth` | Sets of palette keys rendered as Neon / SmoothPlastic in Roblox. |
| `d.studs = False` | Disable studs for the model (or pass `--no-studs`). |
| `d.bone(name, head, tail, parent='Root', mirror=False)` | Add a rig bone; `mirror` also makes an `_R` twin of an `_L` bone. |
| `d.box(size, pos, rot=None, col='main', bone='Root', taper=(1,1), shift=(0,0), mirror=False)` | A box centred at `pos`; `taper` shrinks the +Z face, useful for tips and faceted shapes. |
| `d.seg(a, b, thick, col, bone='Root', taper=(1,1), mirror=False, roll=0)` | A box-like beam between points; `thick` is a number or `(tx, ty)`. |
| `d.slab(pts, thick, col='main', bone='Root', mirror=False)` | A flat solid polygon slab; points should describe a planar, preferably convex polygon. |
| `d.chain(pts, t0, t1, col, bone='Root', mirror=False, bones=None)` | A series of segments through points with changing thickness. |
| `d.horn(base, direction, length, thick, n, bend, col, bone='Root', tip=None, mirror=False)` | A curved tapering block chain; useful for horns, branches, handles and stylised pipes. |
| `d.spikes(a, b, n, h0, h1, w, col, bone='Root', lean=25, tip=None, mirror=False)` | Repeated tapered blocks along a line; useful for spikes, grass, roof details, crystal points or stylised bristles. |
| `d.foot(center, size, toes, col, claw_col, bone='Root', forward=-1, mirror=False)` | Blocky foot/paw helper; usually creature-specific. |
| `d.floating()` | Lists geometry pieces that touch no other piece, by bounding-box check. |
| `rig, meshes = d.finalize()` | Converts blocks to one mesh per colour plus a rig; fills the report. |

Every block gets a single bone weight. Static assets should keep all parts on `Root`; create other bones only when parts need to move. Surface details should overlap the main surface or be offset enough to avoid coplanar colour faces.

### Gotchas

- `seg` with a segment mostly along X: the first thickness is along Y.
- `rot` is applied before `mirror`: give the left (+X) piece's rotation and the right copy is mirrored correctly.
- A tapered box shrinks its local +Z face; rotate it when the taper should point another direction.
- `slab` works best with simple, convex polygons. Split hooked or notched silhouettes into separate slabs.
- The exporter merges all blocks of the same palette key into one MeshPart, so each colour key should represent one material treatment.

## blockkit

| Call | What it makes |
|---|---|
| `bk.side_eye(d, bone, c, (w, h), tilt=10, lid=0.42, cols=('eye','lid'), rim=None)` | Creature eye, placed on a side. |
| `bk.front_eye(d, bone, c, (w, h), tilt=14, lid=0.42, cols=('eye','lid'), rim=None)` | Creature eye, placed on the front face. |
| `bk.leg(d, up, down, top, knee, foot, tu, td, col, hoof=None, hoof_col='hoof')` | Two-block leg with knee overlap. |
| `bk.paw(d, bone, (x, y), (w, l, h), col, claw_col, toes=3)` | Creature paw helper. |
| `bk.tube(d, pts, thick, bones, col, taper=None)` | Connected box chain with overlap. Useful for curved branches or stylised pipes if the colour key and bones are provided. |
| `bk.bat_wing(d, S, E, W, tips, root, arm, claw, mem=('membrane','membrane2'))` | Creature wing helper. |
| `bk.serpent(d, pts, radii, col, belly=None, flat=0.88)` | Serpent body and segment bones. Creature-specific. |

## Build command

```bash
blender -b --factory-startup -P scripts/build.py -- asset.py [--out DIR] [--views a,b] [--no-studs] [--pose] [--colours] [--export] [--res WxH]
```

Writes `<Name>_report.txt`, individual renders and `<Name>_sheet.png`; `--export` also writes `<Name>.fbx` and `<Name>_roblox_setup.luau`. `--pose` is for assets with intended articulation, not ordinary static props. `--colours` shows each colour mesh separately for a Roblox moderation sanity check.

Views: `three_quarter`, `three_quarter_l`, `front`, `side`, `back`, `top`, `low`.
