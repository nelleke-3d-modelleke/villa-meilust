"""Render van renders/scene.npz met Blender/Cycles. Gebruik: scripts/render.sh --camera straat --zon 250,40, of vrij: --pos x,y,z --doel x,y,z --hoek 40 (m)
Aankleding die NIET in het FreeCAD-model zit: bomen, struiken, wolken. Uitzetten: --kaal"""
import argparse,json,math,os,bpy,numpy as np
from mathutils import Vector, Matrix
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAM={'foto1910':((-6.88,-22.45,1.575),(5.98,-.7,1.62),52.6),'foto1990':((-13.13,-25.34,1.512),(5.8,-4.35,4.29),34.55),'geheel':((-9.5,-25,2.2),(6.8,1,6.6),42),'recht':((7.2,-33,2.2),(7.2,0,7.4),33),'rechts':((27,-21,2.),(9.6,1,6.6),40),'veranda':((3.2,-10.6,1.7),(8.5,-1.2,3.1),50),'topgevel':((-1.6,-14,6.),(2.95,0,10.6),42),'loggia':((10.8,-12.2,5.4),(13.5,-2,8.4),46),'tableau':((2.3,-3.3,4.2),(2.83,0,4.9),27),'ingang':((22.,2.3,1.7),(14.7,5.6,3.6),52),'achter':((22,30,3.),(7,8,6.2),38),'west':((-21,-9.5,2.4),(0,5.5,7.2),42),'lucht':((-17,-27,23),(6.5,1.5,5.4),36)}
SCHUIF={'foto1910':.309,'foto1990':.026}
P=lambda t:tuple(map(float,t.split(',')))
a=argparse.ArgumentParser(); a.add_argument('--camera',default='geheel',choices=CAM); a.add_argument('--pos',type=P); a.add_argument('--doel',type=P); a.add_argument('--hoek',type=float); a.add_argument('--samples',type=int,default=48); a.add_argument('--formaat',default='1400x1000'); a.add_argument('--zon',type=P,default=(185,42)); a.add_argument('--licht',type=float,default=-.12); a.add_argument('--kaal',action='store_true'); a.add_argument('--uit'); A=a.parse_args()
pos,doel,hoek=CAM[A.camera]; pos=A.pos or pos; doel=A.doel or doel; hoek=A.hoek or hoek; rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
K=json.load(open(R+'/scripts/kleuren.json')); K.update(grond=[.40,.36,.32],gevelb=[.52,.48,.41],herfst=[.56,.40,.13],olijf=[.30,.34,.23],gevelr=[.4,.27,.2],gevelw=[.80,.78,.72],gevelc=[.72,.67,.56],dakrood=[.38,.17,.11],dakplat=[.30,.30,.30],blad=[.19,.28,.085],blad2=[.25,.33,.10],stam=[.25,.21,.17],plataan=[.50,.48,.38],lavendel=[.36,.27,.55],steel=[.30,.36,.20],roos=[.85,.55,.55],lamp=[.95,.93,.85],lantgroen=[.05,.12,.10],terracotta=[.55,.32,.22])
lin=lambda c:[(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c]; M={}
class N:                                         # klein hulpje voor shadernodes
    def __init__(s,m): s.t=m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.pos=s.t.nodes.new('ShaderNodeNewGeometry')
    def n(s,ty,inp={},**kw):
        q=s.t.nodes.new(ty)
        for k,v in kw.items(): setattr(q,k,v)
        for k,v in inp.items():
            if hasattr(v,'links'): s.t.links.new(v,q.inputs[k])
            else: q.inputs[k].default_value=v
        return q
    def ruis(s,sch,det=8,ruw=.6,vec=None): return s.n('ShaderNodeTexNoise',{'Vector':vec or s.pos.outputs['Position'],'Scale':sch,'Detail':det,'Roughness':ruw}).outputs[0]
    def rek(s,x,a,b,c,d): return s.n('ShaderNodeMapRange',{0:x,1:a,2:b,3:c,4:d}).outputs[0]
    def maal(s,x,y): return s.n('ShaderNodeMath',{0:x,1:y},operation='MULTIPLY').outputs[0]
    def plus(s,x,y): return s.n('ShaderNodeMath',{0:x,1:y},operation='ADD').outputs[0]
    def hsv(s,col,h=.5,sat=1.,v=1.): return s.n('ShaderNodeHueSaturation',{'Color':col,'Hue':h,'Saturation':sat,'Value':v}).outputs[0]
    def meng(s,f,a,b): q=s.n('ShaderNodeMix',data_type='RGBA'); s.zet(q.inputs[0],f); s.zet(q.inputs[6],a); s.zet(q.inputs[7],b); return q.outputs[2]
    def zet(s,i,v):
        if hasattr(v,'links'): s.t.links.new(v,i)
        else: i.default_value=v
    def bult(s,h,st,d=.01): q=s.n('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':d}); s.t.links.new(q.outputs[0],s.b.inputs['Normal'])
rgba=lambda k:(*lin(K[k]),1)
def mat(k):
    if k in M: return M[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; q=N(m); b=q.b; b.inputs['Base Color'].default_value=rgba(k); isl=q.pos.outputs['Random Per Island']; z=q.n('ShaderNodeSeparateXYZ',{0:q.pos.outputs['Position']}).outputs[2]
    b.inputs['Metallic'].default_value={'goud':1.,'brons':.6}.get(k,0)
    b.inputs['Roughness'].default_value={'goud':.24,'water':.04,'glas':.06,'glaslicht':.05,'lood':.42,'loodwit':.45,'zwart':.35,'koper':.5,'staal':.35,'luikrood':.45,'deurgroen':.4,'deurblauw':.45,'wit':.5,'ijzer':.45,'zuilsteen':.6,'hardsteen':.65}.get(k,.85)
    vlek=q.rek(q.ruis(.33,12,.68),.3,.7,.74,1.14); fijn=q.rek(q.ruis(14,5,.7),.3,.7,.88,1.10)
    if (k[-1].isdigit() and k.startswith(('kerk','borst','villa','schv','rood','pijler','schoor','muur'))):            # per steen een eigen tint
        r1=q.maal(isl,1.); r2=q.n('ShaderNodeMath',{0:q.maal(isl,57.31)},operation='FRACT').outputs[0]; r3=q.n('ShaderNodeMath',{0:q.maal(isl,913.7)},operation='FRACT').outputs[0]; bk=True
        v=q.maal(q.maal(q.rek(r1,0,1,.68 if bk else .84,1.26 if bk else 1.1),vlek),fijn); vocht=q.rek(q.plus(z,q.rek(q.ruis(.8,6),.3,.7,-.7,.7)),0,1.7,.74,1.); v=q.maal(v,vocht)
        c=q.hsv(rgba(k),q.rek(r2,0,1,.484 if bk else .494,.514 if bk else .506),q.rek(r3,0,1,.72,1.18),v); q.zet(b.inputs['Base Color'],c); q.bult(q.ruis(38 if bk else 22,6,.7),.5,.006)
    elif (k.startswith(('lei','pan')) and not k.startswith('leer')):
        r1=isl; v=q.maal(q.rek(r1,0,1,.84,1.14),vlek); mos=q.rek(q.ruis(.9,10,.7),.60,.76,0,.5); c=q.hsv(rgba(k),.5,1.,v); q.zet(b.inputs['Base Color'],q.meng(mos,c,(*lin([.33,.33,.26]),1))); q.zet(b.inputs['Roughness'],q.rek(isl,0,1,.42,.68)) if k.startswith('lei') else None; q.bult(q.ruis(30,5),.35,.004)
    elif k.startswith('tegel') and k!='tegel':
        q.zet(b.inputs['Base Color'],q.hsv(rgba(k),.5,.9,q.maal(q.rek(isl,0,1,.8,1.15),fijn))); b.inputs['Roughness'].default_value=.45
    elif k in('klinker','keien','waaier','bestrating','grond','fietspad'):                                           # gebakken klinkers en keien
        L,H_,sch=(.21,.052,1.) if k in('klinker','keien','waaier','grond','fietspad') else (.32,.16,1.); vec=q.n('ShaderNodeVectorRotate',{'Vector':q.pos.outputs['Position'],'Angle':0. if k!='keien' else .32},rotation_type='Z_AXIS').outputs[0]
        t=q.n('ShaderNodeTexBrick',{'Vector':vec,'Color1':(.0,.0,.0,1),'Color2':(1,1,1,1),'Mortar':(.5,.5,.5,1),'Scale':sch,'Mortar Size':.0045,'Mortar Smooth':.3,'Bias':0.,'Brick Width':L,'Row Height':H_*(1.9 if k!='bestrating' else 1)})
        if k=='waaier':                          # segmentbogen van 1,6 m: rijhoogte volgt een cirkelboog
            S_=q.n('ShaderNodeSeparateXYZ',{0:q.pos.outputs['Position']}); W=lambda op,x,y=0.: q.n('ShaderNodeMath',{0:x,1:y},operation=op).outputs[0]
            fx=W('SUBTRACT',W('FRACT',W('DIVIDE',S_.outputs[0],1.6)),.5); yy=W('SUBTRACT',S_.outputs[1],W('MULTIPLY',W('SQRT',W('SUBTRACT',.52,W('MULTIPLY',fx,fx))),1.6)); xx=W('MULTIPLY',W('ARCSINE',W('MULTIPLY',fx,1.38)),1.6)
            cv=q.n('ShaderNodeCombineXYZ',{0:W('ADD',xx,W('MULTIPLY',W('FLOOR',W('DIVIDE',S_.outputs[0],1.6)),7.3)),1:yy,2:0.}).outputs[0]; q.t.links.new(cv,t.inputs['Vector']); t.inputs['Brick Width'].default_value=.12; t.inputs['Row Height'].default_value=.105; t.inputs['Mortar Size'].default_value=.007
        bw=q.n('ShaderNodeSeparateColor',{0:t.outputs[0]}).outputs[0]; v=q.maal(q.maal(q.rek(bw,0,1,.62,1.32),vlek),fijn); c=q.hsv(rgba(k),q.rek(bw,0,1,.485,.512),q.rek(bw,0,1,1.15,.75),v); q.zet(b.inputs['Base Color'],q.meng(t.outputs[1],c,(*lin([.30,.275,.23]),1))); q.zet(b.inputs['Roughness'],q.rek(bw,0,1,.6,.85))
        q.bult(q.plus(q.maal(t.outputs[1],-1.),q.maal(q.ruis(25,5),.5)),.7,.012)
    elif k=='glas':                                 # helder, iets golvend glas: spiegelt de lucht en laat de kamer zien
        tr=q.n('ShaderNodeBsdfTransparent',{0:(.74,.80,.78,1)}); go=q.n('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.015}); bu=q.n('ShaderNodeBump',{'Height':q.ruis(2.6,2),'Strength':.10,'Distance':.02}); q.t.links.new(bu.outputs[0],go.inputs['Normal']); fr=q.n('ShaderNodeFresnel',{'IOR':1.62}); mi=q.n('ShaderNodeMixShader',{0:q.plus(q.maal(fr.outputs[0],1.5),.07)}); q.t.links.new(tr.outputs[0],mi.inputs[1]); q.t.links.new(go.outputs[0],mi.inputs[2]); q.t.links.new(mi.outputs[0],q.t.nodes['Material Output'].inputs['Surface'])
    elif k in('glaslicht',):                                                                # iets bollende ruitjes die de lucht spiegelen
        b.inputs['Specular IOR Level'].default_value=.9; v=q.n('ShaderNodeTexVoronoi',{'Vector':q.pos.outputs['Position'],'Scale':7.}); q.zet(b.inputs['Base Color'],q.hsv(rgba(k),.5,1.,q.rek(q.n('ShaderNodeSeparateColor',{0:v.outputs[1]}).outputs[0],0,1,.55 if k=='glas' else .85,1.5 if k=='glas' else 1.12))); q.bult(q.ruis(5.5,2),.12,.02); b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.03
    elif k=='plataan':
        vv=q.n('ShaderNodeTexVoronoi',{'Vector':q.n('ShaderNodeVectorMath',{0:q.pos.outputs['Position'],1:(2.6,2.6,1.3)},operation='MULTIPLY').outputs[0],'Scale':2.6}); s_=q.rek(q.n('ShaderNodeSeparateColor',{0:vv.outputs[1]}).outputs[0],.45,.55,0,1); q.zet(b.inputs['Base Color'],q.hsv(q.meng(s_,(*lin([.40,.37,.27]),1),(*lin([.62,.60,.47]),1)),.5,1.,fijn)); q.bult(q.plus(q.ruis(6,6),s_),.6,.03)
    elif k=='trottoir':
        t=q.n('ShaderNodeTexBrick',{'Vector':q.pos.outputs['Position'],'Color1':(.0,.0,.0,1),'Color2':(1,1,1,1),'Mortar':(.5,.5,.5,1),'Scale':1.,'Mortar Size':.006,'Brick Width':.3,'Row Height':.3}); c=q.hsv(rgba(k),.5,1.,q.maal(q.maal(q.rek(q.n('ShaderNodeSeparateColor',{0:t.outputs[0]}).outputs[0],0,1,.82,1.15),vlek),fijn)); q.zet(b.inputs['Base Color'],q.meng(t.outputs[1],c,(*lin([.25,.24,.22]),1)))
    elif k in('halfverharding','aarde','asfalt'):
        c=q.hsv(rgba(k),.5,1.,q.maal(q.rek(q.ruis(70,3,.8),.3,.7,.55,1.4),q.rek(q.ruis(.7,8),.3,.7,.85,1.12))); q.zet(b.inputs['Base Color'],c); q.bult(q.ruis(85,3,.8),1.,.02)
    elif k=='gras':
        c=q.meng(q.rek(q.ruis(.5,8),.35,.65,0,1),rgba(k),(*lin([.26,.33,.12]),1)); q.zet(b.inputs['Base Color'],q.hsv(c,.5,1.,q.rek(q.ruis(60,3,.8),.3,.7,.6,1.35))); q.bult(q.ruis(90,3,.8),1.,.03)
    elif k=='water': b.inputs['Specular IOR Level'].default_value=.8; q.bult(q.ruis(3.,4),.12,.02)
    elif k in('gevelb','gevelr'):                                                                             # buurpanden: tint per pand
        oi=q.n('ShaderNodeAttribute',attribute_name='pand').outputs[2]; muur=q.hsv(rgba(k),q.rek(oi,0,1,.488,.525),q.rek(q.n('ShaderNodeMath',{0:q.maal(oi,37.7)},operation='FRACT').outputs[0],0,1,.15,1.2),q.maal(vlek,q.rek(q.n('ShaderNodeMath',{0:q.maal(oi,91.3)},operation='FRACT').outputs[0],0,1,.6,1.35)))
        if k=='gevelr':                          # baksteen: het pand ten noorden van de binnenplaats
            sp_=q.n('ShaderNodeSeparateXYZ',{0:q.pos.outputs['Position']}); bv=q.n('ShaderNodeCombineXYZ',{0:q.plus(sp_.outputs[0],sp_.outputs[1]),1:sp_.outputs[2],2:0.}).outputs[0]; tb=q.n('ShaderNodeTexBrick',{'Vector':bv,'Color1':(*lin([.44,.29,.22]),1),'Color2':(*lin([.33,.21,.165]),1),'Mortar':(*lin([.45,.41,.36]),1),'Scale':1.,'Mortar Size':.005,'Brick Width':.22,'Row Height':.068}); muur=q.hsv(tb.outputs[0],.5,1.,vlek)
        W=lambda op,x,y=0.: q.n('ShaderNodeMath',{0:x,1:y},operation=op).outputs[0]; tv=q.n('ShaderNodeVectorMath',{0:q.pos.outputs['Normal'],1:(0,0,1)},operation='CROSS_PRODUCT').outputs[0]; u=q.n('ShaderNodeVectorMath',{0:q.pos.outputs['Position'],1:tv},operation='DOT_PRODUCT').outputs[1]
        fu=W('ABSOLUTE',W('SUBTRACT',W('FRACT',W('ADD',W('DIVIDE',u,2.35),W('MULTIPLY',oi,9.7))),.5)); fz=W('ABSOLUTE',W('SUBTRACT',W('FRACT',W('DIVIDE',W('ADD',z,W('MULTIPLY',oi,.8)),3.15)),.56)); XY=q.n('ShaderNodeSeparateXYZ',{0:q.pos.outputs['Position']}); steeg=W('MULTIPLY',W('MULTIPLY',W('GREATER_THAN',XY.outputs[0],-9.),W('LESS_THAN',XY.outputs[0],8.3)),W('MULTIPLY',W('GREATER_THAN',XY.outputs[1],-21.7),W('LESS_THAN',XY.outputs[1],1.))); laag=W('LESS_THAN',z,9.2)
        ruit=W('MULTIPLY',W('MULTIPLY',W('LESS_THAN',fu,.20),W('LESS_THAN',fz,.255)),laag); koz=W('MULTIPLY',W('MULTIPLY',W('LESS_THAN',fu,.232),W('LESS_THAN',fz,.28)),laag); stijl=W('ADD',W('LESS_THAN',fu,.012),W('LESS_THAN',W('ABSOLUTE',W('SUBTRACT',fz,.10)),.010)); glas=W('MULTIPLY',ruit,W('LESS_THAN',stijl,.5))
        q.zet(b.inputs['Base Color'],q.meng(glas,q.meng(koz,muur,(*lin([.86,.85,.80]),1)),(*lin([.12,.14,.15]),1))); q.zet(b.inputs['Roughness'],q.rek(glas,0,1,.85,.08))
    elif k in('dakrood','dakplat'):
        oi=q.n('ShaderNodeAttribute',attribute_name='pand').outputs[2]; q.zet(b.inputs['Base Color'],q.hsv(rgba(k),.5,q.rek(q.n('ShaderNodeMath',{0:q.maal(oi,13.7)},operation='FRACT').outputs[0],0,1,.35,1.1),q.maal(vlek,q.rek(oi,0,1,.7,1.15)))); w=q.n('ShaderNodeTexWave',{'Vector':q.pos.outputs['Position'],'Scale':1.2},bands_direction='Z'); q.bult(w.outputs[1],.5,.05)
    elif k.startswith(('blad','gras0','gras1','gras2','gras3')) or k in('steel','herfst','olijf'):
        q.zet(b.inputs['Base Color'],q.hsv(rgba(k),q.rek(isl,0,1,.48,.52),1.,q.rek(isl,0,1,.6,1.4))); b.inputs['Roughness'].default_value=.55; b.inputs['Transmission Weight'].default_value=.0; b.inputs['Subsurface Weight'].default_value=.0
    elif k in('roomwit','kunststeen','granito','gwit','gbeige','cement','blind','leer','leer0','leer1','leer2','trede','hardbruin','gevelw','creme','plint','zandsteen','lijst','voeg','bruin','grijssteen','beeldsteen','koper','bronsgroen','tuinsteen','bakvoeg','hardsteen','zuilsteen','steendonker','pleister','zink','lood','loodwit','rbakmuur'):
        reg=q.rek(q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeVectorMath',{0:q.pos.outputs['Position'],1:(2.2,2.2,.25)},operation='MULTIPLY').outputs[0],'Scale':1.6,'Detail':8,'Roughness':.65}).outputs[0],.35,.72,1.05,.72 if k not in('pleister','gwit','gbeige','roomwit') else .93)   # lekstrepen
        q.zet(b.inputs['Base Color'],q.hsv(rgba(k),.5,1.,q.maal(q.maal(vlek if k not in('pleister','gwit','gbeige','roomwit') else 1.,fijn),reg))); q.bult(q.ruis(26,6,.7),.3,.005)
        if k in('lood','loodwit','zink'): b.inputs['Metallic'].default_value=.25
    M[k]=m; return m
def obj(naam,v,f,k,mats=None,attr=None):
    me=bpy.data.meshes.new(naam); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,f.shape[1])); me.update(); me.validate(); me.shade_flat(); me.materials.append(mat(k))
    if attr is not None: at=me.attributes.new('pand','FLOAT','FACE'); at.data.foreach_set('value',np.asarray(attr,np.float32))
    for m in (mats if mats is not None else [np.eye(4)]): o=bpy.data.objects.new(naam,me); o.matrix_world=Matrix(np.asarray(m).tolist()); sc.collection.objects.link(o)
    return me
Z=np.load(R+'/renders/scene.npz'); ROND=('Vorsten','Loggia - zuilen','Loggia - balusters','Pironnen','korbelen','Korbelen','Kroonlijst','Regenpijpen','waaier','Hek','Poort - stijl','Regenpijp','Vlaggen','Buisl','deurknop','Kilgoten','Beeldhouwwerk','Ontluchting')
for i,(naam,k) in enumerate(json.loads(str(Z['meta']))):
    v,f=Z['v%d'%i]/1000,Z['f%d'%i]
    if not len(f): continue
    if k[-1].isdigit() or any(w in naam for w in('Beeld','beeld','leeuw')): u,inv=np.unique(np.round(v,4),axis=0,return_inverse=True); f=inv.reshape(-1)[f]; v=u      # losse stenen als eilandjes
    mm=[]
    for m in Z['m%d'%i]: m=m.copy(); m[:3,3]/=1000; mm.append(m)
    me=obj(naam,v,f,k,mm)
    if any(r in naam for r in ROND): me.shade_auto_smooth(angle=.7) if hasattr(me,'shade_auto_smooth') else (me.shade_smooth(),me.set_sharp_from_angle(angle=.6))
bpy.ops.mesh.primitive_circle_add(vertices=128,radius=400,fill_type='NGON',location=(0,0,-.10)); bpy.context.object.data.materials.append(mat('gras'))
# ---------------------------------------------------------------- aankleding
def rot(t,s=1.,x=0,y=0,z=0): c,q=math.cos(t)*s,math.sin(t)*s; return np.array([[c,-q,0,x],[q,c,0,y],[0,0,s,z],[0,0,0,1.]])
def blaadjes(C,n,maat):                          # n blaadjes (vierhoeken) rond middelpunten C (x,y,z,straal)
    C=np.asarray(C); w=C[:,3]**2; i=rng.choice(len(C),n,p=w/w.sum()); d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=C[i,:3]+d*(C[i,3]*rng.uniform(.55,1.05,n)**.6)[:,None]
    a=rng.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,d+rng.normal(size=(n,3))*.5); b/=np.linalg.norm(b,axis=1)[:,None]; s=(maat*rng.uniform(.6,1.3,n))[:,None]; q=np.stack([p-a*s,p-b*s*.55,p+a*s,p+b*s*.55],1); return q.reshape(-1,3),np.arange(4*n).reshape(-1,4)
def tak(a,b,r0,r1,n=7):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,[.3,.9,.1]); u/=np.linalg.norm(u); w=np.cross(d,u); t=np.arange(n)*2*math.pi/n; e=np.outer(np.cos(t),u)+np.outer(np.sin(t),w); v=np.r_[a+e*r0,b+e*r1]; return v,np.array([[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)])
def samen(l):
    v=[];f=[];o=0
    for a,b in l: v.append(a); f.append(b+o); o+=len(a)
    return np.concatenate(v),np.concatenate(f)
def boom(naam,h,kroon,mats,k='blad',n=26000,bm=.16):
    st=[tak((0,0,0),(.02*h,0,h*.30),.021*h,.015*h,14)]; C=[]; top=np.array([.02*h,0,h*.30])
    for i in range(34):                          # takken rondom, onderste bijna vlak, bovenste steil
        t=i*2.4+rng.uniform(-.35,.35); q=i/33.; el=-.10+1.45*q+rng.uniform(-.12,.12); L=kroon*(1.02-.18*q)*rng.uniform(.72,1.08); e=top+np.array([L*math.cos(t)*math.cos(el),L*math.sin(t)*math.cos(el),L*math.sin(el)*(h*.70/kroon)*.86+h*.03]); m=top*.8+e*.2+(e-top)*.28+np.array([0,0,.03*h])
        st+=[tak(top*(.75+.25*q),m,.0085*h,.005*h),tak(m,e,.005*h,.0012*h)]; C+=[(*e,kroon*rng.uniform(.17,.27)),(*(m*.35+e*.65),kroon*rng.uniform(.2,.3))]+[(*(e+rng.normal(0,kroon*.17,3)),kroon*rng.uniform(.10,.19)) for _ in range(3)]
    v,f=samen(st); obj(naam+' stam',v,f,'stam',mats); v,f=blaadjes(C,n,bm); obj(naam+' blad',v,f,k,mats)
def haagje(x0,y0,x1,y1,b,h,k,n,maat,z=0):
    L=math.hypot(x1-x0,y1-y0); m=int(L*n); t=rng.random(m); u=rng.uniform(-b/2,b/2,m); w=rng.uniform(.0,h,m); kant=rng.integers(0,3,m); u=np.where(kant==0,b/2,np.where(kant==1,-b/2,u)); w=np.where(kant==2,h,w); dx,dy=(x1-x0)/L,(y1-y0)/L; p=np.c_[x0+(x1-x0)*t-dy*u,y0+(y1-y0)*t+dx*u,z+w]+rng.normal(size=(m,3))*.02
    a=rng.normal(size=(m,3)); a/=np.linalg.norm(a,axis=1)[:,None]; c=np.cross(a,rng.normal(size=(m,3))); c/=np.linalg.norm(c,axis=1)[:,None]; s=(maat*rng.uniform(.6,1.3,m))[:,None]; q=np.stack([p-a*s,p-c*s*.5,p+a*s,p+c*s*.5],1); obj('haag',q.reshape(-1,3),np.arange(4*m).reshape(-1,4),k)
def plek(n,r0,r1,s0=.8,s1=1.2,vrij=()):              # willekeurige plaatsen rond het huis, zicht op de voorgevel vrij
    q=[]
    while len(q)<n:
        t=rng.uniform(0,2*math.pi); r=rng.uniform(r0,r1); x_,y_=7+r*math.cos(t),-2+r*math.sin(t)
        if y_<-6 and abs(x_-2)<22+.25*abs(y_): continue
        q.append(rot(rng.uniform(0,6.28),rng.uniform(s0,s1),x_,y_,-.1))
    return q
if not A.kaal:
    boom('beuk',18.,6.6,plek(11,31,48),'blad',90000,.15); boom('linde',14.,4.7,plek(14,28,56),'blad2',60000,.13); boom('kastanje',15.,5.8,plek(12,34,60),'blad',70000,.16)
    ver=[rot(rng.uniform(0,6.28),rng.uniform(.8,1.35),7+q*math.cos(t),-2+q*math.sin(t),-.1) for t in np.linspace(0,2*math.pi,86,endpoint=False) for q in[rng.uniform(74,105)]]; boom('bosrand',16.,7.,ver,'blad2',30000,.30)
    # gras: echte sprieten, dicht bij het huis kort gemaaid, buiten het pad langer
    import json as js_
    def spriet(n,b_,h0,h1,w):
        p=np.c_[rng.uniform(-b_/2,b_/2,(n,2)),np.zeros(n)]; t=rng.uniform(0,6.28,n); d=np.c_[np.cos(t),np.sin(t),np.zeros(n)]; u=np.c_[-np.sin(t),np.cos(t),np.zeros(n)]*(w*rng.uniform(.7,1.3,n))[:,None]; H_=rng.uniform(h0,h1,n)[:,None]; ne=rng.uniform(.1,.75,n)[:,None]*H_; z=np.array([0,0,1.]); m=p+z*H_*.6+d*ne*.35; e=p+z*H_+d*ne
        v=np.stack([p-u,p+u,m+u*.8,m-u*.8,e],1).reshape(-1,3); i=np.arange(n)[:,None]*5; f=np.concatenate([i+[0,1,2],i+[0,2,3],i+[3,2,4]]); return v,f
    PG=js_.load(open(R+'/scripts/lokaal/gazon.json'))['gazon']
    def binnen(x_,y_,ring):
        q=np.array(ring); a_=q; b_=np.roll(q,-1,0); c_=np.zeros(x_.shape,bool)
        for (ax,ay),(bx,by) in zip(a_,b_):
            if ay!=by: c_^=((ay>y_)!=(by>y_))&(x_<(bx-ax)*(y_-ay)/(by-ay)+ax)
        return c_
    K.update(gras0=[.27,.36,.13],gras1=[.33,.41,.16],gras2=[.22,.31,.11],gras3=[.44,.44,.22])
    zicht=np.array(doel,float)-np.array(pos,float); zicht=zicht[:2]/np.linalg.norm(zicht[:2])
    def kies(st,r_max,test):
        x_,y_=np.meshgrid(np.arange(-70,85,st),np.arange(-75,75,st)); x_=x_.ravel(); y_=y_.ravel(); dx_,dy_=x_-pos[0],y_-pos[1]; r_=np.hypot(dx_,dy_); vz=(dx_*zicht[0]+dy_*zicht[1])/np.maximum(r_,.1); ok=(r_<r_max)&((vz>.35)|(r_<4))&test(x_,y_); return np.c_[x_,y_][ok]
    ig0=lambda x_,y_:np.any([binnen(x_,y_,q[0]) for q in PG],0); hk=lambda x_,y_,h_:np.all([ig0(x_+i_*h_,y_+j_*h_) for i_ in(-1,1) for j_ in(-1,1)],0); ig=lambda x_,y_:hk(x_,y_,.25); igr=lambda x_,y_:hk(x_,y_,.055)&~hk((np.floor(x_/.5+.5))*.5,(np.floor(y_/.5+.5))*.5,.25); buiten_=lambda x_,y_:((x_-7.5)/24.6)**2+((y_+3)/21.6)**2>1
    for a_,(st_,n_,h0,h1,w_,tst,z_,rm) in enumerate(((.5,1500,.03,.065,.0022,ig,.012,60),(.125,95,.03,.06,.0022,igr,.012,34),(1.6,5200,.06,.17,.0045,buiten_,-.10,58))):
        P_=kies(st_,rm,tst); print('gras',len(P_))
        for j_ in range(3):
            q=P_[j_::3]
            if len(q): ms=[rot(math.pi/2*rng.integers(0,4),1.,x_,y_,z_) for x_,y_ in q]; [obj('gras',*spriet(int(n_*fr),st_*1.12,h0,h1*hf,w_),k_,ms) for k_,fr,hf in(('gras0',.5,1.),('gras1',.28,1.1),('gras2',.17,.9),('gras3',.05,1.25))]
    P_=kies(.5,40,ig); q=P_[rng.random(len(P_))<.35]                    # madeliefjes
    if len(q):
        t_=np.arange(8)*math.pi/4; v=np.r_[np.c_[np.cos(t_)*.011,np.sin(t_)*.011,np.full(8,.062)],[[0,0,.066]]]; f=np.array([[i,(i+1)%8,8] for i in range(8)]); K['madelief']=[.93,.92,.88]; obj('madelief',v,f,'madelief',[rot(rng.uniform(0,6),rng.uniform(.8,1.3),x_+rng.uniform(-.25,.25),y_+rng.uniform(-.25,.25),.01) for x_,y_ in np.repeat(q,3,0)])
    # sparren: kransen van hangende takken
    st=[tak((0,0,0),(0,0,11.5),.16,.02,10)]; C=[]
    for h_ in np.arange(1.2,11.3,.42):
        L=2.5*(1-h_/12); m=9
        for i in range(m): t=i*2*math.pi/m+h_*3.1; C+=[(math.cos(t)*L*f,math.sin(t)*L*f,h_-.32*f*L,.13+.16*L*(1-f*.5)) for f in(.3,.55,.8,1.)]
    v,f=samen(st); sp=[rot(.4,1.,-13.5,6.5,-.1),rot(1.4,.85,-17,1,-.1),rot(2.4,1.05,27.5,3.5,-.1),rot(3.4,.9,30,9,-.1),rot(.9,1.,-9,20,-.1),rot(1.9,1.1,29,16,-.1)]; obj('spar stam',v,f,'stam',sp); v,f=blaadjes(C,90000,.09); K['blad3']=[.13,.21,.10]; obj('spar naalden',v,f,'blad3',sp)
    # struiken en perken
    def struik(k,mats,n=5000,m=.055): v,f=blaadjes([(rng.normal(0,.34),rng.normal(0,.34),rng.uniform(.25,.75),.42) for _ in range(9)],n,m); obj('struik',v,f,k,mats)
    rh=[(-6.5,-1.2),(-7.6,.8),(-6.2,3.),(-7.8,5.),(18.8,-1.2),(19.5,10.8),(12,14.5),(8,14.6),(3,14.8),(-3.4,13),(24,-10),(25.5,-8),(-13,-8),(-14.6,-6)]; struik('blad2',[rot(rng.uniform(0,6),rng.uniform(1.,1.7),x_,y_) for x_,y_ in rh]); struik('blad',[rot(rng.uniform(0,6),rng.uniform(.8,1.5),x_+rng.uniform(-1.5,1.5),y_+rng.uniform(-1.2,1.2)) for x_,y_ in rh])
# ---------------------------------------------------------------- lucht: Nishita, met wolken in beeld
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; s=nt.nodes.new('ShaderNodeTexSky')
s.sky_type='NISHITA'; s.sun_elevation=math.radians(A.zon[1]); s.sun_rotation=math.radians(A.zon[0]-318); s.sun_size=math.radians(.9); s.sun_intensity=.75; s.air_density=1.; s.dust_density=1.2   # kompasrichting: 0=N, 90=O; de y-as van het model wijst naar 318 graden
nw=lambda ty,**kw:[setattr(q,k,v) for q in[nt.nodes.new(ty)] for k,v in kw.items()] and q if False else nt.nodes.new(ty)
tc=nw('ShaderNodeTexCoord'); sep=nw('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sep.inputs[0]); dz=nw('ShaderNodeMath'); dz.operation='MAXIMUM'; dz.inputs[1].default_value=.06; nt.links.new(sep.outputs[2],dz.inputs[0]); dv=nw('ShaderNodeVectorMath'); dv.operation='DIVIDE'; cb=nw('ShaderNodeCombineXYZ'); [nt.links.new(dz.outputs[0],cb.inputs[i]) for i in range(3)]; nt.links.new(tc.outputs['Generated'],dv.inputs[0]); nt.links.new(cb.outputs[0],dv.inputs[1])
no=nw('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.62; no.inputs['Detail'].default_value=11; no.inputs['Roughness'].default_value=.58; no.inputs['Distortion'].default_value=.35; nt.links.new(dv.outputs[0],no.inputs['Vector']); mr=nw('ShaderNodeMapRange'); [setattr(mr.inputs[i],'default_value',v) for i,v in((1,.50),(2,.74),(3,0),(4,.85))]; nt.links.new(no.outputs[0],mr.inputs[0])
mx=nw('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(mr.outputs[0],mx.inputs[0]); nt.links.new(s.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(7.2,7.5,8.0,1); lp=nw('ShaderNodeLightPath'); m2=nw('ShaderNodeMix'); m2.data_type='RGBA'; nt.links.new(lp.outputs['Is Diffuse Ray'],m2.inputs[0]); nt.links.new(mx.outputs[2],m2.inputs[6]); nt.links.new(s.outputs[0],m2.inputs[7])
nt.links.new(m2.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.13
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; o.location=pos; o.rotation_euler=(Vector(doel)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle=math.radians(hoek); c.clip_end=2000; c.shift_y=SCHUIF.get(A.camera,0)
x,y=map(int,A.formaat.split('x')); sc.render.resolution_x=x; sc.render.resolution_y=y; sc.render.engine='CYCLES'; sc.cycles.samples=A.samples; sc.cycles.use_denoising=True; sc.cycles.max_bounces=8; sc.cycles.transparent_max_bounces=12; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=A.licht; sc.render.filepath=A.uit or R+'/renders/%s.png'%A.camera; bpy.ops.render.render(write_still=True)
