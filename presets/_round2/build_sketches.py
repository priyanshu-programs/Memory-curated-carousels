import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from playwright.sync_api import sync_playwright
K=Path("D:/carousel-kit-work"); A=K/"library/assets"; S=K/"brand/assets/site"; F=(K/"brand/assets/fonts").as_uri(); O=Path(sys.argv[1]); only=sys.argv[2:]
Z={}
def src(f):
    p=(A/(f+".png")) if (A/(f+".png")).exists() else (S/(f+".webp")) if (S/(f+".webp")).exists() else O/(f+".png")
    if f not in Z: Z[f]=(p.as_uri(),Image.open(p).size)
    return Z[f]
def c(f,crop,x,y,w,h=None,e=""):
    u,(W,H)=src(f); sx,sy,sw,sh=crop; h=h or w*sh/sw; kx,ky=w/sw,h/sh
    return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:url('{u}') {-sx*kx}px {-sy*ky}px/{W*kx}px {H*ky}px no-repeat;{e}\"></div>"
def i(f,x,y,w=None,h=None,e=""):  # whole file; x is the centre, y the base
    u,(W,H)=src(f); w=w or h*W/H; h=h or w*H/W
    return f"<img src='{u}' style='position:absolute;left:{x-w/2}px;top:{y-h}px;width:{w}px;height:{h}px;{e}'>"
def t(x,y,w,s,txt,col="#181310",f="B",e=""): return f"<div class='{f}' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{col};{e}'>{txt}</div>"
M="mix-blend-mode:multiply;"; INK="#181310"; CR="#F4EFE4"; PG="#E6D08A"
plum=c("late-night-phone",(1040,0,400,520),0,0,1080,1404); black=c("small-man-lit-door",(0,140,900,900),0,0,1350,1350)
gold=c("proud-with-phone",(0,160,820,580),0,0,1909,1350); olive=c("table-of-people",(840,0,600,530),0,0,1528,1350)
fade=lambda a,b:f"-webkit-mask-image:linear-gradient(#0000 {a}px,#000 {b}px);"
msg="Message us for a clear report."
rough="filter:url(#r);"
def band(y): return f"<div style='position:absolute;left:-20px;right:-20px;top:{y}px;bottom:-20px;background:#181310;{rough}'></div>"
# cut the woman out of the pale paper
w=Image.open(A/"woman-umbrella-face.png").convert("RGB").crop((360,0,1440,1080)); a=np.asarray(w).astype(int)
pale=(a.min(2)>196)&((a.max(2)-a.min(2))<34)
m=Image.fromarray((pale*255).astype("uint8")).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).convert("L"); m=m.point(lambda v:255 if v>127 else 0)
for p in ((5,5),(5,500),(5,1000),(1075,1000),(1075,600),(200,300),(780,500),(860,600),(840,430),(700,330),(600,330),(330,300)):
    if m.getpixel(p)==255: ImageDraw.floodfill(m,p,128)
al=Image.fromarray(((np.asarray(m)!=128)*255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); w.putalpha(al); w.save(O/"woman.png")
board="<div style='position:absolute;left:0;top:760px;width:1080px;height:590px;overflow:hidden;perspective:760px;perspective-origin:50% -10%'>"+c("board",(40,40,920,920),-760,0,2600,2600,"transform-origin:50% 0;transform:rotateX(60deg);")+"<div style='position:absolute;inset:0;background:linear-gradient(#18131099,#0000 34%)'></div></div>"
sky=olive+"<div style='position:absolute;inset:0;background:linear-gradient(#18131066,#18131022)'></div>"
sh=lambda x,y,w:f"<div style='position:absolute;left:{x-w/2}px;top:{y-w*.09}px;width:{w}px;height:{w*.18}px;background:radial-gradient(#181310cc,#0000 70%)'></div>"
def win(x,y,w,h,inner): return f"<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;border:16px solid #F4EFE4;box-sizing:border-box;{rough}'>{inner}</div>"
def blind(h): return win(45,50,990,h,c("ad-a",(0,0,560,200),-10,-10,1000,h))
def hands(cx,cy,r,ln=1): 
    import math
    o=""
    for deg,l,wd in ((331,.5,18*ln),(12,.8,12*ln)): a=math.radians(deg-90); o+=f"<line x1='{cx}' y1='{cy}' x2='{cx+math.cos(a)*r*l}' y2='{cy+math.sin(a)*r*l}' stroke='#181310' stroke-width='{wd}' stroke-linecap='round'/>"
    return f"<svg style='position:absolute;inset:0;{rough}' width='1080' height='1350'>{o}<circle cx='{cx}' cy='{cy}' r='{14*ln}' fill='#181310'/>@@</svg>"
def curve(d): return f"<svg style='position:absolute;inset:0' width='1080' height='1350'><path d='{d}' fill='none' stroke='#A02A44' stroke-width='13' stroke-linecap='round' stroke-dasharray='2 34'/></svg>"
def sign(x,y,w,h,txt,s,sub="",rot=-1.2,ropes=True):
    r="".join(f"<div style='position:absolute;left:{x+q}px;top:-10px;width:10px;height:{y+20}px;background:#B25A29;border:3px solid #181310'></div>" for q in(90,w-100)) if ropes else ""
    return r+f"<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)'><div style='position:absolute;inset:0;overflow:hidden;border:12px solid #181310;{rough}'>{c('ad-a',(0,0,560,200),0,0,w,h)}</div><div style='position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center'><div class=N style='font-size:{s}px;color:{INK}'>{txt}</div><div class=B style='font-size:36px;margin-top:10px;color:{INK}'>{sub}</div></div></div>"
def rope(d): return f"<svg style='position:absolute;inset:0' width='1080' height='1350'><path d='{d}' fill='none' stroke='#181310' stroke-width='26' stroke-linecap='round'/><path d='{d}' fill='none' stroke='#8E2339' stroke-width='17' stroke-linecap='round'/><path d='{d}' fill='none' stroke='#E0A6A0' stroke-width='5' stroke-dasharray='9 15'/></svg>"
abw="alone-between-lit-windows"
clean=c(abw,(560,215,320,185),115,60,862,215)
X={}
X["B1"]=c(abw,(288,0,864,1080),0,0,1080)+clean+c("figure-red-sun",(0,0,1080,400),0,-60,1080,1010,M+"opacity:.55;-webkit-mask-image:linear-gradient(#000 45%,#0000 96%);")+c("proud-with-phone",(0,160,820,580),0,0,1909,1350,M+"-webkit-mask-image:linear-gradient(#000 60%,#0008 100%);")+t(150,92,780,92,"They judged you <i>before</i> they called",e="text-align:center;")
def lens(x,y,r=62): return f"<div style='position:absolute;left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;overflow:hidden'>{c('night-snow-street',(985,290,280,280),0,0,2*r)}<div style='position:absolute;left:18px;top:10px;width:44px;height:16px;border-radius:50%;background:#fff8;transform:rotate(-30deg)'></div></div>"
X["B2"]=plum+c("woman",(0,0,1080,1080),0,0,1080)+lens(480,575)+lens(632,572)+band(1010)+t(90,1075,920,78,"Your sign is the <i class=g>first</i> hello",CR)
cloth=c("table-of-people",(0,990,1440,90),0,1200,1200,76)+c("table-of-people",(0,990,1440,90),-60,1275,1200,76)
X["B3"]=gold+c("two-smile-at-counter",(150,150,1150,930),0,477,1080,873,fade(0,120))+t(90,95,900,88,"Want to know what <i>they</i> see?")+t(90,325,900,40,msg)
row="".join(sh(x,897,190)+i("pawn-light",x,905,h=430) for x in(95,270,445,620,795,970))
X["F1"]=sky+board+row+sh(700,1275,640)+i("knight-wine-lg",700,1312,h=1190)+t(90,95,900,104,"They all look the <i class=g>same</i>.",CR,"H")+t(90,330,520,42,"You don't have to.",CR)
cl=lambda:i("clock",470,1130,w=780)
X["F2"]=sky+board+sh(470,1100,860)+cl()+hands(287,907,130,.8).replace("@@","")+hands(654,907,130,.8).replace("@@","")+curve("M-20 1010C60 560 330 400 640 470")+i("knight-wine-lg",820,660,h=590,e="transform:rotate(14deg);")+t(90,88,900,100,"How <i class=g>fast</i> do you answer?",CR,"H")
X["F3"]=sky+board+i("hand-wax",440,985,w=880)+sh(880,1215,270)+i("knight-wine-lg",880,1235,h=500)+t(90,85,900,100,"Want to know what <i class=g>they</i> see?",CR,"H")+band(1262)+t(90,1284,900,40,msg,CR)
w6=lambda cr,x,y,w=488,h=450:c("six-lit-windows",cr,x,y,w,h)
X["G1"]=black+blind(360)+t(110,118,880,92,"They judged you <i>before</i> they called")+w6((960,22,444,410),45,440)+w6((38,483,444,410),547,440)+w6((498,22,444,410),45,895)+w6((960,483,444,410),547,895)
X["G2"]=c("woman-tired-papers",(428,0,864,1080),0,0,1080)+f"<div style='position:absolute;left:0;top:1085px;width:1080px;height:265px;overflow:hidden'>{black}</div>"+t(90,1110,920,72,"She will answer <i class=g>tomorrow</i>.",CR)+t(90,1222,920,38,"Her customer asks someone else tonight.",CR)
X["G3"]=black+blind(440)+t(110,110,880,92,"Someone answers.<br>You <i>sleep</i>.")+t(110,370,880,40,msg)+w6((38,22,444,410),95,520,890,822)
X["H1"]=gold+c("hand-draws-circle",(0,330,1080,900),0,450,1080,900,M+fade(0,60))+t(90,105,900,118,"What do they<br>see <i>first</i>?",f="H",e="text-align:center;")
X["H2"]=gold+c("wobbly-circle",(150,480,780,780),70,300,940,940,M+"-webkit-mask-image:radial-gradient(#000 66%,#0000 72%);")+hands(565,690,300).replace("@@","".join(f"<line x1='565' y1='392' x2='565' y2='432' stroke='#181310' stroke-width='12' stroke-linecap='round' transform='rotate({d} 565 690)'/>" for d in(30,60,90,270,300,330)))+t(235,815,620,56,"You closed hours ago.<br>A customer <i>hasn't</i>.",f="H",e="text-align:center;")
X["H3"]=gold+c("figure-red-sun",(0,200,1080,1350),0,0,1080,1350,M)+t(240,330,600,86,"Want to know<br>what <i class=g>they</i> see?",CR,"H","text-align:center;")
sofa=lambda f:c(f,(0,0,560,700),0,0,1080)
X["I1"]=sofa("ad-a")+sh(700,1085,230)+i("king-light",690,1105,h=560)+t(90,85,900,120,"A customer<br>is <i>waiting</i>",f="H")+t(90,345,900,40,"11:02 pm. You closed hours ago.")
X["I2"]=sofa("ad-b")+"".join(i(f,x,1105,h=h) for f,x,h in(("pawn-dark",225,440),("bishop-dark",365,520),("pawn-dark",860,440),("rook-dark",705,480),("king-dark",535,590)))+t(90,85,900,108,"A slow answer<br>feels like a <i class=g>no</i>",CR,"H")
X["I3"]=sofa("ad-c")+i("knight-wine-lg",395,1105,h=400,e="transform:scaleX(-1);")+i("queen-light",700,1105,h=540)+t(90,85,900,104,"Want to know<br>what <i class=g>they</i> see?",CR,"H")+t(90,330,900,40,msg,CR)
X["J1"]=plum+c("man-at-wheel",(385,0,1030,1080),0,218,1080,1132,fade(100,360))+rope("M735 575C830 520 950 485 1100 480")+sign(90,66,900,270,"Does it stop<br>when <i>you</i> stop?",112)
X["J2"]=plum+c("late-night-phone",(420,0,864,1080),0,90,1080,1350,fade(200,300)+"")+f"<div style='position:absolute;left:0;top:180px;width:330px;height:450px;overflow:hidden;-webkit-mask-image:radial-gradient(#000 62%,#0000 74%)'>{plum}</div>"+rope("M-20 480C70 470 120 520 170 600C240 780 330 960 470 1060")+rope("M640 1050C800 900 860 600 1100 480")+sign(60,46,960,250,"11:02 pm. The first<br><i>hello</i> goes out.",96)
X["J3"]=c("shopkeeper-in-window",(716,16,694,867),0,0,1080,1350)+rope("M-20 480C60 600 30 800 110 1000")+rope("M1100 480C1010 600 1060 830 985 1000")+sign(70,985,940,310,"Want to know what <i>they</i> see?",80,msg,0,False)
def face(n,w,f,s="normal"): return f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{F}/{f}')}}"
css=face("Co",700,"cormorant-garamond-700.ttf")+face("Co",700,"cormorant-garamond-700i.ttf","italic")+face("Ma",700,"manrope-700.ttf")+face("Ca",600,"caveat-600.ttf")+"body{margin:0;background:#000}.s{position:relative;width:1080px;height:1350px;overflow:hidden;isolation:isolate}.B{font:700 1px/1.14 Ma;letter-spacing:-.015em}.H{font:700 1px/1.02 Co;letter-spacing:-.01em}.N{font:600 1px/.95 Ca}i{color:#6E1C2E}.B i{font-family:Co;font-size:1.16em;letter-spacing:0;line-height:.9}.N i{font-style:normal}i.g{color:#E6D08A}"
flt="<svg width=0 height=0 style='position:absolute'><filter id=r><feTurbulence baseFrequency='.045' numOctaves='2' seed='4'/><feDisplacementMap in='SourceGraphic' scale='9'/></filter></svg>"
with sync_playwright() as p:
    b=p.chromium.launch(channel="chromium"); g=b.new_page(viewport={"width":1080,"height":1350})
    for k,v in X.items():
        if only and k[0] not in only: continue
        h=O/f"{k}.html"; h.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{flt}<div class=s>{v}</div>",encoding="utf-8"); g.goto(h.as_uri()); g.wait_for_timeout(250); g.screenshot(path=str(O/f"{k}.jpg"),type="jpeg",quality=92)
    b.close()
for n,ks in (("1","BFG"),("2","HIJ")):
    s=Image.new("RGB",(3*600,3*750),"#181310")
    for r,k in enumerate(ks):
        for q in(1,2,3): s.paste(Image.open(O/f"{k}{q}.jpg").resize((590,738)),((q-1)*600,r*750))
    s.save(O/f"view{n}.png")
