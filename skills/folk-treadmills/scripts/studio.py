# blender -b treadmill_set.blend --python studio.py : front 3/4 close-up of every head + a full view -> previews/qa/<Name>.png (ONLY=A,B)
import bpy, os, sys, math, json
from mathutils import Vector
SC = bpy.context.scene; out = os.path.join(os.getcwd(), 'previews', 'qa'); os.makedirs(out, exist_ok=True)
r2b = lambda p: Vector((-p[0], p[2], p[1]))
for o in list(SC.objects):
    if o.type == 'CAMERA': bpy.data.objects.remove(o)
SC.frame_set(1); cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); SC.collection.objects.link(cam); SC.camera = cam
SC.render.engine = 'BLENDER_EEVEE'; SC.eevee.taa_render_samples = 16; SC.render.resolution_x = SC.render.resolution_y = 560; SC.view_settings.view_transform = 'Standard'; SC.view_settings.look = 'None'; SC.view_settings.exposure = .1
SC.world.node_tree.nodes['Background'].inputs[1].default_value = .6
only = os.environ.get('ONLY'); names = list(json.load(open('animdata.json'))) if not only else only.split(',')
M = [o for o in SC.objects if o.type == 'MESH' and o.parent]
for n in names:
    root = bpy.data.objects[n + '_Root']; p = root.matrix_world.translation; x, z = -p.x, p.y
    for o in M: o.hide_render = o.parent is not root or (bool(o.get('lids')) and not os.environ.get('BLINK'))
    for tag, loc, aim, ln in (('a', (14, 18, 34), (0, 13, -12), 50), ('b', (34, 30, 44), (0, 13, -2), 33), ('c', (-30, 22, -42), (0, 12, -8), 46)):
        cd.lens = ln; cam.location = r2b((x + loc[0], loc[1], z + loc[2])); cam.rotation_euler = (r2b((x + aim[0], aim[1], z + aim[2])) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        SC.render.filepath = os.path.join(out, '%s_%s.png' % (n, tag)); bpy.ops.render.render(write_still=True)
print('QA_OK')
