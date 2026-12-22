"""Offline product capture adapter. Timeline units are seconds, origin at beat 1."""
import cv2 as cv, numpy as np, math, subprocess as sp, sys, os, json
from pathlib import Path
from functools import lru_cache
cv.setNumThreads(3)
W,H,FPS=1920,1080,48
SS=(W,H)
def r(x):return max(0,min(1,x))
def ease(x):x=r(x);return x*x*x*(10+x*(-15+x*6))
def out(x):return 1-(1-r(x))**4
def u8(x):return np.uint8(np.clip(x,0,255))
def size(img):return img.shape[1],img.shape[0]
def rz(f,w,h):return cv.resize(f,(int(w),int(h)),interpolation=cv.INTER_AREA if w<f.shape[1] else cv.INTER_LINEAR)
def blend(f,g,a):return cv.addWeighted(f,1-a,g,a,0)
def grad(x,colors):
 pts=np.linspace(0,1,len(colors))
 colors=np.float32(colors)[:,::-1]
 return np.stack([np.interp(x,pts,ch) for ch in colors.T],axis=-1).astype(np.float32)
def scene(dark=False,flip=False):
 y,x=np.mgrid[-.65:.65:1404j,-1.22:1.22:2636j].astype('float32')
 if flip:x=-x
 if dark:
  a=np.exp(-((x-.43)**2/.28+(y+.02)**2/.21))
  bg=np.array([12,10,11],np.float32)+a[:,:,None]*np.array([34,16,17],np.float32)
  return u8(bg)
 base=np.array([250,248,247],np.float32)
 f=base+np.exp(-((x+.83)**2+(y-.36)**2)*4)[:,:,None]*np.array([4,-31,-20],np.float32)
 f+=np.exp(-((x-.77)**2+(y+.32)**2)*5)[:,:,None]*np.array([4,-17,-40],np.float32)
 for i in range(4):
  side=1 if i<2 else -1
  u=side*x;v=side*y
  t=(v-(-.58+.085*(i%2)+.42*np.sin(u*2.4+.3+.5*(i%2))-.20*u*u+.105*u))
  t=t if i<2 else t+.035
  depth=np.clip(-t/(.26+.12*np.cos(u*2.7+i)),0,1)
  q=grad(depth,[[247,246,255],[209,213,253],[170,162,236],[224,230,255],[251,250,255]])
  highlight=np.exp(-abs(t)*270)[:,:,None]
  a=np.where(t<0,.78,.43*np.exp(-t*32))*np.clip(1-depth,0,1)**.54
  a*=np.clip(.53+.42*np.sin(u*3.42-i),.12,1)
  f+=a[:,:,None]*(q-f)+highlight*35
 return u8(f)
@lru_cache(None)
def bg(dark=False,flip=False):
 file=Path('plates')/('bg%d%d.png'%(dark,flip))
 if not file.exists():cv.imwrite(str(file),scene(dark,flip))
 return cv.imread(str(file))
def backdrop(t,dark=False,flip=False):
 b=bg(dark,flip)
 return cv.getRectSubPix(b,SS,(1318+191*math.sin(.46*t),702+110*math.cos(t*.5)))
def load(name):return cv.imread('plates/'+name+'.png',-1)
@lru_cache(None)
def plate(name):
 return load(name) if name!='mark' else cv.imread('inputs/mark.png',-1)
def place(f,name,x,y,z=1,a=1):
 if a<=0:return
 g=plate(name);w,h=size(g);w,h=round(w*z),round(h*z)
 if w<1 or h<1:return
 g=rz(g,w,h);X=round(x-w/2);Y=round(y-h/2)
 x1,y1=max(X,0),max(Y,0);x2,y2=min(W,X+w),min(H,Y+h)
 if x1>=x2 or y1>=y2:return
 g=g[y1-Y:y2-Y,x1-X:x2-X];al=g[:,:,3:].astype('float32')*(a/255)
 p=f[y1:y2,x1:x2];p[:]=p+(g[:,:,:3].astype('float32')-p)*al
def zoom(b,s,x=.5,y=.5):
 w,h=size(b);sx=w/s;sy=h/s
 ox=r((w*x-sx/2)/max(.001,w-sx))*(w-sx)
 oy=r((h*y-sy/2)/max(.001,h-sy))*(h-sy)
 return cv.warpAffine(b,np.float32([[sx/W,0,ox],[0,sy/H,oy]]),SS,flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP,borderMode=cv.BORDER_REPLICATE)
@lru_cache(None)
def demo():return cv.imread('plates/ui.png')
@lru_cache(None)
def selected():return cv.imread('plates/selected.png')
corn=np.loadtxt('inputs/portal/corners.txt').reshape(-1,4,2).astype('float32')
@lru_cache(None)
def model():return rz(demo(),1280,720)
cap=cv.VideoCapture('inputs/launch.mp4')
@lru_cache(2)
def orig(i):
 if int(cap.get(1))!=i:cap.set(1,i)
 ok,f=cap.read();assert ok
 return f
@lru_cache(2)
def movie(i):
 if i<208:return orig(i)
 if i>=324:return demo()
 g=cv.imread('inputs/portal/%03d.png'%i,-1)
 pts=corn[i-208]+np.float32([[-2.5,-2.5],[2.5,-2.5],[2.5,2.5],[-2.5,2.5]])
 m=cv.getPerspectiveTransform(np.float32([[0,0],[1279,0],[1279,719],[0,719]]),pts)
 b=cv.warpPerspective(model(),m,(1280,720),borderMode=cv.BORDER_REPLICATE)
 al=g[:,:,3:4].astype('float32')/255
 return np.uint8(b+(g[:,:,:3].astype('float32')-b)*al)
@lru_cache(None)
def paper_mark():
 # Emphasize ink and wing detail over paper while keeping the alpha channel intact.
 g=plate('mark').copy()
 g[:,:,:3]=cv.LUT(g[:,:,:3],u8(np.interp(np.arange(256),[0,60,124,175,213,244,255],[0,12,38,77,137,212,249])))
 return g
def withmark(b,opacity=.18):
 g=paper_mark();h,w=g.shape[:2];w1=640;h1=round(h/w*w1);g=rz(g,w1,h1)
 l=1294-320;t=734-h1//2
 piece=b[t:t+h1,l:l+w1]
 a=g[:,:,3:4].astype('float32')*(opacity/255)
 piece[:]=piece+(g[:,:,:3].astype('float32')-piece)*a
 return b
def frame(f,b,cx,cy,w,rounded=27):
 w=int(round(w));h=int(round(w*9/16));x=int(cx-w*.5);y=int(cy-h*.5)
 m=np.zeros((270,480),np.uint8);cv.rectangle(m,(x//4,(y+25)//4),((x+w)//4,(y+h+25)//4),255,-1)
 blur=cv.GaussianBlur(m,(0,0),11)
 shadow=cv.resize(blur,SS)
 f=cv.subtract(f,cv.cvtColor(cv.convertScaleAbs(shadow,alpha=.33),cv.COLOR_GRAY2BGR))
 shot=rz(b,w,h);crop=f[y:y+h,x:x+w]
 d=min(round(rounded),w//4,h//4)
 if d>0:
  v,u=np.mgrid[-d:0,-d:0]
  mask=np.clip((d-.5)-np.sqrt((u+.5)**2+(v+.5)**2),0,1)[:,:,None]
  for ys,xs,mm in [(slice(0,d),slice(0,d),mask),(slice(-d,None),slice(0,d),mask[::-1]),(slice(0,d),slice(-d,None),mask[:,::-1]),(slice(-d,None),slice(-d,None),mask[::-1,::-1])]:
   shot[ys,xs]=mm*shot[ys,xs]+(1-mm)*crop[ys,xs]
 crop[:]=shot
 return f
def pointer(f,x,y,t):
 u=r((t-24)/.32)
 if 0<u<1:
  q=f.copy();cv.circle(q,(x,y),int(8+44*out(u)),(224,113,68),3,cv.LINE_AA);f[:]=blend(f,q,.7*(1-u))
 for col,w in [((255,255,255),7),((26,25,28),3)]:
  for a,b in [((x,y-16),(x,y+16)),((x-7,y-17),(x+7,y-17)),((x-7,y+17),(x+7,y+17))]:cv.line(f,a,b,col,w,cv.LINE_AA)
def show(t):
 if t<2:
  n=int(t*2);q=t*2-n;f=backdrop(t*2,n==1,n==2)
  key=['dragon','codex','boot','brand'][n]
  scale=(.91+.088*out(q*2)+.037*q) if n!=3 else (1.085-.115*out(q))
  place(f,key,960,540+(1-out(q*2))*37,scale)
  return f
 if t<18:
  i=min(337,int((t-2)*24+.00001))
  b=movie(i)
  if t>16:b=withmark(b.copy(),.18*out((t-16)/.44))
  if t<4.5:
   # Centre on the in-film control, then pull sharply out on the flash.
   mag=1.92+.33*ease((t-2)/1.5)+.18*ease((t-3.6)/.65)
   mag=1+(mag-1)*(1-ease((t-4.26)/.24))
   return zoom(b,mag,.5,.406+.025*math.cos((t-2)*2))
  if t<12.25:
   mag=1+.33*(1-ease((t-4.5)/1.44))+.072*ease((t-6.4)/1.75)+.063*ease((t-8.5)/1.25)
   mag=1+(mag-1)*(1-ease((t-9.46)/1.6))
   return zoom(b,mag,.5,.42) if mag>1.001 else rz(b,W,H)
  k=ease((t-12.25)/3.25)
  bg1=backdrop(t*.65)
  cy=540+45*k
  f=frame(bg1,b,960,cy,1920-512*k,31*k)
  alpha=out((t-14.5)/.6)
  place(f,'same',960,98+26*(1-alpha),1,alpha)
  place(f,'demo',1820,1022,1,alpha)
  if t>17.75:f=blend(f,backdrop(18,True),ease((t-17.75)/.25))
  return f
 if t<20:
  a=t-18;f=backdrop(t,True)
  if a<.76:
   place(f,'stay',975,540+54*(1-out(a*3)),.9+.1*out(a*2),1-ease((a-.58)/.18))
  else:
   b=out((a-.75)/.44);place(f,'stay2',996,540+60*(1-b),1.055-.075*b,b*(1-ease((a-1.78)/.22)))
  return f
 if t<22.5:
  a=t-20;f=backdrop(t,True);b=out(a/.71)
  place(f,'mark',1330+95*(1-b),540,1.34+.39*(1-b)-.044*a,(.22+.45*(1-ease((a-.29)/1.28)))*out(a/.31))
  place(f,'percent',530-50*(1-b),482,1.08-.08*b,b)
  c=out((a-.25)/.55);place(f,'op',525,697+30*(1-c),.92,c)
  return f
 if t<26.5:
  a=t-22.5;b=demo().copy()
  b[420:500,550:900]=255
  q=ease((t-24)/1);end=round(286+355*q)*2
  if end>572:b[710:780,572:end]=selected()[710:780,572:end]
  withmark(b)
  k=ease(a/1.15)
  # Keep the anchor point of the watermark on the live window.
  factor=1.15+.90*k+.035*math.sin(a*1.22)
  x=.5-.087*k;y=.51-.017*k
  f=zoom(b,factor,x,y)
  xx=round(960+((286+355*q+126*(1-ease(a/1.45)))/1280-x)*1920*factor)
  yy=round(540+((373+53*(1-ease(a/1.45)))/720-y)*1080*factor)
  pointer(f,xx,yy,t)
  alpha=out((a-1.0)/.48)
  mask=np.float32(np.clip(np.linspace(1.85,-.2,300),0,1))[:,None,None] * np.float32(np.clip((1260-np.arange(1920))/110,0,1))[None,:,None]
  f[:300]=f[:300]*(1-mask*alpha)+mask*alpha*255
  place(f,'choose',960,117+20*(1-alpha),1,alpha)
  place(f,'demo',1815,1026,1,alpha)
  return f
 a=t-26.5
 f=backdrop(a*.59+6,False,True)
 b=out(a/.83);c=out((a-.16)/.84);d=out((a-1.39)/.63)
 place(f,'wings',960,319+(1-b)*110,.52+.32*(1-b),b)
 place(f,'brand',960,555+66*(1-c),.94+.05*(1-c),c)
 place(f,'under',971,743+39*(1-d),.87,d)
 return f
def render():
 ff='bin/ffmpeg.exe' if Path('bin/ffmpeg.exe').exists() else 'ffmpeg'
 cmd=[ff,'-v','error','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-framerate',str(FPS),'-i','-','-i','assets/master.wav','-map','0:v','-map','1:a','-map_metadata','-1','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-threads','6','-crf','15','-c:a','aac','-b:a','256k','-ar','48000','-t','30','-movflags','+faststart','renders/Dragon-Codex-Boot-Glasswing-White.mp4']
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(FPS*30):
  f=show(n/FPS);p.stdin.write(f.tobytes())
  if n%240==0:print('seconds',n/FPS,flush=True)
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 if 'render' in sys.argv:render()
 else:
  ts=[.25,.8,1.12,1.85,2.76,4.25,5.34,9.1,10.89,12.66,15.8,17.1,18.4,19.25,20.55,22,23.86,24.69,25.45,29]
  pics=[rz(show(t),360,202) for t in ts]
  cv.imwrite('renders/check.jpg',np.vstack([np.hstack(pics[j:j+4]) for j in range(0,len(pics),4)]),[1,96])



