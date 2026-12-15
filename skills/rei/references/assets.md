# Universal Asset Design Guide

Use this guide for every non-creature asset. The original animal examples are only proof that the builder can make detailed meshes; do not use their faces, body anatomy, or aggressive details as defaults for unrelated objects.

## 1. Coordinates and API shape

- `+Z` is up, `z = 0` is ground level, and one Blender unit equals one Roblox stud.
- The preset `front` view looks towards the model from `-Y`; organise the object's front-facing details accordingly when direction matters.
- Start with `d = sk.StudAsset('AssetName', palette)` and put colour keys in `palette`, each created with `sk.rgb(r, g, b)`.
- Geometry functions default to bone `Root`, so most static props can be built without defining any new bones.
- Use boxes for chunky forms, `seg(a, b, thick, ...)` for beams/poles/branches, and `slab(points, thick, ...)` for flat signs, leaves, fins, blades, panels and irregular plates. Tapered boxes are useful for roof peaks, leaf tips, crystals, arrows, blades and stylised stone.
- Use `mirror=True` only when a true mirrored pair helps. Do not make everything symmetrical by habit.

## 2. Plan from function and silhouette

Before writing code, describe the object's silhouette in one sentence. Then list its major construction groups. Example:

- **Oak tree:** trunk and roots; 3-5 spreading branches; layered leaf masses; sparse accent leaves.
- **Fence:** repeated posts; two or three rails; caps; optional braces or gate hinge/latch.
- **House:** foundation; walls; roof masses; door and windows; corners/trim; one or two theme-specific details.
- **Sword:** blade; guard; grip; pommel; blade groove or edge accents.
- **Crate:** core box; corner braces; planks; lid or seams; latch if needed.
- **Rock:** 2-5 interlocking masses with uneven height and width; a few strata/crystal accents, not a perfect cube stack.
- **Lamp:** base; stem; shade/cage; bulb; a restrained glow accent.

The groups are a reasoning aid. The final model should read as one coherent asset, not a pile of independent cubes.

## 3. Material and colour planning

Usually use 3-7 keys. Pick colours that distinguish actual materials: `bark`, `leaf`, `leaf_light`, `wood`, `wood_dark`, `stone`, `metal`, `glass`, `fabric`, `glow`, `shadow`. A palette can have more when the reference needs it, but avoid a different colour for every tiny block.

- Studded toy surface: leave normal material keys out of `d.smooth`.
- Metal, polished details, glass-like accents, or surfaces that should not read as studded: put their colour keys in `d.smooth` (the output setup uses SmoothPlastic; it is not physically realistic glass/metal).
- Emissive magic, lamp bulbs, lava or energy: add the relevant key to `d.glow`; in Roblox it becomes Neon.
- A material key affects every block assigned that colour, because the exporter merges all blocks of a colour into one MeshPart.

## 4. Connection and overlap rules

The builder reports any block that touches no other block. This is a useful warning, especially for supports and small details. Keep parts intersecting slightly when that represents a solid construction:

- Rails enter fence posts instead of stopping short of them.
- Branches penetrate the trunk and leaf masses overlap the branch tips.
- Table legs enter the underside of the tabletop; chair legs meet the seat and back.
- Roof panels overlap at the ridge; walls meet foundations and corners.
- Handles intersect the body they attach to, and a blade sits inside its guard.
- Decorative markings are sunk slightly into the surface or offset enough to avoid coplanar flicker.

Not every object must be one physically connected lump. A hanging chain, a floating crystal, a gap between fence slats or an open doorway can be intentional. Inspect all `FLOAT` warnings and keep intentional separations visually obvious.

## 5. Shape recipes

### Trees and plants

Use a trunk that is wider near the ground, add one or more branch beams, then shape foliage in 3-6 layered masses. Make the overall crown uneven and species-appropriate: a conifer tapers upward; an oak has a broad lumpy canopy; a palm has a tall bare trunk and long leaf slabs; a dead tree uses angular bare branches and sparse foliage. A few large leaves usually read better than many tiny cubes.

### Fences and gates

Lay out posts at a consistent interval. Use 2-3 rails that visibly enter each post, with a slight overlap. Add caps, diagonal braces, pointed tops, stone bases or a gate latch only if the style calls for them. Use a repeated rhythm, but introduce small variations in wood colour or wear for rustic builds.

### Buildings and ruins

Build the ground/foundation first, then walls, roof, openings and trim. Make door/window openings by leaving actual gaps between blocks; do not paste a dark square over a wall if it should be a hole. Roofs should have clear overhangs and a visible ridge. For ruins, vary heights and break a few edges while keeping the broad silhouette intact.

### Furniture and props

Start from the object’s main function and ergonomics. Check that seats, handles, doors, hinges, lids and supports have believable locations. Add surface panels, seams, bolts and trim sparingly. For a crate, barrel or chest, distinguish the main body from the braces and hardware.

### Weapons, tools and machines

Make orientation obvious: point the blade/barrel/working end in a consistent direction, and make the grip or mounting point easy to identify. Keep narrow pieces thick enough to survive in a Roblox MeshPart. If a machine contains wheels, doors, levers or a turret that should animate, give each moving element its own bone; otherwise keep the object static.

### Rocks, crystals and natural objects

Avoid perfect repetition. Offset sizes and angles; use overlapping tapered boxes and slabs to create irregular facets. Make crystals share a cluster base and fan out from it. Use a second rock shade to suggest planes, not noise.

### Signs, panels and icons as 3D props

Use a slab or plate for the main surface, a frame/backing, and simple raised blocks for symbols. Text is often better added later in Roblox UI; if lettering must be modeled, keep it large and test it at gameplay distance.

## 6. Scale and complexity

Use the requested size when supplied. Otherwise choose a scale relative to the five-stud avatar shown in the review scene and state the chosen dimensions. Useful starting ranges (not strict rules):

| Asset | Common starting size |
|---|---|
| Small pickup / gem / tool | 1-4 studs |
| Crate / chair / lamp | 3-7 studs tall or wide |
| Fence section | 8-16 studs long, 3-5 studs tall |
| Small tree | 10-18 studs tall |
| Large tree | 20-35 studs tall |
| Door / shopfront | 8-14 studs tall |
| Small hut | 12-24 studs tall |

Scale parts for Roblox use, not just for a close-up render. Avoid ultra-thin parts and tiny seams that will disappear at gameplay distance.

## 7. Troubleshooting visuals

- **Looks like a pile of cubes:** strengthen the main silhouette, overlap major masses, vary sizes, and make the secondary pieces follow the object's construction.
- **Looks too busy:** remove decorative blocks before changing the main shapes.
- **Looks too generic:** add one or two defining features that are specific to this asset, not generic spikes/eyes/glow.
- **Looks like a different object from the front:** check the preset `front` view, increase silhouette differences, and ensure no secondary shape accidentally resembles another recognisable item.
- **Detached details:** connect them if they are structural; otherwise make the separation intentional and visible.
- **Colour flicker:** the report detects coplanar faces of different colours. Sink surface details into the base or offset them slightly.
- **Studs dominate tiny parts:** make the part larger, increase useful face area, or use `d.smooth` for those material keys.
- **Requested shape needs curves or round surfaces:** create a blocky faceted approximation from tapered boxes/slabs, or extend `blockkit.py` with a reusable helper. Never use a helper that silently bypasses the exporter's colour/UV/rig pipeline.

## 8. Generic example pattern

```python
"""A static block-built asset."""

def build(sk):
    rgb = sk.rgb
    palette = {
        'main': rgb(112, 78, 48),
        'dark': rgb(66, 48, 35),
        'accent': rgb(170, 125, 73),
    }
    d = sk.StudAsset('ExampleAsset', palette)

    # Geometry defaults to Root, which is correct for static props.
    d.box((4.0, 3.0, 2.0), (0, 0, 1.0), col='main')
    d.box((0.4, 3.2, 0.5), (-1.7, 0, 1.8), col='dark')
    d.box((0.4, 3.2, 0.5), (1.7, 0, 1.8), col='dark')
    return d
```

Use `references/api.md` for arguments and available helper functions. Keep the geometry function calls simple and explicit so a later revision can change proportions without rewriting the entire model.
