#!/usr/bin/env python3
"""Turn the static character meshes into skinned, posable characters (.sk): graft a detailed head,
recolour outfits/skin, fit a 15-bone skeleton and paint smooth weights.  python3 rig.py [name ...]"""
import struct,sys,os,numpy as np,trimesh
from PIL import Image,ImageDraw,ImageFilter
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components
A=os.path.dirname(os.path.abspath(__file__));MD=A+'/assets/models/';OUT=A+'/lib/bm/'
# joints (x,y) in metres on the front view; depth is measured from the mesh. order: hip neck headbase | LSh El Wr Tip | R.. | LHip Kn An | R..
J=dict(
 cleaner_m=(1.80,1.565,[(.01,.90),(.03,1.50),(.03,1.585),(-.17,1.42),(-.205,1.14),(-.325,.955),(-.37,.79),(.215,1.42),(.255,1.13),(.325,.945),(.35,.77),(-.085,.90),(-.145,.50),(-.165,.10),(.10,.90),(.115,.50),(.115,.10)]),
 cleaner_f=(1.68,1.455,[(.0,.86),(.02,1.40),(.02,1.475),(-.165,1.33),(-.20,1.06),(-.205,.80),(-.185,.65),(.185,1.33),(.225,1.05),(.235,.80),(.215,.65),(-.09,.86),(-.11,.47),(-.125,.10),(.09,.86),(.09,.47),(.055,.10)]),
 manager_f=(1.70,1.48,[(.0,.87),(.0,1.41),(.0,1.49),(-.165,1.32),(-.215,1.07),(-.215,.83),(-.185,.68),(.16,1.32),(.205,1.07),(.21,.83),(.2,.71),(-.08,.87),(-.08,.50),(-.075,.11),(.08,.87),(.07,.50),(.045,.11)]),
 owner_m=(1.80,1.56,[(-.01,.92),(.0,1.50),(.0,1.58),(-.185,1.42),(-.245,1.13),(-.23,.87),(-.2,.72),(.195,1.42),(.245,1.13),(.215,.87),(.19,.72),(-.10,.92),(-.13,.50),(-.13,.10),(.08,.92),(.09,.50),(.05,.10)]),
 nurse=(1.68,1.395,[(.0,.85),(.0,1.35),(.0,1.42),(-.15,1.31),(-.295,1.07),(-.50,1.07),(-.68,1.055),(.15,1.31),(.295,1.07),(.50,1.07),(.68,1.055),(-.08,.85),(-.08,.47),(-.06,.09),(.08,.85),(.08,.47),(.07,.09)]),
 chef=(1.80,1.545,[(.0,.92),(.01,1.51),(.01,1.59),(-.18,1.42),(-.315,1.16),(-.44,1.0),(-.57,.87),(.19,1.42),(.32,1.16),(.44,1.0),(.57,.87),(-.09,.92),(-.11,.50),(-.08,.10),(.10,.92),(.10,.50),(.08,.10)]))
# detailed heads: chin and crown height in the head's own 0..1 units
HD=dict(cleaner_m=(.03,1.0),cleaner_f=(.185,1.0),nurse=(.0,.80),latino_m=(.03,1.0))
# character: body, head, shirt, trousers, hair tint
C=dict(crew0=('cleaner_m','cleaner_m',None,None,None),crew1=('cleaner_f','cleaner_f',None,None,None),crew2=('cleaner_f','nurse',None,None,None),crew3=('cleaner_m','latino_m',None,None,None),
 folk0=('owner_m','latino_m',None,None,None),folk1=('manager_f','cleaner_f',None,None,None),folk2=('owner_m','cleaner_m',(92,140,190),(52,58,72),None),folk3=('manager_f','nurse',(214,150,62),(44,48,58),None),
 folk4=('cleaner_m','latino_m',(52,118,112),(150,130,102),None),folk5=('cleaner_f','cleaner_f',(150,62,72),(56,60,70),(66,42,28)),nurse=('nurse','nurse',None,None,None),chef=('chef','latino_m',None,None,None))
def load(n,h=None):
    m=list(trimesh.load(MD+n+'.glb').geometry.values())[0];v=np.array(m.vertices);lo,hi=v.min(0),v.max(0);c=(lo+hi)/2
    v=(v-[c[0],lo[1],c[2]])*((h or 1)/(hi[1]-lo[1]));return v,np.array(m.faces),np.array(m.visual.uv),np.array(m.visual.material.baseColorTexture.convert('RGB')).astype(np.float32)
def weld(v): u,i=np.unique(np.round(v,5),axis=0,return_inverse=True);return u,i.ravel()
def normals(v,f):
    u,i=weld(v);F=i[f];n=np.cross(u[F[:,1]]-u[F[:,0]],u[F[:,2]]-u[F[:,0]]);N=np.zeros_like(u)
    for k in range(3): np.add.at(N,F[:,k],n)
    E=np.vstack([F[:,[0,1]],F[:,[1,2]]]);W=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(u),)*2).tocsr()
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N=N+.35*(W@N)/np.maximum(np.asarray(W.sum(1)),1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;return N[i]
def subdiv(v,f,uv):
    e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);u,i=np.unique(e,axis=0,return_inverse=True);i=i.ravel()+len(v);n=len(f);a,b,c=i[:n],i[n:2*n],i[2*n:]
    v2=np.vstack([v,v[u].mean(1)]);t2=np.vstack([uv,uv[u].mean(1)]);return v2,np.vstack([np.c_[f[:,0],a,c],np.c_[a,f[:,1],b],np.c_[c,b,f[:,2]],np.c_[a,b,c]]),t2
def mask(f,uv,sel,shape,blur=1,grow=3):
    im=Image.new('L',(shape[1],shape[0]));d=ImageDraw.Draw(im);p=np.c_[uv[:,0]*shape[1],(1-uv[:,1])*shape[0]]
    for t in f[sel]: d.polygon([tuple(p[k]) for k in t],fill=255,outline=255)
    return np.asarray(im.filter(ImageFilter.MaxFilter(grow)).filter(ImageFilter.GaussianBlur(blur))).astype(np.float32)[...,None]/255
def lum(t): return t@np.array([.3,.59,.11],np.float32)
def tint(tex,m,col,ref=None):
    w=m[...,0];s=w>.5
    if s.sum()<9: return tex
    L=lum(tex);mean=np.median(L[s]);g=np.clip(L/max(mean,1),.45,1.7)
    if mean<45: g=1+(np.clip((L-mean)/60,-.35,.6))
    return tex*(1-m)+np.clip(g[...,None]*np.array(col,np.float32),0,255)*m
def segd(p,a,b): t=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-a-t[:,None]*(b-a),axis=1)
SK=lambda t:(t[...,0]>t[...,2]*1.22)&(t[...,0]>t[...,1]*1.08)&(t[...,0]>50)
def build(name):
    b,hd,shirt,pant,hair=C[name];H,chin,jt=J[b];v,f,uv,tex=load(b,H)
    # joint depth from mesh
    P,_=trimesh.sample.sample_surface(trimesh.Trimesh(v,f,process=False),60000);j=np.zeros((17,3))
    for i,(x,y) in enumerate(jt):
        r=.03 if 3<=i<=10 else .05;q=P[(abs(P[:,0]-x)<r)&(abs(P[:,1]-y)<.03)];z=np.percentile(q[:,2],[4,96]) if len(q) else [0,0];j[i]=(x,y,(z[0]+z[1])/2)
    if b=='cleaner_m': j[3,2]=j[7,2]=-.075
    # original head size, then cut it off
    up=v[(v[:,1]>chin)];nose=up[abs(up[:,0]-j[2][0])<.05][:,2].max();fx=(np.percentile(up[:,0],2)+np.percentile(up[:,0],98))/2
    crown=v[:,1].max()
    if b=='nurse': crown=1.605
    cy=v[f].mean(1);cu=uv[f].mean(1);tc=tex[np.clip(((1-cu[:,1])*tex.shape[0]).astype(int),0,tex.shape[0]-1),np.clip((cu[:,0]*tex.shape[1]).astype(int),0,tex.shape[1]-1)]
    if b=='manager_f':
        skin=SK(tc)&(lum(tc)>95);drop=(cy[:,1]>chin-.005)&(skin|((abs(cy[:,0])<.075)&(cy[:,2]>.0)));hairF=(cy[:,1]>1.30)&~SK(tc)&(lum(tc)<90)|((cy[:,1]>1.45)&~drop)
    else: drop=np.zeros(len(f),bool);hairF=np.zeros(len(f),bool)
    f=f[~drop];hairF=hairF[~drop];v,f,uv=subdiv(v,f,uv);hairF=np.tile(hairF,4)
    c3=v[f].max(1);col=np.hypot(v[f][:,:,0]-j[1][0],v[f][:,:,2]-(j[1][2]+.0)).max(1);drop=(v[f].min(1)[:,1]>chin-.012)&~hairF;f=f[~drop];hairF=hairF[~drop]
    # weights
    u,wi=weld(v);F=wi[f];E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);G=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(u),)*2).tocsr();G.data[:]=1
    D=np.full((len(u),15),9.)
    for s,(a,l) in enumerate(((3,11),(7,14))):
        o=3+3*s;D[:,o]=segd(u,j[a],j[a+1])/.058;D[:,o+1]=segd(u,j[a+1],j[a+2])/.047;D[:,o+2]=segd(u,j[a+2],j[a+3])/.055
        q=9+3*s;D[:,q]=segd(u,j[l],j[l+1])/.10;D[:,q+1]=segd(u,j[l+1],j[l+2])/.085;an=j[l+2];D[:,q+2]=np.where(u[:,1]<an[1]+.0,segd(u,an,np.array([an[0]+(-.03 if s==0 else .03),.03,an[2]+.15]))/.09,9)
    ys=(j[3][1]+j[7][1])/2;hw=abs(j[7][0]-j[3][0])/2-.035;cz=(j[0][2]+j[1][2])/2;el=np.sqrt(((u[:,0]-j[0][0])/hw)**2+((u[:,2]-cz)/.125)**2)
    tor=np.where(u[:,1]>j[0][1]-.05,el,9);D[:,1]=np.where(u[:,1]>j[0][1]+.10,tor,9);D[:,0]=np.where(u[:,1]<=j[0][1]+.10,tor*.95,9);D[:,2]=np.where(u[:,1]>j[1][1]+.03,0,9)
    if b in('nurse','chef'): # arms held away: anything outside the torso line belongs to the arm
        for s in(0,1):
            sg=-1 if s==0 else 1;out=(u[:,0]*sg>abs(j[3 if s==0 else 7][0])+.03)&(u[:,1]>.75);D[out,0]=D[out,1]=9;D[out,9]=D[out,12]=9
    lab=D.argmin(1)
    side=np.array([0,0,0,0,0,0,0,0,0,1,1,1,2,2,2])
    grp=np.array([0,0,0,1,1,1,2,2,2,0,0,0,0,0,0])
    for it in range(3): # keep only the arm surface that is really attached to the hand
        for g,hb in((1,5),(2,8)):
            m=grp[lab]==g;ix=np.where(m)[0];nc,cc=connected_components(G[ix][:,ix]);cnt=np.bincount(cc,weights=(lab[ix]==hb)+0.);bad=ix[cc!=cnt.argmax()];D2=D[bad].copy();D2[:,(3 if g==1 else 6):(6 if g==1 else 9)]=99;lab[bad]=D2.argmin(1)
    # hands touching hips and shoes touching each other come out fused: cut them apart
    gl,sl=grp[lab][F],side[lab][F];fyw=u[F].mean(1)[:,1];cut=((gl.max(1)!=gl.min(1))&(fyw<min(j[3][1],j[7][1])-.17))|((gl==0).all(1)&((sl==1).any(1)&(sl==2).any(1))&(fyw<j[12][1]+.12));f=f[~cut];F=F[~cut];hairF=hairF[~cut]
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);G=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(u),)*2).tocsr();G.data[:]=1
    nc,cc=connected_components(G);fc_=np.bincount(cc[F[:,0]],minlength=nc);ok=fc_[cc[F[:,0]]]>400;f=f[ok];F=F[ok];hairF=hairF[ok]
    W=np.eye(15)[lab];y=u[:,1];tr=np.isin(lab,(0,1));k=np.clip((y-j[0][1]+.02)/.28,0,1);k=k*k*(3-2*k);W[tr]=0;W[tr,0]=1-k[tr];W[tr,1]=k[tr]
    dg=np.maximum(np.asarray(G.sum(1)).ravel(),1)
    for _ in range(9): W=.4*W+.6*(diags(1/dg)@(G@W))
    nk=np.clip((y-j[1][1]+.015)/.07,0,1)*(np.hypot(u[:,0]-j[1][0],u[:,2]-j[1][2])<.12);hv=np.zeros(len(u),bool);hv[F[hairF].ravel()]=True;nk=np.where(hv,1,nk);W*=(1-nk)[:,None];W[:,2]+=nk
    N=normals(v,f)
    # recolour
    hard=lab[F];hb=lambda *b_:np.isin(hard,b_).all(1);tx=tex.copy();sh=tex.shape
    fu=uv[f].mean(1);fc=tex[np.clip(((1-fu[:,1])*sh[0]).astype(int),0,sh[0]-1),np.clip((fu[:,0]*sh[1]).astype(int),0,sh[1]-1)];skf=SK(fc)&(lum(fc)>70 if b!='cleaner_m' else lum(fc)>45)
    fy=v[f].mean(1)[:,1];arms=hb(3,4,5,6,7,8);hand=np.isin(hard,(5,8)).all(1);neckF=(fy>j[1][1]-.06)&skf;skinF=(arms&skf)|hand|neckF
    if b.startswith('cleaner'): skinF|=np.isin(hard,(4,5,7,8)).all(1)|(np.isin(hard,(3,4,5,6,7,8)).all(1)&(fy<(j[4][1]+j[8][1])/2+.07))
    # where a hand rested on the trousers, paint cloth back over the print it left
    fm=v[f].mean(1);nh=np.minimum(segd(fm,j[5],j[6]),segd(fm,j[9],j[10]));tr=(~arms)&(fy<j[0][1]+.02)&(fy>.35);pr=tr&(nh<.10)&(b not in('nurse','chef'))
    if pr.any(): m=mask(f,uv,pr,sh,3);tx=tx*(1-m)+np.median(fc[tr&(nh>.12)&(fy>.5)],0)*m
    px=tex;isP=dict(cleaner_m=px[...,2]>px[...,0]*1.28+3,cleaner_f=px[...,2]>px[...,0]*1.30+3,owner_m=(px[...,0]>px[...,2]*1.18),manager_f=lum(px)<128).get(b,np.zeros(sh[:2],bool))
    isP=np.asarray(Image.fromarray((isP*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)[...,None]/255
    isP=np.maximum(isP,mask(f,uv,pr,sh))*mask(f,uv,(~arms)&(fy<j[0][1]+.22),sh)
    if shirt: tx=tint(tx,mask(f,uv,(~skinF)&(np.isin(hard,(0,1,2,3,4,6,7,9,12)).all(1))&(~hairF)&((fy>j[0][1]-.12)|arms),sh)*(1-isP*(b not in('owner_m',))),shirt)
    if pant: tx=tint(tx,mask(f,uv,(~arms)&(~skinF)&(fy<=j[0][1]+.20)&(fy>.09),sh)*isP,pant)
    hvs,hf,huv,htex=load('head_'+hd);skh=SK(htex)&(lum(htex)>40);hc=hvs[hf].mean(1);hu=huv[hf].mean(1);ck=(hc[:,1]>.3)&(hc[:,1]<.62)&(hc[:,2]>.12);cc=htex[np.clip(((1-hu[ck,1])*htex.shape[0]).astype(int),0,htex.shape[0]-1),np.clip((hu[ck,0]*htex.shape[1]).astype(int),0,htex.shape[1]-1)];cc=cc[SK(cc)];target=np.percentile(cc,62,axis=0)
    tx=tint(tx,mask(f,uv,skinF,sh),target)
    hcol=np.array((44,30,24))
    if hairF.any(): tx=tint(tx,mask(f,uv,hairF,sh,2),hcol)
    L_=lum(htex);q=np.clip(L_/max(lum(target),1),1,9);skm=np.asarray(Image.fromarray(((SK(htex)|(L_>lum(target)*1.08))*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)[...,None]/255*mask(hf,huv,(hvs[hf].mean(1)[:,1]>.0),htex.shape,2)
    soft=htex*(q**-.72)[...,None];w=np.clip((q-1.05)/.5,0,1)[...,None]*.6+.2;soft=soft*(1-w)+w*target*(lum(soft)/max(lum(target),1))[...,None];htex=htex*(1-skm)+soft*skm
    if hair:
        hy=hvs[hf].mean(1);m=mask(hf,huv,(hy[:,1]>.55),htex.shape,2,11);d=np.clip((70-lum(htex))/25,0,1);d=np.asarray(Image.fromarray((d*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)/255;m=m*d[...,None];L_=lum(htex);htex=htex*(1-m)+np.clip(np.array(hair,np.float32)*(.75+L_/90)[...,None],0,255)*m
    # skin highlights baked into the head picture are pulled back a little
    # place head
    c0,c1=HD[hd];s=(crown-chin)/(c1-c0)*1.02;hvv=hvs*s;fr=(hvs[:,1]>c0)&(hvs[:,1]<c1)&(abs(hvs[:,0])<.15)
    if b=='manager_f': hvv=hvv*[.96,1,.94]
    hvv[:,1]+=chin-c0*s;hvv[:,0]+=fx;hvv[:,2]+=nose-hvv[fr][:,2].max()-(.004)
    if len(hf)>16000: # thin out the head
        import fast_simplification
        pass
    if hd=='cleaner_f': hf=hf[hvs[hf].min(1)[:,1]>c0-.03]
    hn=normals(hvv,hf);HW=np.zeros((len(hvv),15));lo=np.clip((hvv[:,1]-j[1][1]+.015)/.07,0,1);HW[:,2]=lo;HW[:,1]=1-lo
    # clean neck column joining collar and head
    ns,nr=28,9;lo_=np.array([j[1][0],j[1][1]-.07,j[1][2]-.012]);hc_=hvv[(hvv[:,1]>chin)&(hvv[:,1]<chin+.12)];hi_=np.array([fx,chin+.055,(hc_[:,2].min()+hc_[:,2].max())/2-.022]);rb=.066 if hd.endswith('_m') else .055
    tv=[];tn=[]
    for r in range(nr):
        q=r/(nr-1);ce=lo_+(hi_-lo_)*q;rr=rb*(1.12-.28*q+.16*q*q)
        for a in range(ns): t=a/ns*2*np.pi;tv.append(ce+[np.cos(t)*rr,0,np.sin(t)*rr*1.02]);tn.append([np.cos(t),-.1,np.sin(t)])
    tf=[(r*ns+a,r*ns+(a+1)%ns,(r+1)*ns+a) for r in range(nr-1) for a in range(ns)]+[(r*ns+(a+1)%ns,(r+1)*ns+(a+1)%ns,(r+1)*ns+a) for r in range(nr-1) for a in range(ns)]
    dd=np.abs(cc-target).sum(1);best=hu[ck][SK(htex[np.clip(((1-hu[ck,1])*htex.shape[0]).astype(int),0,htex.shape[0]-1),np.clip((hu[ck,0]*htex.shape[1]).astype(int),0,htex.shape[1]-1)])][dd.argmin()] if not hair else hu[ck][0]
    yy,xx=int((1-best[1])*htex.shape[0]),int(best[0]*htex.shape[1]);htex[max(yy-3,0):yy+4,max(xx-3,0):xx+4]=np.clip(target*1.14,0,255)
    tv=np.array(tv);tn=np.array(tn);TW=np.zeros((len(tv),15));q=np.clip((tv[:,1]-j[1][1]+.03)/.10,0,1);TW[:,2]=q;TW[:,1]=1-q
    hf=np.vstack([hf,np.array(tf)+len(hvv)]);hvv=np.vstack([hvv,tv]);hn=np.vstack([hn,tn/np.linalg.norm(tn,axis=1,keepdims=True)]);huv=np.vstack([huv,np.tile(best,(len(tv),1))]);HW=np.vstack([HW,TW])
    k=.89/j[0][1];parts=[(v,N,uv,W[wi],f[~hand],0),(v,N,uv,W[wi],f[hand],0),(hvv,hn,huv,HW,hf,1)]
    with open(OUT+name+'.sk','wb') as fo:
        fo.write((j*k).astype('<f4').tobytes());fo.write(struct.pack('<i',3))
        for V,NN,U,WW,Fc,t in parts:
            us,inv=np.unique(Fc,return_inverse=True);Fc=inv.reshape(-1,3);V,NN,U,WW=V[us]*k,NN[us],U[us],WW[us];o=np.argsort(-WW,1)[:,:4];w4=np.take_along_axis(WW,o,1);w4/=w4.sum(1,keepdims=True)
            fo.write(struct.pack('<iii',len(V),Fc.size,t));fo.write(np.hstack([V,NN,U]).astype('<f4').tobytes());fo.write(o.astype('<i4').tobytes());fo.write(w4.astype('<f4').tobytes());fo.write(Fc.astype('<u4').tobytes())
    for t,n in((tx,'body'),(htex,'head')): Image.fromarray(np.clip(t,0,255).astype(np.uint8)).save(f'{OUT}{name}_{n}.jpg',quality=93)
    print(name,'hands',hand.sum(),'skin',skinF.sum(),'faces',len(f),'head',len(hf),'z',j[3:7,2].round(2))
if __name__=='__main__':
    for n in sys.argv[1:] or C: build(n)
