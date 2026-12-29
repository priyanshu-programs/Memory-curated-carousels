"""cut the new poses out of their flat green and save them trimmed"""
import sys
from pathlib import Path
from PIL import Image,ImageFilter
import numpy as np
D=Path(sys.argv[1]); O=Path("D:/carousel-kit-work/library/assets/figures"); sheet=[]
for n in sys.argv[2:]:
    m=Image.open(D/f"{n}.png").convert("RGBA"); a=np.asarray(m,float).copy(); r,g,b,al=[a[...,i] for i in range(4)]
    d=g-np.maximum(r,b); al2=np.clip(1-(d-5)/45,0,1)*(al/255)
    g2=np.minimum(g,np.maximum(r,b)); a[...,1]=g2; a[...,3]=al2*255
    out=Image.fromarray(a.astype("uint8"),"RGBA"); A=np.asarray(out.getchannel("A"))
    from PIL import ImageOps
    # drop loose specks far from the figure
    k=Image.fromarray(((A>120)*255).astype("uint8")).filter(ImageFilter.MaxFilter(9)); bb=k.getbbox(); out=out.crop(bb); out.save(O/f"{n}.png"); print(n,m.size,"->",out.size,"green left",int(((d>40)&(al2>.5)).sum()),"bg alpha",round(float((A>250).mean()),3)); sheet.append((n,out))
s=Image.new("RGB",(2100,(len(sheet)+5)//6*560),"#EBE8E0")
for i,(n,m) in enumerate(sheet): q=m.copy(); q.thumbnail((330,520)); s.paste(q,(i%6*350+10,i//6*560+540-q.height),q)
s.save(D/"poses.jpg",quality=88)
