import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
SR=44100; D=15.0; N=int(SR*D); t=np.arange(N)/SR; rng=np.random.default_rng(3)
out=np.zeros(N)
def bp(x,lo,hi): b,a=sg.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return sg.lfilter(b,a,x)
def lp(x,f): b,a=sg.butter(2,f/(SR/2)); return sg.lfilter(b,a,x)
def env(a,b,fi=.05,fo=.1):
    e=np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1); return e
def add(x,start,g=1.0):
    i=int(start*SR); n=min(len(x),N-i); out[i:i+n]+=x[:n]*g
# drone
dr=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.4*t+1)+.3*np.sin(2*np.pi*110.3*t))*(0.6+0.4*np.sin(2*np.pi*.2*t))
out+=dr*0.06*np.clip(t/1.5,0,1)*np.clip((15-t)/1.2,0,1)*np.where((t>12.5)&(t<12.62),0,1)
# tuning static + whistle
nz=rng.standard_normal(N)
st=bp(nz,800,6000)*env(0,1.85,.05,.08)*(0.5+0.5*np.abs(np.sin(2*np.pi*3*t)))
f=600+1600*np.clip(t/1.7,0,1)**.7+300*np.sin(2*np.pi*1.3*t); ph=2*np.pi*np.cumsum(f)/SR
out+=st*0.35+np.sin(ph)*0.08*env(.2,1.8,.2,.1)
# kentongan
def tok(g=1.0,dl=1.0):
    n=int(.5*SR); x=np.arange(n)/SR
    s=(np.sin(2*np.pi*520*x)*np.exp(-x/.09)+.5*np.sin(2*np.pi*1180*x)*np.exp(-x/.05)+.25*np.sin(2*np.pi*1870*x)*np.exp(-x/.03))
    s+=bp(rng.standard_normal(n),1500,5000)*np.exp(-x/.006)*.6
    if dl<1: s=lp(s,1800)*1.4
    return s*g
for k,(tt,g) in enumerate([(.25,.7),(.55,.7),(.85,.9)]): add(tok(g),tt)
add(tok(.45,.5),9.4); add(tok(.35,.5),10.1)
for tt in (12.6,12.9,13.2): add(tok(.9),tt)
# studio hum
out+=lp(nz,300)*0.05*env(2.5,7.0,.2,.2)+np.sin(2*np.pi*50*t)*0.012*env(2.5,7,.2,.2)
# phone ring
r=(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(np.sin(2*np.pi*20*t)>0)
out+=bp(r,300,3400)*0.16*(env(5.9,6.45,.02,.03)+env(6.6,7.05,.02,.03))
# penelepon crackle + static
cr=(rng.random(N)<0.002)*rng.standard_normal(N)*3
out+=bp(cr+nz*.25,500,4000)*0.18*env(7.0,9.25,.05,.1)*(0.6+0.4*(np.sin(2*np.pi*.9*t)>0))
# wind + crickets for Nek Ijah
wind=lp(nz,500)*(0.5+0.5*np.sin(2*np.pi*.35*t+1))
out+=wind*0.25*env(9.1,11.0,.2,.15)
cri=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0.3)*(np.sin(2*np.pi*1.7*t)>0)
out+=cri*0.025*env(9.1,11.0,.3,.2)
# Upik stinger + rising static
n=int(1.2*SR); x=np.arange(n)/SR
boom=np.sin(2*np.pi*(60-25*x)*x)*np.exp(-x/.35)+bp(rng.standard_normal(n),200,3000)*np.exp(-x/.08)*.6
add(boom,11.0,.9)
rise=bp(nz,700,7000)*np.clip((t-11.0)/1.5,0,1)**2*env(11.0,12.55,.02,.02)
out+=rise*0.55
# cut flashes whoosh
for c in (2.55,4.95,7.0): add(bp(rng.standard_normal(int(.25*SR)),400,6000)*np.hanning(int(.25*SR)),c-.12,.25)
out=np.clip(out/np.max(np.abs(out))*0.9,-1,1)
wf.write("sfx.wav",SR,(np.stack([out,out],1)*32767).astype(np.int16)); print("ok")
