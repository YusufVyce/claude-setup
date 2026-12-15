# Clean faceted creature construction

Owner-selected project direction, 2026-10-19. Example screenshots show large
deliberate angular surfaces on dinosaurs, crocodiles, sharks, mammals and birds.
Do not reproduce screenshot pixelation as small geometry cells.

- Use connected primary volumes with intentional planar contours, taper, joints,
  substantial feet/hands, thick wing/fin membranes and embedded detail roots.
- Sharp faceted meshes, wedges and tapered polyhedra are valid. This direction
  differs from the separately selectable rigid-cuboid-only preset.
- Preserve material boundaries and flat colors. Do not globally voxelize,
  auto-smooth, blur colors, fuse facial components, or replace a continuous
  diagonal plane with a staircase of tiny boxes.
- Diagnose original source faults separately from conversion artifacts. A direct
  surface transfer removes sampling residue but does not fix unsupported source
  ornaments, bad anatomy, contact, or reference likeness.
- Preserve actual owner sizes and matching articulation. Review source and
  engine views plus bound movement before a roster-wide replacement.

## Observed direct surface transfer

In the actual 2026-10-19 Studio session, CreateEditableMesh followed by
CreateDataModelContentAsync and CreateMeshPartAsync produced a static MeshPart.
Use this in Edit to prepare templates, never regenerate geometry in gameplay.
Keep explicit flat face normals, reverse winding when swapping handedness,
convert linear Blender palette colors to sRGB exactly once, and retain separate
rigid bone/material ownership. Review actual saved/reloaded appearance and
client replication; API success alone proves neither.

Primary documentation, consulted 2026-10-19:
- https://create.roblox.com/docs/reference/engine/classes/AssetService
- https://create.roblox.com/docs/reference/engine/classes/EditableMesh
- https://create.roblox.com/docs/art/blender

Unresolved: per-asset source attachments, visual quality, complete place reload,
and representative-device performance require their own evidence.
# Required attachment and persistence follow-up

Before installing a direct mesh transfer, apply [Faceted attachment and Roblox persistence lessons](faceted-attachment-and-persistence-lessons.md). Current-session opaque mesh content failed a serialization/reload check in the owner's Studio build; correct temporary rendering is insufficient for delivery. Keep active templates protected until a persistent import passes.

