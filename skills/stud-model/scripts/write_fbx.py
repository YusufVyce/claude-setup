# blender -b --factory-startup --python write_fbx.py -- <Name>_geo.json
# Builds one mesh object per piece (<Name>_<piece>) sharing one atlas material, exports <Name>.fbx.
import bpy, json, sys

G = json.load(open(sys.argv[sys.argv.index("--") + 1]))
NAME = G["name"]
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
mat = bpy.data.materials.new(NAME + "_Mat"); mat.use_nodes = True
nt = mat.node_tree
bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(G["png"]); tex.interpolation = "Closest"
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.8
for piece, g in G["pieces"].items():
    me = bpy.data.meshes.new(f"{NAME}_{piece}")
    me.from_pydata(g["verts"], [], g["faces"])
    uvl = me.uv_layers.new(name="UVMap")
    for i, lp in enumerate(me.loops):
        uvl.data[i].uv = g["uvs"][lp.vertex_index]
    me.materials.append(mat)
    me.validate(); me.update()
    ob = bpy.data.objects.new(f"{NAME}_{piece}", me)
    scn.collection.objects.link(ob)
for o in scn.objects: o.select_set(True)
bpy.ops.export_scene.fbx(filepath=G["fbx"], use_selection=True, object_types={"MESH"}, mesh_smooth_type="FACE",
                         path_mode="COPY", embed_textures=True)
print("EXPORTED", G["fbx"])
