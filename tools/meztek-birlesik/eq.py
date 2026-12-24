import cv2,numpy as np,sys
D='/home/claude/mal/p/'
def eq(ad,W=2752,H=1376,orta=180):
    lon=np.radians(orta+(np.arange(W)+.5)/W*360-180); lat=np.radians(90-(np.arange(H)+.5)/H*180); lo,la=np.meshgrid(lon,lat)
    # s: a=0 yonu, r: a=90 yonu, u: yukari
    s=np.cos(la)*np.cos(lo); r=np.cos(la)*np.sin(lo); u=np.sin(la); o=np.zeros((H,W,3),np.uint8); en=np.maximum(np.maximum(abs(s),abs(r)),abs(u))
    for n,(F,R,U) in dict(a0=(s,r,u),a90=(r,-s,u),a180=(-s,-r,u),a270=(-r,s,u),ust=(u,r,-s),alt=(-u,r,s)).items():
        im=cv2.imread(D+f'{ad}_{n}.jpg'); N=im.shape[0]; m=F>=en-1e-9; f=np.where(m,F,1)
        q=cv2.remap(im,((R/f+1)/2*N-.5).astype(np.float32),((1-U/f)/2*N-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); o[m]=q[m]
    return o
if __name__=='__main__':
    for ad in sys.argv[1:]: o=eq(ad); cv2.imwrite(D+ad+'_eq.jpg',o,[1,95]); cv2.imwrite(D+ad+'_ref.jpg',cv2.resize(o,(1792,1008),interpolation=cv2.INTER_AREA),[1,93])
