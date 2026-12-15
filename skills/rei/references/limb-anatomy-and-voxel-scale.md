# Limb Anatomy & Joint Transitions and voxel scale

Research and owner-approved visual lessons saved 2026-10-18. Apply across projects only as construction guidance; each project's references and creature identity still control the result.

## Named modeling pass

Use **Limb Anatomy & Joint Transition Pass** when a creature's legs, arms, feet, or articulated appendages look like stacked blocks or fail to connect convincingly. Map the load path from shoulder/hip through upper segment, elbow/knee, lower segment, wrist/carpus or hock/ankle, and into the paw, hoof, hand, or talons. Give each segment a species-specific mass and taper; make the joint change direction or width for a reason; show the transition into the distal structure. Check contact and pivot clearance in side and front views, plus the actual load/contact pose. Keep hidden construction decisions distinct from visible reference facts.

## Horse-like anatomy guide

Owner supplied an angular horse model as a positive anatomy reference for the unicorn. Visible lesson: the shoulder and upper forelimb form one connected sloping mass; upper and lower limbs taper distinctly; the carpus is readable as an intentional change of direction/plane; the pastern and hoof remain aligned; the hind limb has an angled hock transition; and each hoof grows naturally from the lower leg rather than appearing as a shoe block. The body has a continuous ribcage, tucked waist and croup, while the head, arched neck, mane, tail dock, and feet remain recognizable structures. This is an artistic anatomy benchmark, not a veterinary proportion chart or a request to copy its surface style. For unicorns, read [species-horse.md](species-horse.md) and [feet-hooves-paws-and-talons.md](feet-hooves-paws-and-talons.md); preserve the pet's approved fantasy features and rigid angular style.

## Solid voxel scale benchmark

Owner identifies the game's `outputs/models/original-trex-studio-voxel-20261018` asset as a good use of Studio-Assembled Solid Voxel. The actual reviewed renders show large, readable hard-edged cuboids assembled into coherent skull/jaw, ribcage/waist/hip, upper/lower limb, hock/metatarsus/toes, and tail masses. Detail is added as selected protruding blocks (scutes, facial layers, teeth and claws); broad surfaces are not covered by dense micro-cubes. Preserve a hierarchy of block sizes: major anatomy first, medium joint/armor/face forms second, small accents only where the camera and reference support them. Do not voxelize every detailed source surface into a fine regular grid. Tune block scale from rendered silhouettes and compare against the actual T. rex hero/side/foot renders; the T. rex's species anatomy is not a template for other pets.

## Reusable animal research and limits

- Cornell Lab Bird Academy describes primaries anchored to the wing skeleton, overlapping secondaries forming the lifting surface, and tail feathers fanning for steering. Model a bird wing as a shoulder-to-wrist support with overlapping flight-feather layers, not a thin flat plate; individual species still differ. [Cornell Lab, Everything You Need To Know About Feathers](https://academy.allaboutbirds.org/feathers-article/), researched 2026-10-18.
- Cornell Lab's glossary describes the bird tibiotarsus and tarsometatarsus. A bird's visible long lower leg is not a mammal-style calf; model the knee high/feather-hidden where shown, the hock, tarsus and toes as a connected chain. [Cornell Lab, Bird Terms](https://academy.allaboutbirds.org/bird-academys-a-to-z-glossary/), researched 2026-10-18.
- University of Illinois veterinary resources distinguish canine forelimb carpus and foot from hindlimb stifle, hock and tarsus. Use the correct chain for doglike/catlike pets instead of copying the horse wrist/hock treatment. [Illinois Vet Med, Forelimb](https://vetmed.illinois.edu/demo-sa-orthopedics/orthopedic-exam-forelimb/), [Hindlimb](https://vetmed.illinois.edu/demo-sa-orthopedics/orthopedic-exam-rearlimb/), researched 2026-10-18.
- Animal Diversity Web's Felidae overview reports digitigrade stance, five foredigits and four hinddigits, and retractile claws. Use feline scapular/shoulder mass and paw structure only for feline pets; retain the chosen stylized counts visible in the approved sheet. [ADW, Felidae](https://animaldiversity.org/accounts/Felidae/), researched 2026-10-18.
- Cephalopod arms/tentacles and fish fins are not limb joints. Their species-specific taper, attachment, rays/suckers, and movement must be planned using the approved views and suitable taxon sources. Do not apply the hoof/paw/hock recipe to them. [ADW, Cephalopoda](https://animaldiversity.org/accounts/Cephalopoda/), researched 2026-10-18.

## Review rules

### Exercised converter lessons (2026-10-18)

During the first phoenix anatomy candidates, the cuboid detector incorrectly took the absolute value of each face-normal coordinate before checking orthogonality. This misclassifies arbitrarily rotated cuboids and needlessly breaks them into a regular grid. Compare whole normal directions up to sign instead (`abs(dot(n, existing))`), retaining orientation for the orthogonality test. Actual candidate conversion preserved 973/805 authored cuboids for Prism/Aurora respectively. Preserve meaningful anatomical frames and intentional large blocks before tuning any voxel size.

A body-scale conversion cell can erase a small boolean-cut bill or orbital host while its already-cuboid nasal/eye pieces remain in place. Use an appropriate local detail scale or deliberately authored cuboid host; inspect the actual facial result and attachment, not counts alone. The exercised smaller facial cell removed the reported detached Aurora nasal detail, but introduced/retained hidden-face and coplanar findings requiring further cleanup. This is a useful repair, not proof that the candidates are finished.

For rigid cuboid animation, express breathing through small rigid motion instead of scaling the torso's axes. Distinguish a real knee from a bird's hock in the geometry and skeleton. A separate thigh plus a lower two-link contact solver is a limited implementation choice; do not describe it as complete three-joint IK. Review matched poses when reference views show different wing positions.

Do not confuse pixel detail with anatomical quality. First compare the primary silhouette, segment lengths, joint placement and attachment. Then compare secondary armor/feathers/fur and tertiary claws or gems. If the whole model looks noisy, increase intentional cuboid size and reduce repeated surface pieces before adding details. Inspect front/side/rear/top as relevant and actual action/contact poses. Record unresolved mismatches; successful export is not approval.
