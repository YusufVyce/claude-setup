# Hair, fur, manes and tails: construction and behavior

Use when building or correcting hair, fur, manes, forelocks, beards, feathering around hooves, or hair-bearing tails. This is a researched workflow and owner review standard, not proof that an asset already meets it. Read only the relevant species/tool details. Respect a request to work without image references or generated sheets; use an original design brief in that case.

## Plan the growth and hairstyle before geometry

Record the emitting skin region, growth direction, parting, root density, length range, texture, rest silhouette, gravity, grooming or wind state, and areas that must remain visible. Distinguish the anatomical tail/dock from the hair hanging from it. A horse mane, lion ruff, short wolf coat and fluffy kitten tail need different regional maps. Do not reuse one lock array everywhere.

Author regional guide curves before adding density. Separate facial hair, neck, chest and tail regions where their flow differs. SideFX's grooming workflow separates localized guide styling, generation and deformation; density is downstream of direction and shape. [Source: SideFX Fur workflow](https://www.sidefx.com/docs/houdini/fur/workflow.html).

For equines, choose a natural, trimmed, banded or braided style deliberately. These are distinct forms, not interchangeable reasons for a rigid mane. The extension manual documents breed/use differences, a mane lying along one side, and full natural tails. Preserve the owner's fantasy styling while understanding what it changes. [Source: Oregon State University, Care and Management, printed pages 74–76](https://extension.oregonstate.edu/sites/extd8/files/2023-07/pnw587-03.pdf).

## Build three readable scales

1. **Overall mass:** a coherent silhouette with believable root coverage, thickness, weight and drape. Check this without fine strands or colored stripes.
2. **Primary and secondary clumps:** unequal interlocking groups following shared flow, subdivided into smaller groups. Maintain readable overlap and negative spaces. Avoid evenly spaced strips or identical triangular spikes.
3. **Fine breakup:** limited smaller tips, grooves or flyaways appropriate to the viewing distance and art style. Fine detail must not hide a weak mass.

RenderMan's artist workflow establishes guides and regional masks, then layers clumps and adjusts bend/length/noise. Adopt this hierarchy; adding random noise before resolving the guides creates disorder. [Source: Denis Zen, From Hick to Hipster](https://renderman.pixar.com/from-hick-to-hipster).

## Turn the flow into intentional geometry

These are project construction recommendations synthesized from grooming principles; they are not literal universal biological dimensions:

- Anchor each lock into its emitting region with a plausible initial tangent. Roots should merge into a continuous mass; do not expose isolated peg or tube starts.
- Follow a broad curve through the body of a lock, tapering toward the end. Vary width and depth along its length; a thick constant-section beam reads as armor or a cable. Not every clump needs a dramatic S bend.
- Keep a consistent local frame along the guide. For a procedural sweep, transport the previous frame along the tangent and apply authored roll; do not recompute against a fixed world axis when it causes sudden twists or profile flips.
- Give stylized mesh locks depth, a changing crest and broad flowing planes. Sharp/blocky rendering can preserve continuous directional flow; it does not require hard elbows at every control point. Put more sections where curvature changes, fewer along quiet spans.
- Organize variety around the common flow: unequal clump size, spacing, terminal height and overlap. Adjacent locks should correlate; independent random zigzags do not simulate hair.
- Subdivide a large group with a few branching grooves that follow the strands. Avoid deep parallel trench patterns, blanket studs on hair, or large repeated crosswise tiles. Preserve the project's approved treatment where it explicitly differs.
- Color follows the hairstyle and surface form. A rainbow or celestial palette should not force the groom into a striped fence.

Blender clumping exposes guide selection, influence along the strand, tip spread, offsets and preservation of curve length. Use these concepts to control the hierarchy; do not converge every tip to the same point or collapse all roots into a spike. Check actual node sockets in the installed version. [Source: Blender 4.5 LTS Clump Hair Curves](https://docs.blender.org/UATEST/manual/en/4.5/modeling/geometry_nodes/hair/guides/clump_hair_curves.html).

## Gravity, contact and motion

Explain the hairstyle's pose: natural hanging hair, short stiff coat, groomed lift, braid restraint, wind, or an explicitly magical effect. Ordinary loose hair must not all float horizontally without support. Wrap the mass around the neck/skull/dock before directing free ends outward.

For animation, roots follow the skin; the rest bends with length, stiffness and inertia. Preserve strand length, use body/collar/horn collision where needed, and allow lag, overshoot and settling. Avoid making every lock a rigid copy of the neck animation or driving all locks with the same sine wave.

SideFX distinguishes root position from root orientation, and provides bend/twist constraints and damping. Tune these separately; excessive stiffness or damping can remove the flexibility being sought. Values depend on scale, resolution and solver, so do not copy unexplained presets. [Source: SideFX Vellum Hair](https://www.sidefx.com/docs/houdini//shelf/vellumhair).

For the mesh version, weight the root securely and blend across subsequent joints or deform with guides. Bake to the supported delivery rig only when required. A static candidate does not establish natural animated hair.

## Material and target representation

Check hair under neutral, side and rim lighting. Flow should remain visible in an uncolored silhouette. Strand scattering is directional; a plastic/metal highlight can make the mass look like armor. PBRT describes separate scattering around and along a strand. This supports using direction-aware shading for strand renders, not blindly assigning a strand shader to a large solid clump. [Source: PBRT, Scattering from Hair](https://www.pbr-book.org/4ed/Reflection_Models/Scattering_from_Hair).

Choose curves for authoring/render grooms, solid clumps for the project's faceted assets, or cards where the target and style support them. Source curve density is not a runtime quality metric. Measure final mesh cost and inspect normals, silhouette, material response and deformation after conversion. Do not assume curves, simulation or advanced shaders survive a game export.

## Diagnose, correct, inspect

| Visible problem | Check and correct |
| --- | --- |
| Hair looks like armored strips | Excessive uniform thickness, straight guide segments, repeated widths; reshape the clump hierarchy and guides before adding strands. |
| Stair-step mane or striped curtain | Even spacing, synchronized tips, rigid crosswise rows; vary coherent group size and depth, then merge root coverage. |
| Floating locks or bald root seams | Wrong emitter location, assumed surface coordinates, missing under-mass; inspect root intersections with actual host geometry in multiple views. |
| Ends look shattered or jagged | Too many unrelated directional changes or profile frame flips; restore a continuous tangent/frame and simplify local noise. |
| Mane hides eyes or cuts through ears/horns | Groom envelope ignores anatomy; reroute guides around those structures, checking both sides. |
| Tail resembles a board | Flat root distribution, identical path/width, no layered depth; build a dock-supported mass with unequal internal clumps. |
| Motion stretches, penetrates or jitters | Root binding, rest length, colliders, bend/twist, damping and temporal sampling; diagnose the actual cause. |

Review actual front/side/back/oblique renders, close roots and tips, and a plain silhouette. For animated assets, review start, turn, acceleration, stop and settling in actual playback. Record specific unresolved problems; do not claim exceptional results from a guide, export or component count.

## Celestial unicorn lesson — owner feedback, 2026-10-18

The owner liked the original overall design but identified implausible hair, strange eyes and disconnected parts. The initial mane used repeated thick locks and the tail a regular strip array. Varying a few endpoints improved the outline but did not establish a proper groom. Future correction must replace that construction logic with a coherent root/flow/clump hierarchy, preserving the accepted body/design. Eye and attachment repairs require their own geometry inspection; hair changes cannot mask them. Owner acceptance of the overall design does not approve every component.

Observed during the applied correction: fitting a few guide points did not prevent interpolated lock meshes from entering the neck and emerging as isolated shoulder tufts. Review the entire evaluated sweep and its cross-section, not only the centerline endpoints. A continuous supporting hair mass and clearance against actual neck/shoulder surfaces made the groom readable. Following the rear crest too closely kept the mane in a narrow strip; guides needed to turn over the crest and drape down the side. These are construction lessons from the inspected draft, not proof that the final groom has owner approval.

A subsequent close render exposed a failed repair: independently projecting every vertex onto the host folded the root cross-sections into jagged spikes. Do not preserve that technique as a successful recipe. Fit densely sampled centerlines, orient the profile against a coherent outward surface direction, preserve its thickness and begin with narrow seated roots that widen into clumps. Build continuous root coverage without a folded sheet. Reinspect the actual result; root-center measurements alone missed the defective neighboring faces.
