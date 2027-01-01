# It snows on every model there is. Looks straight down on a finished prop, finds what is flat enough to hold snow, and lays a
# blanket on it with a rounded edge, a lip where there is a drop, and icicles under the lip.  python3 tools/blender/snowcaps.py cot_a mush_*
import sys,os,fnmatch; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
import numpy as np, cv2
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
#           thick cell tris  ice  lo  hi  low(ignore below)
SPEC={
 'cot_a':(.26,.06,2600,1.0),'cot_b':(.26,.06,2600,1.0),'cot_c':(.26,.055,2300,1.0),'inn':(.28,.075,3400,1.0),'house_a':(.24,.07,2400,1.0),'house_b':(.24,.06,2200,1.0),'house_c':(.24,.06,2200,1.0),'tollbooth':(.2,.045,1500,1.0),
 'mush_a':(.34,.085,1500,.7,.46,.72),'mush_b':(.3,.07,1300,.7,.46,.72),'mush_c':(.18,.045,800,.6,.46,.72),'mush_t':(.42,.13,2000,.7,.46,.72),'mush_red':(.07,.018,420,0),'mush_s':(.05,.016,500,0),
 'tree_a':(.11,.04,2200,.25,.12,.45),'tree_b':(.11,.04,2200,.25,.12,.45),'tree_c':(.08,.03,1400,.2,.12,.45),'tree_t':(.16,.06,2400,.25,.12,.45),'stump':(.14,.03,420,0),'redwood':(.2,.06,1500,.3,.12,.45),
 'fence':(.075,.02,420,.6),'stonewall':(.16,.035,620,.4),'signpost':(.05,.016,240,.5),'barrel':(.12,.024,360,0),'crate':(.11,.024,340,0),'cart':(.12,.03,760,.5),'bench':(.1,.022,420,.5),'table':(.1,.024,420,.5),'streetlamp':(.05,.012,320,.8),'waylamp':(.12,.026,560,.6),'well':(.13,.03,820,.7),'oldwell':(.16,.04,1100,.6),
 'rock_a':(.2,.05,620,.3),'rock_b':(.13,.03,380,0),'rock_c':(.34,.09,1200,.5),'menhir':(.16,.035,420,.3),'cliff':(.5,.22,1700,.5),'stall':(.14,.04,900,.8),'boat':(.12,.03,620,.3),'dockpost':(.05,.012,130,0),'boardwalk':(.05,.03,420,.5),'gate_post':(.12,.028,420,.6),'palisade':(.09,.03,620,.3),'woodgate':(.12,.032,700,.7),'grave':(.08,.02,260,.4),'statue':(.12,.04,700,.4),'pumpkin':(.07,.02,300,0),
 'ds_shed':(.2,.045,1500,1.0),'ds_pump':(.09,.022,420,.6),'ds_gate':(.13,.03,520,.5),'ds_gateleaf':(.06,.018,260,.6),'ds_table2':(.07,.02,260,.6),'ds_scuttle':(.05,.016,160,0),
 'ds_clock':(.2,.07,1700,1.0),'ds_lampshed':(.24,.06,1700,1.0),'ds_porch':(.2,.045,1200,1.0),'ds_fhut':(.2,.045,1200,1.0),'ds_obel':(.16,.05,900,.6),'ds_turn':(.12,.035,520,.5),'ds_wellg':(.13,.035,900,0),'ds_icehole':(.06,.03,420,0),
 'ds_burrow1':(.2,.05,1500,.5),'ds_burrow2':(.12,.035,520,.6),'ds_qgate':(.24,.09,3200,.8),'ds_rampart':(.22,.08,900,.9),'ds_spire':(.2,.1,900,.7),'ds_sentry':(.12,.03,520,.8),'ds_cannon':(.07,.022,420,.3),'ds_flagp':(.07,.03,200,0),'ds_quarters':(1.1,.5,3600,0),'ds_bridge':(.07,.05,560,.5),'ds_steeple':(.16,.045,1700,.8),'ds_rick':(.2,.06,1100,.9),'ds_rack':(.05,.02,300,.3),
 'ds_hbits':(.2,.045,3200,1.0),'ds_gwall1':(.15,.032,560,.45,.3,.62,.8),'ds_gwall2':(.15,.032,560,.45,.3,.62,.8),'ds_gwall3':(.15,.032,560,.45,.3,.62,.8),'ds_coop':(.16,.035,1100,.9),'ds_skeps':(.13,.03,1000,.8),'ds_chop':(.07,.02,420,0),'ds_scare':(.06,.018,420,.3),'ds_barrow':(.13,.028,460,.4,.3,.62,.3),'ds_swing':(.07,.022,420,.7),'ds_birdh':(.08,.018,300,.6),'ds_trough':(.07,.022,420,.5),'ds_rosearch':(.06,.022,700,.8),'ds_post':(.08,.02,280,.6),'ds_frames':(.05,.025,620,.3),
 'hand':(1.1,.42,3600,0,.35,.75),'tower_ruin':(.24,.07,1300,.5),'shiprib':(.12,.04,500,.6),'spiralstone':(.12,.035,520,.6),'mush_ring':(.1,.04,500,0),'archwall_p':(.16,.06,900,.6),'castle_far':(.5,.3,2600,0),'dl_row':(.24,.08,2000,.8),'dt_track':(.09,.05,700,0),'dt_pole':(.05,.018,260,.5),'dt_signal':(.05,.02,320,.4),'dt_hut':(.18,.05,900,.8),'bellpost':(.06,.02,260,.4),'winch':(.08,.025,420,.3),'netrack':(.06,.02,320,.8),'anchor':(.08,.02,260,.2) }
def cap(name,T,c,tris,ice,lo=.3,hi=.62,low=.05,src=None):
    reset(); p=os.path.join(OUT,(src or name)+'.glb'); bpy.ops.import_scene.gltf(filepath=p); vs=[];fs=[]
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        M=o.matrix_world; b=len(vs); vs+=[M@v.co for v in o.data.vertices]; skip=[i for i,m in enumerate(o.data.materials) if m and m.name.split('.')[0] in('glow_amber','jar')]; fs+=[[b+i for i in q.vertices] for q in o.data.polygons if q.material_index not in skip]
    bvh=BVHTree.FromPolygons(vs,fs); A=np.array(vs); x0,y0=A[:,:2].min(0)-3*c; x1,y1=A[:,:2].max(0)+3*c; top=A[:,2].max()+1; W=int((x1-x0)/c)+1; H=int((y1-y0)/c)+1
    z=np.full((H,W),-9.,np.float32); nz=np.zeros((H,W),np.float32); d=V((0,0,-1))
    for j in range(H):
        for i in range(W):
            h=bvh.ray_cast(V((x0+i*c,y0+j*c,top)),d)
            if h[0] is not None: z[j,i]=h[0].z; nz[j,i]=abs(h[1].z)
    R=np.random.default_rng(abs(hash(name))%9999 if False else sum(map(ord,name))); hit=z>low; f=ss(lo,hi,cv2.GaussianBlur(nz*hit,(0,0),1.0)/np.maximum(.2,cv2.GaussianBlur(hit.astype(np.float32),(0,0),1.0))); m=hit&(f>.12)
    n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4); 
    for k in range(1,n):
        if st[k,4]<max(6,.012/c/c): m[lab==k]=False
    J=max(.12,c*2.4); pad=np.pad(z,1,constant_values=-9); pm=np.pad(m,1); edge=np.zeros_like(m); drop=np.zeros((H,W),np.float32)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): q=pad[1+dy:H+1+dy,1+dx:W+1+dx]; out=(~pm[1+dy:H+1+dy,1+dx:W+1+dx])|(z-q>J); edge|=out&m; drop=np.maximum(drop,np.where(out&m,np.minimum(z-q,9),0))
    core=(m&~edge).astype(np.uint8); D=(cv2.distanceTransform(core,cv2.DIST_L2,3)+.35)*c; wr=T*1.35; k=np.clip(D/wr,0,1); ns=cv2.GaussianBlur(R.standard_normal((H,W)).astype(np.float32),(0,0),max(2,.5/c)); ns/=ns.std()+1e-6
    t=T*np.sqrt(1-(1-k)**2)*(.35+.65*cv2.GaussianBlur(f,(0,0),1.5))*(1+.16*ns)
    # soften what is underneath, but only along the same sheet
    zs=z.copy()
    for _ in range(3): b=np.where(m,zs,0); w=m.astype(np.float32); g=cv2.GaussianBlur(b,(0,0),1.1)/np.maximum(1e-3,cv2.GaussianBlur(w,(0,0),1.1)); zs=np.where(m&(np.abs(g-zs)<J),np.maximum(zs-.02,g),zs)
    # a lip, where there is a drop
    zz=np.where(m,zs+t,-9); M2=m.copy(); lip=np.zeros_like(m)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        s=np.roll(np.roll(zz,dy,0),dx,1); sm=np.roll(np.roll(m&edge&(drop>.25),dy,0),dx,1)&~m; new=sm&(~M2|(s-T*.32>zz)); zz=np.where(new,s-T*.3,zz); M2|=sm; lip|=new
    idx=-np.ones((H,W),int); P=[];C=[]
    for j in range(H):
        for i in range(W):
            if M2[j,i]: idx[j,i]=len(P); P.append((x0+i*c+R.uniform(-.2,.2)*c,y0+j*c+R.uniform(-.2,.2)*c,float(zz[j,i]))); C.append(.8 if lip[j,i] else 1.)
    F=[]
    for j in range(H-1):
        for i in range(W-1):
            q=[idx[j,i],idx[j,i+1],idx[j+1,i+1],idx[j+1,i]]; zq=[P[a][2] for a in q if a>=0]
            if min(q)>=0 and max(zq)-min(zq)<J*2.0+T*.6: F.append(tuple(q))
            elif sum(a>=0 for a in q)==3 and max(zq)-min(zq)<J*1.6+T*.5: F.append(tuple(a for a in q if a>=0))
    if not F: print(name,'nothing holds'); return
    E={}
    for q in F:
        for a,b in zip(q,q[1:]+q[:1]): E[(a,b)]=E.get((a,b),0)+1
    rim=[(a,b) for a,b in E if (b,a) not in E]; low_={}; cen={}
    for a,b in rim:
        for v in(a,b):
            if v not in low_: j=int(round((P[v][1]-y0)/c)); i=int(round((P[v][0]-x0)/c)); low_[v]=len(P); th=T*.55 if lip[min(H-1,j),min(W-1,i)] else float(t[min(H-1,j),min(W-1,i)])+.05; P.append((P[v][0],P[v][1],P[v][2]-max(.03,th))); C.append(.5)
    F+=[(b,a,low_[a],low_[b]) for a,b in rim]; used=sorted({a for q in F for a in q}); rm={a:i for i,a in enumerate(used)}; o=mk('sn',[P[a] for a in used],[tuple(rm[a] for a in q) for q in F],'snow'); cc=[C[a] for a in used]
    a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); 
    for i,q in enumerate(cc): a.data[i].color=(q,q,min(1,q*1.12),1)
    nt=sum(len(q.vertices)-2 for q in o.data.polygons)
    if nt>tris: mod(o,'DECIMATE',ratio=tris/nt)
    mod(o,'SMOOTH',factor=.35,iterations=1); boxuv(o,.95); o.data.shade_smooth(); parts=[o]
    # icicles, in families
    if ice:
        ys,xs=np.where(m&edge&(drop>.42)); got=[]; o_=R.permutation(len(ys)); 
        for q in o_:
            i,j=xs[q],ys[q]; x,y=x0+i*c,y0+j*c; fam=.5+.5*math.sin(x*2.3+y*1.7+math.sin(x*.9)*2); 
            if R.random()>ice*(.25+.75*fam) or any((x-a)**2+(y-b)**2<(.055+.11*(1-fam))**2 for a,b in got): continue
            got.append((x,y)); L=float(min(drop[j,i]*.6,(.07+.5*R.random()**2.2*fam)*(.6+T*1.6))); r=.012+L*.045; gy=float(cv2.sumElems(np.zeros(1))[0]); zt=float(zs[j,i])+.02; 
            # out under the lip
            ox=oy=0
            for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
                a_,b_=j+dy,i+dx
                if 0<=a_<H and 0<=b_<W and not m[a_,b_]: ox+=dx; oy+=dy
            l=math.hypot(ox,oy) or 1; x+=ox/l*c*.75; y+=oy/l*c*.75
            e=tube([(x,y,zt),(x+R.uniform(-.006,.006),y+R.uniform(-.006,.006),zt-L*.45),(x,y,zt-L)],[r,r*.66,.0015],4,3,'ice',.3,cap=False); at=e.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); 
            for v in e.data.vertices: g=.7+.3*min(1,(zt-v.co.z)/max(L,.01)); at.data[v.index].color=(g,g,g,1)
            parts.append(e)
            if len(got)>(95 if name in('inn','cot_a','cot_b','cot_c') else 42): break
    r=join(parts,'sn_'+name); print('sn_'+name,sum(len(q.vertices)-2 for q in r.data.polygons),'tris',len(parts)-1,'icicles'); export('sn_'+name,[r])
if __name__=='__main__':
    want=sys.argv[1:] or ['*']
    for k,s in SPEC.items():
        if any(fnmatch.fnmatch(k,w) for w in want):
            if not os.path.exists(os.path.join(OUT,k+'.glb')): print('no',k); continue
            cap(k,*s)
