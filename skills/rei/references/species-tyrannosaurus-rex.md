# Tyrannosaurus rex anatomy and cuboid construction notes

Research saved 2026-10-18 for reuse in Rei. Scope: adult *Tyrannosaurus rex* anatomy for an original stylized model, especially a rigid-cuboid Roblox/voxel interpretation. This is not a reference sheet or a claim that any particular restoration is definitive.

## Sources consulted

- American Museum of Natural History, [The Annotated Tyrannosaurus rex](https://www.amnh.org/exhibitions/permanent/saurischian-dinosaurs/tyrannosaurus-rex): current mount uses a stalking posture with lowered head, extended raised tail and a foot slightly lifted; AMNH explains the shift away from the old upright pose.
- American Museum of Natural History, [Ask a Scientist About T. rex](https://www.amnh.org/explore/ology/paleontology/ask-a-scientist-about-t-rex): Mark Norell describes a birdlike posture with an S-shaped neck, backbone near parallel to ground and long tail acting as a counterweight; adult arms were very short and could not touch each other.
- American Museum of Natural History, [Tyrannosaurus rex facts](https://www.amnh.org/explore/ology/ology-cards/003-tyrannosaurus-rex): bipedal locomotion and tail used for balance; the museum also discusses modern raised-tail, non-tail-dragging reconstructions.
- Natural History Museum, [How did Tyrannosaurus rex use its arms?](https://www.nhm.ac.uk/discover/how-did-tyrannosaurus-use-its-arms.html): adult arms around one metre on an animal around 12 metres long, very small relative to body; jaw lined with about 60 teeth, some reaching 20 cm.
- Natural History Museum, [Tyrannosaurus rex dinosaur directory](https://www.nhm.ac.uk/discover/dino-directory/tyrannosaurus.html): large powerful jaws, tooth form, and growth-related arm proportions; juveniles' arms were more proportionally substantial than adults'.
- American Museum of Natural History, [T. rex educator guide](https://www.amnh.org/content/download/242887/4197931/file/Trex_EducatorsGuide.pdf): presents integument uncertainty; adult *T. rex* may have lost most feathers and retained patches, with much of the body scaly. This is a cautious inference, not a preserved full-body skin map.
- Brochu, C. R. (2003), [Osteology of Tyrannosaurus rex: Insights from a Nearly Complete Skeleton and High-Resolution Computed Tomographic Analysis of the Skull](https://www.tandfonline.com/doi/full/10.1080/02724634.2003.10010947), *Journal of Vertebrate Paleontology*: detailed skeletal and skull reference; used as a specialist source anchor, not copied as a complete soft-tissue reconstruction.
- Quinlan, Derstler & Miller (2007), [Anatomy and Function of Digit III of the Tyrannosaurus rex Manus](https://gsa.confex.com/gsa/2007AM/webprogram/Paper132345.html), *GSA Abstracts with Programs*: reports a specimen preserving a fused, slightly flexed third manual digit. This complicates the simplified common two-functional-digit representation; keep that interpretation explicit when choosing the classic two-digit silhouette.
- [Tyrannosaurus rex footstrike patterns and locomotor estimates](https://royalsocietypublishing.org/doi/10.1098/rsos.252139), *Royal Society Open Science* (2026): separates the pes into metatarsal, proximal phalanx and distal phalanx contact regions and discusses distal-foot contact. Useful for keeping the model digitigrade rather than supporting its weight on a human-like heel/sole.
- [Cranial mechanics and feeding in Tyrannosaurus rex](https://pmc.ncbi.nlm.nih.gov/articles/PMC1691752/), *Nature* (2005): structural analysis of skull mechanics and loading; supports treating the skull/jaw as a deep, integrated, robust assembly rather than a thin face plate.

## Stable modeling implications

- Keep the torso/back axis broadly horizontal. Place a substantial ribcage and pelvis ahead of a long tail; the tail projects behind the hips and counterbalances the head/chest. Keep it above the ground in the standing pose.
- Use a lifted S-curve neck leading forward from the shoulder mass to the skull; avoid an upright humanlike torso and a head perched on a vertical neck.
- Use two powerful hind limbs to support the body. Readable construction includes large thigh mass, a distinct knee, backward-set lower leg/ankle, and a foot contacting the ground under the body's center of balance. Theropod feet are tridactyl, with three primary forward-facing toes and claws; do not model the hind feet as hands or generic paws.
- Adult forelimbs are dramatically reduced relative to body size. Each arm is short, close to the chest, and has two fingers. Keep arms a small accessory mass rather than a second pair of walking legs.
- Build a deep, broad-backed skull with an extended but robust muzzle and substantial lower jaw. Preserve a mouth opening, embedded tooth roots, large tooth rhythm and side-set forward-capable eyes under a strong brow. The skull must read as an animal head from front, side and three-quarter views, not a plain cube.
- For this strict cuboid preset, express muscle and bone transitions as overlapping, angled, stepped cuboid groups with individually rigid parts. Map the anatomy first; do not reduce the legs to two identical bars or the head to one block. Keep claws/teeth faceted only by smaller connected cuboids, not wedges or tapered meshes.

## Additional anatomy notes from the 2026-10-18 repair

### Skull and mouth

- Tyrannosaurid skulls are deep and mechanically robust, with a broad posterior region and a rounded, broad-based rostrum. Do not make the face a flat-front box: step the rear skull, orbital/temporal region, cheek, nasal bridge and upper jaw into a connected profile. T. rex eyes face forward enough for overlapping visual fields, so place each eye at the side-front corner of the skull instead of at the extreme side.
- Preserve clear separation between the upper and lower jaws. In a stylized open-mouth pose, lower the lower jaw and keep the muzzle from occluding the gape in side and three-quarter views. Tooth rows should be rooted in gum rails and remain visible within the mouth opening.
- The lower jaw should not become a single box-shaped slab around the oral opening. Suggest its paired left/right rami and fused front symphysis as connected volumes, leaving the center of the gape open. Recess the throat behind those jaw rails; a single large dark cuboid reads as a rectangular cutout, while a narrow, partially occluded inner plane gives more depth. This is a cuboid translation of mandibular anatomy, not literal internal fossil structure.
- Oral soft tissues and colors are not fossil-preserved. A dark rear cavity, burgundy inner mouth, gum rails and an attached tongue are presentation choices. Seat them inside the jaw volume: avoid a flat red stripe or floating tongue.

### Pes (foot)

- The three main forward digits are not equal bars: digit III is longest and centered; digits II and IV are shorter and fan subtly outward. Fossil-based museum descriptions note T. rex toes are somewhat thinner than older, Allosaurus-informed restorations.
- Treat the foot as digitigrade: the metatarsus and proximal-to-distal toe chain determine contact; do not add a flat human-like heel/sole. For a display pose, claws/toe tips must reach the ground and all transitions should remain attached.
- Build a clear ankle-to-metatarsus transition, then separate proximal, middle and distal toe segments. Connect them with slight overlaps; step down cuboid size for claw/toe tips (never use tapered geometry in the rigid-cuboid style). Keep each claw attached to its distal phalanx. A reduced hallux sits farther back and above the main ground-contact surface.
- Remove broad generic paw pads and block heels that hide the digits. Check toe count and ground contact from front, side and three-quarter renders.

### Manus (hand)

- Tyrannosaurid hands have two functional clawed digits. The manus should read as a compact metacarpal/palm and two short, separately rooted digits, not a human hand or two thin hanging rods. Model the phalanges and claws as short overlapping rigid cuboids, with a compact grasping curl.
- A GSA abstract reports a T. rex specimen with a fused, slightly flexed third manual digit. The exact frequency/variation and external soft-tissue expression are unresolved, so two digits are a clear, conventional stylized choice, not an absolute statement that every specimen had only two rays.
- Forelimb orientation and precise soft-tissue pose are reconstruction choices; fossils support the two-digit structure more strongly than a specific pose. Keep the tiny adult arms close to the chest, and label exact wrist rotation as an artistic interpretation.

### Review gate for this species

- Render skull/mouth, both hands and feet as close-ups in addition to the full body. Check mouth cavity depth, tooth visibility, jaw separation, eye position, two-digit hand readability, three separate foot digits, ankle/foot continuity, claw attachment and ground contact. Correct a structural cause and rerender instead of hiding a miss with decorative blocks.

## Uncertainty and artistic choices

- Exact skin covering, lips, keratin, color pattern, soft-tissue proportions and adult feather distribution are not preserved as a complete body impression. The cited AMNH guide treats adult feathering as uncertain and likely reduced. Select a coherent stylized skin treatment and record it as an art choice; do not label it a fossil-observed color map.
- Soft-tissue silhouettes vary across museum mounts and reconstructions. Treat skeletal balance and major limb/head relationships as better-supported constraints than precise cartoon body contours.
- A static display pose with both feet grounded is an artistic choice. Keep the tail and head positions balanced; a one-foot-raised stalking pose requires a genuinely supported pose and review, not just lifting a foot from a two-foot stance.

## Applied test-model decisions

For the first Rei intake test, the owner chose Studio-Assembled Solid Voxel and declined generated reference sheets. The candidate uses an adult *T. rex* body plan, a scaly olive palette, a grounded two-foot pose, a long raised balancing tail, two tiny two-fingered arms and a stepped but animal-readable head. Those style, palette and pose details are artistic choices, not observed fossil facts. No external images are used as identity references.
