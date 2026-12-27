#!/usr/bin/env python3
"""python3 check.py get <index:hf_file_stem>...   download clips to ../build/muse/<video>/<n>.mp4
python3 check.py sheet <index>...   contact sheet per clip: 4 frames per planned shot, with real cut times"""
import sys,os,re,subprocess,json
from concurrent.futures import ThreadPoolExecutor
import plan
from PIL import Image,ImageDraw
V=plan.plan();B=plan.P('../build/muse');BASE='https://d8j0ntlcm91z4.cloudfront.net/user_3JnD4L1Ug6YB4EqrBSEkmW14n3y/hf_%s.mp4'
def path(i,r=''): return f"{B}/{V[i//100-1]['id']}/{i%100}{r}.mp4"
def get(a):
    i,u=a.split(':');r='';m=re.match(r'(\d+)(\w*)',i);p=path(int(m[1]),m[2]);os.makedirs(os.path.dirname(p),exist_ok=True)
    subprocess.run(['curl','-sf','--retry','3','-o',p,BASE%u],check=True)
def cuts(p,t=.2):
    e=subprocess.run(['ffmpeg','-i',p,'-an','-vf',f"select='gt(scene,{t})',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
    return [round(float(x),2) for x in re.findall(r'pts_time:([\d.]+)',e)]
def sheet(a):
    m=re.match(r'(\d+)(\w*)',a);i=int(m[1]);p=path(i,m[2]);c=V[i//100-1]['clips'][i%100-1];W,H=150,267;N=4
    im=Image.new('RGB',(W*N*2+10,(H+16)*((len(c['shots'])+1)//2)+16),'white');d=ImageDraw.Draw(im);d.text((4,2),f'{a} cuts {cuts(p)}',fill='red')
    for k,s in enumerate(c['shots']):
        x0=(k%2)*(W*N+10);y=16+k//2*(H+16);a0,b0=s['at']-c['t0'],s['end']-c['t0'];d.text((x0+2,y+2),f"{a0:.1f}-{b0:.1f} {s['text'][:95]}",fill='black')
        for n in range(N):
            t=a0+.25+(b0-a0-.5)*n/(N-1);f=f'/tmp/chk_{a}_{k}_{n}.jpg'
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf',f'scale={W}:{H}','-q:v','3',f])
            if os.path.exists(f): im.paste(Image.open(f),(x0+n*W,y+15));os.remove(f)
    os.makedirs(B+'/sheets',exist_ok=True);im.save(f'{B}/sheets/{a}.jpg',quality=85);return a
if __name__=='__main__': print(*ThreadPoolExecutor(4).map(globals()[sys.argv[1]],sys.argv[2:]))
