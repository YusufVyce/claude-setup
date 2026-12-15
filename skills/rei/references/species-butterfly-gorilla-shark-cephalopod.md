# Butterfly, gorilla, shark and cephalopod construction notes

Research date: 2026-10-18. These notes support the owner's InfinityButterfly, RiftbornTitan, RiftbornMawshark and RiftbornKraken revisions. They describe biological analogs; the approved fantasy sheets remain the design authority.

## Adult butterfly

Adult insect structure separates head, thorax and abdomen. Six legs and both wing pairs attach to the thorax; do not attach the rear legs to an abdomen as if it were a mammal's pelvis. Butterflies generally have slender antennae with clubbed/truncated ends. Wing veins branch through continuous scale-bearing surfaces; gaps between colored regions are not wing anatomy.

Construction: distinguish larger forewing and smaller hindwing lobes, maintain independent thoracic hinges, real sheet thickness, contiguous color regions and supported veins. Coxa, femur, tibia and tarsus must be recognizable small jointed segments. Keep the abdomen small and segmented rather than giving it a humanoid torso. Preserve the fantasy wing outline and gold ornament layout.

Sources: [Smithsonian, Butterflies and Beyond](https://naturalhistory.si.edu/education/teaching-resources/life-science/butterflies-and-beyond), read, including its antenna/scales discussion and linked butterfly photograph. [Butterfly Conservation, Butterfly Body Parts](https://butterfly-conservation.org/discover-and-learn/activities-and-resources/butterfly-body-parts), indexed excerpt supported thoracic attachment; full page returned 403. The previously indexed Florida Museum educator PDF redirected to a 404 page, so no full-text access is claimed.

## Gorilla

Gorillas have stocky bodies, short muzzles, strong jaws, long arms, bent hind legs and large grasping hands. Knuckle walking bears weight on curled fingers. Their feet are plantigrade and five-digit, not canine hock-and-paw constructions or hooves. Actual primate shoulders and muscle groups must produce the upper-arm and forearm silhouette.

Construction: broad scapular/upper thoracic mass, head seated between the shoulders, chest sloping into a compact abdomen/pelvis. Model the deltoid cap, anterior biceps, posterior triceps, narrower elbow/olecranon, fuller proximal forearm and tapering wrist separately enough to affect the silhouette. Connect a broad metacarpal/palm fan, thenar/hypothenar regions, four curled fingers and thumb. Rear calf ends at an ankle, heel and plantigrade sole; include forward toes and an inward hallux with flat nails. Fit armor around the tissue rather than using rectangular sleeves to hide two box-shaped limb segments. These muscle-volume prescriptions are modeling synthesis, not measured anatomical dimensions from the source.

Sources: [University of Michigan ADW, Gorilla gorilla](https://animaldiversity.org/accounts/Gorilla_gorilla/), physical description read. [Gorilla SSP Resource Kit](https://gorillassp.org/GorillaSSP/media/Gorilla-SSP-Files-Documents/General/Gorilla-Resource-Kit_2009.pdf), indexed 36-page PDF; subsequent text/page fetches partly timed out, so do not claim a full visual study of its pages. ADW's pictures page was opened; text extraction did not expose its image links.

## Shark anatomy for a fantasy land creature

The white shark has a relatively short conical rostrum, a large triangular first dorsal fin, a caudal keel and a crescent-like tail. Its teeth are broad triangular blades, with more slender lower teeth. Gill openings lie behind the eye/head region. Most sharks have five gill openings, with exceptions; the exact fantasy sheet count is unresolved.

Construction: give the Mawshark a tapered three-dimensional snout and supported rear jaw hinge, continuous gum arcs and mouth depth; teeth need attached roots, not detached spikes. Its approved arms/legs remain fantasy anatomy. Build those as coherent load-bearing shoulder/upper-limb/elbow/forearm/wrist/hand and thigh/calf/ankle/foot chains. Retain pale ventral regions and a narrowing tail peduncle with attached fins. The fantasy tail may retain a somewhat larger upper lobe; do not incorrectly present that exaggeration as an exact white-shark tail. A real shark does not supply a biological precedent for a mammalian limb/torso skeleton.

Sources: [Florida Museum, White Shark](https://www.floridamuseum.ufl.edu/discover-fish/species-profiles/white-shark/), distinctive features and dentition read, linked photograph opened. [Florida Museum, Shark Anatomy](https://www.floridamuseum.ufl.edu/discover-fish/sharks/anatomy/), lateral/ventral/head/fin diagram index inspected. [Atlantic Shark ID guide](https://www.floridamuseum.ufl.edu/discover-fish/sharks/id-guide/), distinguishes five-, six- and seven-gill groups.

## Kraken / cephalopod analog

Cephalopod eyes belong below the mantle near the arm crown. Octopuses have eight arms; squid have eight arms and two feeding tentacles. A beak lies within the arm crown. The fantasy reference's eight appendages are retained; do not add two limbs merely to turn it into a literal squid.

The rejected Kraken had two explicit raised `HeavyOrbitBrow` beams. Their removal is an owner-directed design correction. Keep the recessed eye opening and supporting mantle armor; do not replace them with detached human eyebrow strips. Its stern expression is fantasy art direction, not a claim that a real squid has those eye shapes.

Source: [Monterey Bay Aquarium, Cephalopods](https://www.montereybayaquarium.org/animals-the-ocean/animals-a-to-z/cephalopods), mantle/limbs/beak anatomy read.

## Execution lessons from these revisions

- A partial wing left after repeated boolean inlays cannot be restored just by changing voxel sampling. Diagnose the authored solid. Reconstruct its complete original outline as continuous cuboid regions when that is the defect.
- A silhouette that still reads as two sticks/prisms needs primary muscle and joint reconstruction, not another armor-detail pass.
- Repeated surface seating must update stored `layer_root` and `layer_tip` coordinates. Otherwise a second seating pass applies an incorrect displacement from stale metadata.
- Inspect unarmored anatomy and actual evaluated mesh motion as well as the dressed render. Record remaining mesh/likeness problems separately from successful exports.
