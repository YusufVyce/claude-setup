# CSG planar residue and motion-state diagnosis

Observed in Blender 4.5.14, 2026-10-19. Reuse with actual evidence; thresholds are pipeline-specific.

- A negative signed-volume shell does not by itself prove a volumetric part is inverted. Inspect its faces, material and thickness. Here several “closed shells” were two/four triangles with essentially zero thickness and signed volume near numerical precision, produced by overlapping cuboid CSG. Reversing normals would retain the artifact.
- In the exercised roster, removing proven closed planar residue at thickness ≤1e-6 from separate new copies removed 2,252 shells with unchanged external bounds. This reduced raw findings from 611 to 484, not to zero; it did not fix all detached parts or anatomical differences.
- Rewelding coincident geometry and dissolving collinear triangles can reveal more planar residue after edge-fan repair. Retain original rigid bone ownership and do not weld across joints. Review real renders and raw topology after each step.
- The owl had a rear-skull rectangle represented twice using opposite diagonals. Triangle-key deduplication misses that case. Inspected coordinates/material established matching coverage; one observed duplicate tessellation was removed. Do not delete an arbitrary triangle merely to satisfy a checker.
- The exact boolean solver did not improve this owl pilot. Do not assume a slower/more exact solver automatically produces better geometry or materials.
- Rest-pose QA saves an armature in REST display state. Actual motion preview must explicitly set pose_position='POSE' and measure evaluated mesh displacement. Keyframe existence or bone transforms alone are insufficient. Owl's corrected preview produced actual wing phases with ~1.8426-unit max mesh displacement.

The owl geometry check passed with no errors after targeted repair, with warnings retained. This establishes that bounded result, not a finished full-roster model or owner approval. Keep sources, raw reports, before/after views and diagnosed coordinates available.
