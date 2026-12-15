# Native rigid transfer lessons, 2026-10-18

Observed in the Lucky Block project. Reuse the diagnosis where the same pipeline applies; do not assume every project stores colors or clips the same way.

- Chunked JSON must be reconstructed in numeric offset order. Five-digit zero padding fails once offsets reach six digits. Sort using tonumber(Name), or use fixed sequential chunk indices with sufficient width. Seven installed loaders needed correction; four model payloads and 21 clip modules then loaded. Recreate a failed ModuleScript after changing its source when a cached require error persists.
- This Blender material pipeline stores diffuse_color in linear RGB. Native Color3 palette transfer needs linear-to-sRGB conversion exactly once. Mark corrected template revisions; do not repeatedly convert already corrected colors. Actual Titan viewport showed formerly near-black purple layers again after correction.
- Large foot core blocks can hide newly articulated toes. Review bare and dressed close renders and shorten the actual occluding core where justified. Adding hidden digit boxes is not a visible anatomical improvement.
- Split-hoof coordinates must be checked against each actual ankle. A correct pair of halves at the shared centerline is still wrong.
- A supported claw root and curved tip are one digit. Do not treat each generated piece as an independent digit and duplicate metacarpal supports.
- Slow quadruped Walk and diagonal Run need separate contact phases. Numeric loop seams and contact heights are useful diagnostics but do not prove natural motion or lack of sliding.
- Actual R6 has rigid arms/legs and no elbow or knee articulation. Review the actual player mounted against horns, armor and spikes. Named per-pet sequence drafts do not prove fitted grips or clearance. Titan runtime review exposed unresolved shoulder-spike clearance.
- Rendered bound poses establish actual geometry movement; inspect playback and actual mount transitions before declaring an animation finished. Preserve uncertainty and remaining mismatches.

Use an edit-time compiled cache when the project already uses rigid part assemblies. Never repeat expensive CSG during gameplay. In this project, grouping source cuboids by rigid bone and palette reduced four focused pets to 65–235 rendered surfaces each; that count alone does not establish performance on a user's device.

## Owner sizing and source-frame repairs observed 2026-10-19

- Snapshot the owner's actual edited model instances before template replacement. Edits may be in a cache or a temporary Workspace review copy, while active templates remain unchanged. Preserve owner-modified review objects in a named backup before clearing a temporary stage.
- Roblox Model:ScaleTo is absolute. Apply growth with template:GetScale() multiplied by the growth multiplier. Preserve owner base scale in rebuildable data and restore it only once on an unscaled fallback construction. Confirm active, cached and source scales agree. This project's fresh Solo Play confirmed all42 template scales and three normally equipped followers; it did not verify every mount fit.
- Keep authored source seat offsets in unscaled coordinates; multiply by the final model scale when placing the seat. Normalize newly captured physical lid positions/sizes by template scale before storing them in unscaled source data. The blink controller scales translation at playback.
- Bake nonuniform source object transforms into mesh coordinates before cuboid conversion. Normalizing a sheared CFrame afterward silently changes actual volume. Verify orthogonal box axes and include unapplied mesh scale once. A loose cuboid classification admitted a .00438 edge dot product on a Hydra foot; native export now rejects it and reconverts that element.
- Restoring an old model is different from importing its newer authored descendant. Preserve the original in rollback, identify actual source revision, and pair every transferred construction with its matching rig/clips. The newer Leviathan uses LeviathanSpine.* rather than the obsolete Coil.* chain.
- Multiple heads need distinct lid names and attachment parents per actual head. Derive each eye plane and support from named source geometry; preserve hydra eye count and head ownership. Static closure on one imported Hydra is bounded evidence, not proof for every eye or pose.
