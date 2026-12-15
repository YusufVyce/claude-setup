# Advanced creature construction and review

Use for demanding reference replicas, complex anatomy, dense creatures or a roster with rejected drafts. This is an execution standard, not a promise of superiority over artists. The standard is supported by the actual model and review evidence.

## Work from observations to construction

Create one [creature worksheet](../templates/CREATURE_WORKSHEET.md) per asset. Open actual references first. Mark each decision as observed, hidden construction choice, or unresolved. Preserve the reference's deliberate stylization. Anatomical knowledge explains how the shown shape connects and moves; it does not authorize a different silhouette.

### Establish a reproducible reference frame

Record source image/version, relevant crops, front/up axes, grounded plane, neutral stance and view direction. Distinguish orthographic views from perspective hero views. Do not distort a model to compensate for a wide-angle reference, or claim a match from a flattering camera. Record that the view is approximate when projection cannot be recovered.

Use landmarks appropriate to the species: skull extremities and jaw hinge; eye centers and muzzle end; neck base and chest/hip extrema; shoulder/elbow/wrist and hip/knee/ankle; soles/toe tips; wing roots/elbow/wrist/primary tips; tail root and major bends. Compare normalized ratios such as skull length to ribcage length, head width to shoulder width, and wingspan to trunk length. Image ratios constrain design; they are not invented physical measurements. If views conflict, compare original authority and label the discrepancy.

### Trace the anatomy beneath the styling

Explain the creature's actual support and movement before decorating it:

- **Head:** cranial vault/occiput, temporal/orbital structure, nasal bridge and muzzle or beak, zygomatic/masticatory region where appropriate, posterior mandible and hinge, mouth cavity, rooted teeth, ear/horn/crest roots. Model the visible depth and plane transitions; avoid an interchangeable cube with detached facial stickers.
- **Trunk:** connected neck into shoulder/scapular mass, ribcage/keel, abdominal tuck, pelvis/haunches and tail root. Read the side/back construction. The same longitudinal prism must not stand in for a horse, bear, lizard and gorilla.
- **Limbs:** identify the actual segments and load-bearing contacts. Plantigrade, digitigrade, unguligrade, grasping, knuckle-walking and splayed reptile limbs require different joint paths, feet and contact poses. Reproduce the stylized proportions actually shown.
- **Flying anatomy:** distinguish arm/forearm/wrist and primary/secondary/covert rows from membrane fingers/bays. Trace where each feather or membrane is supported. A flat fan or disconnected diamond field is not a constructed wing.
- **Extended anatomy:** describe the continuous tail/coil/tentacle/trunk centerline, root, taper and bend support. Know which side has suckers, belly scales, fins or hair. Preserve appendage counts and identity.
- **Surface structures:** distinguish anatomy, fur/feathers/scales, armor, straps, ornaments and material markings. A color patch may be an inlay/texture rather than raised geometry. A mane grows over a neck; armor fits a body. Identify actual roots and growth/overlap directions.

For a fictional creature, use visible structure and the intended movement as evidence. An unknown internal mechanism can be a practical hidden design decision, but must not be presented as observed anatomy.

## Build with a three-scale hierarchy

1. **Primary forms:** complete connected body volumes, silhouette, anatomical proportions and joint positions. Inspect front/side/top before detail. If the torso or head is wrong, repair it here.
2. **Secondary construction:** actual facial planes/muzzle/jaw, muscle masses, feet/digits, wing structure, mane/fur/feather rows, armor shells and equipment mounts. Keep thickness, overlap and negative spaces coherent from all relevant views.
3. **Tertiary details:** observed seams, small plates, vents, fasteners, scales/studs, surface accents and material variation. Their scale and placement must match the reference and remain readable at the game camera distance.

Do not increase component counts to simulate quality. Prefer a few accurate major forms over noisy detail hiding weak anatomy. Vary geometry because the reference changes form, not randomly. Keep sharp block-only construction when requested; faceted intentional volumes still need correct shape and depth.

## Topology, surfaces and attachment

Use closed solids where thickness is visible; remove unintended internal scraps and normal errors. Preserve silhouette-critical geometry before decimation. Rigid segmented styles can use rigid attachments; deforming joints need topology/weights designed for their range. Do not apply a generic automatic rig as proof of anatomical correctness.

Keep explicit component identity, anatomical host, attachment bone and construction role. Seat detail roots against the correct actual surface using measured geometry/rays where useful; bounding-box proximity alone is insufficient. Preserve full feature clusters during proportional changes. Regenerate matching rest endpoints, attachment transforms and deformation fields when anatomy changes. Distal detail and stud relief must follow the same deformation as their supporting membrane or shell.

Avoid z-fighting and unintentional floating tips/roots. A detail can be intentionally suspended only when the reference and its mount explain that suspension. Review attachment in poses, not only at rest.

## Materials and presentation

Save both neutral geometry review and material review. Use a consistent camera and comparable framing for before/after images. Record display/view transform and lighting. Geometry-only Workbench can expose structure but cannot verify the actual shader, normal map, metalness, glow or texture transfer. Use an actual material render for those claims.

Separate material color boundaries, roughness, metal-like accents and emissive regions intentionally. Check color management before remodeling a washed-out or dark asset. Retain physical texture pitch after resizing; do not let a tiny stud pattern obscure small beaks, pupils, teeth or thin feathers. Do not add textures to a project that requires built-in Studs-only map surfaces.

## Authored movement from anatomical mechanics

Plan a motion brief for each species and action: intent, tempo, support contacts, center-of-mass path, major joint motion, anticipation, force/contact, follow-through and recovery. Tail/ear/feather lag supports the action; it must not compensate for a mechanically wrong core pose.

- Walk/run: distinguish the species' gait and phase pattern. Maintain support and balance, actual upper/lower leg movement, appropriate toe/hoof/knuckle roll, stride length and contact height. Inspect foot locking/sliding, knee/hock direction and shoulder/hip weight transfer.
- Flight: deliberate shoulder excursion, elbow/wrist relationship, supported feather/membrane motion, downstroke versus recovery, body pitch/heave and folded feet. Derive rotations from the actual rest wing direction; do not copy angles from a differently oriented wing. Inspect head/body clearance and extreme deformation.
- Jaw/actions: use the posterior hinge, maintain supported cheeks/gums/teeth and mouth depth, avoid separating a face from its skull. Review contact/clearance and recovery, not merely the open-mouth frame.
- Coils/tentacles/swimming: preserve centerline continuity and overlapping joints; choose distributed bending, support/brace or fin motion appropriate to that body. Legless assets are not certified by empty foot-contact diagnostics.

Inspect actual bound mesh poses and playback, including transitions and loop seams. Numeric probes can identify defects; they do not establish natural or high-end movement. Reusing a retained cycle must be described as retained/rebound motion, not newly authored premium animation.

## Part-correspondence review and completion

Record a verdict per asset and the exact evidence reviewed. Use the [review record template](../templates/ASSET_REVIEW.json). Review each asset individually; never mark a whole roster finished because a pilot or exports passed.

| Stage | Required evidence |
| --- | --- |
| Identity | Correct creature, mood, silhouette and appendage/equipment counts versus actual references |
| Primary anatomy | Compared full depth/proportions, connected body, stance, joint/contact layout |
| Part construction | Corresponding head/face/feet/wings/tail/mane/armor parts match reference volume, placement, attachment and detail layout |
| Motion | Actual bound playback and needed extreme/contact/transition views reviewed; defects corrected or explicitly open |
| Surface/material | Neutral geometry plus actual material presentation reviewed where material claims are made |
| Delivery | Current editable source, matching rig/actions, exports, relative resources and readable handoff |
| Target engine | Import/scale/material/collision/animation/performance status stated separately and verified only in that engine |

Use pass/partial/fail/not verified only for the specific evidence. Keep owner approval separate. A draft can be delivered for review; it must not be disguised as an exact finished replica. Conversely, do not invent an approval stop for routine corrections already authorized. Keep working on the diagnosed causes, inspect again and state the real remaining differences.

## Fast work without quality drift

### Style references and fitted decoration — observed lesson, 2026-10-18

When the owner selects another creature as a **style** reference, separate its construction language (plane shapes, layer thickness, ornament rhythm, material boundaries and surface treatment) from its species anatomy. Preserve the target animal's body plan and identity. Do not copy antlers, digit structure, proportions or coat color merely because they appear in the style example.

For armor or cloth, fitting only outline vertices can leave the underlying body's bulge poking through the middle. Inspect the complete covered area in actual renders. A rigid or hanging panel can use an envelope that clears sampled host surfaces across its interior, with proper thickness and visible straps/roots at real support points. A fitted/deforming panel needs corresponding surface conformance and articulation clearance. Preserve the thickness of moved ornaments by translating an assembly coherently; projecting every vertex to one surface value can flatten it.

Reuse primitive construction utilities, camera/measurement tools and file operations. Do not substitute species templates for observed anatomy. Preserve approved assets and reuse their quality principles without copying their anatomy into other creatures. Batch independent renders/exports, but inspect the results and fix per-asset failures. Stop failed jobs from silently passing on stale files. Preserve a versioned source and a review ledger so a long roster pass can resume without redoing successful work.
