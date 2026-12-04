import cv2, numpy as np
W,H=1080,1920
def view(im,cx,cy,z,interp=cv2.INTER_LANCZOS4):
    vw=1080/z; vh=vw*1920/1080; x0=float(np.clip(cx-vw/2,0,1080-vw)); y0=float(np.clip(cy-vh/2,0,1920-vh))
    M=np.float32([[1080/vw,0,-x0*1080/vw],[0,1920/vh,-y0*1920/vh]]); return cv2.warpAffine(im,M,(1080,1920),flags=interp,borderMode=cv2.BORDER_REPLICATE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def light():
    t=yy/H; top=np.array([247,245,248],np.float32); bot=np.array([226,222,231],np.float32)   # BGR
    bg=top*(1-t[...,None])+bot*t[...,None]
    r=np.sqrt(((xx-540)/1.0)**2+((yy-820)/1.15)**2); g=np.exp(-(r/620)**2)[...,None]
    lil=np.array([219,125,199],np.float32); bg=bg*(1-0.20*g)+lil*0.20*g
    v=np.sqrt(((xx-540)/700)**2+((yy-960)/1100)**2); bg*= (1-0.06*np.clip(v-0.6,0,1))[...,None]
    return bg
def dark():
    bg=np.zeros((H,W,3),np.float32)+np.array([14,10,11],np.float32)
    r=np.sqrt(((xx-540))**2+((yy-760)/1.2)**2); g=np.exp(-(r/720)**2)[...,None]
    pur=np.array([138,2,118],np.float32); bg=bg+pur*0.55*g
    t=np.clip((yy-1300)/620,0,1)[...,None]; bg=bg*(1-0.35*t)
    return bg
def decont(im,a):
    # the cloth colour behind each edge pixel: the frame where alpha<0.05, filled inward by normalised blur
    m=(a<0.05).astype(np.float32); B=np.zeros_like(im,np.float32)
    num=cv2.GaussianBlur(im.astype(np.float32)*m[...,None],(0,0),25); den=cv2.GaussianBlur(m,(0,0),25)[...,None]+1e-4; B=num/den
    F=(im.astype(np.float32)-(1-a[...,None])*B)/np.maximum(a[...,None],0.05)
    F=np.where(a[...,None]>0.98,im.astype(np.float32),F); return np.clip(F,0,255)
def comp(raw,al,bgf,mode):
    a=al.astype(np.float32)/255; a=np.clip((a-0.04)/0.92,0,1)
    F=decont(raw,a); Fv=view(F,540,900,1.30); av=view(a,540,900,1.30,cv2.INTER_LINEAR)
    bg=bgf()
    if mode=='light':
        M=np.float32([[1,0,-38],[0,1,22]]); sh=cv2.GaussianBlur(cv2.warpAffine(av,M,(1080,1920),borderMode=cv2.BORDER_REPLICATE),(0,0),26)*0.20   # shifted, no wrap-around; bg=bg*(1-sh[...,None])
    else:
        rim=np.clip(av-cv2.GaussianBlur(av,(0,0),6),0,1)*1.4; Fv=Fv+np.array([219,125,199],np.float32)*rim[...,None]*0.35
    out=Fv*av[...,None]+bg*(1-av[...,None]); return np.clip(out,0,255).astype(np.uint8)
R='raw/'; T='matte_test/'
A=[(cv2.imread(R+'IMG_7815/0108.jpg'),cv2.imread(T+'p7815.png',0)),(cv2.imread(R+'IMG_7820/0078.jpg'),cv2.imread(T+'p7820.png',0))]
tiles=[]
for mode,f in (('light',light),('dark',dark)):
    for raw,al in A: tiles.append(comp(raw,al,f,mode))
for i,tl in enumerate(tiles): cv2.imwrite(f'matte_test/c{i}.jpg',tl,[cv2.IMWRITE_JPEG_QUALITY,92])
sm=[cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in tiles]
pad=lambda x: cv2.copyMakeBorder(x,0,0,0,12,cv2.BORDER_CONSTANT,value=(60,60,60))
grid=np.hstack([pad(sm[0]),pad(sm[1]),pad(sm[2]),sm[3]])
cv2.putText(grid,'1  Clean light studio',(20,50),cv2.FONT_HERSHEY_SIMPLEX,1.3,(118,2,138),3,cv2.LINE_AA)
cv2.putText(grid,'2  Dark Nitron studio',(2*552+20,50),cv2.FONT_HERSHEY_SIMPLEX,1.3,(255,255,255),3,cv2.LINE_AA)
cv2.imwrite('/home/user/nitron/deliver-v2/ad-bundle-background-options.jpg',grid,[cv2.IMWRITE_JPEG_QUALITY,90]); print(grid.shape)
