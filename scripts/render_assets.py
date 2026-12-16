# Original architectural concept assets, generated locally with Blender.
import bpy, math, random, os, sys
from mathutils import Vector
random.seed(12)
out=os.path.abspath(os.path.join(os.path.dirname(__file__),'../public/images'))
os.makedirs(out,exist_ok=True)
def mat(name,color,rough=.7,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if any(t in name.lower() for t in ['grass','lawn','limestone','concrete','road','walnut','foliage']):
  nodes=m.node_tree.nodes;links=m.node_tree.links;n=nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=36 if 'lawn' in name.lower() or 'grass' in name.lower() else 10;n.inputs['Detail'].default_value=3;n.inputs['Roughness'].default_value=.72
  ramp=nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(*(c*.70 for c in color),1);ramp.color_ramp.elements[1].color=(*(min(1,c*1.22) for c in color),1)
  links.new(n.outputs['Fac'],ramp.inputs['Fac']);links.new(ramp.outputs['Color'],p.inputs['Base Color'])
  bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.17;bump.inputs['Distance'].default_value=.11;links.new(n.outputs['Fac'],bump.inputs['Height']);links.new(bump.outputs['Normal'],p.inputs['Normal'])
 return m
def cube(n,loc,scale,ma,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(ma)
 if bevel:
  mod=o.modifiers.new('Edge chamfer','BEVEL');mod.width=bevel;mod.segments=2
  mod=o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
 return o
def ball(n,loc,s,ma):
 bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=loc);o=bpy.context.object;o.name=n;o.scale=s;o.data.materials.append(ma);
 for f in o.data.polygons:f.use_smooth=True
 return o
def tree(x,y,s=1):
 cube('Tree trunk',(x,y,1.5*s),(.18*s,.18*s,3*s),wood)
 for dx,dy,z,r in [(0,0,3.5,1.6),(.8,.2,3.3,1.1),(-.7,0,3.5,1.2),(0,.6,4.3,1.1)]:
  ball('Canopy',(x+dx*s,y+dy*s,z*s),(r*s,r*s,r*.9*s),leaf[random.randrange(len(leaf))])
def tower(x,y,levels,w=9,d=8,commercial=False):
 h=levels*2.65
 cube('Tower cladding',(x,y,h/2),(w,d,h),stone,.08)
 for i in range(levels):
  z=i*2.65+1.42
  for yy in [y-d/2-.035,y+d/2+.035]:
   for j in range(4):
    xx=x-w/2+(j+.5)*w/4
    cube('Glazed facade',(xx,yy,z),(w/4-.34,.09,1.94),glass,.025)
    cube('Mullion',(xx,yy-.06,z),(.055,.13,1.94),metal)
   cube('Horizontal facade band',(x,yy,z-1.11),(w+.12,.25,.21),trim)
   if not commercial and yy<y:
    cube('Balcony slab',(x,yy-.68,z-1.0),(w*.9,1.35,.16),trim,.03)
    cube('Glass balcony balustrade',(x,yy-1.35,z-.58),(w*.9,.06,.75),glass)
  for xx in [x-w/2-.03,x+w/2+.03]:
   for j in range(3):
    yy=y-d/2+(j+.5)*d/3
    cube('Side window',(xx,yy,z),(.1,d/3-.35,1.88),glass)
 cube('Roof parapet',(x,y,h+.14),(w+.3,d+.3,.35),trim,.05)
 cube('Lift headroom',(x+.7,y,h+1.2),(3,2.8,2.2),stone,.05)
def villa(x,y):
 cube('Villa base',(x,y,.18),(8.7,7.8,.35),trim,.08)
 cube('Ground floor',(x,y,1.75),(7.7,6.7,3.05),stone,.04)
 cube('Upper pavilion',(x+1.15,y+.35,4.65),(5.55,5.7,2.7),stone,.04)
 cube('Roof overhang',(x+1.15,y+.35,6.12),(6.1,6.2,.28),trim,.06)
 cube('Ground terrace canopy',(x-1.25,y-2.1,3.32),(5.7,4,.19),wood)
 for z,xx,w in [(1.65,x-1.2,4.6),(4.5,x+1.15,4.6)]:
  cube('Sliding glass',(xx,y-3.38 if z<2 else y-2.55,z),(w,.12,2.35),glass,.03)
  for j in range(4):cube('Window frames',(xx-w/2+j*w/3,y-3.48 if z<2 else y-2.65,z),(.055,.14,2.35),metal)
 cube('Timber accents',(x+3.2,y-3.38,1.65),(1.05,.08,2.4),wood)
 cube('Pool water',(x-2.0,y-5.4,.14),(5.5,2.25,.12),water,.02)
 cube('Pool stone edge',(x-2.0,y-5.4,.03),(5.9,2.6,.1),trim,.03)
def road(x,y,w,d):
 cube('Asphalt road',(x,y,.045),(w,d,.09),asphalt)
 if w>d:
  for xx in range(-int(w/2)+2,int(w/2),4):cube('Road marking',(x+xx,y,.101),(1.6,.08,.015),white)
 else:
  for yy in range(-int(d/2)+2,int(d/2),4):cube('Road marking',(x,y+yy,.101),(.08,1.6,.015),white)
def park(x,y,w,d):
 cube('Lawn',(x,y,.10),(w,d,.18),grass)
 cube('Path',(x,y,.22),(w,.8,.08),trim)
 cube('Reflecting pool',(x,y+1.2,.22),(w*.46,d*.34,.08),water,.08)
 for i in range(7):tree(x-w/2+1+(w-2)*i/6,y-d/2+1,.65)
def plots(x,y,cols=5,rows=3):
 for i in range(cols):
  for j in range(rows):
   xx=x+(i-(cols-1)/2)*7.2;yy=y+(j-(rows-1)/2)*8
   cube('Plot', (xx,yy,.1),(6.65,7.36,.15),grass)
   for dx in [-3.3,3.3]:cube('Boundary edge',(xx+dx,yy,.18),(.09,7.4,.18),trim)
   for dy in [-3.68,3.68]:cube('Boundary edge',(xx,yy+dy,.18),(6.6,.09,.18),trim)
   if (i+j)%4==0:tree(xx-2.3,yy+2.8,.6)
def reset():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 for m in list(bpy.data.materials):bpy.data.materials.remove(m)
def setup(kind):
 global stone,trim,wood,glass,metal,grass,leaf,water,asphalt,white
 reset()
 stone=mat('Warm limestone',(0.76,.71,.60));trim=mat('Ivory concrete',(.85,.83,.76));wood=mat('Walnut slats',(.31,.15,.07));glass=mat('Reflective glazing',(.16,.30,.33),.16,.46);metal=mat('Bronze window frame',(.11,.12,.11),.3,.75)
 grass=mat('Lawn',(.24,.37,.13));leaf=[mat('Foliage '+str(i),c) for i,c in enumerate([(.12,.26,.08),(.16,.34,.095),(.22,.36,.12)])];water=mat('Pool',(.035,.27,.36),.14,.55);asphalt=mat('Road',(.14,.155,.15));white=mat('Paint',(.8,.81,.7))
 cube('Terrain',(0,0,-.40),(120,100,.8),mat('Surrounding dry grass',(.36,.42,.23)))
 road(0,-22,92,6);road(-24,0,5,57);road(24,0,5,57)
 for i in range(12):tree(-22+i*4,-18,.65);tree(-22+i*4,18,.8)
 if kind=='apartments':
  for x,y,l in [(-14,3,12),(0,7,14),(14,3,10)]:tower(x,y,l)
  park(0,-10,38,11)
 elif kind=='villas':
  for x in [-15,0,15]:
   for y in [-6,10]:villa(x,y)
  road(0,2,48,3)
 elif kind=='plots':
  plots(0,-1,5,3);park(0,17,38,6)
 elif kind=='community':
  for x,y,l in [(-15,7,8),(15,7,7),(-15,-7,6),(15,-7,5)]:tower(x,y,l,8,7)
  park(0,0,16,24)
 elif kind=='township':
  tower(-13,10,9);tower(0,11,8);villa(13,11);villa(13,-3);plots(-9,-7,3,2);park(0,-17,36,6)
 else:
  tower(-12,4,10,12,10,True);tower(10,4,8,13,11,True);park(0,-10,35,10)
 for i in range(18):
  x=random.choice([-30,30])+random.uniform(-3,3);y=random.uniform(-24,25);tree(x,y,random.uniform(.6,1.1))
 # Street furniture, parked vehicles and layered landscaping.
 for k in range(9):
  x=-20+k*4.8;y=-22.4
  cube('Vehicle lower body',(x,y,.48),(3.45,1.55,.65),[trim,glass,wood][k%3],.22)
  cube('Vehicle glazed cabin',(x-.15,y,.98),(1.65,1.28,.5),glass,.18)
  for dx in [-1.06,1.06]:
   for dy in [-.74,.74]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.27,depth=.18,location=(x+dx,y+dy,.33),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(asphalt)
 for k in range(7):
  x=-22+k*7
  cube('Lamp standard',(x,-18.1,1.3),(.09,.09,2.6),metal)
  cube('Lamp housing',(x,-18.1,2.61),(.42,.62,.13),metal,.03)
  for dx in [-1.2,1.2]:ball('Low landscape shrub',(x+dx,-17.5,.44),(.75,.65,.52),leaf[k%3])
 # camera and gentle daylight
 scene=bpy.context.scene
 scene.world.use_nodes=True
 w=scene.world.node_tree;w.nodes.clear();sky=w.nodes.new('ShaderNodeTexSky');sky.sky_type='NISHITA';sky.sun_elevation=math.radians(34);sky.sun_rotation=math.radians(120);sky.sun_disc=False
 bg=w.nodes.new('ShaderNodeBackground');bg.inputs['Strength'].default_value=.35;wo=w.nodes.new('ShaderNodeOutputWorld');w.links.new(sky.outputs['Color'],bg.inputs['Color']);w.links.new(bg.outputs[0],wo.inputs['Surface'])
 bpy.ops.object.light_add(type='SUN',location=(10,-25,35));bpy.context.object.rotation_euler=(math.radians(29),math.radians(-28),math.radians(-32));bpy.context.object.data.energy=2.0
 bpy.ops.object.camera_add(location=(68,-92,68 if kind in ['apartments','commercial'] else 76));cam=bpy.context.object;target=Vector((0,1,13 if kind in ['apartments','commercial'] else 5));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=90 if kind in ['apartments','commercial'] else 78;scene.camera=cam
 scene.render.engine='CYCLES';scene.cycles.samples=20;scene.cycles.use_denoising=False;scene.render.resolution_x=960;scene.render.resolution_y=630;scene.render.resolution_percentage=100
 scene.view_settings.view_transform='AgX';scene.render.image_settings.file_format='PNG';scene.render.filepath=os.path.join(out,kind+'.png')
 bpy.ops.render.render(write_still=True)
for kind in ['plots','villas','apartments','community','township','commercial']:
 setup(kind)
