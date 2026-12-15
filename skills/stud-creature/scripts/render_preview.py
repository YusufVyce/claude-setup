# blender -b <Name>.blend --python render_preview.py -- <preview_dir> <rig.py> <lighting.json> <stud_rgba.png> [stills]
# Lights the scene from Roblox Lighting values (lighting.json, read from Studio with luau/read_lighting.luau) and
# renders PNG frames: still_front, still_back, then <anim>_<view>_NNN for every animation / view in rig.VIEWS.
# Mapping is tuned so white / light models keep their shape (no blown-out highlights): the sun is a bit under
# Roblox brightness, ambient is low, the post step (make_gifs.py) adds saturation + a little contrast.
import bpy, os, sys, math, json, importlib.util
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
PREV, RIGF, LIGHTF, STUD = a[0], a[1], a[2], a[3]
STILLS_ONLY = len(a) > 4 and a[4] == "stills"
os.makedirs(PREV, exist_ok=True)
spec = importlib.util.spec_from_file_location("rigcfg", RIGF)
rig = importlib.util.module_from_spec(spec); spec.loader.exec_module(rig)
L = json.load(open(LIGHTF))
scn = bpy.context.scene
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
mesh = next(o for o in bpy.data.objects if o.type == "MESH")

for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scn.render.engine = eng; break
    except TypeError:
        pass
try:
    scn.eevee.taa_render_samples = 32
except AttributeError:
    pass
scn.view_settings.view_transform = "Standard"
scn.view_settings.look = "None"
scn.view_settings.exposure = L.get("ExposureCompensation", 0) - 0.15
RES = getattr(rig, "PREVIEW_RES", 480)
scn.render.resolution_x = scn.render.resolution_y = RES

lerp = lambda p, q, t: [p[i] + (q[i] - p[i]) * t for i in range(3)]
# ---- sun (Roblox SunDirection points TO the sun; recipe -> blender axes (x, -z, y))
sx, sy, sz = L.get("SunDirection", [0, 0.92, -0.4])
sun_dir = Vector((sx, -sz, sy)).normalized()
sd = bpy.data.lights.new("Sun", "SUN")
sd.energy = 1.35 * L.get("Brightness", 1.5)
sd.color = lerp([1, 1, 1], L.get("ColorShift_Top", [1, 1, 1]), 0.3)
sd.angle = math.radians(2 + 16 * L.get("ShadowSoftness", 0.25))
sun = bpy.data.objects.new("Sun", sd); scn.collection.objects.link(sun)
sun.rotation_euler = (-sun_dir).to_track_quat("-Z", "Y").to_euler()
# soft fill from the camera side so the shaded side never goes muddy
fd = bpy.data.lights.new("Fill", "SUN"); fd.energy = 0.35; fd.angle = math.radians(30)
fd.color = L.get("OutdoorAmbient", [0.5, 0.5, 0.6])
fill = bpy.data.objects.new("Fill", fd); scn.collection.objects.link(fill)

# ---- world: sky gradient for the camera, ambient (OutdoorAmbient-heavy) for lighting
amb_c = lerp(L.get("Ambient", [0.5, 0.5, 0.5]), L.get("OutdoorAmbient", [0.5, 0.5, 0.5]), 0.7)
w = bpy.data.worlds.new("RobloxSky"); scn.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld"); mix = nt.nodes.new("ShaderNodeMixShader")
lp = nt.nodes.new("ShaderNodeLightPath")
amb = nt.nodes.new("ShaderNodeBackground"); amb.inputs["Color"].default_value = (*amb_c, 1)
amb.inputs["Strength"].default_value = 0.5
sky = nt.nodes.new("ShaderNodeBackground"); tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ"); ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (*L.get("SkyHorizon", [0.12, 0.62, 1.0]), 1)
ramp.color_ramp.elements[1].position = 0.6
ramp.color_ramp.elements[1].color = (*L.get("SkyZenith", [0.0, 0.42, 1.0]), 1)
nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], sky.inputs["Color"])
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
nt.links.new(amb.outputs["Background"], mix.inputs[1]); nt.links.new(sky.outputs["Background"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

# ---- studded grass ground
gme = bpy.data.meshes.new("Ground")
gme.from_pydata([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [], [(0, 1, 2, 3)])
ground = bpy.data.objects.new("Ground", gme); scn.collection.objects.link(ground)
gm = bpy.data.materials.new("GroundMat"); gm.use_nodes = True; g = gm.node_tree; g.nodes.clear()
gout = g.nodes.new("ShaderNodeOutputMaterial"); bsdf = g.nodes.new("ShaderNodeBsdfPrincipled")
bsdf.inputs["Roughness"].default_value = 0.9
gtc = g.nodes.new("ShaderNodeTexCoord"); mp = g.nodes.new("ShaderNodeMapping")
mp.inputs["Scale"].default_value = (1 / 3.2, 1 / 3.2, 1)
im = g.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(STUD); im.interpolation = "Closest"
mc = g.nodes.new("ShaderNodeMix"); mc.data_type = "RGBA"; mc.blend_type = "MULTIPLY"
mc.inputs[6].default_value = (*L.get("Ground", [0.26, 0.70, 0.07]), 1)
g.links.new(gtc.outputs["Object"], mp.inputs["Vector"]); g.links.new(mp.outputs["Vector"], im.inputs["Vector"])
g.links.new(im.outputs["Color"], mc.inputs[7]); g.links.new(im.outputs["Alpha"], mc.inputs["Factor"])
g.links.new(mc.outputs[2], bsdf.inputs["Base Color"]); g.links.new(bsdf.outputs["BSDF"], gout.inputs["Surface"])
gme.materials.append(gm)

# ---- camera framed on the rest-pose bounds
cd = bpy.data.cameras.new("Cam"); cd.lens = 50
cam = bpy.data.objects.new("Cam", cd); scn.collection.objects.link(cam); scn.camera = cam
for pb in arm.pose.bones:
    pb.rotation_mode = "XYZ"; pb.location = (0, 0, 0); pb.rotation_euler = (0, 0, 0)
arm.animation_data.action = None
bpy.context.view_layer.update()
ev = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
vs = [mesh.matrix_world @ v.co for v in ev.data.vertices]
lo = Vector([min(v[i] for v in vs) for i in range(3)]); hi = Vector([max(v[i] for v in vs) for i in range(3)])
ctr = (lo + hi) / 2; size = (hi - lo).length
DIRS = {"front": (0.55, 0.75, 0.33), "back": (-0.55, -0.75, 0.33), "side": (0.95, 0.28, 0.25),
        "head": (0.3, 0.92, 0.25)}            # blender axes: front of the model = +Y


def look(view):
    d = Vector(DIRS[view]).normalized()
    dist = size * getattr(rig, "CAM_DIST", 1.9)
    cam.location = ctr + d * dist
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    fill.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()


def render(tag, act, view):
    look(view)
    arm.animation_data.action = act
    if act is None:
        for pb in arm.pose.bones:
            pb.location = (0, 0, 0); pb.rotation_euler = (0, 0, 0)
    n = int(act["frames"]) if act else 1
    for f in range(n):
        scn.frame_set(f)
        scn.render.filepath = os.path.join(PREV, f"{tag}_{f:03d}.png")
        bpy.ops.render.render(write_still=True)


render("still_front", None, "front")
render("still_back", None, "back")
if not STILLS_ONLY:
    views = getattr(rig, "VIEWS", {})
    for an in rig.ANIMS:
        for v in views.get(an, ["front"]):
            render(f"{an}_{v}", bpy.data.actions[an], v)
print("DONE render", scn.render.engine)
