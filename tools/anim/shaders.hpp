#pragma once
// GLSL for the Busy B animation engine: PBR materials (scanned, CC0), image-based light, soft shadows, one-bounce GI.
static const char* VS_SCENE = R"(#version 450 core
layout(location=0) in vec3 aN; layout(location=1) in vec3 aS; layout(location=2) in vec3 aQ;
layout(location=3) in mat4 iM; layout(location=7) in vec4 iD; layout(location=8) in vec4 iC; layout(location=9) in vec4 iR; layout(location=10) in vec4 iP;
uniform mat4 VP; uniform int uT; uniform vec3 cR,cU;
out vec3 wp,wn,op; out vec4 col; flat out vec4 mr; flat out vec4 pp; out vec2 uv; flat out vec3 on;
void main(){ vec3 p,n=aN;
 if(uT==0){ float r=min(iD.w,min(iD.x,min(iD.y,iD.z))); p=aS*(iD.xyz-r)+aN*r; }
 else if(uT==1){ p=aN*iD.xyz; n=normalize(aN/max(iD.xyz,1e-4)); }
 else if(uT==2){ float r=mix(iD.x,iD.z,aS.x); p=vec3(aN.x*r,aS.x*iD.y+aN.y*r,aN.z*r); }
 else if(uT==3){ float r=mix(iD.x,iD.z,aS.x); float b=min(iD.w,min(r,iD.y*.5)); p=vec3(aQ.x*max(r-b*aS.y,0.)*aS.z,aS.x*iD.y+(aS.x<.5?1.:-1.)*b*(1.-aS.y)*aS.z,aQ.z*max(r-b*aS.y,0.)*aS.z); }
 else if(uT==4){ p=vec3(aQ.x*(iD.x+aS.x*iD.y),aS.y*iD.y,aQ.z*(iD.x+aS.x*iD.y)); }
 else if(uT==5){ p=aS*iD.xyz; n=normalize(aN/max(iD.xyz,1e-4)); }
 else if(uT==6){ p=vec3(aS.x*iD.x,0,aS.z*iD.z); n=vec3(0,1,0); }
 else if(uT==8){ p=aS*iD.x; }
 else { p=vec3(0); }
 uv=uT==8?aQ.xy:aS.xz*.5+.5; op=p; on=aN;
 vec4 w=iM*vec4(p,1);
 if(uT==7){ w=iM*vec4(0,0,0,1); w.xyz+=(cR*aS.x+cU*aS.z)*iD.x; n=vec3(0,1,0);} 
 wp=w.xyz; wn=normalize(mat3(iM)*n); col=iC; mr=iR; pp=iP; gl_Position=VP*w; })";

static const char* FS_DEPTH = R"(#version 450 core
in vec3 wp; in vec4 col; in vec2 uv; uniform int dA; uniform sampler2D mD; void main(){ if(dA==1&&texture(mD,uv).a<.5)discard; } )";

static const char* FS_SCENE = R"(#version 450 core
#define SB 6
#define SP 10
in vec3 wp,wn,op; in vec4 col; flat in vec4 mr; flat in vec4 pp; in vec2 uv; flat in vec3 on;
layout(location=0) out vec4 oC; layout(location=1) out vec4 oN;
uniform vec3 cam; uniform mat4 SVP; uniform sampler2DShadow sh; uniform sampler2D refl; uniform sampler2D cleanT; uniform sampler2D tex; uniform int uT; uniform int pass; uniform int hasTex;
uniform vec3 kd,kc,skyc,gndc,fogc; uniform float fogd,time,ceilH; uniform vec4 pl[4]; uniform vec4 plc[4]; uniform vec2 res; uniform float lampOn;
uniform sampler2D mD,mN,mR; uniform int mf; uniform vec2 mk; uniform sampler2DArray aD,aNr,aR; uniform vec4 avg[12]; uniform sampler2D hdr; uniform vec3 sh9[9]; uniform vec2 hk; uniform sampler2D shz; uniform float shR; uniform float mip0;
layout(location=2) out vec4 oA;
float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);} 
vec2 h2(vec2 p){return vec2(h1(p),h1(p+17.3));}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);} 
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
vec3 env(vec3 d,float r){ float a=atan(d.z,d.x)+hk.y; vec2 u=vec2(a*.159155+.5,acos(clamp(d.y,-1.,1.))*.31831); vec3 c=min(textureLod(hdr,u,r*(1.7-.7*r)*7.).rgb*hk.x,vec3(9.));
 if(d.y>.02&&lampOn>0.){ vec2 q=(wp.xz+d.xz/d.y*(max(ceilH-wp.y,.3))); vec2 f=abs(fract(q/vec2(1.8,2.4))-.5); float s=.04+r*.35; float l=smoothstep(.17+s,.17-s,f.x)*smoothstep(.27+s,.27-s,f.y); c+=l*lampOn*1.1*(1.-r*.75);} return c; }
vec3 irr(vec3 n){ float c=cos(hk.y),s=sin(hk.y); n=vec3(n.x*c-n.z*s,n.y,n.x*s+n.z*c); return max(sh9[0]*.282095+.488603*(sh9[1]*n.y+sh9[2]*n.z+sh9[3]*n.x)+1.092548*(sh9[4]*n.x*n.y+sh9[5]*n.y*n.z+sh9[7]*n.x*n.z)+sh9[6]*.315392*(3.*n.z*n.z-1.)+sh9[8]*.546274*(n.x*n.x-n.y*n.y),0.)*hk.x; }
float shade(vec3 p,vec3 n){ bool sk=uT==8&&(mf&48)!=0; vec4 q=SVP*vec4(p+n*(sk?.05:.016)+kd*(sk?.03:0.),1); q.xyz=q.xyz*.5+.5; if(q.x<0.||q.y<0.||q.x>1.||q.y>1.||q.z>1.)return 1.; float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;
 float bz=0.,bn=0.; for(int i=0;i<SB;i++){ float r=sqrt((float(i)+.5)/float(SB)); float t=a+float(i)*2.4; float z=textureLod(shz,q.xy+vec2(cos(t),sin(t))*r*.30/(2.*shR),0.).r; if(z<q.z-.0007){bz+=z;bn+=1.;} } if(bn<.5)return 1.;
 float pen=clamp((q.z-bz/bn)*31.*.075,.006,.22)/(2.*shR); float s=0.; for(int i=0;i<SP;i++){ float r=sqrt((float(i)+.5)/float(SP)); float t=a*1.7+float(i)*2.4; s+=texture(sh,vec3(q.xy+vec2(cos(t),sin(t))*r*pen,q.z-.0006-pen*.05)); } return s/float(SP); }
float gls0(float a,float b){return 0.;}
float line(float x,float w){float d=fwidth(x);x=abs(fract(x-.5)-.5);return 1.-smoothstep(w,w+d*1.4+1e-4,x);} 
void main(){
 if(uT==7){ float d=length(uv*2.-1.); float a=smoothstep(1.,0.,d); a=mr.x>.5?a*a:(smoothstep(1.,.86,d)*(.35+.65*smoothstep(.45,.95,d))); vec3 c=col.rgb*(mr.z>0.?mr.z:1.)*(mr.z>0.?1.:(.55+.6*max(skyc.r,.4))); oC=vec4(c,a*col.a); oN=vec4(0); oA=vec4(0); return; }
 vec3 N=normalize(wn),V=normalize(cam-wp); bool bkf=false; if(dot(N,V)<0.){N=-N;bkf=true;} vec3 al=col.rgb; float ro=mr.x,me=mr.y,em=mr.z,alpha=col.a; int pat=int(mr.w+.5); float sc=pp.x,dirt=pp.y,gl=pp.z,sd=pp.w; float refK=0.;
 vec3 aw=abs(on); vec2 q=pat<30?((abs(N.y)>.6)?wp.xz:(abs(N.x)>.6?wp.zy:wp.xy)):(aw.y>.6?op.xz:(aw.x>.6?op.zy:op.xy)); if(pat>=30)pat-=30; q=q*sc+sd*3.7; float bump=0.;
 float cl=0.,wet=0.; bool fl=gl>0.; if(fl&&abs(N.y)>.9){ vec4 m=texture(cleanT,wp.xz/16.+.5); cl=m.r; wet=m.g; }
 const int LY[20]=int[20](-1,0,1,2,8,-1,3,-1,9,-1,10,4,5,-1,6,0,7,-1,8,-1); const float LS[20]=float[20](1.,.8,1.7,.42,2.2,1.,3.,1.,1.6,1.,2.,1.6,3.,1.,1.4,1.,.22,1.,2.4,1.); int ly=pat<20?LY[pat]:-1; float rk=1.; vec3 tn=vec3(0,0,1); vec2 tu=q;
 if(ly>=0){ tu=q/LS[pat]; vec3 d=texture(aD,vec3(tu,ly)).rgb/avg[ly].rgb; float st=pat==1||pat==4||pat==8?.55:pat==18?.45:pat==16?.6:.9; al*=mix(vec3(1),d,st); rk=mix(1.,texture(aR,vec3(tu,ly)).g/avg[ly].a,.8); tn=texture(aNr,vec3(tu,ly)).xyz*2.-1.; float ns1=pat==3?2.2:pat==16?.8:pat==18?.7:pat==2?.7:.8; tn.xy*=ns1; }
 if(pat==1){ vec2 t=q/.305; vec2 id=floor(t); float v=h1(id); al*=.94+.09*v; float s=ns(q*160.)*.6+ns(q*70.+id*9.)*.4; al=mix(al,al*.72,smoothstep(.66,.74,s)*.7); al=mix(al,vec3(1),smoothstep(.70,.8,ns(q*95.+40.))*.35); float g=max(line(t.x,.004),line(t.y,.004)); al*=1.-.35*g; }
 else if(pat==2){ }
 else if(pat==3){ ro=1.; float fd=1.-smoothstep(2.5,8.,length(cam-wp)); float lp=ns(q*150.)*.6+ns(q*62.)*.4; al*=mix(1.,.62+.76*lp,.35+.65*fd); vec2 t=q/.6; vec2 id=floor(t); al*=.93+.13*h1(id); al*=1.-.16*max(line(t.x,.008),line(t.y,.008)); }
 else if(pat==4){ vec2 t=q/ (pp.z>=0.?.45:.45); vec2 id=floor(t); al*=.94+.08*h1(id)+.05*fbm(q*5.); float g=max(line(t.x,.012),line(t.y,.012)); vec3 gc=mix(vec3(.72,.70,.66),vec3(.20,.17,.13),dirt*(1.-cl)); al=mix(al,gc,g); ro=mix(ro,.95,g); refK-=g*.8; }
 else if(pat==5){ vec2 t=q*30.; vec2 i=floor(t); float m=9.;vec2 mi; for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);vec2 o=h2(i+g);float d=length(g+o-fract(t));if(d<m){m=d;mi=i+g;}} float k=h1(mi+5.); vec3 ch=k<.3?vec3(.86,.80,.70):k<.5?vec3(.35,.33,.32):k<.7?vec3(.70,.42,.30):k<.85?vec3(.45,.55,.52):vec3(.95); al=mix(al,ch,smoothstep(.42,.30,m)*step(.25,h1(mi+9.))); vec2 g=q/1.2; float br=max(line(g.x,.003),line(g.y,.003)); al=mix(al,vec3(.72,.58,.30),br); }
 else if(pat==6){ if(gl>0.){vec2 t=q/3.; al*=1.-.5*max(line(t.x,.0015),line(t.y,.0015));} }
 else if(pat==7){ float f=ns(vec2(q.x*4.,q.y*420.)); al*=.9+.16*f; ro=clamp(ro+.12*(f-.5),.05,1.); }
 else if(pat==8){ vec2 t=vec2(q.x/.20,q.y/.10); t.x+=.5*mod(floor(t.y),2.); vec2 id=floor(t); al*=.95+.07*h1(id); float g=max(line(t.x,.012),line(t.y,.024)); al=mix(al,mix(vec3(.80,.79,.76),vec3(.35,.31,.26),dirt),g); ro=mix(ro,.9,g); }
 else if(pat==9){ float f=fbm(q*1.6+fbm(q*2.2)*2.2); float v=smoothstep(.06,0.,abs(f-.5)); al=mix(al,al*vec3(.62,.63,.66),v*.7); al*=.96+.06*ns(q*8.); vec2 t=q/.9; al*=1.-.3*max(line(t.x,.0025),line(t.y,.0025)); }
 else if(pat==10){ float s=ns(q*90.); al=mix(al,vec3(.38,.44,.52),smoothstep(.74,.8,s)); al=mix(al,vec3(.55),smoothstep(.76,.8,ns(q*70.+9.))*.8); ro=.95; }
 else if(pat==11){ }
 else if(pat==12){ ro=.95; }
 else if(pat==13){ float s=ns(q*85.),s2=ns(q*85.+33.); al=mix(al,vec3(.90),smoothstep(.72,.76,s)); al=mix(al,vec3(.15,.17,.20),smoothstep(.73,.77,s2)); }
 else if(pat==14){ }
 else if(pat==15){ vec2 t=q/vec2(.6,.6); float g=max(line(t.x,.018),line(t.y,.018)); al*=.93+.09*ns(q*140.); al=mix(al,vec3(.86),g); }
 else if(pat==16){ ro=1.; }
 else if(pat==17){ float t=q.y/.028; al*=1.-.45*line(t,.05)*step(.04,abs(fract(q.x*2.)-.5)); }
 else if(pat==18){ ro=.95; }
 else if(pat==19){ float t=ns(q*38.+vec2(time*.2,0)); al*=.92+.12*t; }
 ro=clamp(ro*rk,.03,1.); if(ly>=0&&gls0(gl,cl)<2.){ vec3 dp1=dFdx(wp),dp2=dFdy(wp); vec2 du1=dFdx(tu),du2=dFdy(tu); vec3 p2=cross(dp2,N),p1=cross(N,dp1); vec3 T1=p2*du1.x+p1*du2.x,B1=p2*du1.y+p1*du2.y; float im=inversesqrt(max(max(dot(T1,T1),dot(B1,B1)),1e-20)); float fa=1.-smoothstep(3.,9.,length(cam-wp)); vec3 g=vec3(tn.xy*fa,tn.z); N=normalize(T1*im*g.x+B1*im*g.y+N*max(g.z,.2)); }
 if(dirt>0.&&pat!=8){ float f=fbm(wp.xz*1.3+3.)*.6+fbm(wp.xz*6.)*.4; float d=dirt*(1.-cl); if(abs(N.y)<.6)f=fbm(wp.xy*2.+wp.zz)*.7+.3*(1.-clamp(wp.y,0.,1.)); float k=smoothstep(.62-.5*d,.95-.35*d,f+.22*d)*d; vec3 dc=vec3(.36,.29,.20); al=mix(al,al*.55+dc*.25,k*.9); al=mix(al,mix(al,vec3(.48,.43,.36),.35),d*.8); ro=mix(ro,.95,d*.8); refK-=d*.9; float sm=smoothstep(.80,.83,ns(vec2(wp.x*3.+wp.z*1.2,wp.z*9.)*1.3)); al=mix(al,vec3(.08),sm*d*.55*step(.45,h1(floor(wp.xz*1.5)))); }
 if(hasTex==1){ vec4 t=texture(tex,vec2(uv.x,uv.y)); al=t.rgb*col.rgb; alpha*=t.a; if(alpha<.02)discard; }
 if(uT==8){ if((mf&1)==1){ vec4 t=texture(mD,uv); if((mf&8)==8){ if(t.a<.5)discard; t.rgb/=max(t.a,.5); } al=t.rgb*col.rgb; } ro*=mk.x; me=mk.y; if((mf&4)==4){ vec3 r=texture(mR,uv).rgb; ro*=r.g; me*=r.b; } if((mf&2)==2){ vec3 t=texture(mN,uv).xyz*2.-1.; vec3 dp1=dFdx(wp),dp2=dFdy(wp); vec2 du1=dFdx(uv),du2=dFdy(uv); vec3 p2=cross(dp2,N),p1=cross(N,dp1); vec3 T1=p2*du1.x+p1*du2.x,B1=p2*du1.y+p1*du2.y; float im=inversesqrt(max(max(dot(T1,T1),dot(B1,B1)),1e-20)); N=normalize(T1*im*t.x+B1*im*t.y+N*max(t.z,.2)); } ro=clamp(ro,.04,1.); }
 al=pow(max(al,0.),vec3(2.2)); oA=vec4(al*(1.-me),1);
 if(wet>0.){ al*=1.-.28*wet; ro=mix(ro,.08,wet); }
 float gls=clamp(gl*(1.+refK),0.,1.); if(fl)gls=max(gls,wet*.85);
 float s=pass==1?1.:(bkf&&uT==8&&(mf&48)!=0?.8:shade(wp,N)); float nl=max(dot(N,kd),0.); vec3 F0=mix(vec3(.04),al,me); vec3 dif=al*(1.-me);
 float wrap=max((dot(N,kd)+.35)/1.35,0.); vec3 L=kc*(nl*s+wrap*wrap*.10*mix(.4,1.,s));
 vec3 amb=irr(N); vec3 c=dif*(L+amb);
 for(int i=0;i<4;i++){ if(pl[i].w<=0.)continue; vec3 d=pl[i].xyz-wp; float r2=dot(d,d); d/=sqrt(r2); float at=pl[i].w/(1.+r2*plc[i].w); c+=dif*plc[i].rgb*at*max(dot(N,d)*.7+.3,0.); vec3 H=normalize(d+V); c+=plc[i].rgb*at*pow(max(dot(N,H),0.),mix(120.,6.,ro))*(1.-ro)*.6; }
 vec3 H=normalize(kd+V); float a2=max(ro*ro,.02);a2*=a2; float nh=max(dot(N,H),0.); float D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)); float nv=max(dot(N,V),.03); vec3 F=F0+(1.-F0)*pow(1.-max(dot(V,H),0.),5.); c+=kc*s*nl*min(D,30.)*F*.25*(uT==8&&(mf&48)!=0?.45:1.);
 float clo=uT==8?((mf&16)==16?.22:((mf&32)==32?.6:1.)):1.; vec3 Fr=F0+(max(vec3(1.-ro),F0)-F0)*pow(1.-nv,5.); vec3 R=reflect(-V,N); vec3 e=env(R,ro); 
 if(fl&&abs(N.y)>.9&&pass==0){ vec2 suv=gl_FragCoord.xy/res; float lod=mix(5.,.6,gls)+ro*1.; vec2 j=(vec2(ns(wp.xz*14.),ns(wp.xz*14.+9.))-.5)*.010*(1.2-gls); vec3 rc=textureLod(refl,suv+j,lod).rgb; float f=.05+.55*pow(1.-nv,3.); c=mix(c,rc,clamp(gls*(f+.16),0.,.8)); }
 else c+=e*Fr*mix(1.,.45,ro)*clo;
  c+=pow(max(col.rgb,0.),vec3(2.2))*em;
 if(hasTex==1&&em>0.) c=al*em;
 float dc=max(length(cam-wp)-5.5,0.); c=mix(c,fogc,1.-exp(-dc*fogd));
 oC=vec4(c,alpha); oN=vec4(N*.5+.5,1); })";

static const char* VS_FS = R"(#version 450 core
out vec2 uv; void main(){ uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2); gl_Position=vec4(uv*2.-1.,0,1);} )";

static const char* FS_AO = R"(#version 450 core
#define SA 10
in vec2 uv; out vec4 o; uniform sampler2D dep,nrm,src; uniform mat4 iP,Pm,Vm; 
vec3 vp(vec2 u){float d=textureLod(dep,u,0.).r;vec4 q=iP*vec4(vec3(u,d)*2.-1.,1);return q.xyz/q.w;}
void main(){ float d0=textureLod(dep,uv,0.).r; if(d0>=.99999){o=vec4(0,0,0,1);return;} vec3 p=vp(uv); vec3 n=normalize(mat3(Vm)*(textureLod(nrm,uv,0.).xyz*2.-1.)); float a=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283; float s=0.; vec3 g=vec3(0); float R=clamp(-p.z*.22,.08,.75);
 for(int i=0;i<SA;i++){ float t=(float(i)+.5)/float(SA); float r=t*t*R+.004; float b=a+float(i)*2.4; vec2 o2=vec2(cos(b),sin(b))*r*Pm[1][1]*.5/-p.z; o2.x*=Pm[0][0]/Pm[1][1]; vec2 u=uv+o2; vec3 q=vp(u)-p; float l=length(q); vec3 dr=q/max(l,1e-4); float nd=max(dot(dr,n)-.08,0.); float w=1./(1.+l*l*14.); s+=nd*w; vec3 nq=mat3(Vm)*(textureLod(nrm,u,0.).xyz*2.-1.); g+=min(textureLod(src,u,3.).rgb,vec3(3.))*nd*max(dot(-dr,nq)+.15,0.)/(1.+l*l*5.); } 
 o=vec4(g/float(SA)*2.6,clamp(1.-s/float(SA)*2.3,0.,1.)); })";

static const char* FS_DOWN = R"(#version 450 core
in vec2 uv; out vec4 o; uniform sampler2D src; uniform float thr; void main(){ vec2 t=1./vec2(textureSize(src,0)); vec3 c=vec3(0); for(int y=0;y<2;y++)for(int x=0;x<2;x++)c+=min(texture(src,uv+(vec2(x,y)-.5)*t*2.).rgb,vec3(8.)); c*=.25; if(thr>0.){float l=max(c.r,max(c.g,c.b)); c*=smoothstep(thr,thr*2.2,l);} o=vec4(c,1);} )";

static const char* FS_POST = R"(#version 450 core
in vec2 uv; out vec4 o; uniform sampler2D src,ao,blm,dep,alb; uniform float foc,dofK,time,fade,znear,zfar,sat; uniform vec3 grade;
float lz(float d){return znear*zfar/(zfar-d*(zfar-znear));}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);} float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
void main(){ vec2 px=1./vec2(textureSize(src,0)); 
 float z=lz(textureLod(dep,uv,0.).r); float coc=clamp(abs(1./foc-1./z)*dofK*foc,0.,1.);
 vec3 c;
 if(coc<.06){ vec3 m=textureLod(src,uv,0.).rgb; vec3 a=textureLod(src,uv+px*vec2(-.5,-.5),0.).rgb,b=textureLod(src,uv+px*vec2(.5,-.5),0.).rgb,d=textureLod(src,uv+px*vec2(-.5,.5),0.).rgb,e=textureLod(src,uv+px*vec2(.5,.5),0.).rgb; float la=lum(a/(1.+a)),lb=lum(b/(1.+b)),ld=lum(d/(1.+d)),le=lum(e/(1.+e)),lm=lum(m/(1.+m)); float mn=min(lm,min(min(la,lb),min(ld,le))),mx=max(lm,max(max(la,lb),max(ld,le)));
  if(mx-mn>max(.035,mx*.12)){ vec2 dir=vec2(-((la+lb)-(ld+le)),((la+ld)-(lb+le))); float rd=max((la+lb+ld+le)*.03,.008); float rm=1./(min(abs(dir.x),abs(dir.y))+rd); dir=clamp(dir*rm,-6.,6.)*px; vec3 A=.5*(textureLod(src,uv+dir*(1./3.-.5),0.).rgb+textureLod(src,uv+dir*(2./3.-.5),0.).rgb); vec3 B=A*.5+.25*(textureLod(src,uv-dir*.5,0.).rgb+textureLod(src,uv+dir*.5,0.).rgb); float lB=lum(B/(1.+B)); c=(lB<mn||lB>mx)?A:B; } else c=m; }
 else { c=vec3(0); float w=0.; float an=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283; for(int i=0;i<10;i++){ float r=sqrt((float(i)+.5)/10.)*coc*13.; float t=an+float(i)*2.4; vec2 u=uv+vec2(cos(t),sin(t))*r*px; float zs=lz(textureLod(dep,u,0.).r); float cs=clamp(abs(1./foc-1./zs)*dofK*foc,0.,1.); float k=zs<z-.05?max(cs,.05):1.; c+=min(textureLod(src,u,1.).rgb,vec3(6.))*k; w+=k; } c/=w; }
 vec4 a=vec4(0); float aw=0.; vec2 ap=1./vec2(textureSize(ao,0)); for(int y=-1;y<=2;y++)for(int x=-1;x<=2;x++){ vec2 u=uv+(vec2(x,y)-.5)*ap*1.2; float w=exp(-abs(lz(textureLod(dep,u,0.).r)-z)*9.)+1e-3; a+=textureLod(ao,u,0.)*w; aw+=w; } a/=aw; vec3 ab=textureLod(alb,uv,0.).rgb; vec3 mb=max(vec3(a.a),((2.04*ab-.33)*a.a-4.79*ab+.64)*a.a*a.a+(2.76*ab+.69)*a.a); c*=mix(vec3(1),mix(vec3(a.a),mb,.6),.92); c+=a.rgb*ab*.9;
 vec3 b=textureLod(blm,uv,1.).rgb*.45+textureLod(blm,uv,2.).rgb*.3+textureLod(blm,uv,4.).rgb*.25; c+=b*.35;
 c=aces(c*.84*grade); c=pow(c,vec3(1./2.2)); float l=lum(c); c=mix(vec3(l),c,sat); vec2 q=uv-.5; c*=1.-dot(q,q)*.34; c+=(fract(sin(dot(gl_FragCoord.xy+time*61.,vec2(12.98,78.23)))*43758.5)-.5)*.010; o=vec4(c*fade,1); })";
