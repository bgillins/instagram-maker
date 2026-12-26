#pragma once
// Busy B animation engine: real-time 3D renderer in C++ / OpenGL (offscreen, EGL).
#define GL_GLEXT_PROTOTYPES
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GL/gl.h>
#include <GL/glext.h>
#define GLM_ENABLE_EXPERIMENTAL
#include <glm/glm.hpp>
#include <glm/gtc/matrix_transform.hpp>
#include <glm/gtx/transform.hpp>
#include <vector>
#include <map>
#include <string>
#include <functional>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include "shaders.hpp"
#define STB_IMAGE_IMPLEMENTATION
#include <stb/stb_image.h>
#include <thread>
using namespace glm; using std::vector; using std::string;
typedef vec3 V3; typedef mat4 M4;
const float PI=3.14159265f;
inline float sat(float x){return clamp(x,0.f,1.f);} inline float ss(float a,float b,float x){x=sat((x-a)/(b-a));return x*x*(3-2*x);}
inline float eo(float x){x=sat(x);return 1-powf(1-x,3);} inline float eio(float x){x=sat(x);return x*x*x*(x*(x*6-15)+10);}
inline float back(float x){x=sat(x);float c=1.4f;return 1+(c+1)*powf(x-1,3)+c*powf(x-1,2);}
inline float hsh(float n){return fract(sinf(n*127.1f+3.7f)*43758.5453f);}
inline V3 hex(unsigned h){return V3((h>>16&255)/255.f,(h>>8&255)/255.f,(h&255)/255.f);}
inline M4 T(V3 p){return translate(M4(1),p);} inline M4 T(float x,float y,float z){return T(V3(x,y,z));}
inline M4 RX(float a){return rotate(M4(1),a,V3(1,0,0));} inline M4 RY(float a){return rotate(M4(1),a,V3(0,1,0));} inline M4 RZ(float a){return rotate(M4(1),a,V3(0,0,1));}
inline M4 S(float s){return scale(M4(1),V3(s));} inline V3 xf(const M4&m,V3 p){return V3(m*vec4(p,1));}

struct Mat{ V3 c{.8f}; float ro=.6f,me=0,em=0; int pat=0; float sc=1,dirt=0,gl=0,sd=0,a=1; bool cast=true,refl=true;
  Mat(){} Mat(V3 c_,float r=.6f,float m=0):c(c_),ro(r),me(m){} Mat(unsigned h,float r=.6f,float m=0):c(hex(h)),ro(r),me(m){}
  Mat P(int p,float s=1,float seed=0)const{Mat m=*this;m.pat=p;m.sc=s;m.sd=seed;return m;} Mat L(int p,float s=1,float seed=0)const{return P(p+30,s,seed);} // L: pattern in object space
  Mat D(float d)const{Mat m=*this;m.dirt=d;return m;} Mat G(float g)const{Mat m=*this;m.gl=g;return m;} Mat E(float e)const{Mat m=*this;m.em=e;return m;}
  Mat A(float a)const{Mat m=*this;m.a=a;return m;} Mat NS()const{Mat m=*this;m.cast=false;return m;} Mat NR()const{Mat m=*this;m.refl=false;return m;} };
struct Inst{M4 M;vec4 D,C,R,Pp;};
struct Vtx{V3 n,s,q;};
struct Mesh{GLuint vao=0,vbo=0,ibo=0,inst=0;int n=0;int ut=0;};
struct Key{int mesh;GLuint tex;bool cast,refl;int ms=-1;bool operator<(const Key&o)const{return std::tie(mesh,tex,cast,refl,ms)<std::tie(o.mesh,o.tex,o.cast,o.refl,o.ms);}};
struct MSet{GLuint d=0,n=0,r=0;int fl=0;float ro=1,me=0;V3 col{1};float al=1;}; struct Part{int mesh,ms;}; struct RawPart{vector<Vtx> v;vector<unsigned> ix;int ms;}; struct Bm{vector<Part> p;vector<RawPart> raw;};
extern string ASSET;
struct Trans{Key k;Inst i;float d;};

enum {M_BOX,M_ELL,M_CAP,M_CYL,M_TOR,M_PLANE,M_BB,M_DOME,M_WEDGE,M_BOWL,M_USER};
struct Cam{V3 e{0,1.6f,4},t{0,1,0};float fov=38,foc=-1,dof=0,roll=0;};
struct Light{V3 kd{.4f,.9f,.5f},kc{2.2f,2.05f,1.85f},sky{.62f,.68f,.75f},gnd{.34f,.30f,.26f},fog{.8f,.82f,.85f};float fogd=0,lamp=0,ceil=3;V3 grade{1,1,1};float sat=1.08f;float shR=5;vec4 pl[4]{};vec4 plc[4]{};};

struct Engine{
 vector<MSet> sets; std::map<string,Bm> bms; std::map<string,std::pair<GLuint,vector<V3>>> hdrs; string hdrName="large_corridor"; float hdrRot=0,hdrGain=1; GLuint aD=0,aN=0,aR=0,shZ=0,sA=0,smp=0; vec4 avg[12]; vector<int> pool; int poolN=0; bool HQ=getenv("ANIM_HQ")!=0;
 int W,H,OW,OH; GLuint pS,pD,pAO,pDn,pPo; GLuint fS,fbS,fbSh,shT,fbR,rC,rD,fbA,aoT,fbO,oT,sC,sN,sD,fbB,bT,cleanT,vaoE; vector<Mesh> ms; std::map<Key,vector<Inst>> op; vector<Trans> tr; vector<Inst> bbA; M4 VP,V,P; Cam cam; Light li; float time=0; int bm=5;
 vector<unsigned char> cln; // 512x512 RG floor mask (r=cleaned, g=wet)
 static GLuint sh(GLenum t,const char*s){GLuint o=glCreateShader(t);string src=s;if(getenv("ANIM_HQ")){auto rp=[&](const char*a,const char*b){size_t i=src.find(a);if(i!=string::npos)src.replace(i,strlen(a),b);};rp("SB 6","SB 20");rp("SP 10","SP 40");rp("SA 10","SA 40");}s=src.c_str();glShaderSource(o,1,&s,0);glCompileShader(o);int k;glGetShaderiv(o,GL_COMPILE_STATUS,&k);if(!k){char b[4096];glGetShaderInfoLog(o,4096,0,b);fprintf(stderr,"SHADER %s\n",b);exit(2);}return o;}
 static GLuint prog(const char*v,const char*f){GLuint p=glCreateProgram();glAttachShader(p,sh(GL_VERTEX_SHADER,v));glAttachShader(p,sh(GL_FRAGMENT_SHADER,f));glLinkProgram(p);int k;glGetProgramiv(p,GL_LINK_STATUS,&k);if(!k){char b[4096];glGetProgramInfoLog(p,4096,0,b);fprintf(stderr,"LINK %s\n",b);exit(2);}return p;}
 GLuint tex(int w,int h,GLenum f,int lv=1,GLenum mn=GL_LINEAR){GLuint t;glCreateTextures(GL_TEXTURE_2D,1,&t);glTextureStorage2D(t,lv,f,w,h);glTextureParameteri(t,GL_TEXTURE_MIN_FILTER,lv>1?GL_LINEAR_MIPMAP_LINEAR:mn);glTextureParameteri(t,GL_TEXTURE_MAG_FILTER,mn);glTextureParameteri(t,GL_TEXTURE_WRAP_S,GL_CLAMP_TO_EDGE);glTextureParameteri(t,GL_TEXTURE_WRAP_T,GL_CLAMP_TO_EDGE);return t;}
 GLuint fbo(vector<GLuint> c,GLuint d){GLuint f;glCreateFramebuffers(1,&f);vector<GLenum> a;for(size_t i=0;i<c.size();i++){glNamedFramebufferTexture(f,GL_COLOR_ATTACHMENT0+i,c[i],0);a.push_back(GL_COLOR_ATTACHMENT0+i);}if(d)glNamedFramebufferTexture(f,GL_DEPTH_ATTACHMENT,d,0);if(a.empty())glNamedFramebufferDrawBuffer(f,GL_NONE);else glNamedFramebufferDrawBuffers(f,a.size(),a.data());if(glCheckNamedFramebufferStatus(f,GL_FRAMEBUFFER)!=GL_FRAMEBUFFER_COMPLETE){fprintf(stderr,"fbo incomplete\n");exit(2);}return f;}
 int addMesh(const vector<Vtx>&v,const vector<unsigned>&ix,int ut){Mesh m;m.ut=ut;m.n=ix.size();glCreateVertexArrays(1,&m.vao);glCreateBuffers(1,&m.vbo);glCreateBuffers(1,&m.ibo);glCreateBuffers(1,&m.inst);glNamedBufferData(m.vbo,v.size()*sizeof(Vtx),v.data(),GL_STATIC_DRAW);glNamedBufferData(m.ibo,ix.size()*4,ix.data(),GL_STATIC_DRAW);
  glVertexArrayVertexBuffer(m.vao,0,m.vbo,0,sizeof(Vtx));glVertexArrayElementBuffer(m.vao,m.ibo);glVertexArrayVertexBuffer(m.vao,1,m.inst,0,sizeof(Inst));glVertexArrayBindingDivisor(m.vao,1,1);
  for(int i=0;i<3;i++){glEnableVertexArrayAttrib(m.vao,i);glVertexArrayAttribFormat(m.vao,i,3,GL_FLOAT,GL_FALSE,i*12);glVertexArrayAttribBinding(m.vao,i,0);}
  for(int i=0;i<8;i++){glEnableVertexArrayAttrib(m.vao,3+i);glVertexArrayAttribFormat(m.vao,3+i,4,GL_FLOAT,GL_FALSE,i*16);glVertexArrayAttribBinding(m.vao,3+i,1);}
  ms.push_back(m);return ms.size()-1;}
 // surface of revolution from a profile (r,y), normals computed; mesh is scaled by D
 int lathe(vector<vec2> pr,int seg=36){vector<Vtx> v;vector<unsigned> ix;int n=pr.size();for(int i=0;i<n;i++){vec2 a=pr[max(i-1,0)],b=pr[min(i+1,n-1)];vec2 t=normalize(b-a+vec2(1e-6f,0));vec2 nn(t.y,-t.x);for(int j=0;j<=seg;j++){float g=j*2*PI/seg;v.push_back({normalize(V3(cosf(g)*nn.x,nn.y,sinf(g)*nn.x)+V3(0,1e-5f,0)),V3(cosf(g)*pr[i].x,pr[i].y,sinf(g)*pr[i].x),V3(0)});}}
  for(int i=0;i<n-1;i++)for(int j=0;j<seg;j++){unsigned a=i*(seg+1)+j,b=a+seg+1;ix.insert(ix.end(),{a,b,a+1,a+1,b,b+1});}return addMesh(v,ix,5);}
 void meshes(){
  {vector<Vtx> v;vector<unsigned> ix;int k=3,n=2*(k+1);for(int f=0;f<6;f++){int ax=f/2;float sg=f&1?1.f:-1.f;unsigned b=v.size();auto cd=[&](int i,float&d,float&s){if(i<=k){s=-1;d=tanf(-PI/4+PI/4*i/k);}else{s=1;d=tanf(PI/4*(i-k-1)/k);}};for(int i=0;i<n;i++)for(int j=0;j<n;j++){float du,su,dv,sv;cd(i,du,su);cd(j,dv,sv);V3 d,s;d[ax]=sg;s[ax]=sg;d[(ax+1)%3]=du;s[(ax+1)%3]=su;d[(ax+2)%3]=dv;s[(ax+2)%3]=sv;v.push_back({normalize(d),s,V3(0)});}for(int i=0;i<n-1;i++)for(int j=0;j<n-1;j++){unsigned a=b+i*n+j;ix.insert(ix.end(),{a,a+n,a+1,a+1,a+n,a+n+1});}}addMesh(v,ix,0);}
  auto sph=[&](int seg,int rg,bool cap){vector<Vtx> v;vector<unsigned> ix;int R=0;auto ring=[&](float ph,float sy){for(int j=0;j<=seg;j++){float g=j*2*PI/seg;v.push_back({V3(cosf(g)*cosf(ph),sinf(ph),sinf(g)*cosf(ph)),V3(sy,0,0),V3(0)});}R++;};for(int i=0;i<=rg;i++){float ph=-PI/2+PI*i/rg;if(cap&&i==rg/2){ring(ph,0);ring(ph,1);}else ring(ph,i>rg/2?1:0);}for(int i=0;i<R-1;i++)for(int j=0;j<seg;j++){unsigned a=i*(seg+1)+j,b=a+seg+1;ix.insert(ix.end(),{a,b,a+1,a+1,b,b+1});}return addMesh(v,ix,cap?2:1);};
  sph(32,20,false);sph(20,12,true);
  {vector<Vtx> v;vector<unsigned> ix;int seg=40;auto ring=[&](float sx,float sy,float sz,int nm){for(int j=0;j<=seg;j++){float g=j*2*PI/seg;V3 q(cosf(g),0,sinf(g));v.push_back({nm==0?V3(0,-1,0):nm==1?q:V3(0,1,0),V3(sx,sy,sz),q});}};ring(0,1,0,0);ring(0,1,1,0);ring(0,0,1,1);ring(1,0,1,1);ring(1,1,1,2);ring(1,1,0,2);for(int i=0;i<5;i++)for(int j=0;j<seg;j++){unsigned a=i*(seg+1)+j,b=a+seg+1;ix.insert(ix.end(),{a,b,a+1,a+1,b,b+1});}addMesh(v,ix,3);}
  {vector<Vtx> v;vector<unsigned> ix;int sg=48,rs=12;for(int i=0;i<=sg;i++)for(int j=0;j<=rs;j++){float g=i*2*PI/sg,h=j*2*PI/rs;V3 q(cosf(g),0,sinf(g));v.push_back({q*cosf(h)+V3(0,sinf(h),0),V3(cosf(h),sinf(h),0),q});}for(int i=0;i<sg;i++)for(int j=0;j<rs;j++){unsigned a=i*(rs+1)+j,b=a+rs+1;ix.insert(ix.end(),{a,b,a+1,a+1,b,b+1});}addMesh(v,ix,4);}
  vector<Vtx> q={{V3(0,1,0),V3(-1,0,-1),V3(0)},{V3(0,1,0),V3(1,0,-1),V3(0)},{V3(0,1,0),V3(1,0,1),V3(0)},{V3(0,1,0),V3(-1,0,1),V3(0)}};vector<unsigned> qi={0,1,2,0,2,3};addMesh(q,qi,6);addMesh(q,qi,7);
  {vector<vec2> p;for(int i=0;i<=14;i++){float a=PI/2*i/14;p.push_back({cosf(a),sinf(a)});}lathe(p);} // dome
  {vector<Vtx> v;vector<unsigned> ix;auto tri=[&](V3 a,V3 b,V3 c){V3 n=normalize(cross(b-a,c-a));for(V3 p:{a,b,c}){ix.push_back(v.size());v.push_back({n,p,V3(0)});}};V3 a(-1,0,-1),b(1,0,-1),c(1,0,1),d(-1,0,1),e(-1,1,-1),f(1,1,-1);tri(a,b,c);tri(a,c,d);tri(a,e,f);tri(a,f,b);tri(d,c,f);tri(d,f,e);tri(a,d,e);tri(b,f,c);addMesh(v,ix,5);} // wedge
  {vector<vec2> p;for(int i=0;i<=12;i++){float a=-PI/2+PI/2*i/12;p.push_back({cosf(a),1+sinf(a)});}p.push_back({1.02f,1.03f});p.push_back({.95f,1.04f});for(int i=12;i>=0;i--){float a=-PI/2+PI/2*i/12;p.push_back({cosf(a)*.9f,1.02f+sinf(a)*.88f});}lathe(p);} // bowl
 }
 void init(int w,int h,int ow,int oh){W=w;H=h;OW=ow;OH=oh;
  auto g=(PFNEGLGETPLATFORMDISPLAYEXTPROC)eglGetProcAddress("eglGetPlatformDisplayEXT");EGLDisplay d=EGL_NO_DISPLAY;int a,b;bool ok=false;
  auto qd=(PFNEGLQUERYDEVICESEXTPROC)eglGetProcAddress("eglQueryDevicesEXT");EGLDeviceEXT dv[16];int nd=0;if(qd&&!getenv("ANIM_SW")){qd(16,dv,&nd);const char*w=getenv("ANIM_GPU");int st=w?atoi(w):0;for(int i=st;i<nd&&!ok;i++){d=g(EGL_PLATFORM_DEVICE_EXT,dv[i],0);ok=d!=EGL_NO_DISPLAY&&eglInitialize(d,&a,&b);}}
  if(!ok){d=g(EGL_PLATFORM_SURFACELESS_MESA,EGL_DEFAULT_DISPLAY,0);ok=eglInitialize(d,&a,&b);}
  if(!ok){fprintf(stderr,"no EGL\n");exit(2);}eglBindAPI(EGL_OPENGL_API);int at[]={EGL_CONTEXT_MAJOR_VERSION,4,EGL_CONTEXT_MINOR_VERSION,5,EGL_CONTEXT_OPENGL_PROFILE_MASK,EGL_CONTEXT_OPENGL_CORE_PROFILE_BIT,EGL_NONE};EGLContext c=eglCreateContext(d,EGL_NO_CONFIG_KHR,0,at);if(!eglMakeCurrent(d,0,0,c)){fprintf(stderr,"no ctx\n");exit(2);}
  fprintf(stderr,"GL: %s\n",glGetString(GL_RENDERER));
  pS=prog(VS_SCENE,FS_SCENE);pD=prog(VS_SCENE,FS_DEPTH);pAO=prog(VS_FS,FS_AO);pDn=prog(VS_FS,FS_DOWN);pPo=prog(VS_FS,FS_POST);meshes();surfaces();glCreateVertexArrays(1,&vaoE);
  shT=tex(2048,2048,GL_DEPTH_COMPONENT24);glTextureParameteri(shT,GL_TEXTURE_COMPARE_MODE,GL_COMPARE_REF_TO_TEXTURE);glTextureParameteri(shT,GL_TEXTURE_COMPARE_FUNC,GL_LEQUAL);fbSh=fbo({},shT);
  sC=tex(W,H,GL_RGBA16F,5);sA=tex(W,H,GL_RGBA8);sN=tex(W,H,GL_RGBA8,1,GL_NEAREST);sD=tex(W,H,GL_DEPTH_COMPONENT32F,1,GL_NEAREST);fbS=fbo({sC,sN,sA},sD);{glGenTextures(1,&shZ);glTextureView(shZ,GL_TEXTURE_2D,shT,GL_DEPTH_COMPONENT24,0,1,0,1);glTextureParameteri(shZ,GL_TEXTURE_COMPARE_MODE,GL_NONE);glTextureParameteri(shZ,GL_TEXTURE_MIN_FILTER,GL_NEAREST);glTextureParameteri(shZ,GL_TEXTURE_MAG_FILTER,GL_NEAREST);}
  rC=tex(W/2,H/2,GL_RGBA16F,6);rD=tex(W/2,H/2,GL_DEPTH_COMPONENT24);fbR=fbo({rC},rD);aoT=tex(W/2,H/2,GL_RGBA16F);fbA=fbo({aoT},0);bT=tex(W/4,H/4,GL_RGBA16F,bm);fbB=fbo({bT},0);PW=W<OW?W:OW;PH=W<OW?H:OH;oT=tex(PW,PH,GL_RGBA8);fbO=fbo({oT},0);if(PW!=OW){fbU=fbo({tex(OW,OH,GL_RGBA8)},0);}
  cleanT=tex(512,512,GL_RG8);cln.assign(512*512*2,0);}
 // ---- imported assets
 static unsigned char* img(const string&f,int&w,int&h,int want=4){int n;return stbi_load(f.c_str(),&w,&h,&n,want);}
 GLuint load(const string&f){int w,h;auto*d=img(f,w,h);if(!d){fprintf(stderr,"no tex %s\n",f.c_str());return 0;}int lv=1+(int)log2f(max(w,h));GLuint t=tex(w,h,GL_RGBA8,lv);glTextureParameteri(t,GL_TEXTURE_WRAP_S,GL_REPEAT);glTextureParameteri(t,GL_TEXTURE_WRAP_T,GL_REPEAT);glTextureParameterf(t,0x84FE,HQ?8.f:2.f);glTextureSubImage2D(t,0,0,0,w,h,GL_RGBA,GL_UNSIGNED_BYTE,d);glGenerateTextureMipmap(t);stbi_image_free(d);return t;}
 void surfaces(){const char*nm[11]={"linoleum_brown","laminate_floor_02","poly_wool_herringbone","white_plaster_02","brick_wall_10","asphalt_02","oak_veneer_01","cotton_jersey","painted_plaster_wall","white_plaster_02","rubber_tiles"};GLuint*A[3]={&aD,&aN,&aR};const char*sf[3]={"_d.jpg","_n.jpg","_r.jpg"};vector<unsigned char*> px(33);vector<std::thread> th;for(int i=0;i<33;i++)th.emplace_back([&,i]{int w,h;px[i]=img(ASSET+"/../lib/tex/"+nm[i/3]+sf[i%3],w,h);});for(auto&t:th)t.join();
  for(int k=0;k<3;k++){GLuint t;glCreateTextures(GL_TEXTURE_2D_ARRAY,1,&t);glTextureStorage3D(t,11,GL_RGBA8,1024,1024,11);for(int i=0;i<11;i++)if(px[i*3+k])glTextureSubImage3D(t,0,0,0,i,1024,1024,1,GL_RGBA,GL_UNSIGNED_BYTE,px[i*3+k]);glGenerateTextureMipmap(t);glTextureParameteri(t,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);glTextureParameteri(t,GL_TEXTURE_MAG_FILTER,GL_LINEAR);glTextureParameteri(t,GL_TEXTURE_WRAP_S,GL_REPEAT);glTextureParameteri(t,GL_TEXTURE_WRAP_T,GL_REPEAT);glTextureParameterf(t,0x84FE,HQ?8.f:2.f);*A[k]=t;}
  for(int i=0;i<11;i++){double a[4]={0,0,0,0};for(int j=0;j<1024*1024;j+=37){for(int c=0;c<3;c++)a[c]+=px[i*3][j*4+c];a[3]+=px[i*3+2][j*4+1];}double n=(1024*1024+36)/37*255.;avg[i]=vec4(a[0]/n,a[1]/n,a[2]/n,a[3]/n);avg[i]=max(avg[i],vec4(.02f));}for(auto p:px)stbi_image_free(p);}
 std::pair<GLuint,vector<V3>>& hdri(const string&n){auto it=hdrs.find(n);if(it!=hdrs.end())return it->second;int w,h,c;float*d=stbi_loadf((ASSET+"/../lib/hdri/"+n+".hdr").c_str(),&w,&h,&c,3);if(!d){fprintf(stderr,"no hdri %s\n",n.c_str());exit(2);}vector<V3> L(9,V3(0));double lum=0,wt=0;for(int y=0;y<h;y+=2)for(int x=0;x<w;x+=2){float th=(y+.5f)/h*PI,ph=((x+.5f)/w-.5f)*2*PI;V3 v(sinf(th)*cosf(ph),cosf(th),sinf(th)*sinf(ph));float da=sinf(th)*(2*PI/w*2)*(PI/h*2);V3 q=min(V3(d[(y*w+x)*3],d[(y*w+x)*3+1],d[(y*w+x)*3+2]),V3(40));float Y[9]={.282095f,.488603f*v.y,.488603f*v.z,.488603f*v.x,1.092548f*v.x*v.y,1.092548f*v.y*v.z,.315392f*(3*v.z*v.z-1),1.092548f*v.x*v.z,.546274f*(v.x*v.x-v.y*v.y)};for(int i=0;i<9;i++)L[i]+=q*Y[i]*da;lum+=dot(q,V3(.3f,.6f,.1f))*da;wt+=da;}float A[9]={1,.6667f,.6667f,.6667f,.25f,.25f,.25f,.25f,.25f};float k=1/(lum/wt);for(int i=0;i<9;i++)L[i]*=A[i]*k;V3 av=L[0]*.282095f;V3 wb=mix(V3(1),dot(av,V3(.3f,.6f,.1f))/av,.65f);for(auto&q:L)q*=wb;for(int i=0;i<w*h;i++)for(int c=0;c<3;c++)d[i*3+c]=min(d[i*3+c]*k*wb[c],60.f);GLuint t=tex(w,h,GL_RGB16F,9);glTextureParameteri(t,GL_TEXTURE_WRAP_S,GL_REPEAT);glTextureSubImage2D(t,0,0,0,w,h,GL_RGB,GL_FLOAT,d);glGenerateTextureMipmap(t);stbi_image_free(d);return hdrs[n]={t,L};}
 Bm& bm3(const string&n){auto it=bms.find(n);if(it!=bms.end())return it->second;Bm b;string base=ASSET+"/../lib/bm/"+n;FILE*f=fopen((base+".bm").c_str(),"rb");if(!f){fprintf(stderr,"no model %s\n",n.c_str());return bms[n]=b;}int np;if(fread(&np,4,1,f)!=1)exit(2);for(int i=0;i<np;i++){int h[3];float m[6];if(fread(h,4,3,f)!=3||fread(m,4,6,f)!=6)exit(2);vector<float> v(h[0]*8);RawPart r;r.ix.resize(h[1]);if(fread(v.data(),32,h[0],f)!=(size_t)h[0]||fread(r.ix.data(),4,h[1],f)!=(size_t)h[1])exit(2);r.v.resize(h[0]);for(int j=0;j<h[0];j++){float*q=&v[j*8];r.v[j]={V3(q[3],q[4],q[5]),V3(q[0],q[1],q[2]),V3(q[6],1-q[7],0)};}MSet s;s.fl=h[2];s.col=V3(m[0],m[1],m[2]);s.al=m[3];s.ro=m[4];s.me=m[5];string t=base+"_"+std::to_string(i);if(s.fl&1)s.d=load(t+((s.fl&8)?"d.png":"d.jpg"));if(s.fl&2)s.n=load(t+"n.jpg");if(s.fl&4)s.r=load(t+"r.jpg");sets.push_back(s);r.ms=sets.size()-1;b.p.push_back({addMesh(r.v,r.ix,8),r.ms});b.raw.push_back(r);}fclose(f);return bms[n]=b;}
 // draw an imported model; tint multiplies its albedo
 void model(const string&n,const M4&M,V3 tint=V3(1),float ro=1,bool cast=true){Bm&b=bm3(n);for(auto&p:b.p){MSet&s=sets[p.ms];Mat k(tint*((s.fl&1)?V3(1):pow(s.col,V3(1/2.2f))),ro);k.a=s.al<.95f?s.al:1;k.cast=cast;Inst i{M,vec4(1),vec4(k.c,k.a),vec4(k.ro,0,0,0),vec4(1,0,0,0)};Key q{p.mesh,0,cast,true,p.ms};if(k.a<.995f)tr.push_back({q,i,0});else op[q].push_back(i);}}
 int dyn(const vector<Vtx>&v,const vector<unsigned>&ix){if(poolN==(int)pool.size()){pool.push_back(addMesh(v,ix,8));}Mesh&m=ms[pool[poolN]];glNamedBufferData(m.vbo,v.size()*sizeof(Vtx),v.data(),GL_STREAM_DRAW);glNamedBufferData(m.ibo,ix.size()*4,ix.data(),GL_STREAM_DRAW);m.n=ix.size();return pool[poolN++];}
 // ---- submission
 void add(int m,const M4&M,vec4 D,const Mat&k,GLuint tx=0){Inst i{M,D,vec4(k.c,k.a),vec4(k.ro,k.me,k.em,k.pat),vec4(k.sc,k.dirt,k.gl,k.sd)};Key q{m,tx,k.cast,k.refl};if(k.a<.995f)tr.push_back({q,i,0});else op[q].push_back(i);}
 void box(const M4&M,V3 h,float r,const Mat&k){add(M_BOX,M,vec4(h,min(r,min(h.x,min(h.y,h.z)))),k);}
 void bx(const M4&M,float x,float y,float z,float w,float h,float d,float r,const Mat&k){box(M*T(x,y,z),V3(w,h,d)*.5f,r,k);}
 void ell(const M4&M,V3 r,const Mat&k){add(M_ELL,M,vec4(r,0),k);} void sph(V3 p,float r,const Mat&k){ell(T(p),V3(r),k);}
 static M4 along(V3 a,V3 b){V3 y=b-a;float l=length(y);y=l>1e-5f?y/l:V3(0,1,0);V3 x=abs(y.y)<.95f?normalize(cross(V3(0,1,0),y)):normalize(cross(V3(0,0,1),y));V3 z=cross(x,y);M4 m(1);m[0]=vec4(x,0);m[1]=vec4(y,0);m[2]=vec4(z,0);m[3]=vec4(a,1);return m;}
 void cap(V3 a,V3 b,float ra,float rb,const Mat&k){add(M_CAP,along(a,b),vec4(ra,length(b-a),rb,0),k);}
 void cyl(const M4&M,float r,float h,float r2,float bv,const Mat&k){add(M_CYL,M,vec4(r,h,r2,bv),k);} void rod(V3 a,V3 b,float r,const Mat&k,float bv=.002f){cyl(along(a,b),r,length(b-a),r,bv,k);}
 void tor(const M4&M,float R,float r,const Mat&k){add(M_TOR,M,vec4(R,r,0,0),k);} void mesh(int m,const M4&M,V3 s,const Mat&k){add(m,M,vec4(s,0),k);}
 void quad(const M4&M,float hw,float hd,const Mat&k,GLuint tx=0){add(M_PLANE,M,vec4(hw,1,hd,0),k,tx);}
 void glow(V3 p,float r,V3 c,float a,float em=1.5f){Mat k(c);k.ro=1;k.em=em;k.a=a;Inst i{T(p),vec4(r,0,0,0),vec4(c,a),vec4(1,0,em,0),vec4(0)};bbA.push_back(i);}
 void bubble(V3 p,float r,V3 c,float a){Inst i{T(p),vec4(r,0,0,0),vec4(c,a),vec4(0,0,0,0),vec4(0)};bbA.push_back(i);}
 GLuint texFrom(int w,int h,const unsigned char*bgra){int lv=1+(int)log2f(max(w,h));GLuint t=tex(w,h,GL_RGBA8,lv);glTextureSubImage2D(t,0,0,0,w,h,GL_BGRA,GL_UNSIGNED_BYTE,bgra);glGenerateTextureMipmap(t);return t;}
 void paint(float x,float z,float r,int ch,float v,float soft=.35f){int cx=(x/16+.5f)*512,cz=(z/16+.5f)*512,R=r/16*512+2;for(int j=max(0,cz-R);j<=min(511,cz+R);j++)for(int i=max(0,cx-R);i<=min(511,cx+R);i++){float d=length(vec2((i+.5f)/512*16-8-x,(j+.5f)/512*16-8-z));float k=1-ss(r*(1-soft),r,d);auto&p=cln[(j*512+i)*2+ch];p=max((int)p,(int)(k*v*255));}}
 void clearFloor(){std::fill(cln.begin(),cln.end(),0);}
 void begin(){poolN=0;op.clear();tr.clear();bbA.clear();}
 static void u1(GLuint p,const char*n,float v){glProgramUniform1f(p,glGetUniformLocation(p,n),v);} static void ui(GLuint p,const char*n,int v){glProgramUniform1i(p,glGetUniformLocation(p,n),v);} static void u3(GLuint p,const char*n,V3 v){glProgramUniform3f(p,glGetUniformLocation(p,n),v.x,v.y,v.z);} static void u4(GLuint p,const char*n,const M4&m){glProgramUniformMatrix4fv(p,glGetUniformLocation(p,n),1,0,&m[0][0]);}
 int lUT,lHT,dUT; 
 void drawB(const Key&k,const Inst*v,int n,bool depth){Mesh&m=ms[k.mesh];glNamedBufferData(m.inst,n*sizeof(Inst),v,GL_STREAM_DRAW);glUniform1i(depth?dUT:lUT,m.ut);if(!depth){glUniform1i(lHT,k.tex?1:0);if(k.tex)glBindTextureUnit(3,k.tex);if(k.ms>=0){MSet&s=sets[k.ms];ui(pS,"mf",s.fl);glProgramUniform2f(pS,glGetUniformLocation(pS,"mk"),s.ro,s.me);if(s.d)glBindTextureUnit(5,s.d);if(s.n)glBindTextureUnit(6,s.n);if(s.r)glBindTextureUnit(7,s.r);}}else{bool a=k.ms>=0&&(sets[k.ms].fl&8);ui(pD,"dA",a);if(a){ui(pD,"mD",5);glBindTextureUnit(5,sets[k.ms].d);}}glBindVertexArray(m.vao);glDrawElementsInstanced(GL_TRIANGLES,m.n,GL_UNSIGNED_INT,0,n);}
 vec2 project(V3 p){vec4 q=VP*vec4(p,1);if(q.w<=.01f)return vec2(-9999);return vec2((q.x/q.w*.5f+.5f)*OW,(.5f-q.y/q.w*.5f)*OH);}
 void setCam(const Cam&c){cam=c;V3 up=V3(sinf(c.roll),cosf(c.roll),0);V3 f=normalize(c.t-c.e);if(fabsf(f.y)>.985f)up=V3(0,0,-1);V=lookAt(c.e,c.t,up);P=perspective(radians(c.fov),W/(float)H,.05f,80.f);VP=P*V;}
 bool PZ=!getenv("NOPZ");int PW=0,PH=0;GLuint fbU=0;
 void render(float fade=1){
  lUT=glGetUniformLocation(pS,"uT");lHT=glGetUniformLocation(pS,"hasTex");dUT=glGetUniformLocation(pD,"uT");
  glEnable(GL_DEPTH_TEST);glDepthFunc(GL_LEQUAL);glDisable(GL_BLEND);glDepthMask(1);
  V3 kd=normalize(li.kd);V3 fc=cam.t+(normalize(cam.t-cam.e)*.2f);float R=li.shR;V3 up=fabsf(kd.y)>.95f?V3(0,0,1):V3(0,1,0);M4 SV=lookAt(fc+kd*15.f,fc,up);{vec4 o=SV*vec4(0,0,0,1);float tx=2*R/2048;M4 sn=T(roundf(o.x/tx)*tx-o.x,roundf(o.y/tx)*tx-o.y,0);SV=sn*SV;}M4 SP=ortho(-R,R,-R,R,1.f,32.f)*SV;
  V3 f=normalize(cam.t-cam.e),rt=normalize(cross(f,V3(V[0][1],V[1][1],V[2][1]))),u=cross(rt,f);
  // shadow
  glBindFramebuffer(GL_FRAMEBUFFER,fbSh);glViewport(0,0,2048,2048);glClear(GL_DEPTH_BUFFER_BIT);glUseProgram(pD);u4(pD,"VP",SP);glEnable(GL_POLYGON_OFFSET_FILL);glPolygonOffset(1.5,3);for(auto&b:op)if(b.first.cast&&b.first.mesh!=M_PLANE)drawB(b.first,b.second.data(),b.second.size(),true);glDisable(GL_POLYGON_OFFSET_FILL);
  // common
  glTextureSubImage2D(cleanT,0,0,0,512,512,GL_RG,GL_UNSIGNED_BYTE,cln.data());
  glUseProgram(pS);u4(pS,"SVP",SP);ui(pS,"sh",0);ui(pS,"refl",1);ui(pS,"cleanT",2);ui(pS,"tex",3);glBindTextureUnit(0,shT);glBindTextureUnit(1,rC);glBindTextureUnit(2,cleanT);
  u3(pS,"kd",kd);u3(pS,"kc",li.kc);u3(pS,"skyc",li.sky);u3(pS,"gndc",li.gnd);u3(pS,"fogc",li.fog);u1(pS,"fogd",li.fogd);u1(pS,"time",time);u1(pS,"ceilH",li.ceil);u1(pS,"lampOn",li.lamp);{const char*n[8]={"mD","mN","mR","aD","aNr","aR","hdr","shz"};for(int i=0;i<8;i++)ui(pS,n[i],5+i);glBindTextureUnit(8,aD);glBindTextureUnit(9,aN);glBindTextureUnit(10,aR);auto&hd=hdri(hdrName);glBindTextureUnit(11,hd.first);glBindTextureUnit(12,shZ);glProgramUniform3fv(pS,glGetUniformLocation(pS,"sh9"),9,&hd.second[0].x);glProgramUniform4fv(pS,glGetUniformLocation(pS,"avg"),11,&avg[0].x);float g=dot((li.sky+li.gnd)*.5f,V3(.3f,.6f,.1f))*hdrGain;glProgramUniform2f(pS,glGetUniformLocation(pS,"hk"),g,hdrRot);u1(pS,"shR",li.shR);}glProgramUniform4fv(pS,glGetUniformLocation(pS,"pl"),4,&li.pl[0].x);glProgramUniform4fv(pS,glGetUniformLocation(pS,"plc"),4,&li.plc[0].x);
  bool hasFl=false;for(auto&b:op)for(auto&i:b.second)if(i.Pp.z>0){hasFl=true;}
  auto trans=[&](bool rf){V3 ce=rf?V3(cam.e.x,-cam.e.y,cam.e.z):cam.e;for(auto&t:tr)t.d=length(V3(t.i.M[3])-ce);std::sort(tr.begin(),tr.end(),[](auto&a,auto&b){return a.d>b.d;});glEnable(GL_BLEND);glBlendFuncSeparate(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA,GL_ONE,GL_ONE);glColorMaski(1,0,0,0,0);glColorMaski(2,0,0,0,0);glDepthMask(0);for(auto&t:tr)if(!rf||t.k.refl)drawB(t.k,&t.i,1,false);if(!bbA.empty()){Key k{M_BB,0,false,false};drawB(k,bbA.data(),bbA.size(),false);}glDisable(GL_BLEND);glColorMaski(1,1,1,1,1);glColorMaski(2,1,1,1,1);glDepthMask(1);};
  if(hasFl){glBindFramebuffer(GL_FRAMEBUFFER,fbR);glViewport(0,0,W/2,H/2);glClearColor(li.fog.x,li.fog.y,li.fog.z,1);glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);u4(pS,"VP",VP*scale(M4(1),V3(1,-1,1)));u3(pS,"cam",V3(cam.e.x,-cam.e.y,cam.e.z));u3(pS,"cR",rt);u3(pS,"cU",V3(u.x,-u.y,u.z));ui(pS,"pass",1);for(auto&b:op){if(!b.first.refl)continue;if(b.first.mesh==M_PLANE&&!b.second.empty()&&b.second[0].Pp.z>0)continue;drawB(b.first,b.second.data(),b.second.size(),false);}trans(true);glGenerateTextureMipmap(rC);}
  glBindFramebuffer(GL_FRAMEBUFFER,fbS);glViewport(0,0,W,H);glClearColor(li.fog.x,li.fog.y,li.fog.z,1);glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);u4(pS,"VP",VP);u3(pS,"cam",cam.e);u3(pS,"cR",rt);u3(pS,"cU",u);ui(pS,"pass",0);glProgramUniform2f(pS,glGetUniformLocation(pS,"res"),W,H);if(PZ){glUseProgram(pD);u4(pD,"VP",VP);glColorMaski(0,0,0,0,0);glColorMaski(1,0,0,0,0);glColorMaski(2,0,0,0,0);for(auto&b:op)drawB(b.first,b.second.data(),b.second.size(),true);glColorMaski(0,1,1,1,1);glColorMaski(1,1,1,1,1);glColorMaski(2,1,1,1,1);glUseProgram(pS);}for(auto&b:op)drawB(b.first,b.second.data(),b.second.size(),false);trans(false);
  glGenerateTextureMipmap(sC);
  // post
  glDisable(GL_DEPTH_TEST);glBindVertexArray(vaoE);auto fs=[&]{glDrawArrays(GL_TRIANGLES,0,3);};
  glUseProgram(pAO);glBindFramebuffer(GL_FRAMEBUFFER,fbA);glViewport(0,0,W/2,H/2);glBindTextureUnit(0,sD);glBindTextureUnit(1,sN);ui(pAO,"dep",0);ui(pAO,"nrm",1);ui(pAO,"src",2);glBindTextureUnit(2,sC);u4(pAO,"iP",inverse(P));u4(pAO,"Pm",P);u4(pAO,"Vm",V);fs();
  glUseProgram(pDn);glBindFramebuffer(GL_FRAMEBUFFER,fbB);glViewport(0,0,W/4,H/4);glBindTextureUnit(0,sC);ui(pDn,"src",0);u1(pDn,"thr",1.5f);fs();glGenerateTextureMipmap(bT);
  glUseProgram(pPo);glBindFramebuffer(GL_FRAMEBUFFER,fbO);glViewport(0,0,PW,PH);glBindTextureUnit(0,sC);glBindTextureUnit(1,aoT);glBindTextureUnit(2,bT);glBindTextureUnit(3,sD);ui(pPo,"src",0);ui(pPo,"ao",1);ui(pPo,"blm",2);ui(pPo,"dep",3);ui(pPo,"alb",4);glBindTextureUnit(4,sA);u1(pPo,"foc",cam.foc>0?cam.foc:length(cam.t-cam.e));u1(pPo,"dofK",cam.dof);u1(pPo,"time",fract(time)*7);u1(pPo,"fade",fade);u1(pPo,"znear",.05f);u1(pPo,"zfar",80);u1(pPo,"sat",li.sat);u3(pPo,"grade",li.grade);fs();}
 void read(unsigned char*bgra){static vector<unsigned char> t;t.resize(OW*OH*4);glPixelStorei(GL_PACK_ALIGNMENT,4);if(fbU){glBlitNamedFramebuffer(fbO,fbU,0,0,PW,PH,0,0,OW,OH,GL_COLOR_BUFFER_BIT,GL_LINEAR);}glBindFramebuffer(GL_READ_FRAMEBUFFER,fbU?fbU:fbO);glReadPixels(0,0,OW,OH,GL_BGRA,GL_UNSIGNED_BYTE,t.data());for(int y=0;y<OH;y++)memcpy(bgra+y*OW*4,t.data()+(OH-1-y)*OW*4,OW*4);}
};
