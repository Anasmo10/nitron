"""Nitron bundle ad — his voice track: each piece cut in his pauses, 12 ms fades, every piece at the same speech level."""
import numpy as np, subprocess, json, wave
SR=48000; B='/home/user/work/ad1'
SEG=[(0.00,'IMG_7811',0.18,2.78),(2.60,'IMG_7815',0.80,4.95),(6.75,'IMG_7820',1.10,1.92),(7.57,'IMG_7820',2.34,6.45),
     (11.68,'IMG_7826',2.38,7.30),(16.60,'IMG_7811',2.74,4.05),(17.91,'IMG_7812',0.62,2.60)]
T=20.91+0.8; out=np.zeros(int(T*SR))
def load(n,a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',f'{B}/src/{n}.MOV','-ac','1','-ar',str(SR),'-af','highpass=f=80','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(np.float64)
def speech_rms(x):
    h=int(0.02*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); act=e[e>e.max()*0.12]; return np.sqrt((act**2).mean())
for t0,n,a,b in SEG:
    x=load(n,a,b); x=x/speech_rms(x)*0.10; f=int(0.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    i=int(round(t0*SR)); out[i:i+len(x)]+=x
pk=np.abs(out).max(); print('peak',round(pk,3))
out=out/max(pk,1e-9)*0.9
subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le',f'{B}/snd/voice.wav'],input=out.tobytes(),check=True)
print('voice', round(len(out)/SR,2),'s')
