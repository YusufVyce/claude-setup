# EL4CTEO Blender workflows in Rei

Installed 2026-10-18 at owner request from https://github.com/EL4CTEO/blender-skills, commit `71d031dab8bc6729504d11a78cbe91945401045f`. MIT copyright and license are retained in [the bundled toolkit](../toolkits/el4cteo-blender-skills/LICENSE). All 22 skills are installed separately in the user's Codex skills directory. Portable copies, including each skill's scripts/references and the shared helper, are included under `toolkits/el4cteo-blender-skills/` so Rei can be shared without depending on this workstation's installation paths.

## Read only the workflow needed

Start with [Blender Core](../toolkits/el4cteo-blender-skills/skills/blender-core/SKILL.md). Follow its sibling links/routing within the bundled `skills/` directory. The useful creature routes are:

- [Scene setup](../toolkits/el4cteo-blender-skills/skills/blender-scene-setup/SKILL.md): units, collections, explicit names and organized scenes.
- [Hard surface construction](../toolkits/el4cteo-blender-skills/skills/blender-hardsurface-modeling/SKILL.md): context-safe operations and geometry cleanup. Bevels and smoothing are optional for other styles; the selected strict solid voxel preset keeps zero bevels and rigid cuboids.
- [Character rigging](../toolkits/el4cteo-blender-skills/skills/blender-character-rigging/SKILL.md) and [animation](../toolkits/el4cteo-blender-skills/skills/blender-animation/SKILL.md): skeletons, attachments, actions, contact, timing and export baking. For rigid voxel assets each component retains single-segment ownership; do not add deforming skin or shape keys merely because a workflow demonstrates them.
- [Asset QA](../toolkits/el4cteo-blender-skills/skills/blender-asset-qa/SKILL.md): detached parts, normals, scale, geometry and visual review. Configure scale/contact tolerances for the actual model. Inspect intentional overlapping blocks and articulated clearances before changing them; blindly welding all blocks can destroy pivots and the approved style. Record actual findings and corrections.
- [Lighting/lookdev](../toolkits/el4cteo-blender-skills/skills/blender-lighting-lookdev/SKILL.md), [rendering](../toolkits/el4cteo-blender-skills/skills/blender-rendering/SKILL.md): consistent multi-view and motion evidence.
- [Game optimization](../toolkits/el4cteo-blender-skills/skills/blender-game-optimization/SKILL.md), [export](../toolkits/el4cteo-blender-skills/skills/blender-export-pipelines/SKILL.md), [automation](../toolkits/el4cteo-blender-skills/skills/blender-pipeline-automation/SKILL.md): measured budgets, explicit selection, reproducible export and batch jobs.

UV, PBR, baking, sculpting, geometry nodes, facial animation, simulation, weather and addon workflows are available in the bundle when the asset calls for them. They do not change the current pet art direction or authorize external actions.

## Compatibility and precedence

Upstream targets Blender 5.2+. This project's actual runtime is **Blender 4.5.14 LTS**, verified with the installed core environment report on 2026-10-18. The read-only report completed successfully; it does not establish that every upstream script works on 4.5. Check actual `bpy.app.version` and API availability before invoking a helper. Adapt a project-local copy when needed; preserve the upstream snapshot. For example, this runtime exposes `BLENDER_EEVEE_NEXT`, whereas the upstream 5.2 guide uses `BLENDER_EEVEE`. Do not upgrade Blender or migrate existing assets as an incidental installation step.

Rei's owner rules, approved references, anatomy breakdowns, style choice and motion review remain authoritative. Source examples and claims of testing/professional quality are upstream documentation, not evidence that a particular current pet passed review. Use concrete reports plus actual inspected renders/playback. Preserve editable sources and distinguish unreviewed candidates from approved models.

## Installation evidence

The Codex installer installed 22 named skills without replacing existing directories. The core `env_report.py` ran under the local Blender runtime and reported its version, available engines, scene and addon capabilities. The portable bundle includes the original license. Skill discovery becomes available on the next user turn; bundled instructions can already be read by path.
