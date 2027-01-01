import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, noise, Euler, Quaternion
from mathutils.bvhtree import BVHTree
pi=math.pi; V=Vector
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OUT=os.path.join(ROOT,'build','glb'); os.makedirs(OUT,exist_ok=True)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def material(name):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True
    base=name.split('.')[0].split('#')[0]; p=os.path.join(ROOT,'assets','tex',base+'.webp'); nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    return m
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mk(name,verts,faces,mat,uvs=None,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.validate(); me.update()
    o=link(bpy.data.objects.new(name,me)); me.materials.append(material(mat))
    if uvs is not None:
        l=me.uv_layers.new(name='UV'); 
        for p in me.polygons:
            for li,vi in zip(p.loop_indices,p.vertices): l.data[li].uv=uvs[(p.index,vi)] if isinstance(uvs,dict) else uvs[vi]
    if smooth: me.shade_smooth()
    return o
def lathe(prof,seg=20,mat='velvet',ts=.8,mod=None,arc=(0,2*pi),cap=False,name='lathe',vshift=0,face='out'):
    """prof [(r,z)], mod(ang,t,r,z)->(r,z) or (x,y,z)"""
    full=abs(arc[1]-arc[0]-2*pi)<1e-4; n=seg+1; vs=[];uv=[];fs=[]; L=0; mr=max(r for r,_ in prof); reps=max(1,round(2*pi*mr*.75/ts*(arc[1]-arc[0])/(2*pi))) if full else 2*pi*mr*.75/ts*(arc[1]-arc[0])/(2*pi)
    for j,(r,z) in enumerate(prof):
        if j: L+=math.hypot(r-prof[j-1][0],z-prof[j-1][1])
        for i in range(n):
            a=arc[0]+(arc[1]-arc[0])*i/seg; t=j/(len(prof)-1); q=mod(a,t,r,z) if mod else (r,z)
            if len(q)==2: q=(q[0]*math.sin(a),-q[0]*math.cos(a),q[1])
            vs.append(q); uv.append((i/seg*reps,L/ts+vshift))
    for j in range(len(prof)-1):
        for i in range(seg):
            a=j*n+i; b=a+1; c=b+n; d=a+n; fs.append((a,b,c,d) if prof[j+1][1]>=prof[j][1] or True else (a,d,c,b))
    o=mk(name,vs,fs,mat,uv); 
    if full: weld(o,.00005)
    fixn(o); o.data.update(); k=0; vsn=o.data.vertices; cz=sum(v.co.z for v in vsn)/len(vsn); cx=sum(v.co.x for v in vsn)/len(vsn) if full else 0; cy=sum(v.co.y for v in vsn)/len(vsn) if full else 0
    for f in o.data.polygons:
        c=f.center; k+=f.area*(f.normal.z if face in('up','down') else f.normal.x*(c.x-cx)+f.normal.y*(c.y-cy)+f.normal.z*(c.z-cz))
    if (k<0)!=(face in('down','in')): flip(o)
    return o
def weld(o,d=1e-4):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=d); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6); bm.to_mesh(o.data); bm.free(); return o
def fixn(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def flip(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def catmull(pts,n):
    P=[V(p) for p in pts]; 
    if len(P)==2: return [P[0].lerp(P[1],i/(n-1)) for i in range(n)]
    Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; out=[]; m=len(P)-1
    for i in range(n):
        t=i/(n-1)*m; k=min(int(t),m-1); u=t-k; a,b,c,d=Q[k:k+4]; out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return out
def lerpr(rs,t):
    if not hasattr(rs,'__len__'): return rs
    x=t*(len(rs)-1); k=min(int(x),len(rs)-2) if len(rs)>1 else 0; 
    return rs[k]+(rs[k+1]-rs[k])*(x-k) if len(rs)>1 else rs[0]
def tube(pts,rs,seg=8,n=None,mat='bark',ts=.8,flat=1.0,cap=True,mod=None,up=(0,0,1),name='tube',raw=False):
    n=n or max(2,len(pts)); P=[V(p) for p in pts] if raw else catmull(pts,n); n=len(P); vs=[];uv=[];fs=[]; T=(P[1]-P[0]).normalized(); U=V(up); 
    if abs(T.dot(U))>.95: U=V((1,0,0)) if abs(T.x)<.9 else V((0,1,0))
    X=T.cross(U).normalized(); L=0; mr=max(rs) if hasattr(rs,'__len__') else rs; reps=max(1,round(2*pi*mr/ts))
    for j in range(n):
        T2=(P[min(j+1,n-1)]-P[max(j-1,0)]).normalized(); q=T.rotation_difference(T2); X=(q@X).normalized(); T=T2; Y=T.cross(X).normalized(); r=lerpr(rs,j/(n-1))
        if j: L+=(P[j]-P[j-1]).length
        for i in range(seg+1):
            a=2*pi*i/seg; k=mod(a,j/(n-1)) if mod else 1; vs.append(P[j]+X*math.cos(a)*r*k+Y*math.sin(a)*r*k*flat); uv.append((i/seg*reps,L/ts))
    for j in range(n-1):
        for i in range(seg): a=j*(seg+1)+i; fs.append((a,a+1,a+seg+2,a+seg+1))
    if cap:
        for j,rv in ((0,True),(n-1,False)):
            c=len(vs); vs.append(P[j]); uv.append((.5,j*.1)); b=j*(seg+1)
            for i in range(seg): fs.append((c,b+i+1,b+i) if rv else (c,b+i,b+i+1))
    o=mk(name,vs,fs,mat,uv); weld(o,1e-5); fixn(o); return o
def prim(kind,mat,loc=(0,0,0),scale=(1,1,1),rot=(0,0,0),ts=.8,bevel=0,seg=16,sub=2,name=None,**k):
    bm=bmesh.new()
    if kind=='box': bmesh.ops.create_cube(bm,size=1)
    elif kind=='ico': bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=.5)
    elif kind=='sph': bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=max(6,seg//2),radius=.5)
    elif kind=='cyl': bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=k.get('r1',.5),radius2=k.get('r2',.5),depth=1)
    S=Matrix.Diagonal((*scale,1)); bmesh.ops.transform(bm,matrix=S,verts=bm.verts)
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:] ,offset=bevel,segments=1,affect='EDGES',profile=.6)
    bmesh.ops.transform(bm,matrix=Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4(),verts=bm.verts)
    me=bpy.data.meshes.new(name or kind); bm.to_mesh(me); bm.free(); me.materials.append(material(mat)); o=link(bpy.data.objects.new(name or kind,me)); boxuv(o,ts)
    if kind in('box',): me.set_sharp_from_angle(angle=.6) if hasattr(me,'set_sharp_from_angle') else None
    me.shade_smooth()
    if kind in('box','cyl'): sharp(o,35)
    return o
def sharp(o,deg=40):
    o.data.shade_smooth(); 
    try: o.data.set_sharp_from_angle(angle=math.radians(deg))
    except Exception as e: print('sharp',e)
    return o
def boxuv(o,ts=1.0,off=(0,0)):
    me=o.data; l=me.uv_layers.get('UV') or me.uv_layers.new(name='UV'); me.update()
    for p in me.polygons:
        n=p.normal; a=max(range(3),key=lambda i:abs(n[i]))
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co; u=(c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y); l.data[li].uv=(u[0]/ts+off[0],u[1]/ts+off[1])
    return o
def cyluv(o,ts=1.0,c=(0,0),reps=None):
    me=o.data; l=me.uv_layers.get('UV') or me.uv_layers.new(name='UV'); R=sum(math.hypot(v.co.x-c[0],v.co.y-c[1]) for v in me.vertices)/len(me.vertices); reps=reps or max(1,round(2*pi*R/ts))
    for p in me.polygons:
        a0=math.atan2(p.center.y-c[1],p.center.x-c[0])
        for li in p.loop_indices:
            v=me.vertices[me.loops[li].vertex_index].co; a=math.atan2(v.y-c[1],v.x-c[0]); 
            while a-a0>pi: a-=2*pi
            while a-a0<-pi: a+=2*pi
            l.data[li].uv=(a/(2*pi)*reps,v.z/ts)
    return o
def warp(o,f):
    for v in o.data.vertices: v.co=V(f(v.co.copy()))
    o.data.update(); return o
def rough(o,amt,freq=2.0,seed=0,oct=3,axis=None):
    me=o.data; me.update(); ns=[v.normal.copy() for v in me.vertices]; s=V((seed*7.13,seed*3.7,seed*1.9))
    for v,n in zip(me.vertices,ns):
        k=noise.fractal(v.co*freq+s,1.0,2.0,oct); v.co+= (n if axis is None else V(axis))*k*amt
    me.update(); return o
def xf(o,loc=(0,0,0),rot=(0,0,0),scale=1):
    s=scale if hasattr(scale,'__len__') else (scale,)*3; M=Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()@Matrix.Diagonal((*s,1)); o.data.transform(M)
    if s[0]*s[1]*s[2]<0: flip(o)
    o.data.update(); return o
def dup(o,**k):
    c=link(bpy.data.objects.new(o.name,o.data.copy())); 
    for a in ('bones','pw','tint'): 
        if a in o: c[a]=o[a]
    return xf(c,**k) if k else c
def mod(o,kind,**k):
    m=o.modifiers.new('m',kind)
    for a,b in k.items(): setattr(m,a,b)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); old=o.data; o.modifiers.clear(); o.data=me; bpy.data.meshes.remove(old); return o
def joinraw(objs):
    bm=bmesh.new(); 
    for o in objs: bm.from_mesh(o.data)
    me=bpy.data.meshes.new('j'); bm.to_mesh(me); bm.free(); r=link(bpy.data.objects.new('j',me))
    for o in objs: bpy.data.objects.remove(o)
    return r
def blob(objs,voxel=.02,tris=1200,mat='skin',ts=.5,smooth=2,uv='box',noise_=0,nf=6,seed=0):
    o=joinraw(objs); mod(o,'REMESH',mode='VOXEL',voxel_size=voxel,use_smooth_shade=True)
    if smooth: mod(o,'SMOOTH',factor=.6,iterations=smooth)
    if noise_: rough(o,noise_,nf,seed)
    n=sum(len(p.vertices)-2 for p in o.data.polygons)
    if n>tris: mod(o,'DECIMATE',ratio=tris/n)
    o.data.materials.clear(); o.data.materials.append(material(mat)); (boxuv if uv=='box' else cyluv)(o,ts); o.data.shade_smooth(); return o
def sph(loc,r,scale=(1,1,1),rot=(0,0,0),sub=2): return prim('ico','x',loc,tuple(2*r*s for s in scale),rot,sub=sub)
def caps(a,b,r1,r2,n=5,seg=10): 
    a,b=V(a),V(b); return joinraw([tube([a,b],[r1,r2],seg,n,'x',cap=True),sph(a,r1),sph(b,r2)])
def tint(o,c): o['tint']=list(c); return o
def B(o,*bones,p=4): # the same bone named twice would leave the part unbound: it would hang in the air at rest height
    if len(set(bones))<len(bones): print('DUP',bones)
    o['bones']=','.join(dict.fromkeys(bones)); o['pw']=p; return o
def deform_smooth(o,f):
    return warp(o,f)
def ao(objs,rays=26,dist=.6,ground=True,strength=.95,floor=.18,skip=()):
    dg=bpy.context.evaluated_depsgraph_get(); vs=[];fs=[]
    for o in objs:
        b=len(vs); vs+=[v.co.copy() for v in o.data.vertices]; fs+=[[b+i for i in p.vertices] for p in o.data.polygons]
    bvh=BVHTree.FromPolygons(vs,fs); r=random.Random(3); dirs=[]
    while len(dirs)<rays:
        d=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))
        if .05<d.length<1: dirs.append(d.normalized())
    for o in objs:
        me=o.data; me.update(); t=o.get('tint'); t=list(t) if t else [1,1,1]
        a=me.color_attributes.get('Col') or me.color_attributes.new('Col','FLOAT_COLOR','POINT'); me.color_attributes.active_color=a
        try: me.color_attributes.render_color_index=me.color_attributes.active_color_index
        except: pass
        ks=[0.]*len(me.vertices); bad=set()
        for v in me.vertices:
            n=v.normal; p=v.co+n*.012*max(1,dist); occ=0; w=0
            for d in dirs:
                dd=(d+n*1.02).normalized(); c=1; w+=c; h=bvh.ray_cast(p,dd,dist)
                if h[0] is not None: occ+=c*(1-h[3]/dist)**.7
                elif ground and dd.z<0 and p.z>0 and p.z/-dd.z<dist: occ+=c*(1-(p.z/-dd.z)/dist)*.7
            k=max(floor,1-strength*1.5*occ/w); ks[v.index]=k
            if occ/w>.55: bad.add(v.index)
        if bad and len(bad)<len(ks):
            nb={i:[] for i in bad}
            for e in me.edges:
                x,y=e.vertices
                if x in nb: nb[x].append(y)
                if y in nb: nb[y].append(x)
            for _ in range(4):
                done=[]
                for i in list(bad):
                    g=[ks[j] for j in nb[i] if j not in bad]
                    if g: done.append((i,sum(g)/len(g)*.72))
                for i,k in done: ks[i]=max(floor,k); bad.discard(i)
        pre=me.color_attributes.get('Pre') # painted already: only a little of the shade gets on it
        if pre: C_=[tuple(q.color) for q in pre.data]; me.color_attributes.remove(pre); a=me.color_attributes.get('Col'); me.color_attributes.active_color=a; [setattr(a.data[i],'color',(c[0]*(.62+.38*k),c[1]*(.62+.38*k),c[2]*(.62+.38*k),1)) for i,(k,c) in enumerate(zip(ks,C_))]; continue
        for i,k in enumerate(ks): a.data[i].color=(t[0]*k,t[1]*k,t[2]*k,1)
def ramp(G,u): # G [(t,(r,g,b))]
    for (a,c0),(b,c1) in zip(G,G[1:]):
        if u<=b: q=max(0,(u-a)/(b-a)); return [c0[i]+(c1[i]-c0[i])*q for i in range(3)]
    return list(G[-1][1])
def paint(o,f): # its own colour, vertex by vertex: f(co)->(r,g,b)
    a=o.data.color_attributes.new('Pre','FLOAT_COLOR','POINT')
    for v in o.data.vertices: a.data[v.index].color=(*f(v.co),1)
    return o
def join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; 
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=name; o.data.name=name; return o
def skeleton(bones,name='rig'):
    """bones {name:(head,tail,parent)}"""
    ad=bpy.data.armatures.new(name); ao_=link(bpy.data.objects.new(name,ad)); bpy.context.view_layer.objects.active=ao_; bpy.ops.object.mode_set(mode='EDIT')
    for n,(h,t,p) in bones.items():
        b=ad.edit_bones.new(n); b.head=h; b.tail=t if (V(t)-V(h)).length>1e-3 else V(h)+V((0,0,.05)); 
        if p: b.parent=ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); return ao_
def segd(p,a,b):
    a,b=V(a),V(b); ab=b-a; t=max(0,min(1,(p-a).dot(ab)/max(ab.length_squared,1e-9))); return (p-(a+ab*t)).length
def skin(objs,bones):
    for o in objs:
        bn=o.get('bones','root').split(','); pw=o.get('pw',4); [print('NOBONE',q) for q in bn if q not in bones]; gs={b:o.vertex_groups.new(name=b) for b in bn}
        for v in o.data.vertices:
            if len(bn)==1: gs[bn[0]].add([v.index],1,'REPLACE'); continue
            ws=[(1/(segd(v.co,*bones[b][:2])+.012)**pw,b) for b in bn]; ws=sorted(ws,reverse=True)[:4]; s=sum(w for w,_ in ws)
            for w,b in ws:
                if w/s>.01: gs[b].add([v.index],w/s,'REPLACE')
def export(name,objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,name+'.glb'),export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_animations=False,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_active_vertex_color_when_no_material=True,export_normals=True,export_tangents=False,export_morph=False,export_skins=True,export_influence_nb=4,export_extras=False)
def finish_char(name,parts,bones,extras=None,aod=.5,ground=True):
    extras=extras or {}; allp=parts+[p for ps in extras.values() for p in ps]; ao(parts,dist=aod,ground=ground)
    for k,ps in extras.items(): ao(ps,dist=aod*.6,ground=False)
    skin(allp,bones); arm=skeleton(bones,name); outs=[]
    for nm,ps in [(name+'_body',parts)]+[(k,ps) for k,ps in extras.items()]:
        o=join(ps,nm); o.parent=arm; m=o.modifiers.new('Armature','ARMATURE'); m.object=arm; outs.append(o)
    t=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in outs); print(f'{name}: {t} tris'); export(name,[arm]+outs); 
    for o in outs+[arm]: bpy.data.objects.remove(o)
def tess(o,L):
    bm=bmesh.new(); bm.from_mesh(o.data)
    for _ in range(4):
        es=[e for e in bm.edges if e.calc_length()>L]
        if not es: break
        bmesh.ops.subdivide_edges(bm,edges=es,cuts=1,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(o.data); bm.free(); return o
def finish_prop(name,parts,aod=.8,ground=True,rays=22,floor=.2,cut=1.3):
    if cut: [tess(o,cut) for o in parts]
    ao(parts,rays=rays,dist=aod,ground=ground,floor=floor); o=join(parts,name); t=sum(len(p.vertices)-2 for p in o.data.polygons); print(f'{name}: {t} tris'); export(name,[o]); bpy.data.objects.remove(o)
