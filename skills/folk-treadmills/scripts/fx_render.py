# blender -b treadmill_set.blend --python fx_render.py : dusk frames + depth + camera for the VFX treadmills (fx_comp.py adds the particles)
import bpy, os, sys, math, json, numpy as np
from mathutils import Vector
sys.path.insert(0, os.getcwd()); import ts_fx
SC = bpy.context.scene; out = os.path.join(os.getcwd(), 'previews', 'fxbase'); os.makedirs(out, exist_ok=True)
r2b = lambda p: Vector((-p[0], p[2], p[1])); RES = 480
for o in list(SC.objects):
    if o.type in ('LIGHT', 'CAMERA'): bpy.data.objects.remove(o)
w = bpy.data.worlds.new('D'); SC.world = w; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.06, .075, .15, 1); bg.inputs[1].default_value = 1
for loc, e, c in (((40, 60, 50), 1.5, (1, .9, .8)), ((-50, 30, 20), .5, (.6, .7, 1)), ((0, 40, -60), .6, (.7, .6, 1))):
    L = bpy.data.lights.new('L', 'SUN'); L.energy = e; L.color = c; ob = bpy.data.objects.new('L', L); SC.collection.objects.link(ob); ob.rotation_euler = (-r2b(loc)).to_track_quat('-Z', 'Y').to_euler()
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); SC.collection.objects.link(cam); SC.camera = cam; cd.lens = 35; cd.sensor_width = 36; cd.clip_end = 3000
me = bpy.data.meshes.new('F'); me.from_pydata([(-900, -900, -.02), (900, -900, -.02), (900, 900, -.02), (-900, 900, -.02)], [], [(0, 1, 2, 3)]); fl = bpy.data.objects.new('F', me); SC.collection.objects.link(fl); fm = bpy.data.materials.new('F'); fm.use_nodes = True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.05, .055, .09, 1); fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; me.materials.append(fm)
SC.render.engine = 'BLENDER_EEVEE'; SC.render.resolution_x = SC.render.resolution_y = RES; SC.render.resolution_percentage = 100; SC.view_settings.view_transform = 'Standard'
dm = bpy.data.materials.new('Z'); dm.use_nodes = True; nt = dm.node_tree; nt.nodes.clear(); a = nt.nodes.new('ShaderNodeCameraData'); e = nt.nodes.new('ShaderNodeEmission'); m = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(a.outputs['View Z Depth'], e.inputs['Strength']); nt.links.new(e.outputs[0], m.inputs[0])
with bpy.data.libraries.load(os.path.join(os.getcwd(), 'fxkit.blend')) as (s_, d_): d_.meshes = [m for m in s_.meshes if m.startswith('FX_')]
FXM = {m.name: m for m in d_.meshes}
only = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else [o.name[:-5] for o in SC.objects if o.name.endswith("_Root")]; cams = {}; meshes = [o for o in SC.objects if o.type == 'MESH' and o is not fl]
for n in only:
    root = bpy.data.objects[n + '_Root']; p = root.matrix_world.translation; x, z = -p.x, p.y
    for o in meshes: o.hide_render = not (o.parent and o.parent.name == root.name) or bool(o.get('lids'))
    cam.location = r2b((x + 33, 26, z + 40)); cam.rotation_euler = (r2b((x, 14.5, z - 7)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update()
    cams[n] = dict(m=[list(r) for r in cam.matrix_world.inverted()], x=x, z=z, lens=35 / 36)
    FL = []
    for q in ts_fx.EMIT[n].get('floaters', []) if n in ts_fx.EMIT else []:
        me = FXM['FX_' + q['mesh']].copy(); mt = bpy.data.materials.new('fx'); mt.use_nodes = True; nt2 = mt.node_tree; nt2.nodes.clear(); em = nt2.nodes.new('ShaderNodeEmission'); ou = nt2.nodes.new('ShaderNodeOutputMaterial'); nt2.links.new(em.outputs[0], ou.inputs[0]); h = q['color']; em.inputs[0].default_value = tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,); em.inputs[1].default_value = 1.25; me.materials.clear(); me.materials.append(mt); ob = bpy.data.objects.new('fx', me); SC.collection.objects.link(ob); ob.scale = (q['s'],) * 3; FL.append((ob, q))
    def floats(f):
        t = f / 24 * 4
        for ob, q in FL:
            a = math.radians(q['v'] * t) + q['p']; y = q['y'] + q['bob'] * math.sin(t * q['w'] * 1.57 + q['p']); px_, pz_ = q['x'], q['z']; ob.rotation_mode = 'XYZ'
            if q['style'] == 'orbit': px_, pz_ = 17 * math.cos(a), 4 + 20 * math.sin(a)
            ob.location = r2b((x + px_, y, z + pz_)); e = dict(tilt=(1.15, .35 * (1 if px_ > 0 else -1), a), face=(0, a, 0), spin=(0, 0, a), tumble=(a * .7, a * .4, a), sway=(0, math.sin(a) * .4, math.sin(a * .8) * .5), orbit=(0, 0, a * 2))[q['style']]; ob.rotation_euler = e
    for f in range(0, 24, int(os.environ.get('STEP', 1))):
        SC.frame_set(1 + f * 4); floats(f); SC.view_layers[0].material_override = None; bg.inputs[1].default_value = 1; SC.render.image_settings.file_format = 'PNG'; SC.render.filepath = os.path.join(out, '%s_%02d.png' % (n, f)); bpy.ops.render.render(write_still=True)
        SC.view_layers[0].material_override = dm; bg.inputs[1].default_value = 1e5; SC.render.image_settings.file_format = 'OPEN_EXR'; fn = os.path.join(out, 'z.exr'); SC.render.filepath = fn; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(fn); d = np.empty(RES * RES * 4, np.float32); im.pixels.foreach_get(d); bpy.data.images.remove(im); d = d.reshape(RES, RES, 4)[::-1, :, 0].copy(); d[d < 3] = 1e4; np.save(os.path.join(out, '%s_%02d.npy' % (n, f)), d.astype(np.float16) if d.max() < 60000 else d)
    for ob, q in FL: bpy.data.objects.remove(ob)
json.dump(cams, open(os.path.join(out, 'cams.json'), 'w')); print('FXR_OK')
