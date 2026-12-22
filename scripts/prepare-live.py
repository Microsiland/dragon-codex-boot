import numpy as np, cv2 as cv, os,math
from pathlib import Path
import hashlib
from concurrent.futures import ThreadPoolExecutor
cv.setNumThreads(1)
root=Path(__file__).resolve().parents[1]
app=root if (root/'DragonCodexBoot.exe').is_file() else root/'build/DragonCodexBoot'
dest=str(app/'media/portal')
os.makedirs(dest,exist_ok=True)
def lerp(d,k):
 a=list(d)
 n=np.searchsorted(a,k)
 if n==0:return np.array(d[a[0]],float)
 if n==len(a):return np.array(d[a[-1]],float)
 t=(k-a[n-1])/(a[n]-a[n-1])
 return np.array(d[a[n-1]])*(1-t)+np.array(d[a[n]])*t
# Corners of the original glass, including the portion above the screen.
panel={
208:[941,-75,1001,318,900,668,744,573],
209:[811,-84,1057,290,947,668,605,578],
210:[735,-103,1081,268,974,668,517,578],
211:[621,-111,1124,254,1011,667,377,579],
212:[529,-114,1146,238,1033,669,309,581],
213:[443,-100,1181,218,1069,669,245,587],
214:[359,-100,1201,202,1097,669,200,588],
215:[330,-92,1219,181,1117,667,155,593],
216:[302,-92,1232,164,1134,669,133,595],
217:[250,-83,1251,146,1151,669,103,598],
218:[214,-77,1258,131,1164,669,88,601],
219:[191,-70,1262,118,1172,669,75,604],
220:[169,-64,1265,106,1184,668,64,605],
221:[153,-58,1267,97,1190,668,57,609],
222:[138,-52,1267,87,1196,666,49,610],
224:[116,-38,1266,68,1203,665,45,613],
226:[103,-29,1265,56,1208,663,43,616],
228:[94,-21,1260,44,1211,660,42,619],
230:[87,-15,1253,35,1213,656,42,621],
232:[84,-8,1243,30,1212,653,43,623],
235:[84,0,1227,22,1205,647,45,625],
237:[89,10,1208,24,1196,640,52,624],
240:[101,21,1179,27,1177,628,73,619],
242:[110,30,1162,34,1161,620,86,614],
245:[122,40,1146,43,1146,611,105,607],
248:[131,47,1133,49,1134,605,119,602],
251:[138,53,1125,54,1125,600,129,599],
256:[146,59,1115,60,1116,596,141,596],
262:[152,63,1108,64,1109,593,149,593],
270:[156,66,1103,66,1103,591,154,591],
282:[157,67,1101,67,1102,591,156,591],
296:[156,66,1101,66,1102,591,155,591],
301:[152,65,1106,65,1106,595,152,595],
306:[141,60,1123,60,1123,604,141,604],
308:[130,55,1135,55,1135,612,130,612],
310:[116,48,1153,48,1153,622,116,622],
312:[94,40,1178,40,1178,640,94,640],
314:[64,29,1211,29,1211,660,64,660],
316:[39,18,1241,18,1241,682,39,682],
318:[21,11,1260,11,1260,698,21,698],
320:[9,6,1272,6,1272,710,9,710],
322:[3,2,1278,2,1278,716,3,716],
324:[0,0,1280,0,1280,720,0,720]}
# Independent rotoscope guides for head, wings, hem and tail.
pose={
208:[652,27,615,381,307,793,348,415,761,748],
209:[652,30,615,389,308,825,344,432,770,766],
210:[653,30,615,388,310,841,338,434,778,775],
212:[665,34,615,386,310,870,334,437,790,806],
215:[674,38,615,390,310,912,321,441,835,855],
219:[678,38,615,394,292,950,296,440,870,904],
224:[678,38,615,398,270,967,276,440,898,941],
230:[676,38,615,399,251,955,251,440,904,958],
235:[670,57,601,407,249,929,242,445,886,937],
237:[661,79,583,415,256,901,251,454,863,903],
240:[650,124,551,443,271,864,272,477,817,854],
242:[644,154,543,455,281,839,285,483,792,831],
245:[638,182,534,469,301,812,305,500,770,799],
248:[634,204,531,479,318,792,318,511,748,772],
251:[631,220,529,486,335,778,335,520,734,755],
255:[629,232,528,495,345,765,350,534,723,737],
260:[628,236,526,502,353,757,354,541,719,724],
266:[627,239,525,506,357,754,356,545,718,716],
276:[627,240,524,509,360,751,360,548,717,713],
296:[627,240,524,509,360,751,360,548,717,713]}
def subject(i,f):
 x,t,b,l,ly,r,ry,sl,sr,tail=lerp(pose,i)
 s=(b-t)/577.
 m=np.zeros((720,1280),np.uint8)
 def poly(coords):
  cv.fillPoly(m,[np.rint(coords).astype('int32')],255,lineType=cv.LINE_AA)
 def loc(xx,yy):return x+(xx-678)*s,t+(yy-38)*s
 def body(coords):poly([loc(xx,yy)for xx,yy in coords])
 body([(644,38),(652,45),(654,61),(669,55),(676,42),(690,42),(688,56),(702,62),(705,45),(716,37),(715,54),(726,72),(722,86),(737,111),(725,111),(741,144),(769,178),(737,186),(766,223),(799,240),(811,263),(842,278),(864,292),(850,298),(828,291),(811,281),(821,335),(808,369),(743,412),(623,395),(538,345),(542,315),(528,290),(506,297),(501,286),(542,263),(558,238),(594,216),(615,187),(575,187),(607,159),(631,114),(615,115),(633,97),(636,84),(630,70),(644,52)])
 for sign,tip,ty in [(-1,l,ly),(1,r,ry)]:
  span=abs(x-tip)
  def wing(u,v):return x+sign*span*u, t+s*(v-38)+(ty-t-s*(270-38))*u**2
  coords=[(.13,168),(.29,185),(.37,178),(.43,155),(.43,133),(.395,123),(.44,124),(.61,139),(.74,157),(.86,186),(.95,224),(1,270),(.96,244),(.9,228),(.83,218),(.77,216),(.735,232),(.705,222),(.655,215),(.6,216),(.555,230),(.527,216),(.48,210),(.43,218),(.4,227),(.35,218),(.18,222)]
  poly([wing(u,v) for u,v in coords])
 def skirt(u,v):
  px=x+(sr-x if u>=0 else x-sl)*u
  return px,t+s*(v-38)
 poly([skirt(u,v) for u,v in [(-.43,267),(-.58,335),(-.64,355),(-.93,379),(-1,401),(-.965,431),(-.86,452),(-.72,472),(-.64,484),(-.91,536),(-.89,551),(-.56,556),(-.34,535),(-.11,529),(-.09,581),(0,615),(.058,595),(.081,531),(.3,554),(.62,558),(.9,540),(.77,485),(.89,455),(1,419),(.84,383),(.61,332),(.43,267)]])
 if tail>sr-6:
  poly([skirt(.5,431),skirt(.85,470),(tail-24*s,t+s*473),(tail,t+s*463),(tail-13*s,t+s*504),(tail-52*s,t+s*529),skirt(.55,546)])
 y0=max(0,int(t)-7);y1=int(b)+8;x0=int(l)-8;x1=int(r)+12
 crop=f[y0:y1,x0:x1].astype('float32')
 yy,xx=np.ogrid[y0:y1,x0:x1]
 g=cv.cvtColor(crop.astype(np.float32),cv.COLOR_BGR2GRAY)
 # Reject neutral video text crossing the face, project list and old input arrow.
 edit=(g<88)|((g<146)&(abs(xx-x)>100*s)&(i<219))|((g<148)&(yy<t+34*s)&(i>=238))
 if 208<=i<=220:
  edit|=(yy>443)&(xx<np.interp(i,[208,213,215,217,220],[801,691,608,553,510]))&(g<212)&(abs(xx-x)>40*s)
  edit|=(yy>443)&(yy<558)&(np.abs(crop[:,:,0]-crop[:,:,2])<13)&(g<194)
  if i<215:
   edit|=(yy<245)&(xx<np.interp(i,[208,211,212,213,214],[815,675,612,535,485]))&(g<178)&(abs(xx-x)>50*s)
   edit|=(yy<125)&(yy>0)&(abs(xx-x)>42*s)&(g<172)
 if i>=237:edit|=(yy<225)&(abs(xx-x)>32*s)&(g<146)
 if i>=239:edit|=(yy<225)&(g<116)
 edit&=(m[y0:y1,x0:x1]>0)
 if np.any(edit):crop=cv.inpaint(crop.astype('uint8'),cv.dilate(edit.astype('uint8'),np.ones((3,3),np.uint8)),4,cv.INPAINT_TELEA).astype('float32')
 # Compensate the translucent input panel and interpolate across its upper rule.
 y,mul=lerp({208:[405,.39],212:[457,.22],215:[469,.139],216:[474,.121],220:[481,.086],224:[483,.059],227:[484,.048],230:[485,.04],235:[483,.025],237:[481,.021],240:[477,.01],242:[474,.006],245:[472,.004],251:[470,0],260:[469,0],276:[468,0]},i)
 delta=yy-(y+(xx-640)*mul)
 right=np.interp(i,[208,214,219,224,235,240,245,260],[935,904,878,864,837,824,815,805])
 correction=np.clip((delta-1)/5,0,1)*np.clip((right-xx)/12,0,1)*np.clip((y+87-yy)/10,0,1)
 crop=np.clip(crop+(crop-240)*correction[:,:,None]*1.02,105,255)
 if i>=215:
  border=((abs(delta)<3.0)&(xx<right+2)&(m[y0:y1,x0:x1]>0)).astype('uint8')
  crop=cv.inpaint(crop.astype('uint8'),border,4,cv.INPAINT_NS).astype('float32')
 if i<222:
  soften=np.clip((222-i)/5,0,1)*np.maximum((yy>440)&((xx<x-38)|(i<215)),((yy<232)&(xx<x-65))*(i<=214))
  crop=crop+(cv.GaussianBlur(crop,(0,0),5)-crop)*soften[:,:,None]
 g=cv.cvtColor(crop.astype(np.float32),cv.COLOR_BGR2GRAY)
 # Nearby light grey UI becomes transparent at the edge, retain pale cloth inside.
 v=m[y0:y1,x0:x1]
 d=cv.distanceTransform((v>120).astype('uint8'),cv.DIST_L2,3)
 tone=np.clip((227-g)/20,0,1)
 inside=np.clip((d-1)/(14*s),0,1)
 a=np.clip((d+.6)/2,0,1)*np.maximum(tone,inside)
 a*=np.where(d>0,1.,0.)
 a=cv.GaussianBlur(a,(0,0),.8)
 a*=1-.32*np.clip((delta+24)/62,0,1)*np.clip((abs(xx-x)-14*s)/(55*s),0,1)
 # Restore contrast lost behind the glass. Remove the straight input field edge.
 if i>=220:
  k=np.clip((yy-458)/16,0,1)*np.clip((i-219)/15,0,1)
  lines=cv.morphologyEx(g,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_RECT,(1,5)))-g
  crop+=np.clip(lines,0,18)[:,:,None]*k[:,:,None]
 crop=230+(crop-230)*np.interp(i,[208,213,222,241,250,265],[1.0,1.4,1.08,1.14,1.36,1.53])
 f[y0:y1,x0:x1]=np.clip(crop,0,255)
 m[:]=0;m[y0:y1,x0:x1]=np.uint8(a*255)
 # The painted send button crosses the trailing hem for a few frames.
 if 210<=i<=251:
  ax,ay=lerp({210:[911,582],215:[875,568],218:[858,564],222:[834,561],226:[818,560],230:[808,558],235:[801,553],240:[792,541],245:[783,532],251:[778,528]},i)
  cv.ellipse(m,(int(ax),int(ay)),(20,20),0,0,360,0,-1,cv.LINE_AA)
  m=cv.GaussianBlur(m,(3,3),.6)
 return m
def make(i, f):
 q=lerp(panel,i).reshape(4,2)
 original=f.copy()
 if i<=302:
  sub=subject(min(296,i),f)
  if i==231:
   # This is the decoded artwork, never a screenshot of the client.
   x,y,w,h=cv.boundingRect(sub)
   color=np.uint8(np.clip((f[y:y+h,x:x+w].astype(float)-220)*1.65+[253,219,222],18,255))
   overlay=np.dstack((color,sub[y:y+h,x:x+w]))
   if not cv.imwrite(str(app/'DragonMark.png'),overlay):
    raise IOError('Cannot write DragonMark.png')
  if i>=297:
   sub=np.uint8(sub*np.clip((302-i)/6,0,1))
 else:sub=np.zeros((720,1280),np.uint8)
 hole=np.zeros_like(sub)
 cv.fillConvexPoly(hole,np.rint(q).astype(np.int32),255,lineType=cv.LINE_AA)
 f[hole==0]=original[hole==0]
 if 208<=i<=215:
  # No original text may survive where the rotating title and sidebar cross the wings.
  if i<212:sub[:247,:]=np.uint8(sub[:247,:]*.66)
  if i==211 or i==212:sub[135:232,430:609]=0
  if i==213:sub[130:225,391:501]=0
  if i==214:sub[129:229,325:461]=0
  if i<=215:sub[441:569,:]=np.uint8(sub[441:569,:]*.55)
 if i<324:
  hole=cv.GaussianBlur(hole,(5,5),.9)
  rim=cv.polylines(np.zeros_like(sub),[np.rint(q).astype(np.int32)],True,255,2,cv.LINE_AA)
  rim=cv.GaussianBlur(rim,(0,0),1.2)
  f[rim>65]=(245,205,189)
 alpha=np.maximum(255-hole,sub)
 if 208<=i<=302:
  # A soft ivory backlight isolates the light dress over busy live chats.
  k=np.interp(i,[208,213,218,220,240,253,297,302],[.97,.83,.38,.15,.06,.025,.025,0])
  x,t,b,*_=lerp(pose,i)
  Y,X=np.ogrid[:720,:1280]
  halo=np.exp(-((Y-(b+t)*.5)/((b-t)*.56))**2-((X-x)/((b-t)*.48))**2)*.59
  a=(k+(1-k)*halo)*hole/255
  A=alpha.astype('float32')/255
  add=(1-A)*a
  f=np.uint8(np.clip((f*A[:,:,None]+np.array([251,242,241])*add[:,:,None])/np.maximum((A+add)[:,:,None],.001),0,255))
  alpha=np.uint8((A+add)*255)
 if i>=296 and i<=318:
  # Retain the radial flash, without compositing the source UI lettering.
  Y,X=np.ogrid[:720,:1280]
  rad=np.sqrt((Y-325.)**2+(X-630.)**2)
  radius=np.interp(i,[296,297,299,301,303,306,309,312,316,318],[1,34,88,141,192,290,420,525,675,805])
  band=np.exp(-((rad-radius)/max(17,radius*.22))**2)
  a=(band*.74+np.exp(-(rad/(radius*.68+1))**2)*.65*np.clip((310-i)/6,0,1))*hole/255
  a*=np.clip((319-i)/6,0,1)
  A=alpha.astype('float32')/255*(1-a)
  alpha=A+a
  c=np.array([245,196,181])+np.array([10,57,72])*(1-band[:,:,None])
  f=np.uint8(np.clip((f*A[:,:,None]+c*a[:,:,None])/np.maximum(alpha[:,:,None],.001),0,255));alpha=np.uint8(alpha*255)
 f[alpha==0]=0
 img=cv.merge((*cv.split(f),alpha))

 if not cv.imwrite(dest+'/%03d.png'%i,img,[cv.IMWRITE_PNG_COMPRESSION,2]):
  raise IOError('Cannot write frame %d' % i)

if __name__=='__main__':
 video=app/'media/startup.mp4'
 if hashlib.sha256(video.read_bytes()).hexdigest() != 'a322c9947e6486c887cdc0ba913bbe57476b230abf45d85d95d86bce3898cfcd':
  raise ValueError('Live background requires the bundled startup.mp4')
 cap=cv.VideoCapture(str(video))
 with ThreadPoolExecutor(4) as pool:
  tasks=[]
  for i in range(324):
   ok, frame=cap.read()
   if not ok: raise IOError('Cannot decode frame %d' % i)
   if i>=208:
    tasks.append(pool.submit(make,i,cv.resize(frame,(1280,720),interpolation=cv.INTER_AREA)))
    if len(tasks)>=8: tasks.pop(0).result()
  for task in tasks: task.result()
 cap.release()
 with open(dest+'/corners.txt','w') as out:
  for i in range(208,325):out.write(' '.join(str(round(v)) for v in lerp(panel,i))+'\n')
