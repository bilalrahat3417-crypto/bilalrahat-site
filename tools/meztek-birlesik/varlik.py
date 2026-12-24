# Meztek: bilgisayardan gelen PNG'leri sayfanin gorsellerine cevirir
import cv2,glob,os,re,sys
K='/mnt/user-data/uploads/Meztek Insaat/web3d/'; W='/home/claude/bilalrahat-site/dogukent-meztek/img/'; os.makedirs(W+'a',exist_ok=True)
def yaz(f,im,q): cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,q] if f.endswith('webp') else [cv2.IMWRITE_JPEG_QUALITY,q])
kucuk=lambda im,w: cv2.resize(im,(w,round(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA) if im.shape[1]>w else im
n=dict(a=0,h=0,k=0,oda=0)
akis={int(re.findall(r'a_(\d+)',f)[0]) for f in glob.glob(K+'akis/a_*.png')}; net={int(re.findall(r'n_(\d+)',f)[0]) for f in glob.glob(K+'net/n_*.png')}
for f in glob.glob(K+'t1/t_*.png'):
    d=int(re.findall(r't_(\d+)',f)[0]); im=None
    if d not in akis and not os.path.exists(W+'a/a%03d.webp'%d): im=cv2.imread(f); yaz(W+'a/a%03d.webp'%d,kucuk(im,1440),80); n['a']+=1
    if d not in net and not os.path.exists(W+'h%02d.webp'%(d//10)): im=cv2.imread(f) if im is None else im; yaz(W+'h%02d.webp'%(d//10),im,86); n['h']+=1
for d in akis:
    o=W+'a/a%03d.webp'%d; s=K+'akis/a_%03d.png'%d
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(s): yaz(o,cv2.imread(s),80); n['a']+=1
for d in net:
    o=W+'h%02d.webp'%(d//10); s=K+'net/n_%03d.png'%d
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(s): im=cv2.imread(s); yaz(o,im,84); yaz(W+'hk%02d.webp'%(d//10),kucuk(im,1920),84); n['h']+=1
for f in glob.glob(K+'kesit/*.png'):
    ad=os.path.basename(f)[:-4]; o=W+ad+'.webp'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): yaz(o,cv2.imread(f),86); n['k']+=1
for f in glob.glob(K+'oda/*.png'):
    ad=os.path.basename(f)[:-4]; o=W+ad+'.jpg'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): yaz(o,cv2.imread(f),88); n['oda']+=1
print(n,len(glob.glob(W+'a/*.webp')))
