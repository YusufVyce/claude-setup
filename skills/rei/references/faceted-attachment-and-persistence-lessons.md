# Faceted attachment and Roblox persistence — observed 2026-10-19

## Geometry repair findings

Directly transferring an authored angular mesh avoids voxel stair-stepping, but does not repair actual unsupported components. In the current 42-pet roster, raw source review identified 82 unsupported details across nine pets. Exact Fresh-component/world-bounds matching identified the components before correction. Isolated corrected Fresh and Rigged copies retain the original rigs/actions and front-facing feature layouts.

- Recessed eye plates need real rear depth into their skull/socket backing. Preserve the visible eye aperture and front plane; extend the hidden back, rather than moving the eyes out of their sockets.
- Crystal/spine roots must enter the actual trunk/skull. Preserve the tip and intermediate profile and correct the root itself. Verify the constructor's vertex order first.
- Teeth must emerge from the mandible. Seat their root ring without replacing the tooth with a generic primitive or moving its visible tip.
- Rivets, nostrils, bridle straps, gold scale fittings and wing stars need explicit semantic host geometry. Fit to the relevant actual surface, not an unrelated nearest part or a host bounding box.
- Transfer source edits to a bound joined mesh only after matching its world-space vertices. Abort on missing hosts, unmatched vertices, conflicting coincident changes, or absent support rays. Apply the object's inverse transform when writing local vertices; do not double-apply owner scale.
- A planar rear layer may overhang a tapered host at its corners. Sample the layer and its center against the explicit host, then extend the back as a plane until its supported region embeds. Inspect the resulting silhouette and attachment in a real render.

Focused recheck: all nine corrected sources report no floating islands at the recorded 0.025 world-unit tolerance. This does not prove every moving attachment, exact reference likeness or watertightness. Coplanar overlaps remain a separate finding. Diagnose them by original component, bone and material; same-color contact seams and different-color overlapping feather/armor faces need different treatment. Do not erase ornaments or fuse different anatomical segments to silence a report.

## Critical failed Studio persistence route

Observed in the user's actual Studio place, 122919825752892:

1. `CreateEditableMesh` → `CreateDataModelContentAsync(Content.fromObject(editable))` → `CreateMeshPartAsync(content)` can render correct surfaces in the current session.
2. The returned mesh content is opaque and has no ordinary uploaded MeshId. After the place reopened, earlier candidates lost content and rendered as bounding boxes. Their `MeshContent.SourceType` became `None`.
3. An explicit `SerializationService:SerializeInstancesAsync` / `DeserializeInstancesAsync` round trip reproduced the loss. Actual official Studio captures confirmed the boxes.
4. Subtracting a distant cutter through either GeometryService or the legacy BasePart operation did not establish durable geometry. The round-tripped probe still rendered as boxes. Do not treat this as a persistence workaround.
5. `AssetService:CreateAssetAsync` was advertised in official documentation but returned `CreateAssetAsync and CreateAssetVersionAsync are not available yet` in this Studio build. No asset was created by the pilot attempt.

Therefore these temporary candidates must not replace active templates. Mark them as requiring persistent import and use the normal Studio 3D Importer or an authorized, configured asset upload route. Verify actual saved/reloaded geometry and then runtime replication/animation. Never equate a successful temporary mesh creation, a preserved instance name/Size, or a JSON/FBX export with a durable Roblox import. Preserve owner templates and scale settings while resolving this gate.

Primary API references, consulted 2026-10-19:

- https://create.roblox.com/docs/reference/engine/classes/AssetService
- https://create.roblox.com/docs/reference/engine/classes/EditableMesh
- https://create.roblox.com/docs/reference/engine/classes/SerializationService
- https://create.roblox.com/docs/reference/engine/classes/GeometryService
- https://create.roblox.com/docs/reference/engine/datatypes/Content

The runtime observations above are specific measured results, not a guarantee that all Studio versions or documented future APIs behave identically.
