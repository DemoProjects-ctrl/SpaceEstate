import bpy, math, os
from mathutils import Vector
out=os.path.abspath(os.path.join(os.path.dirname(__file__),'../public'));os.makedirs(out+'/models',exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,color,rough=.7):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough
 if name in ['Oak','Linen','Limestone','Plaster']:
  n=m.node_tree.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=35;n.inputs['Detail'].default_value=3
  b=m.node_tree.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.15;b.inputs['Distance'].default_value=.06
  m.node_tree.links.new(n.outputs['Fac'],b.inputs['Height']);m.node_tree.links.new(b.outputs[0],p.inputs['Normal'])
 return m
oak=mat('Oak',(.33,.20,.11));wall=mat('Plaster',(.81,.78,.69));stone=mat('Limestone',(.67,.64,.58));linen=mat('Linen',(.76,.69,.57));moss=mat('Moss upholstery',(.30,.40,.32));shadow=mat('Anthracite',(.065,.085,.081),.36);green=mat('Leaf',(.18,.31,.12));glass=mat('Glass concept',(.39,.61,.67),.14);cream=mat('Ivory',(.91,.86,.77));metal=mat('Brass',(.48,.33,.17),.35)
def box(name,loc,s,ma,b=.04):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(ma)
 if b:
  f=o.modifiers.new('Soft edges','BEVEL');f.width=b;f.segments=3
  f=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def sphere(name,loc,s,ma):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,location=loc,radius=1);o=bpy.context.object;o.name=name;o.scale=s;o.data.materials.append(ma)
 for p in o.data.polygons:p.use_smooth=True
 return o
# Contemporary living room, original concept; panorama is rendered from eye level.
box('Floor oak',(0,0,-.12),(7,6,.24),oak,0)
for i in range(21):box('Oak plank seam',(-3.47+i*.33,0,.008),(.012,6,.014),shadow,0)
box('Rear plaster wall',(0,2.98,1.5),(7,.15,3),wall,.02)
box('Left wall',(-3.48,0,1.5),(.16,6,3),wall,.02)
box('Right wall',(3.48,0,1.5),(.16,6,3),wall,.02)
box('Ceiling',(0,0,3.06),(7,6,.12),cream,0)
box('Window lower wall',(0,-2.98,.24),(7,.16,.48),wall,.02)
box('Window top beam',(0,-2.98,2.9),(7,.16,.22),wall,.02)
for x in [-3.42,-1.7,0,1.7,3.42]:box('Window mullion',(x,-2.98,1.65),(.09,.18,2.35),shadow,.01)
box('Roof curtain pocket',(0,-2.84,2.77),(7,.13,.15),stone,.01)
for i in range(14):
 x=-3.3+i*.095;box('Linen curtain fold',(x,-2.76,1.53),(.10,.13,2.47),linen,.025)
for i in range(14):
 x=3.3-i*.095;box('Linen curtain fold',(x,-2.76,1.53),(.10,.13,2.47),linen,.025)
box('Sofa base',(-2.45,.42,.33),(1.1,3.65,.46),linen,.12);box('Sofa back',(-2.96,.42,.79),(.27,3.65,.78),linen,.11)
for y in [-.87,.42,1.71]:
 box('Seat cushion',(-2.36,y,.63),(.86,1.10,.23),linen,.09);box('Back cushion',(-2.68,y,.92),(.27,1.12,.55),linen,.12)
for y in [-1.34,2.2]:box('Sofa arm',(-2.44,y,.73),(1.13,.24,.7),linen,.09)
for y,co in [(-.78,moss),(.1,cream),(1.65,moss)]:
 o=box('Throw pillow',(-2.54,y,1.04),(.25,.49,.48),co,.12);o.rotation_euler[1]=.18
box('Woven rug',(-.8,.38,.035),(3.65,3.65,.045),stone,.04)
box('Coffee table top',(-.75,.42,.48),(1.2,1.75,.12),oak,.12)
for x in [-1.17,-.33]:
 for y in [-.14,.98]:box('Table leg',(x,y,.24),(.07,.07,.42),shadow,.015)
box('Book',(-.91,.42,.57),(.28,.36,.045),cream,.018);box('Book',(-.8,.46,.62),(.23,.31,.045),moss,.018)
sphere('Ceramic bowl',(-.44,.92,.59),(.16,.16,.055),metal)
box('TV media wall',(3.31,.3,1.45),(.18,3.8,2.7),oak,.015)
for i in range(16):box('Vertical oak batten',(3.2,-1.43+i*.24,1.45),(.1,.095,2.65),oak,.014)
box('Media console',(3.0,.30,.35),(.64,3.4,.58),stone,.05)
box('Television',(3.1,.30,1.4),(.075,2.22,1.25),shadow,.03)
box('Screen',(3.054,.3,1.4),(.016,2.12,1.15),mat('Screen',(.026,.032,.035),.15),.025)
box('Console behind sofa',(0,2.65,.41),(2.5,.5,.78),oak,.04)
for i in range(3):
 x=-.9+i*.91;box('Framed art',(x,2.86,1.83),(.76,.08,.92),oak,.03);box('Art canvas',(x,2.81,1.83),(.66,.025,.82),cream,.01);box('Art geometric', (x-.1,2.785,1.7),(.26,.02,.42),[moss,stone,oak][i],.025)
# planter and plant with leaves
bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.27,depth=.59,location=(2.55,-2.1,.30));bpy.context.object.name='Stone planter';bpy.context.object.data.materials.append(stone)
for i in range(13):
 a=i*2.4;z=.8+i*.065;leaf=sphere('Plant leaf',(2.55+math.cos(a)*.25,-2.1+math.sin(a)*.24,z),(.16,.10,.32),green);leaf.rotation_euler=(.25,a,.5)
box('Reading chair base',(1.7,1.88,.43),(1.04,.92,.43),moss,.13);box('Reading chair back',(1.7,2.3,.93),(1.04,.22,.8),moss,.13)
# exterior scenery visible through unglazed window
box('Terrace deck',(0,-4.9,-.16),(13,4,.27),stone,.02)
for x in [-5,-2,2,5]:
 box('Exterior column',(x,-6,1.5),(.14,.14,3),stone,.015)
 for i in range(5):sphere('Exterior foliage',(x+(i%2)*.35,-6.7,1.5+i*.37),(.72,.55,.83),green)
# Ceiling suspended lamps and light sources.
def light(name,loc,energy,size,color,target):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.shape='DISK';o.data.size=size;o.data.color=color;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
light('Window daylight',(0,-3.8,2.15),1100,5,(.86,.92,1),(0,1,1))
light('Ceiling fill',(0,0,2.85),330,4,(1,.85,.67),(0,0,0))
light('Soft bounce',(-2,2.6,2.2),140,2,(1,.91,.77),(0,0,1))
scene=bpy.context.scene;scene.world.use_nodes=True;scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(.55,.65,.8,1);scene.world.node_tree.nodes.get('Background').inputs[1].default_value=.45
# Export reusable concept interior GLB with authored geometry, excluding camera and lamps.
bpy.ops.object.select_all(action='DESELECT')
for obj in bpy.data.objects:
 if obj.type=='MESH':obj.select_set(True)
bpy.ops.export_scene.gltf(filepath=out+'/models/concept-living-room.glb',export_format='GLB',use_selection=True,export_apply=True)
bpy.ops.object.camera_add(location=(.2,.55,1.65));cam=bpy.context.object;cam.name='360 panorama';cam.data.type='PANO';cam.data.panorama_type='EQUIRECTANGULAR';cam.rotation_euler=(math.radians(90),0,math.radians(0));scene.camera=cam
scene.render.engine='CYCLES';scene.cycles.samples=28;scene.cycles.use_denoising=False;scene.render.resolution_x=1600;scene.render.resolution_y=800;scene.render.resolution_percentage=100;scene.view_settings.view_transform='AgX';scene.render.image_settings.file_format='PNG';scene.render.filepath=out+'/images/interior-360.png'
bpy.ops.render.render(write_still=True)
