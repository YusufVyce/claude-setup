# Reference sheets and close-up construction

Use this workflow when the owner requests reference generation or chooses a detailed sheet after Rei asks because a modeling task has no usable references. Also use it when the existing supplied views do not resolve construction at a useful size, after explaining the gap and obtaining the owner's choice to generate. Preserve the project's original identity and authority. Generating a more detailed sheet does not approve a different creature or count as modeling it. If the owner declines generated sheets, continue from the written design and clearly record construction choices and remaining uncertainty.

## Reference hierarchy and scope

1. Read the owner's latest choices and inspect the actual original images, including relevant front, side, back and top views.
2. Identify the subject explicitly if an image contains a roster. Name its row and exclude the other subjects from the generation request.
3. Record fixed identity: species; head, limb, wing and tail counts; silhouette/proportions; palette/material roles; equipment; ornaments; mood; size convention; and intended motion. Preserve friendly animals as friendly and menacing ones as menacing.
4. Owner-approved models can demonstrate construction quality. A benchmark is not permission to transfer its horns, armor, body plan or expression to another species.
5. Where generated views conflict, return to the original authority and compare visible evidence. A project may explicitly designate its original front as the identity anchor. Record unresolved consequential ambiguity and ask the owner when closer crops/cross-view comparison cannot settle it.

The current Steal a Lucky Block owner selected only Ancient Hydra, Riftborn Hydra, Cosmic Leviathan and Riftborn Dreadtiger as good models on 2026-10-18. That is project-specific approval, not a universal style rule. The remaining 38 models and newly generated reference sheets remain candidates until the owner accepts them.

## Two useful scales of reference

### Full model turnaround

Show the same asset in a large three-quarter hero plus aligned front, left/right, back and top views as relevant. Keep stance, proportions, appendage count, palette and equipment layout consistent. Make views large enough to read. A crowded roster is useful for collection identity, but cannot replace an individual construction sheet when details are unresolved.

Use neutral readable lighting/backgrounds. Show the whole silhouette, contact points and rear construction. Avoid particles, excessive bloom, scenery, dramatic perspective or poses that conceal joints. Use the project's established scale rather than invented numerical scale labels.

### Closer detailed construction sheet

For complex assets, provide a separate detail sheet or sufficiently large dedicated close-up panels. Increase the image size or separate the sheet when labels and surfaces become unreadable.

Choose views by the actual unresolved construction:

| Area | What the close-up must explain |
| --- | --- |
| Head | Skull/temple/forehead volumes, muzzle or beak projection, actual jaw hinge/opening, teeth roots, recessed eye/orbit/brow, ear/horn/crest roots; front and side depth |
| Feet/hands | Upper/lower limb relation, wrist/ankle/heel, planted sole or hoof split, digit count and direction, rooted nail/claw/talon thickness; palm/sole when needed |
| Feathered wing | Shoulder, upper arm, elbow, forearm, wrist/hand; primary/secondary/covert overlap, feather shaft/root, folded clearance and front/back construction |
| Membrane wing | Root, arm/elbow/wrist/fingers, continuous membrane bays, leading/trailing edge thickness and folding clearance |
| Torso/armor | Chest, ribcage, waist and hips; underlying body, overlapping layer thickness, recesses/material boundaries, front/side/back joins |
| Mane/fur | Where locks grow, growth direction, root thickness, overlap around neck/back and shoulder clearance; side view is essential |
| Tail/tentacle/trunk | Continuous root, taper, segment pivots, underside/top layers, tip construction and bend clearance |
| Equipment | Real mount/grip/strap/hinge/fastener and thickness; separation of moving surfaces |

Exploded views may clarify construction, but also include an assembled view. An intentionally exploded panel is not a guide for leaving pieces floating in the finished asset. Generated internal axles, sockets, hinges or other previously unseen mechanisms are proposed construction aids, not observed anatomy or approved equipment. Use a practical hidden rig when appropriate; do not add invented visible hardware solely because an AI close-up drew it.

## Generation workflow

Use an available image-generation tool according to its skill and current schema. Inspect every local input first. Supply the original reference image as an actual input, not only a text description. Label which inputs establish identity and which merely illustrate construction quality. Keep the requested style explicit, including sharp/blocky-only geometry when the owner requires it.

Request deliberate primary anatomy, secondary structure and tertiary details. Ask for physically buildable thickness and attachment, consistent views and preserved expression. More detail must clarify the existing character, not add arbitrary equipment or hide a primitive torso under surface noise.

Example brief structure:

```text
Subject: [one named asset / exact roster row].
Identity reference: [supplied original sheet]. Ignore other subjects.
Preserve: [species/counts/silhouette/palette/equipment/mood].
Construction to resolve: [specific anatomy/depth/attachment problem].
Style: [project's actual angular/material/stud conventions].
Views: large three-quarter; consistent front/side/back/top as useful.
Close-ups: [head, feet, wing root, tail, equipment as applicable].
Clarity: assembled depth, real connections and joint clearance;
neutral lighting, readable scale, no effects hiding structure.
Avoid: [known failure modes specific to this asset].
```

For a roster, save one explicit subject brief per unfinished asset. Keep approved assets excluded. Track generated, inspected, needs correction and owner-approved states separately; do not label a whole batch approved because the tool completed.

## Inspect, correct and persist

Open the actual output at useful resolution. Count heads/limbs/digits/wings; compare silhouettes and front/back placement; inspect anatomy, layering and attachment. Check whether close-ups match the full views. Resolve drift against original references; do not silently adopt generated contradictions. For example, a bird foot close-up may show a different toe count than the hero, or an invented avatar-height label may conflict with the project's common-pet size convention. Treat these as defects in the reference, not new design facts.

If a consequential feature is inconsistent, make a targeted correction or resolve it from the original evidence before modeling. Keep the canonical interpretation and remaining uncertainty in the saved component breakdown. Do not guess by averaging incompatible views.

An exercised example: a detailed Treasure Crab sheet introduced duplicate eye pairs. A targeted edit specified exactly two eye stalks in every hero/orthographic/close-up panel while preserving the chest, eight walking legs, two pincers and layout. The corrected sheet was then inspected again. Generating an impressive detailed image did not exempt it from the anatomy check.

Save the source input paths, complete prompt, tool/mode, output path, review state and discrepancy notes. Copy project-bound generated images from the tool's default output directory into the workspace; preserve originals and prior versions. Do not invent save paths before the tool returns them. Name assets by subject and version so sheets cannot be mistaken for editable models or approved renders.

Before geometry work, inspect the actual detailed sheets, then save anatomy/depth/movement/execution plans. Reference generation, model generation, rendered model review and owner approval are distinct stages.
