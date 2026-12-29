import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
o=Path(sys.argv[1])/"r3"; A=Path("library/assets")
I=lambda m:Image.fromarray((m*255).astype("uint8")); N=lambda i:np.asarray(i)>127
def grow(m,k): return N(I(m).filter(ImageFilter.MaxFilter(2*k+1)))
def shrink(m,k): return N(I(m).filter(ImageFilter.MinFilter(2*k+1)))
def comp(m,seed):
    i=I(m).copy(); ImageDraw.floodfill(i,seed,77); return np.asarray(i)==77
def holes(m):
    p=np.pad(m,1); i=I(~p).copy(); ImageDraw.floodfill(i,(0,0),77); return ~(np.asarray(i)==77)[1:-1,1:-1]
def cut(name,f,box,seed,dark=80,skin=True,close=4,cuty=None,reach=16,erase=(),skinbox=None,crayon=None):
    im=Image.open(A/f"{f}.png").convert("RGB").crop(box); a=np.asarray(im).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    d=a.max(2)<dark
    if cuty: d[cuty:]&=False
    core=comp(grow(d,close),seed)&grow(d,1)
    if skin:
        s=(r>165)&(g<135)&(r-g>70)&(b<120)
        if cuty: s[cuty:]&=False
        if skinbox:
            k=np.zeros_like(s)
            for q in skinbox: k[q[1]:q[3],q[0]:q[2]]=True
            s&=k
        near=grow(core,reach)&s; core=core|comp_all(s,near)
    m=holes(shrink(grow(core,close),close))
    if skin: m&=~((r-g>45)&(r<150)&(r>85)&(g<48))
    if crayon: q=crayon; k=np.zeros_like(m); k[q[1]:q[3],q[0]:q[2]]=True; m|=k&(r-g>45)&(r>70)
    for q in erase: m[q[1]:q[3],q[0]:q[2]]=False
    al=I(m).filter(ImageFilter.GaussianBlur(.9)); im.putalpha(al); im=im.crop(al.point(lambda v:255 if v>90 else 0).getbbox()); im.save(o/f"{name}.png"); print(name,im.size)
def comp_all(s,near):
    k=near
    for _ in range(14): k=grow(k,3)&s
    return k
cut("sit","figure-sits-on-circle",(380,180,800,900),(170,560),skinbox=[(110,280,215,370),(200,520,260,580),(20,610,70,660)],erase=[(0,640,75,720),(75,632,280,720),(280,648,420,720)][1:])
cut("stand","figure-at-the-gap",(380,200,760,860),(180,350),skinbox=[(170,90,235,170),(0,230,50,280),(240,270,300,310)],erase=[(0,566,380,660)])
cut("arms","figure-red-sun",(180,560,900,1900),(360,900),dark=62,skinbox=[(20,250,140,350),(590,250,700,350)])
cut("hand","hand-draws-circle",(200,380,1080,1150),(790,500),skin=False,close=3)
cut("umb","alone-between-lit-windows",(540,420,910,1020),(190,350),close=5,erase=[(346,60,370,600),(354,0,370,80)])
s=Image.new("RGB",(1980,900),"#EBE8E0")
for i,n in enumerate(["sit","stand","arms","hand","phone","umb"]):
    im=Image.open(o/f"{n}.png"); im.thumbnail((325,860)); s.paste(im,(i*330,0),im)
s.save(o/"cuts.jpg")
