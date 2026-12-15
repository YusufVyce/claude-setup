# blender -b --factory-startup --python rig_animate.py -- <work_dir> <Name> <rig.py> <export_dir>
# Imports <work_dir>/<Name>.fbx + .png (baked by stud-model), joins the pieces into ONE skinned mesh (each piece
# weighted 100% to its own bone), builds the armature from rig.py, keys every animation in rig.ANIMS, and writes
#   <export_dir>/<Name>.fbx            rig + mesh, no animation (3D Importer)
#   <export_dir>/<Name>_<Anim>.fbx     one take each (Animation Editor > Import > From FBX Animation)
#   <export_dir>/<Name>.blend          editable scene
# Bone axes: every bone points straight up (+Y in Roblox / recipe space), roll 0, so in rig.ANIMS
#   rot X = pitch (+ tips the FRONT up; on a leg + swings the foot FORWARD)
#   rot Y = yaw (turn left/right)        rot Z = roll about the back axis (+ swings a part hanging at -x... see SKILL.md)
#   loc   = (x, up, back)  i.e. local Y is up, local Z points to the BACK (-Z local = forward)
import bpy, os, sys, math, importlib.util, shutil
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
SRC, NAME, RIGF, DST = a[0], a[1], a[2], a[3]
spec = importlib.util.spec_from_file_location("rigcfg", RIGF)
rig = importlib.util.module_from_spec(spec); spec.loader.exec_module(rig)
FPS = getattr(rig, "FPS", 30)
PIV, PARENT, ANIMS = rig.PIVOTS, rig.PARENT, rig.ANIMS
PIECE_BONE = getattr(rig, "PIECE_BONE", {})     # optional piece -> bone override (default: same name)
b3 = lambda p: Vector((p[0], -p[2], p[1]))      # recipe (x, y, z) -> blender (x, -z, y)

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.fps = FPS
bpy.ops.import_scene.fbx(filepath=os.path.join(SRC, NAME + ".fbx"))
for img in bpy.data.images:
    img.filepath = os.path.join(SRC, NAME + ".png"); img.reload(); img.pack()
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
for o in meshes:
    piece = o.name.split("_", 1)[1]
    bone = PIECE_BONE.get(piece, piece)
    assert bone in PIV or bone == "Root", f"piece {piece}: no bone/pivot for it in rig.PIVOTS"
    bpy.context.view_layer.objects.active = o
    for x in meshes: x.select_set(x == o)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    vg = o.vertex_groups.get(bone) or o.vertex_groups.new(name=bone)
    vg.add([v.index for v in o.data.vertices], 1.0, "REPLACE")
    for p in o.data.polygons: p.use_smooth = False
for x in meshes: x.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.object.join()
body = bpy.context.active_object
body.name = body.data.name = NAME
mat = body.data.materials[0]; mat.name = NAME + "_Mat"
body.data.materials.clear(); body.data.materials.append(mat)
for p in body.data.polygons: p.material_index = 0
for m in list(bpy.data.materials):
    if m.users == 0: bpy.data.materials.remove(m)
for n in mat.node_tree.nodes:
    if n.type == "TEX_IMAGE": n.interpolation = "Closest"
    if n.type == "BSDF_PRINCIPLED":
        n.inputs["Roughness"].default_value = 0.8
        for k in ("Specular IOR Level", "Specular"):
            if k in n.inputs: n.inputs[k].default_value = 0.2

# ---------------------------------------------------------------- armature
arm_data = bpy.data.armatures.new(NAME + "Rig")
arm = bpy.data.objects.new(NAME + "Rig", arm_data)
scn.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm
for x in bpy.data.objects: x.select_set(x == arm)
bpy.ops.object.mode_set(mode="EDIT")
eb = arm_data.edit_bones
r = eb.new("Root"); r.head = (0, 0, 0); r.tail = (0, 0, 0.5); r.roll = 0
for name, p in PIV.items():
    b = eb.new(name); h = b3(p); b.head = h; b.tail = h + Vector((0, 0, 0.4)); b.roll = 0
for name in PIV:
    eb[name].parent = eb[PARENT.get(name, "Root")]; eb[name].use_connect = False
bpy.ops.object.mode_set(mode="OBJECT")
body.parent = arm
mod = body.modifiers.new("Armature", "ARMATURE"); mod.object = arm


def rest():
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"; pb.location = (0, 0, 0); pb.rotation_euler = (0, 0, 0)


actions = {}
arm.animation_data_create()
for an, A in ANIMS.items():
    act = bpy.data.actions.new(an)
    arm.animation_data.action = act
    rest()
    n = A["frames"]
    tracks = dict(A["tracks"])
    for bname in ["Root", *PIV]:                       # every bone keyed at both ends -> clean loops
        tracks.setdefault(bname, {})
    for bname, tr in tracks.items():
        pb = arm.pose.bones[bname]
        rot = tr.get("rot") or [(0, (0, 0, 0)), (n, (0, 0, 0))]
        loc = tr.get("loc") or [(0, (0, 0, 0)), (n, (0, 0, 0))]
        for f, v in rot:
            pb.rotation_euler = tuple(math.radians(x) for x in v); pb.keyframe_insert("rotation_euler", frame=f)
        for f, v in loc:
            pb.location = v; pb.keyframe_insert("location", frame=f)
    act.use_fake_user = True
    act["frames"] = n
    actions[an] = act
    print("ANIM", an, n, "frames", round(n / FPS, 2), "s")


def export(path, act):
    arm.animation_data.action = act
    if act is None:
        rest()
        scn.name = NAME
    else:
        scn.name = act.name
        scn.frame_start, scn.frame_end = 0, int(act["frames"])
    for x in bpy.data.objects: x.select_set(x in (arm, body))
    bpy.ops.export_scene.fbx(
        filepath=path, use_selection=True, object_types={"ARMATURE", "MESH"},
        apply_unit_scale=True, apply_scale_options="FBX_SCALE_ALL", global_scale=1.0,
        axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE", use_armature_deform_only=True,
        add_leaf_bones=False, primary_bone_axis="Y", secondary_bone_axis="X",
        path_mode="COPY", embed_textures=True,
        bake_anim=act is not None, bake_anim_use_all_bones=True, bake_anim_use_nla_strips=False,
        bake_anim_use_all_actions=False, bake_anim_force_startend_keying=True,
        bake_anim_step=1.0, bake_anim_simplify_factor=0.0)
    print("EXPORTED", path)


os.makedirs(DST, exist_ok=True)
for e in os.listdir(DST):                               # only this creature's files, keep anything else
    if e.startswith(NAME) and os.path.isfile(os.path.join(DST, e)):
        os.remove(os.path.join(DST, e))
export(os.path.join(DST, NAME + ".fbx"), None)
for an, act in actions.items():
    export(os.path.join(DST, f"{NAME}_{an}.fbx"), act)
for e in os.listdir(DST):
    if e.endswith(".fbm"): shutil.rmtree(os.path.join(DST, e), ignore_errors=True)
arm.animation_data.action = next(iter(actions.values()))
scn.name = "Scene"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DST, NAME + ".blend"))
print("DONE rig", NAME)
