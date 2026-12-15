# splits a big set for export, 22 treadmills a part: blender -b treadmill_set.blend --python halve.py -- <part 0, 1, 2 ...> -> export_<part>/treadmill_set.blend
import bpy,sys,json,os
i,S=int(sys.argv[-1]),22; N=list(json.load(open('animdata.json'))); keep=set(N[i*S:(i+1)*S])
for o in list(bpy.data.objects):
    r=o.parent
    if r and r.name.endswith('_Root') and r.name[:-5] not in keep: bpy.data.objects.remove(o)
for o in list(bpy.data.objects):
    if o.name.endswith('_Root') and o.name[:-5] not in keep: bpy.data.objects.remove(o)
for m in list(bpy.data.meshes):
    if not m.users: bpy.data.meshes.remove(m)
u={o.data.name for o in bpy.data.objects if o.type=='MESH' and o.parent}
for o in list(bpy.data.collections['Kit'].objects):
    if o.data.name not in u: bpy.data.objects.remove(o)
d='export_%d'%i; os.makedirs(d,exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(d+'/treadmill_set.blend'))
