# Verified Blender binding and attachment lessons

These mechanisms were exercised in Blender 4.5.14 on a rigid-component creature pipeline. Adapt APIs to the actual installed Blender version. The numeric tolerances below are examples from that project, not universal quality thresholds.

## Contents

- Source state and transforms
- Proportion/rest-rig changes
- Surface fitting and floating-part diagnosis
- Motion evidence and bounded handoff

## Preserve and inventory source state

Save a clean editable source before modifying geometry, plus the rigged source separately. Record component identity, attachment bone, world bounds, source/reference path, unit scale, rest bone heads/tails/parents, semantic leg chains and weight-field metadata. Keep approved sources isolated; exclude them from mutable batch jobs.

Track original component identifiers in custom properties or a sidecar mapping. Do not rely only on long object-name substring matching: Blender names may be truncated or receive suffixes, so a derivative surface may no longer contain its full host name. Keep host/role/attachment identity explicitly.

When deleting Blender datablocks, snapshot names/materials and other needed values before removal. Accessing an already removed object's RNA afterward raises `ReferenceError`. Snapshot lists before deleting their members.

## Flush deferred transforms before binding or joining

The library-append join defect caused original cores to collapse or separate because their world matrices were read before dependency updates. The confirmed repair was to update the view layer after linking/appending, then preserve evaluated world transforms through parenting and joining.

```python
# Link appended objects to the intended scene collection first.
bpy.context.view_layer.update()
for obj in source_parts:
    world = obj.matrix_world.copy()
    obj.parent = rig
    obj.matrix_world = world
bpy.context.view_layer.update()
# Only now group/join rigid objects by attachment, if the export needs it.
```

Use `obj.matrix_world @ vertex.co` for world points and its inverse when writing corrected world positions back to local mesh coordinates. Apply the correct inverse-transpose for transformed normals. Flush scene changes before measuring bounds or transforming appended components.

Before reusing an armature, check every attachment bone exists. Clear/rebuild intended vertex groups, retain appropriate blended fields for deforming membranes or soft bodies, and check for unweighted vertices. Joining rigid pieces by attachment reduced render/export object overhead while editable components remained in the source. It did not prove runtime performance or artistic quality.

## Changed proportions and rest skeletons

If the rest skeleton is unchanged, rebind edited geometry to the retained rig/actions and compare action names/key counts to establish what was preserved. Do not claim new animation authorship from this operation.

If joint endpoints or hierarchy changed, regenerate or deliberately update the matching rest rig before motion review. Binding enlarged/compacted geometry to the previous rest skeleton can look correct in one frame and distort in motion.

- Scale complete wing geometry around its actual root and carry all relevant root/forearm/finger endpoints and weight bounds through the same transformation. Audit descendants, not only the two most obvious bones.
- Carry attached armor, ornaments and face features through the same anatomical deformation. A torso-only shrink can expose unsupported hips; fit the connected layout and matching facts coherently.
- Preserve endpoint distance when narrowing long limbs: decompose each point into axial and perpendicular components, and scale only the perpendicular offset when the intended change is bulk.
- Tail taper can change radial width while keeping axial joint endpoints fixed. Check inter-segment overlap after tapering.
- Keep foot soles/floor reference and intended planted pose while editing. Repair root construction at the real pivot instead of translating the entire grounded assembly.
- Semantic ground-foot IK mappings must match the creature. Small hanging serpent arms are not automatically ground feet; empty leg samples are not a foot-contact pass.

Store rest-skeleton-change metadata so batch orchestration cannot accidentally select an old rig. In the exercised collection, 16 changed rigs were regenerated and 26 unchanged rigs retained. Those counts describe that batch only.

## Fit detail to actual supporting surfaces

Use actual mesh ray hits or closest triangle points when fitting plates, leaves, mane roots and eye assemblies. A component bounding box can include empty space. Recompute/invalidate cached BVHs when the supporting geometry or transform changes.

Use semantic support: a nose belongs to its muzzle, a tooth root to its upper/lower jaw, a chest to its shell mount, an eye frame to the skull. A nearest unrelated object can close a numeric gap while producing the wrong anatomy. Keep coherent feature clusters together when relocating them.

For teeth, extending the root into the correct jaw while retaining the tip avoided moving the whole tooth into the wrong place. Inspect actual mouth visibility afterward: an external black mouth panel can obscure otherwise attached teeth. For eyes, inspect whether the skull or a forward brow hides the iris despite physical contact.

New supports/details need appropriate UVs and material roles. Repeated stud normal relief requires consistent physical pitch on relevant surfaces; copying an old UV field through a strong deformation can stretch its pattern. Inspect the rendered material rather than assuming a UV layer guarantees correct relief.

## Physical attachment diagnostic sequence

1. Evaluate world-space source geometry and exclude cameras/stages/proxies.
2. Use AABB/sweep tests as a broad phase, not proof of physical contact.
3. Examine actual triangles with BVH overlap, inside tests and sampled nearest-surface distance under a recorded unit-relative tolerance.
4. Build a physical assembly graph across neighboring bones as well as same-bone components. Same-bone-only graphs can falsely flag detail supported by another joint's geometry.
5. Identify each disconnected cluster's semantic host and intended joint. Distinguish genuine gaps from deliberate suspension or an intentionally separated review view.
6. Repair the identified cause. For articulated roots, build parent/child support meeting at the actual pivot; do not bridge a moving joint with one rigid decorative object. For surface detail, seat the cluster into its actual host. Preserve planted feet.
7. Recompute the source diagnostic and inspect new static/posed renders. Record remaining/deferred findings explicitly.

The exercised audit progressed from many same-bone warnings to 100 cross-bone source clusters, then specific root/detail repairs and zero reported disconnected clusters in 42 rest sources. The final tolerance was approximately `0.028 * unitScale`. This establishes only that diagnostic's sampled rest-source proximity result. It does not establish watertight topology, zero posed gaps, zero intersections, anatomy quality or owner approval.

## Source/rest and motion review

Measure editable source vertex count and world bounds, then compare the rig's evaluated REST geometry. The exercised binder preserved vertex counts and bounds within `0.0001`. These checks caught transform/join regressions; equal bounds alone do not prove every vertex, material or pose is correct.

Render actual motion using a fixed camera framing fitted across the clip bounds so scale changes and distortions are visible. In the exercised preview workflow, 16 actual evenly distributed poses formed a GIF/contact sheet and four phase samples per pet supported roster triage. Inspect actual contact, airborne/extreme, first/last and loop-seam frames; increase sampling around failures. A four-frame sheet is not exhaustive every-action certification.

Check root direction/height, upper/lower limb motion, foot clearance/sliding, balance/weight transfer, jaw/neck continuity, wing/finger/membrane clearance and secondary tail/feather lag. Compare front/side/back as relevant. Inspect materials separately when Workbench geometry renders cannot show normal-map relief, gloss or emission. Use consistent before/after camera, scale and lighting to avoid misleading comparisons.

Preserve sources, rigs, baked exports, facts, actual previews and review limits in the handoff. Pack Blender image resources when applicable; this does not guarantee shader/normal transfer through FBX. Check archive integrity and included paths without describing that as visual approval. Mark target-engine import, scale, materials, uploaded animation, collision and performance unverified until actually exercised there.

## 2026-10-18: rigid cleanup can discard binding
Applying a Geometry Nodes Boolean union can remove both deform data and the object vertex-group list. Capture the authored rigid bone name BEFORE applying the modifier, recreate its group afterward, and assign every output vertex weight 1. Preserve attachment metadata. After any topology replacement, assert exactly one valid bone influence per rigid vertex. A moving skeleton is insufficient evidence: measure evaluated mesh displacement across the clip and inspect rendered phases. If reconstructing an existing export binding, use its explicit attachment field or a unique original bone-name mapping; fail on ambiguity.

At a union edge shared by more than two faces, separate local surface fans at each vertex using adjacency only across ordinary two-face edges. Preserve positions and materials, then recalculate each resulting closed shell outward. This is a topology repair for edge-only contacts, not a license to bridge detached details or ignore remaining raw QA findings.

Thin slanted membranes must be sampled in their anatomical plane, with cell depth fitted to actual thickness. A coarse world-axis grid can miss most of a diagonal sheet despite a successful export. Inspect the rendered membrane between its supporting fingers before/after conversion. Preserve genuine thickness and rigid articulation.
