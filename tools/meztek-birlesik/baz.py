import sys,base64; sys.argv=['x','insa']; sys.path.insert(0,'/home/claude/film'); import os; os.chdir('/home/claude/film')
import cek3d as c
from playwright.sync_api import sync_playwright
J=open('/home/claude/d3/v/film3d.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=c.ac(b,1920,1080,1)
    # goz: k ile kucuk yaricap = ic mekan kamerasi
    Y=.55+4*3.05
    K=dict(salon_a=dict(P=.70,k=[[1.7,Y+1.30,2.4],155,0,4.1],fov=52,g=.25), salon_b=dict(P=.70,k=[[1.9,Y+1.30,4.2],22,0,3.9],fov=52,g=.25), mutfak=dict(P=.70,k=[[5.9,Y+1.35,2.0],165,0,4.0],fov=52,g=.25), dis_a=dict(k=[[-4,13.6,8.7],-32,.6,84],fov=33,g=.42), dis_b=dict(k=[[-6,14.8,8.7],-26,1.2,62],fov=36,g=.1))
    for n,o in K.items(): u,_=pg.evaluate('o=>__f(o)',o); open(f'/home/claude/mal/{n}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
