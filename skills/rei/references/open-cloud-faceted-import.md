# Durable faceted import — observed 2026-10-19

The owner-authorized Open Cloud route produced approved package assets for all42 pets under creator1839214684. No paid upload or place publication occurred. The prior temporary opaque-content route remains unsuitable: its surfaces disappeared on serialization/reload.

## Proven steps

- Read the owner-specified credential privately, check enabled/expired state, creator identity and Assets Read/Write scopes through Roblox introspection. A valid key can have zero scopes. Save only an encrypted local connection outside the workspace; never include credentials in logs, payloads or shared archives.
- Upload FBX as Model, not Mesh. Use expectedPrice=0. Record accepted operation IDs immediately, then poll for completed asset IDs and moderation. Resume accepted operations after network interruptions; do not repost them. Retry only confirmed terminal failures, retaining failed operation history.
- Keep an authoritative journal per pet when uploading concurrently. A shared JSON journal alone can lose another worker's results. The current batch used two bounded workers.
- The first rigged FBX imported permanent meshes but lost flat material regions. Export exact source triangles as static bone/material groups with deterministic names and a saved index map. Restore their recorded sRGB palette, then weld to the existing native rig.
- Measured conversion: Blender(x,y,z) → Roblox(-x,z,y), at100× scale. Export the inverse: Roblox(x,y,z) → Blender(-x,z,y). This inverse has positive determinant, so retain triangle winding. Validate every imported center and size; the initial left/right flip was caught by these checks. Moving centers alone would leave internally mirrored meshes.
- Normalize imported units, set exact source bounds/center, restore colors and precise rendering, and bind each group to the original source bone. Preserve original clips, eyelids and seat offsets. Apply the owner's complete model scale once.

## Actual evidence and remaining gates

All42 isolated candidates, totaling2941 MeshParts, retained permanent MeshIds, source rig attachments and owner scales through SerializationService round trips. Selected uploaded meshes retained triangle counts and signed volumes. A close actual Studio capture of the serialized Sapphire Wolf showed restored facets/colors. All42 rigs were posed with native clip transform math in Edit, including Leviathan Slither; this is not full runtime playback approval.

A subsequent seven-row capture returned identical blank white images as Studio closed/disconnected. These are failed evidence. Active templates had not yet been replaced. Reconnect, inspect real rendered results, then perform the protected active/cache swap with the old owner templates retained in rollback. Do not treat an approved upload, valid MeshId, blank capture or editor pose as complete art/runtime approval.

Official references consulted2026-10-19:

- https://create.roblox.com/docs/cloud/auth/api-keys
- https://create.roblox.com/docs/cloud/guides/usage-assets
- https://create.roblox.com/docs/reference/engine/classes/SerializationService

The coordinate/material behavior above is specific measured behavior for this configuration, not a universal exporter default.
