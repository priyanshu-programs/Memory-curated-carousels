import sys
from pathlib import Path
from PIL import Image,ImageFilter,ImageOps,ImageChops
import numpy as np
S=Path("D:/carousel-kit-work/brand/assets/site"); hx=lambda c:tuple(int(c[i:i+2],16) for i in (1,3,5))
def load(n):
    m=Image.open(S/f"{n}.webp").convert("RGBA"); return m.crop(m.getchannel("A").point(lambda v:255*(v>40)).getbbox())
def ink(n,h,cuts=(.34,.62),cols=("#181310","#8d857a","#F4EFE4"),soft=1.0):
    """drawn piece as solid ink in three flat tones: no dots, sharp at any size"""
    m=load(n) if isinstance(n,str) else n; W=round(m.width*h/m.height); s=2; m=m.resize((W*s,h*s),Image.LANCZOS)
    g=np.asarray(m.convert("L").filter(ImageFilter.GaussianBlur(2.2*s*soft)),float); a=np.asarray(m.getchannel("A").filter(ImageFilter.GaussianBlur(2*s)),float)
    k=a>128; lo,hi=np.percentile(g[k],(2,98)); g=(g-lo)/(hi-lo); o=np.zeros((*g.shape,4),np.uint8); o[...,:3]=hx(cols[0]); o[g>cuts[0],:3]=hx(cols[1]); o[g>cuts[1],:3]=hx(cols[2]); o[...,3]=k*255
    return Image.fromarray(o,"RGBA").resize((W,h),Image.LANCZOS)
def big(n,h):
    m=load(n); return m.resize((round(m.width*h/m.height),h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,120,2))
def grow(a,r,wob=3,seed=1):
    a=a.filter(ImageFilter.GaussianBlur(r*.7)); rng=np.random.default_rng(seed); n=Image.fromarray((rng.random((max(2,a.height//45),max(2,a.width//45)))*255).astype("uint8")).resize(a.size,Image.BICUBIC)
    v=np.asarray(a,float)/255; t=.075+.07*(np.asarray(n,float)/255); return Image.fromarray(((v>t)*255).astype("uint8")).filter(ImageFilter.GaussianBlur(.8))
def sticker(m,edge=16,col="#F4EFE4",off=None,offcol="#6E1C2E",shadow=None,rot=0,sop=110):
    """thick pale edge, second colour edge moved aside, hard shadow"""
    if rot: m=m.rotate(rot,Image.BICUBIC,expand=True)
    p=edge*3+max([abs(v) for v in (off or (0,0))+(shadow or (0,0))]); c=Image.new("RGBA",(m.width+2*p,m.height+2*p)); c.paste(m,(p,p),m); A=c.getchannel("A"); E=grow(A,edge) if edge else A
    o=Image.new("RGBA",c.size)
    def lay(al,cl,d=(0,0),op=255):
        L=Image.new("RGBA",c.size,(*hx(cl),0)); L.putalpha(ImageChops.offset(al,*d).point(lambda v:v*op//255)); o.alpha_composite(L)
    if shadow: lay(E,"#181310",shadow,sop)
    if off: lay(E,offcol,off)
    if edge: lay(E,col)
    o.alpha_composite(c); return o
if __name__=="__main__":
    out=Image.new("RGB",(2000,1100),"#B25A29"); x=20
    for m in (sticker(ink("knight-wine-lg",800),18,off=(26,14),rot=-10),sticker(ink("king-dark",640),14,rot=12),sticker(ink("queen-light",640),0,shadow=(40,50),rot=35),sticker(ink("clock",420),14)): out.paste(m,(x,60),m); x+=m.width-60
    out.save(sys.argv[1])
