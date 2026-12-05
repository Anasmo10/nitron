"""Nitron bundle ad v3 — music made in code for this ad (no samples, no third-party track: cleared for paid use).
Client, 5 Dec: «الفيديو يكون فيه ساوند افكت وباك جراوند ساوند مثل ميوزك». The kit's synth bed is 808 + kick: a phone speaker
plays almost none of it, so the client heard no music. This one lives where a phone can play it: a bass with harmonics
(saw, 150–1000 Hz), chord stabs, clap, hats, an arp; four-on-the-floor house at 128 BPM in D minor (Dm–B♭–F–C).
Bar 8 = 15.00 s = «ومع البكج» (the offer): one bar of build before it, then the drop. 20.75 s = the end card: a hit and an outro.
python3 music_ad.py <out.wav>"""
import sys, numpy as np
from scipy.signal import butter, sosfilt
SR=48000; T=25.0; N=int(T*SR); rng=np.random.default_rng(11)
BPM=128; B=60/BPM; S16=B/4; BAR=4*B; DROP=8*BAR; END=20.75
def tt(d): return np.arange(int(d*SR))/SR
def filt(x,k,f,o=2): return sosfilt(butter(o,f,btype=k,fs=SR,output='sos'),x,axis=0)
L=np.zeros(N); R=np.zeros(N)
def at(t,x,g=1.0,pan=0.0):
    i=int(round(t*SR));
    if i>=N: return
    x=x[:N-i]; L[i:i+len(x)]+=x*g*np.sqrt(1-pan)*0.7071*1.4142/1.4142; R[i:i+len(x)]+=x*g*np.sqrt(1+pan)*0.7071
def kick():
    t=tt(0.32); f=48+110*np.exp(-t/0.035); s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.16)
    c=filt(rng.standard_normal(len(t))*np.exp(-t/0.004),'band',[1800,6000])*0.5        # the click a phone hears
    return np.tanh(1.6*(s+c))
def clap():
    t=tt(0.30); e=sum(np.exp(-np.clip(t-d,0,None)/0.008)*(t>=d) for d in (0,0.011,0.022))+0.6*np.exp(-np.clip(t-0.03,0,None)/0.09)*(t>=0.03)
    return filt(rng.standard_normal(len(t))*e,'band',[900,3800])*0.9
def hat(op=False): t=tt(0.20 if op else 0.05); return filt(rng.standard_normal(len(t)),'high',7000)*np.exp(-t/(0.07 if op else 0.014))
def saw(f,t,det=0.0): return 2*((f*2**(det/12)*t+rng.random())%1)-1
def bass(f,d=0.20):
    t=tt(d); x=0.6*saw(f,t)+0.4*saw(2*f,t); env=np.minimum(1,t/0.004)*np.exp(-t/0.11)
    cut=filt(x*env,'low',1100,2); return np.tanh(1.8*cut)
def stab(fs,d=0.26,lp=3200):
    t=tt(d); x=sum(saw(f,t,dt) for f in fs for dt in (-0.10,0,0.10))/(3*len(fs)); env=np.minimum(1,t/0.003)*np.exp(-t/0.10)
    return filt(x*env,'low',lp,2)
def pluck(f,d=0.16): t=tt(d); ph=(f*t)%1; return filt((np.where(ph<0.5,1,-1)*0.6+(2*ph-1)*0.4)*np.exp(-t/0.05),'low',4200)
def pad(fs,d,lp=1600):
    t=tt(d); x=sum(saw(f,t,dt) for f in fs for dt in (-0.08,0.08))/(2*len(fs)); env=np.minimum(1,t/0.4)*np.minimum(1,(d-t)/0.6).clip(0,1)
    return filt(x*env,'low',lp,2)
def crash(d=1.6): t=tt(d); return filt(rng.standard_normal(len(t)),'high',4500)*np.exp(-t/0.55)
def riser(d):
    t=tt(d); x=rng.standard_normal(len(t)); out=np.zeros_like(x); blk=1024
    for i in range(0,len(x),blk):
        f=400*(9000/400)**(i/len(x)); out[i:i+blk]=filt(x[max(0,i-2048):i+blk],'band',[f*0.7,min(f*1.4,20000)])[-len(x[i:i+blk]):]
    return out*(t/d)**2
CH=[[293.66,349.23,440.00],[293.66,349.23,466.16],[261.63,349.23,440.00],[261.63,329.63,392.00]]   # Dm Bb F C
RT=[73.42,58.27,87.31,65.41]
nbars=int(np.ceil(END/BAR))
for b in range(nbars):
    t0=b*BAR; c=b%4; build=(b==7)                       # bar 7 (13.125–15.0): the build into the offer
    if b*BAR>=END-1e-6: break
    for q in range(4):
        tq=t0+q*B
        if tq>=END-0.01: continue
        if not build: at(tq,kick(),0.95)
        if q in (1,3) and not build: at(tq,clap(),0.55,0.1)
        if not build: at(tq+2*S16,hat(True),0.16,0.25)                      # off-beat open hat
        for s in range(4):
            if tq+s*S16<END-0.01: at(tq+s*S16,hat(),0.10+(0.05 if s==2 else 0),-0.2)
        if not build: at(tq+2*S16,bass(RT[c]),0.62)                           # house bass on the off-beat
        if not build and q==0: at(tq,bass(RT[c],0.12),0.40)
    for s in (3,6,11,14):                                                    # syncopated chord stabs
        ts=t0+s*S16
        if ts<END-0.01: at(ts,stab(CH[c],lp=(1200+2600*((ts-t0)/BAR) if build else 3200)),0.42,(-0.3 if s%2 else 0.3))
    if b>=2:                                                                  # the arp from «قطعتين» on
        arp=[f*2 for f in CH[c]]+[CH[c][1]*2]
        for s in range(16):
            ts=t0+s*S16
            if ts<END-0.01 and (s%2==0 or b>=8): at(ts,pluck(arp[s%4]),0.13 if b<8 else 0.17,(-0.5 if s%2 else 0.5))
    at(t0,pad(CH[c],BAR+0.1),0.16)
    if build:
        at(t0,riser(BAR),0.35); [at(t0+s*S16,clap(),0.12+0.4*(s/16)**2,0.0) for s in range(0,16,1 if True else 2)]
at(DROP,crash(),0.35); at(0,crash(1.2),0.20)
# end card: a hit, then the outro (the chord held, soft hats) to the last frame
at(END,kick(),1.0); at(END,crash(2.2),0.40); at(END,bass(RT[0],0.6),0.6)
at(END,pad(CH[0]+[587.33],4.2,lp=2400),0.34)
for s in range(int((T-END-0.5)/S16)):
    at(END+0.47+s*S16*2,hat(),0.07,0.2)
X=np.stack([L,R],1)
# sidechain pump from the kick (the groove breathes; the voice sits in the dips too)
kt=np.zeros(N)
for b in range(nbars):
    if b==7: continue
    for q in range(4):
        tq=b*BAR+q*B
        if tq<END: i=int(tq*SR); n=min(N-i,int(0.3*SR)); kt[i:i+n]=np.maximum(kt[i:i+n],np.exp(-np.arange(n)/SR/0.09))
X=X*(1-0.35*kt)[:,None]
# a small room
ir=rng.standard_normal(int(0.9*SR))*np.exp(-np.arange(int(0.9*SR))/SR/0.22); ir=filt(ir,'low',5000)
from scipy.signal import fftconvolve
X=X+0.10*np.stack([fftconvolve(X[:,0],ir)[:N],fftconvolve(X[:,1],ir[::-1])[:N]],1)/np.abs(ir).sum()*40
X=filt(X,'high',30); X=X/np.abs(X).max()*0.89
fo=int(1.0*SR); X[N-fo:]*=np.linspace(1,0,fo)[:,None]
import subprocess
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(SR),"-ac","2","-i","-",sys.argv[1]],input=(np.clip(X,-1,1)*32767).astype('<i2').tobytes(),check=True)
print("music", sys.argv[1], f"{T}s, drop at {DROP:.3f}s")
