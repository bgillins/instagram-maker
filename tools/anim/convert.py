#!/usr/bin/env python3
"""glTF/GLB -> compact .bm mesh + JPG/PNG maps for the engine.  convert.py out_dir name=path[:height_m[:yaw_deg]] ..."""
import sys,struct,os,numpy as np,trimesh
from PIL import Image
def conv(out,name,path,height=0,yaw=0,tex=1024):
    s=trimesh.load(path,process=False);parts=[]
    if isinstance(s,trimesh.Trimesh): s=trimesh.Scene(s)
    for node in s.graph.nodes_geometry:
        M,g=s.graph[node];m=s.geometry[g].copy();m.apply_transform(M);parts.append(m)
    if yaw:
        R=trimesh.transformations.rotation_matrix(np.radians(yaw),[0,1,0]);[m.apply_transform(R) for m in parts]
    lo=np.min([m.bounds[0] for m in parts],0);hi=np.max([m.bounds[1] for m in parts],0)
    k=height/(hi[1]-lo[1]) if height else 1;c=(lo+hi)/2
    by={}
    for m in parts:
        mt=getattr(m.visual,'material',None);by.setdefault(id(mt),[mt,[]])[1].append(m)
    f=open(f'{out}/{name}.bm','wb');f.write(struct.pack('<i',len(by)));tot=0
    for i,(mt,ms) in enumerate(by.values()):
        V=[];I=[];o=0
        for m in ms:
            uv=getattr(m.visual,'uv',None);uv=np.zeros((len(m.vertices),2)) if uv is None else uv
            p=(m.vertices-[c[0],lo[1],c[2]])*k;V.append(np.hstack([p,m.vertex_normals,uv]).astype('<f4'));I.append(m.faces+o);o+=len(p)
        V=np.vstack(V);I=np.vstack(I).astype('<u4');tot+=len(I);fl=0
        def sv(im,suf,png=False):
            im=im.copy();im.thumbnail((tex,tex));e='png' if png else 'jpg';im.convert('RGBA' if png else 'RGB').save(f'{out}/{name}_{i}{suf}.{e}',**({} if png else dict(quality=88)))
        d=getattr(mt,'baseColorTexture',None);n=getattr(mt,'normalTexture',None);r=getattr(mt,'metallicRoughnessTexture',None);col=[1,1,1,1]
        if d is not None:
            al=d.mode=='RGBA' and np.asarray(d)[...,3].min()<128;sv(d,'d',al);fl|=1|(8 if al else 0)
        bc=getattr(mt,'baseColorFactor',None)
        if bc is not None: col=[float(x)/(255 if max(bc)>1 else 1) for x in bc]
        if n is not None: sv(n,'n');fl|=2
        if r is not None: sv(r,'r');fl|=4
        def nz(x,y): return y if x is None else float(x)
        f.write(struct.pack('<iii6f',len(V),len(I)*3,fl,*col[:4],nz(getattr(mt,'roughnessFactor',None),1 if r is not None else .6),nz(getattr(mt,'metallicFactor',None),1 if r is not None else 0)));f.write(V.tobytes());f.write(I.tobytes())
    print(name,'parts',len(by),'tris',tot,'size',np.round((hi-lo)*k,2))
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for a in sys.argv[2:]:
        n,p=a.split('=');p=p.split(':');conv(out,n,p[0],float(p[1]) if len(p)>1 else 0,float(p[2]) if len(p)>2 else 0)
