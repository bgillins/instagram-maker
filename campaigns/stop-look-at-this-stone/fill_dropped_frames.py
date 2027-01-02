"""Fill dropped frames of a phone clip of a still scene: both neighbours are moved to the in-between camera position
(homography from tracked points) and blended. Writes 30 fps.
usage: fill_dropped_frames.py in.mp4 out.mp4 from to      (seconds; needs ffmpeg, numpy, opencv, scipy)"""
import sys,subprocess,numpy as np,cv2
from scipy.linalg import fractional_matrix_power as power
cv2.setNumThreads(2)
src,out,t0,t1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
ask=lambda *a:subprocess.run(['ffprobe','-v','error','-select_streams','v:0',*a,src],capture_output=True,text=True).stdout
ts=sorted(float(x) for x in ask('-show_entries','packet=pts_time','-of','csv=p=0').replace(',','').split())
w,h=map(int,ask('-show_entries','stream=width,height','-of','csv=p=0:s=x').strip().split('x')[:2])
D=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',src,'-an','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
E=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-threads','2','-crf','13','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
last=None; n=made=0
for i,t in enumerate(ts):
    b=D.stdout.read(w*h*3)
    if len(b)<w*h*3 or t>t1: break
    f=np.frombuffer(b,np.uint8).reshape(h,w,3)
    if t<t0: continue
    k=int(round((t-ts[i-1])*29.67))-1 if last is not None else 0
    if k>0:
        ga,gb=(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in (last,f))
        p=cv2.goodFeaturesToTrack(ga,900,.004,14); q,ok,_=cv2.calcOpticalFlowPyrLK(ga,gb,p,None,winSize=(31,31),maxLevel=5)
        g=ok.ravel()==1; M,inl=cv2.findHomography(p[g],q[g],cv2.RANSAC,2.0); M/=M[2,2]
        for s in range(1,k+1):
            a=s/(k+1); full=np.ones((h,w),np.float32); pic=0; wt=0
            for im,T,c in ((last,power(M,a).real,1-a),(f,power(np.linalg.inv(M),1-a).real,a)):
                m=cv2.warpPerspective(full,T,(w,h))*c; m=np.maximum(m,0)[...,None]+1e-4*c
                pic=pic+cv2.warpPerspective(im,T,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*m; wt=wt+m
            E.stdin.write(np.clip(pic/wt,0,255).astype(np.uint8).tobytes()); n+=1; made+=1
            print('filled frame',n-1,'between',round(ts[i-1],3),'and',round(t,3),'points',int(inl.sum()),'of',len(inl))
    E.stdin.write(f.tobytes()); n+=1; last=f
E.stdin.close(); E.wait(); D.kill(); print(n,'frames,',made,'filled')
