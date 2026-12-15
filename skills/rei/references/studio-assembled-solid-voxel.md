# Studio-Assembled Solid Voxel (Blocky VoxelArt)

Use this as an **explicitly selected modeling style** when the owner requests it. It is a strict construction preset, not a universal rule for Rei or a replacement for an asset's approved reference. When selected, its geometry rules take precedence over incompatible optional recipes elsewhere in this skill. Preserve the requested creature identity, anatomy, proportions, expression, and reference detail layout within this style.

## Form language

- Build every visible solid form from discrete, rigid rectangular cuboids. Keep each cuboid's corners sharp and unbeveled at 90 degrees. Do not use curved or smoothed surfaces, rounded primitives, deforming meshes, bevels, tapered prisms, wedges, or lofted/chamfered forms in this preset.
- Create anatomical transitions with thoughtfully sized, stepped and overlapping cuboid assemblies. A leg is not automatically two generic boxes: map its species-specific muscle volumes, upper/lower segments, joints, ankle/wrist, digits and contact shape, then express each mass with connected cuboids. Apply the same anatomy-first rule to skulls, muzzles, jaws, torsos, wings and tails.
- A rotated cuboid remains a cuboid and is allowed. Build finer silhouettes by arranging cuboids at deliberate angles and successively changing their dimensions; do not disguise a prohibited wedge or curved mesh as a voxel element.
- Establish broad primary masses and the readable silhouette first. Use enough secondary cuboids to explain the anatomy and attachment. Avoid both bare placeholder geometry and noisy micro-block clutter.

## Layered physical details

- Make scales, ridges, plates, feather groups, facial features and color markings from actual geometry: smaller protruding blocks, thin rectangular plates, shallow recesses, or overlapping/inset cuboids with deliberate depth.
- Fit details to their host surfaces. Give every protruding element a seated base and visible attachment; use overlap where appropriate to prevent accidental floating gaps. Keep separate elements separated only when the reference/design intends a gap or articulation.
- Shape recognizable heads from multiple connected volumes: skull, brow/eye socket, cheek, muzzle or beak, jaw and mouth interior as anatomy requires. Eyes, teeth and nostrils must have scale and depth appropriate to the face, not read as stickers.
- Construct color patterns with inset or overlapping cuboids at clear material boundaries. Use geometry for intended depth; do not claim a flat color patch is sculpted relief.

## Rigid segmentation and movement

- Keep each cuboid rigid. Attach it to one deliberate parent/joint segment, or assign it 100% to one bone. Do not blend skin weights across cuboids or stretch/deform their volume.
- Split moving wings, tails, necks, limbs or tentacles into enough articulated rigid sections for the requested motion. Place pivots at anatomical joints, align adjoining geometry with controlled overlap, and preserve a clear parent-child hierarchy.
- Plan joint range, body and armor clearance, foot contact, balance and weight transfer before animation. Inspect actual playback through full motion; segmented parts can still clip, separate or lose contact if pivots and overlaps are wrong. Correct the cause and review again.
- Static pieces may be batched for performance only if their final geometry retains the intended rigid segment identities, pivots and attachment behavior. Verify the resulting handoff before claiming those properties survived export.

## Surface treatment

- Use flat matte colors or deliberate micro-resolution pixel-grid textures. Keep colors clean and role-based, with contrast carried by layered geometry and scene lighting.
- Do not bake gradients, ambient occlusion, shadows or realistic lighting into textures for this preset. Use the target engine/render scene's lights to reveal block faces and cast shadows.
- Inspect material boundaries and the silhouette under intended lighting. Geometry detail must remain readable without relying on baked shading.

## Required planning and review

Before construction, inspect the actual approved references and save the anatomy/component breakdown and execution plan required by Rei's owner modeling rule. Include cuboid decomposition, front-to-back depth, attachments, segment ownership, pivots, overlap, materials and motion clearance. For original assets, document the chosen proportions and body plan before building.

After building, inspect real renders from useful front, side and oblique views. For animated assets inspect actual playback and key poses. Check for accidental floating/intersecting details, unsupported anatomy, generic box limbs, thin/flat wings, unreadable faces, joint gaps, clipping, unintended smooth/beveled forms, and texture-baked shading. Identify a specific cause for each defect, correct it, and inspect again. Report unresolved issues and unverified exports plainly.
