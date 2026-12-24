import sys,base64,os; sys.argv=['x','insa']; sys.path.insert(0,'/home/claude/film'); os.chdir('/home/claude/film')
import cek3d as c, cv2, numpy as np
from playwright.sync_api import sync_playwright
Y=.55+4*3.05; D='/home/claude/mal/p/'
YER=dict(salon=[1.9,Y+1.5,3.3])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=c.ac(b,1200,1200,1)
    for ad,yer in YER.items():
        F={}
        for n,(a,e) in dict(a0=(0,0),a90=(90,0),a180=(180,0),a270=(270,0),ust=(0,-89.99),alt=(0,89.99)).items():
            u,_=pg.evaluate('o=>__f(o)',dict(P=.70,k=[yer,a,e,.001],fov=90,g=.25)); im=cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1); F[n]=im; cv2.imwrite(D+f'{ad}_{n}.jpg',im)
