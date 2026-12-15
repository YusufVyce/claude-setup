# close-up of the side props: blender -b treadmill_set.blend --python rails.py
import bpy,os,json
from mathutils import Vector
SC=bpy.context.scene; r2b=lambda p:Vector((-p[0],p[2],p[1]))
for o in list(SC.objects):
    if o.type=='CAMERA': bpy.data.objects.remove(o)
cd=bpy.data.cameras.new('C');cam=bpy.data.objects.new('C',cd);SC.collection.objects.link(cam);SC.camera=cam;SC.render.engine='BLENDER_EEVEE';SC.eevee.taa_render_samples=8;SC.render.resolution_x=460;SC.render.resolution_y=340;SC.view_settings.view_transform='Standard';cd.lens=50;SC.frame_set(1);SC.world.node_tree.nodes['Background'].inputs[1].default_value=.6
M=[o for o in SC.objects if o.type=='MESH' and o.parent]; os.makedirs('previews/rails',exist_ok=True)
for n in (os.environ['ONLY'].split(',') if os.environ.get('ONLY') else json.load(open('animdata.json'))):
    root=bpy.data.objects[n+'_Root'];p=root.matrix_world.translation;x,z=-p.x,p.y
    for o in M:o.hide_render=o.parent is not root or bool(o.get('lids'))
    cam.location=r2b((x+22,17,z+27));cam.rotation_euler=(r2b((x+1,4,z+6))-cam.location).to_track_quat('-Z','Y').to_euler();SC.render.filepath=os.getcwd()+'/previews/rails/%s.png'%n;bpy.ops.render.render(write_still=True)
