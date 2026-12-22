"""Glasswing. 15 bars, 120 bpm. Rendered stems are deterministic."""
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io.wavfile import write
sr=48000
N=sr*30
rng=np.random.default_rng(213)
synth=np.zeros((2,N));drums=synth.copy();bass=synth.copy()
TAU=np.pi*2
def hz(n):return 440*2**((n-69)/12)
def env(t,a,s,rel):
 return (1-np.exp(-t/a))*np.minimum(1,np.maximum((t[-1]-t)/rel,0))**2*np.exp(-s*t)
def time(d):return np.arange(round(sr*d))/sr
def mix(buf,at,x,g,pan=0):
 n=round(at*sr);m=min(len(x),N-n)
 if m>0:buf[:,n:n+m]+=g*np.sqrt([[.5-.5*pan],[.5+.5*pan]])*x[:m]
def color(x,f,kind='low'):return sosfilt(butter(2,f,kind,fs=sr,output='sos'),x)
def key(at,n,g=.1,p=0,d=1.25):
 t=time(d);w=TAU*t*hz(n)
 s=np.sin(w+1.1*np.sin(2*w)*np.exp(-13*t))+.36*np.sin(w*2.002)*np.exp(-5*t)+.15*np.sin(w*3.993)*np.exp(-12*t)
 mix(synth,at,s*env(t,.003,3.4,.23),g,p)
def chord(at,notes,d,k):
 t=time(d)
 for j,n in enumerate(notes):
  for dir in (-1,1):
   w=TAU*hz(n+dir*.055)*t+.125*np.sin(TAU*.6*t+dir+j)
   x=np.sin(w)+.23*np.sin(2*w)+.085*np.sin(3*w)
   mix(synth,at,x*env(t,.145,.19,.65),k*.042,dir*.68)
def low(at,n,d,g):
 t=time(d);w=TAU*hz(n)*(t+.00075*(1-np.exp(-t*53)))
 x=np.tanh(1.13*np.sin(w)+.52*np.sin(2*w)+.24*np.sin(3*w)+.09*np.sin(4*w))
 mix(bass,at,x*env(t,.009,1.2,min(.11,d/3)),g)
def kick(at,g):
 t=time(.41)
 x=np.sin(TAU*(50*t+2.3*(1-np.exp(-t*52))+.7*(1-np.exp(-t*370))))
 x+=.04*rng.normal(size=len(t))*np.exp(-280*t)
 mix(drums,at,np.tanh(1.6*x)*env(t,.001,10,.12),g)
def rim(at,g):
 t=time(.24);v=rng.normal(size=len(t))
 x=color(color(v,1400,'high'),8400)
 impulse=sum(np.exp(-np.maximum(0,t-q)*112)*(t>=q) for q in (0,.009,.021))
 x=x*(impulse+.42*np.exp(-t*15))+.31*np.sin(192*TAU*t)*np.exp(-28*t)
 mix(drums,at,x*env(t,.001,1,.1),g,.08)
def hat(at,g,d,pan):
 t=time(d);x=color(rng.normal(size=len(t)),7600,'high')
 mix(drums,at,x*env(t,.0012,5/d,.02),g,pan)
# bass, close voicing, syncopated plucks
bars=[
(29,[53,60,64,69,72],[79,81,84,88]),
(31,[55,59,62,69],[83,81,79,74]),
(33,[57,60,64,67,72],[76,84,83,79]),
(29,[53,57,60,64,67],[81,79,76,72]),
(36,[55,60,64,67,74],[76,79,86,84]),
(31,[55,59,62,67,69],[83,81,79,74]),
(33,[57,60,64,67,72],[84,83,79,76]),
(29,[53,57,60,64,67],[81,84,88,86]),
(36,[55,60,64,67,74],[84,79,76,74]),
(28,[52,59,64,67],[76,83,79,76]),
(29,[53,60,64,69,72],[79,81,84,88]),
(33,[57,60,64,67],[84,83,79,76]),
(31,[55,59,62,67,69],[79,74,81,83]),
(29,[53,57,60,64,67],[81,79,76,74]),
(36,[48,55,60,64,67,74],[72,79,84,88])]
kicks=[]
for i,(root,notes,lead) in enumerate(bars):
 a=i*2
 chord(a,notes,2.58 if i!=14 else 2,1 if i!=9 else .6)
 for j,n in enumerate(notes):key(a+j*.014,n,.088,(-.54+.21*j),1.95)
 if i==14:
  low(a,36,1.65,.23);key(a,84,.14);key(a+.021,79,.097,-.36);continue
 times=([0,.5,1,1.5] if i==0 else [0,.375,.75,1.50] if i%2==0 else [0,.625,1,1.375])
 if i==9:times=[0,1]
 if i==13:times=[0,.5,.75,1.5]
 for j,dt in enumerate(times):
  key(a+dt,lead[j],(.131,.070,.10,.085)[j],(-.26,.33,-.15,.17)[j],1.17)
 if i in [2,3,4,5,6,7,10,11,12]:
  for j in range(8):
   key(a+j*.25+.126,notes[(j*3+i)%len(notes)]+12,.043 if j%2 else .031,.45*np.sin(j*1.3),.4)
 if i==9:low(a,root,1.18,.153);continue
 if i in [1,8,13]:
  low(a,root,.89,.21);low(a+1,root,.5,.161);beats=[0,1] if i!=13 else [0,.5]
 else:
  low(a,root,.68,.27);low(a+.75,root+12,.19,.16);low(a+1,root,.31,.265);low(a+1.37,root,.34,.195);low(a+1.75,root+12,.18,.13)
  beats=[0,.5,1,1.5] if i in (0,2,3,4,5,6,7,11,12) else [0,.75,1.5]
 for q in beats:
  kick(a+q,.48 if q==0 else .366);kicks.append(a+q)
 if i not in (1,8,13):
  for j in range(4):
   hat(a+j*.5+.25,.069 if j%2==0 else .045,.164,(-1)**j*.27)
   if i in (3,4,5,6,7,11,12):hat(a+j*.5+.386,.024,.093,.43)
  for h in [.5,1.5]:rim(a+h+.006,.101)
 if i in [3,7,12]:rim(a+1.764,.046)
for ch in range(2):
 t=time(1.5);ir=color(rng.normal(size=len(t)),5600)*env(t,.03,4.9,.12)
 ir=ir/(np.linalg.norm(ir)+1e-9)
 synth[ch]+=fftconvolve(synth[ch],ir)[:N]*.185
lag=int(.375*sr)
synth[:,lag:]+=synth[::-1,:-lag]*.126
for k in kicks:
 t=time(.285);a=round(sr*k)
 synth[:,a:a+len(t)]*=1-.36*np.exp(-13*t)
 bass[:,a:a+len(t)]*=1-.59*np.exp(-19*t)
master=synth+drums+bass
master=np.tanh(master*1.19)
master*=.86/abs(master).max()
master[:,-24000:]*=np.linspace(1,0,24000)
write('assets/music.wav',sr,np.int16(master.T*32767))
print('rms',20*np.log10(np.std(master)))
