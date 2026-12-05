import cv2, numpy as np, os, sys
def false_holes(a, raw):
    m=(a<0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    hsv=cv2.cvtColor(raw,cv2.COLOR_BGR2HSV); out=[]
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar>2500 or x==0 or y==0 or x+w>=a.shape[1] or y+h>=a.shape[0]: continue   # enclosed and small only
        v=hsv[...,2][lab==i]
        if np.median(v)<150: out.append((i,ar,int(np.median(v))))                     # dark inside: not the white cloth
    return out,lab
if __name__=='__main__':
    for n in sys.argv[1:]:
        d=f'/home/user/work/ad1/cc/{n}'; ks=sorted(int(f[:5]) for f in os.listdir(d)); cnt=0
        for k in ks:
            a=cv2.imread(f'{d}/{k:05d}.png',cv2.IMREAD_UNCHANGED)[...,3].astype(np.float32)/255; raw=cv2.imread(f'/home/user/work/ad1/raw/{n}/{k:04d}.jpg')
            h,_=false_holes(a,raw); cnt+=bool(h)
        print(n,'frames with false holes:',cnt,'of',len(ks),flush=True)
