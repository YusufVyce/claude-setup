# Into Roblox

## Import

1. In Roblox Studio, choose **File > Import 3D** and select `<Name>.fbx`. Keep the imported rigged model; the exporter includes a Root skeleton even for static props. You should get a Model named `<Name>` with one MeshPart per colour key.
2. Open **View > Command Bar**, paste all of `<Name>_roblox_setup.luau`, and press Enter. It sets the palette colours, applies Neon to keys marked glow, SmoothPlastic to keys marked smooth, and the stud MaterialVariant to other keys when studs are enabled.

The import step is performed in Studio. If a supported Roblox Studio integration is available, it may be possible to run the setup script after you import the FBX; the import itself still needs to be completed in Studio.

## Studs and materials

The stud look in Roblox uses a `MaterialVariant` in `MaterialService`: a colour map and normal map, one stud per tile (`StudsPerTile = 1`). The exporter generates UVs so the studs tile at roughly one cell per stud.

- If the game already has a MaterialVariant with "stud" in its name, the setup script reuses it.
- If it does not, the setup script creates `MaterialService.Stud` with the community "2022 studs" texture IDs used by the original pack (`rbxassetid://10509831729` colour and `rbxassetid://10509831753` normal). Replace those IDs if you use your own textures: `textures/stud_color.png` and `textures/stud_normal.png` are now your custom stud tile (made from `textures/stud_source.png`; the old pair is in `textures/old/`). Upload both in Studio and put the new ids in the setup script (COLOR_MAP / NORMAL_MAP). The Blender preview still draws its own procedural studs.
- To make the model without studs, build with `--no-studs` or set `STUDS = false` at the top of the setup script.
- Keys in `d.glow` become Neon; keys in `d.smooth` become SmoothPlastic. SmoothPlastic is a simplified treatment, not physically accurate metal or glass.

Studs scale with the model. Build the asset at the dimensions it will have in-game rather than relying on scaling after import.

## Animation

Static assets should normally stay on `Root`; they can still be moved as a whole in Roblox. Animated assets need bones with clear names, a valid parent hierarchy, and each part assigned to the bone it should follow. Use `--pose` to test moving joints before export. Example moving parts include doors, lids, wheels, turrets, creature limbs and tails. Do not create unnecessary bones for ordinary props.

## Limits and checks

- The report lists triangle counts by colour. Keep each colour mesh under Roblox's 20,000-triangle limit.
- `--colours` renders each colour mesh separately. Review those before uploading; Roblox moderates imported meshes individually, so a single colour mesh should not create an unintended shape when seen alone.
- Fix unresolved coplanar faces of different colours; they may flicker in Roblox.
- Treat each `FLOAT` report entry as a prompt to inspect that piece. Structural pieces should connect; intentional gaps or floating decorative elements are valid when clearly designed that way.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Parts are grey or white | The setup script was not run, or the model was renamed. `NAME` must match the imported model name. |
| Studs look smeared or cut | The model was scaled after import, or a block is extremely thin. Rebuild at the intended size. |
| A colour flickers | Different-colour faces are coplanar. Check the report and move/sink surface details slightly. |
| See-through holes | A face normal is wrong or a custom shape was built incorrectly; inspect the mesh. |
| Some bones are missing | A bone has no weighted vertices; the builder adds hidden anchors for non-Root bones, but always verify the rig. |
| Asset faces the wrong way | Rotate the Model in Studio. The default front view is from `-Y` in Blender. |
| A colour mesh looks strange on its own | Use `--colours`, adjust the palette assignments or merge that detail into the neighbouring material key. |
