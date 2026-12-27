"""Builds realistic, posable people for Blender from the CC0 MakeHuman/MPFB base mesh (shipped in the `anny` wheel).
Body shape = blended morph targets; 52 facial expressions = shape keys; skeleton + skin weights from the MPFB default rig."""
import bpy,json,gzip,os,math,random,numpy as np
from mathutils import Vector,Matrix,bvhtree
D=os.environ.get('MH_DATA') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib/anny/data');M=D+'/mpfb2'
def _obj():
    V=[];T=[];F={};g=None
    for l in open(M+'/3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': T.append([float(x) for x in p[1:3]])
        elif p[0] in 'go': g=p[1]
        elif p[0]=='f': F.setdefault(g,[]).append([tuple(int(q or 0)-1 for q in (x.split('/')+[0])[:2]) for x in p[1:]])
    return np.array(V),np.array(T),F
V0,UV,FG=_obj()
def tgt(path):
    a=np.zeros_like(V0);op=gzip.open if path.endswith('gz') else open
    with op(path,'rt') as f:
        for l in f:
            p=l.split()
            if len(p)==4 and p[0]!='#': a[int(p[0])]=[float(x) for x in p[1:]]
    return a
def B(a): return np.stack([a[:,0],-a[:,2],a[:,1]],1)*.1   # MakeHuman decimetres, Y up -> Blender metres, Z up
def shape(g='male',age=.45,race=(0,0,1),muscle=.5,weight=.5,height=0,prop=.6,detail={}):
    """race=(african,asian,caucasian) weights; age 0=young 1=old; muscle/weight 0..1 (.5 average)"""
    v=V0.copy();MD=M+'/targets/macrodetails/'
    ages={'young':1-age,'old':age}
    def tri(x): return {'min':max(0,1-2*x),'average':1-abs(2*x-1),'max':max(0,2*x-1)}
    for a,wa in ages.items():
        for r,wr in zip(('african','asian','caucasian'),race):
            if wa*wr>.001: v+=wa*wr*tgt(f'{MD}{r}-{g}-{a}.target.gz')
        for m,wm in tri(muscle).items():
            for w,ww in tri(weight).items():
                k=wa*wm*ww
                if k<.001: continue
                v+=k*tgt(f'{MD}universal-{g}-{a}-{m}muscle-{w}weight.target.gz')
                if height: 
                    p=f'{MD}height/{g}-{a}-{m}muscle-{w}weight-{"max" if height>0 else "min"}height.target.gz'
                    if os.path.exists(p): v+=k*abs(height)*tgt(p)
                p=f'{MD}proportions/{g}-{a}-{m}muscle-{w}weight-idealproportions.target.gz'
                if os.path.exists(p): v+=k*prop*tgt(p)
    for k,w in detail.items(): v+=w*tgt(f'{M}/targets/{k}.target.gz')
    return v
VG=json.load(open(M+'/mesh_metadata/basemesh_vertex_groups.json'))
def idx(n): return np.concatenate([np.arange(a,b+1) for a,b in VG[n]])
WT=json.load(open(M+'/rigs/standard/weights.default.json'))['weights'];RIG=json.load(open(M+'/rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG)
def mesh(name,v,faces,uv=True,col=None):
    """faces: list of [(vi,ti),..] over the full vertex array; keeps only used vertices. returns object, index map"""
    use=sorted({q[0] for f in faces for q in f});mp={o:i for i,o in enumerate(use)}
    me=bpy.data.meshes.new(name);me.from_pydata(v[use].tolist(),[],[[mp[q[0]] for q in f] for f in faces])
    if uv:
        l=me.uv_layers.new(name='UV');l.data.foreach_set('uv',np.array([UV[q[1]] for f in faces for q in f]).ravel())
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(name,me);(col or bpy.context.scene.collection).objects.link(o);return o,np.array(use)
def weights(o,use,arm):
    inv=np.full(len(V0),-1);inv[use]=np.arange(len(use))
    for b,l in WT.items():
        vg=None
        for i,w in l:
            j=inv[int(i)]
            if j>=0 and w>.002:
                vg=vg or o.vertex_groups.new(name=b);vg.add([int(j)],w,'REPLACE')
    m=o.modifiers.new('Rig','ARMATURE');m.object=arm;m.use_deform_preserve_volume=True;o.parent=arm
def armature(name,v):
    a=bpy.data.armatures.new(name);o=bpy.data.objects.new(name,a);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
    def pt(d):
        s=d['strategy']
        if s=='CUBE': return v[idx(d['cube_name'])].mean(0)
        if s=='VERTEX': return v[d['vertex_index']]
        if s=='MEAN': return v[d['vertex_indices']].mean(0)
        raise ValueError(s)
    for n,b in RIG.items():
        e=a.edit_bones.new(n);e.head=pt(b['head']);e.tail=pt(b['tail']);e.roll=b.get('roll',0)
        if e.length<.002: e.tail=e.head+Vector((0,0,.01))
    for n,b in RIG.items():
        if b.get('parent'): a.edit_bones[n].parent=a.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT');o.hide_render=True;return o
FU=sorted(f[:-7] for f in os.listdir(D+'/faceunits01/targets/faceunits') if f.endswith('.target'))
def body(name,**kw):
    raw=shape(**kw);v=B(raw);gz=v[idx('joint-ground')].mean(0)[2];v[:,2]-=v[:13380,2].min()
    arm=armature(name,v);o,use=mesh(name+'_body',v,FG['body']);keys={}
    o.shape_key_add(name='Basis')
    for f in FU:
        d=B(tgt(f'{D}/faceunits01/targets/faceunits/{f}.target'));keys[f]=d
        if abs(d[use]).max()<1e-6: continue
        k=o.shape_key_add(name=f,from_mix=False);k.data.foreach_set('co',(v[use]+d[use]).ravel())
    weights(o,use,arm)
    s=o.modifiers.new('Sub','SUBSURF');s.levels=1;s.render_levels=2
    return dict(name=name,v=v,arm=arm,body=o,use=use,keys=keys)
