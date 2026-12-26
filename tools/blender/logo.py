import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
def img_mat(name,rough=.32,metal=1.0,tint=(1,1,1),scale=2.2,bump=.35,emit=None):
    m=bpy.data.materials.new('r_'+name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.join(ROOT,'assets/tex',name+'.webp')); im.projection='BOX'; im.projection_blend=.25; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],im.inputs[0]); mx=nt.nodes.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY'; mx.inputs[1].default_value=tint; nt.links.new(im.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; bp_=nt.nodes.new('ShaderNodeBump'); bp_.inputs['Strength'].default_value=bump; nt.links.new(im.outputs[0],bp_.inputs['Height']); nt.links.new(bp_.outputs[0],b.inputs['Normal']); return m
def glow(c,s): m=bpy.data.materials.new('g'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; b.inputs['Base Color'].default_value=(*c,1); return m
def light(loc,c,e,size=1.5): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.color=c; d.size=size; o=link(bpy.data.objects.new('l',d)); o.location=loc; o.rotation_euler=(V((0,0,0))-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
reset(); sc=bpy.context.scene; f=bpy.data.fonts.load('/tmp/pirata.ttf'); c=bpy.data.curves.new('t','FONT'); c.body='HIMAYE'; c.font=f; c.size=1.0; c.extrude=.085; c.bevel_depth=.022; c.bevel_resolution=2; c.align_x='CENTER'; c.align_y='CENTER'; c.space_character=1.06; o=link(bpy.data.objects.new('t',c)); o.rotation_euler=(pi/2,0,0); brass=img_mat('brass',.34,.55,(1.5,1.32,1.0),1.0,.4); c.materials.append(brass)
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); vs=[o.matrix_world@v.co for v in me.vertices]; x0=min(v.x for v in vs); x1=max(v.x for v in vs); z0=min(v.z for v in vs); z1=max(v.z for v in vs); print('bbox',x0,x1,z0,z1)
# a dark iron backing plate that follows the letters
c2=c.copy(); c2.materials.clear(); c2.materials.append(img_mat('iron',.5,1,(.35,.32,.6),1.4,.6)); c2.offset=.035; c2.extrude=.04; c2.bevel_depth=.012; o2=link(bpy.data.objects.new('t2',c2)); o2.rotation_euler=(pi/2,0,0); o2.location=(0,.09,0)
# lamp on a chain from the last letter
lx=x1-.02; parts=[]
def add(ob,m): ob.data.materials.clear(); ob.data.materials.append(m); return ob
addL=lambda ob,m: add(xf(ob,(lx+.22,0,0)),m)
top=z1-.02
add(tube([(lx-.12,0,top),(lx+.06,0,top+.05),(lx+.2,0,top-.02),(lx+.22,0,top-.14)],[.02,.018,.016,.012],8,16,'x'),brass)
for i in range(5): add(xf(tube([(.018*math.cos(a),0,.03*math.sin(a)) for a in [j*2*pi/10 for j in range(11)]],[.0065]*11,5,mat='x',raw=True,cap=False),(lx+.22,0,top-.17-i*.045),(0,0,(i%2)*pi/2)),brass)
Lz=top-.84; s=.95
addL(lathe([(.0,Lz-.02*s),(.115*s,Lz-.015*s),(.13*s,Lz),(.11*s,Lz+.035*s),(.095*s,Lz+.045*s)],20,'x'),brass); addL(lathe([(.105*s,Lz+.33*s),(.15*s,Lz+.34*s),(.13*s,Lz+.39*s),(.06*s,Lz+.46*s),(.0,Lz+.47*s)],20,'x'),brass)
for a in (pi/4,3*pi/4,5*pi/4,7*pi/4): addL(tube([(.1*s*math.cos(a),.1*s*math.sin(a),Lz+.03*s),(.125*s*math.cos(a),.125*s*math.sin(a),Lz+.19*s),(.105*s*math.cos(a),.105*s*math.sin(a),Lz+.35*s)],[.009*s]*3,5,6,'x'),brass)
addL(lathe([(.05*s,Lz+.04*s),(.095*s,Lz+.12*s),(.1*s,Lz+.2*s),(.07*s,Lz+.3*s),(0,Lz+.34*s)],20,'x'),glow((1,.36,.04),9))
pl=bpy.data.lights.new('p','POINT'); pl.energy=16; pl.color=(1,.45,.1); pl.shadow_soft_size=.1; po=link(bpy.data.objects.new('p',pl)); po.location=(lx+.22,-.25,Lz+.2)
light((-3,-4,3.4),(.62,.68,1),420,2.4); light((2.6,-3.6,-1.5),(1,.46,.18),210,1.6); light((0,-2.5,4),(1,.92,.8),240,3.4); light((-3.5,1.5,-1),(.5,.2,1),160,2)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.05,.05,.22,1); bg.inputs[1].default_value=.9
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; W=x1-x0+.62; cam.ortho_scale=W; co=link(bpy.data.objects.new('c',cam)); co.location=((x0+x1)/2+.17,-6,(z0+z1)/2-.09); co.rotation_euler=(pi/2,0,0); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=72; sc.cycles.use_denoising=False; sc.render.film_transparent=True; sc.render.resolution_x=1400; sc.render.resolution_y=int(1400*(z1-z0+.42)/W); sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/tmp/logo.png'; bpy.ops.render.render(write_still=True)
