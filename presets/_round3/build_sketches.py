import sys
from pathlib import Path
from PIL import Image,ImageOps
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
K=Path("D:/carousel-kit-work"); O=Path(sys.argv[1]); only=sys.argv[2:]; F=(K/"brand/assets/fonts").as_uri(); G=(K/"library/assets/figures"); S=K/"brand/assets/site"; B=K/"brand/assets"
BO,WI,IN,CR,CA="#EBE8E0","#6E1C2E","#181310","#F4EFE4","#FDFBF5"
h=Image.open(S/"hand-plot.webp").convert("RGBA"); l=ImageOps.autocontrast(h.convert("L")); c=Image.new("RGBA",h.size,CR); c.putalpha(Image.composite(ImageOps.invert(l),Image.new("L",h.size,0),h.getchannel("A"))); c.save(O/"plotcream.png")
def crop(f,b,n): Image.open(B/f).convert("RGB").crop((b[0],b[1],b[0]+b[2],b[1]+b[3])).resize((b[2]*2,b[3]*2),Image.LANCZOS).save(O/n)
crop("brand-grid.jpg",(5,647,350,310),"tel.png"); crop("moodboard.jpg",(2,4,254,308),"chess.png")
def im(p,x,y,w=None,h=None,e=""):
    W,H=Image.open(p).size; w=w or h*W/H; h=h or w*H/W
    return f"<img src='{Path(p).as_uri()}' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{e}'>"
fig=lambda n,*a,**k: im(G/f"{n}.png",*a,**k)
def t(x,y,w,s,txt,col=IN,f="C",lh=None,e=""): return f"<div class='{f}' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{col};{f'line-height:{lh};' if lh else ''}{e}'>{txt}</div>"
def sh(x,y,w,o=.32): return f"<div style='position:absolute;left:{x-w/2}px;top:{y-w*.055}px;width:{w}px;height:{w*.11}px;background:radial-gradient(#181310,#0000 68%);opacity:{o}'></div>"
def svg(b,e=""): return f"<svg width='1080' height='1350' style='position:absolute;left:0;top:0;overflow:visible;{e}'>{b}</svg>"
def line(d,w=22): return svg(f"<path d='{d}' fill='none' stroke='{WI}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' filter='url(#wax)'/>")
def sheet(d,col,sx=8,sy=16,blur=16): return svg(f"<path d='{d}' fill='#181310' opacity='.42' transform='translate({sx} {sy})' style='filter:blur({blur}px)'/><path d='{d}' fill='{col}' filter='url(#edge)'/><path d='{d}' fill='none' stroke='#fff' stroke-opacity='.28' stroke-width='3' filter='url(#edge)'/>")
import random
def torn(x,y,w,h,side,seed=3,amp=9,step=13):
    r=random.Random(seed); P=[(x,y),(x+w,y)]
    if side=="r": P=[(x,y)]+[(x+w+r.uniform(-amp,amp)*(1.4 if i%4==0 else 1),y+i*step) for i in range(int(h/step)+1)]+[(x,y+h)]
    else: P=[(x,y),(x+w,y)]+[(x+w-i*step,y+h+r.uniform(-amp,amp)*(1.4 if i%4==0 else 1)) for i in range(int(w/step)+1)]
    return "M"+"L".join(f"{a:.0f} {b:.0f}" for a,b in P)+"Z"
def photo(n,x,y,w,h,rot,clip=False):
    c="<div style='position:absolute;left:50%;top:-34px;width:62px;height:58px;margin-left:-31px;background:#181310;clip-path:polygon(22% 0,78% 0,100% 100%,0 100%)'></div>" if clip else ""
    return f"<div style='position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:#fff;padding:12px;box-sizing:border-box;box-shadow:5px 12px 26px #1813106b'><img src='{(O/n).as_uri()}' style='width:100%;height:100%;object-fit:cover;display:block'>{c}</div>"
MS="Message us for a clear report on what works and what does not."
X={}
# K: data-fig = letter span to stand on
X["K1"]=(BO,t(90,100,900,88,"What do they",f="D")+f"<div class=D id=big style='position:absolute;left:-34px;top:570px;font-size:424px;line-height:1;color:{WI};white-space:nowrap;letter-spacing:-.02em'>not<span id=i>ı</span>ce</div>"+f"<div id=fig style='position:absolute'>{fig('sit',0,0,h=300)}</div>"+t(90,1165,420,36,"Look at your business like a stranger.",f="M"),
 "const r=i.getBoundingClientRect(),b=big.getBoundingClientRect();const base=b.top+424*(.5+.29);fig.style.left=(r.left+r.width/2-112)+'px';fig.style.top=(base-424*.475-283)+'px'")
X["K2"]=(BO,f"<div class=D style='position:absolute;left:100px;top:-205px;width:1100px;text-align:center;font-size:1150px;line-height:1.2;color:{WI}'>O</div>"+sh(640,1318,330)+fig("arms",640-124,900,h=424)+t(400,350,500,80,"The photo<br>on <i>top</i>",WI,"D",1.0,"text-align:center")+t(440,535,420,32,"Show your door, your room, or you at work. They do not know your logo yet.",f="M",e="text-align:center")+t(90,1245,200,30,"[ 1 ]",f="T"),"")
X["K3"]=(WI,f"<div class=D style='position:absolute;left:-210px;top:-60px;font-size:1080px;line-height:1.2;color:{CR};transform:rotate(-6deg)'>3</div>"+im(O/"plotcream.png",455,60,w=690)+t(560,640,470,72,"Look as<br>a <i class=g>stranger</i>",CR,"D",1.0)+"".join(t(560,y,60,34,n,CR,"D")+t(612,y-3,400,32,x,CR,"M") for y,n,x in((838,"1","Search your name on a phone you do not use."),(985,"2","Write down the first three things you feel."),(1132,"3","Change the first one this week."))),"")
X["K4"]=(BO,t(90,100,900,100,"Want to know<br>what <i>they</i>",f="D",lh=1.02)+f"<div class=D id=big style='position:absolute;left:-36px;top:395px;font-size:600px;line-height:1;color:{WI};white-space:nowrap;letter-spacing:-.03em'>se<span id=i>e</span>?</div><div id=fig style='position:absolute'>{fig('stand',0,0,h=330)}</div>"+t(90,1140,600,36,MS,f="M"),
 "const r=i.getBoundingClientRect(),b=big.getBoundingClientRect();const base=b.top+600*(.5+.29);fig.style.left=(r.left+r.width/2-92)+'px';fig.style.top=(base-600*.485-326)+'px'")
X["L1"]=(BO,t(90,95,930,140,"Where do you<br><i>lose</i> them?",lh=.98)+line("M-20 905C160 915 380 872 606 862")+line("M850 902C920 898 1000 906 1100 905")+fig("stand",420,436,h=430)+t(90,1160,560,36,"Follow one customer, from the first look to the first hello.",f="M"),"")
X["L2"]=(BO,t(90,95,930,116,"They wrote.<br><i>Nobody</i> said hello.",lh=1.0)+line("M-20 905C30 902 60 860 110 800")+photo("tel.png",90,440,430,392,-2)+line("M330 822C330 930 250 1010 330 1050C420 1090 470 960 400 915C360 890 420 860 520 850C780 825 760 440 1100 420")+t(500,965,500,37,"Send one short reply by itself, day and night. Say that you have the message, and when you will answer.",f="M")+t(90,1240,420,30,"[ AFTER HOURS ]",f="T"),"")
slip=lambda y,r,a,b:f"<div style='position:absolute;left:90px;top:{y}px;width:570px;height:210px;background:{CA};transform:rotate({r}deg);box-shadow:4px 10px 20px #18131040'><div class=C style='position:absolute;left:38px;top:44px;font-size:52px;color:{WI};font-weight:600;white-space:nowrap'>{a}</div><div class=M style='position:absolute;left:38px;top:122px;font-size:31px;color:{IN};white-space:nowrap'>{b}</div></div><div style='position:absolute;left:345px;top:{y-22}px;width:60px;height:46px;background:#181310;clip-path:polygon(22% 0,78% 0,100% 100%,0 100%)'></div>"
X["L3"]=(BO,t(90,90,930,104,"The first hello,<br>in three <i>lines</i>",lh=1.0)+line("M-20 425C120 440 230 492 375 492C520 492 620 470 712 452L1052 448C1070 446 1085 442 1100 440")+sh(880,1050,290)+fig("arms",702,436,h=612)+slip(495,-1,"We have your message.","Now they stop looking for others.")+slip(735,1,"We answer by ten.","Give a time, and keep it.")+slip(975,-1,"Send a photo if you can.","It saves a round of questions."),"")
X["L4"]=(BO,t(90,85,930,124,"Want to know<br>where they <i>stop</i>?",lh=1.0)+line("M-20 440C30 450 40 600 60 700C75 790 110 806 170 803C280 798 380 806 478 800")+fig("hand",462,410,w=622)+fig("sit",165,530,h=290)+t(90,1050,680,38,MS,f="M"),"")
X["M1"]=(BO,sheet("M-20 -20H1100V872C1000 872 900 850 838 806C780 826 650 826 556 806C500 846 380 862 240 856C140 852 60 850 -20 850Z",WI,0,20,20)+svg("<path d='M556 806C564 750 560 700 540 630M838 806C830 750 836 700 858 630' stroke='#181310' stroke-opacity='.35' stroke-width='26' fill='none' style='filter:blur(14px)'/><path d='M574 806C582 750 578 700 560 640M820 806C812 750 816 700 838 640' stroke='#fff' stroke-opacity='.13' stroke-width='16' fill='none' style='filter:blur(9px)'/>")+t(90,95,950,164,"A PRETTY<br>PAGE.",CR,lh=.9,e="letter-spacing:-.02em")+t(90,420,950,132,"An <i class=g>empty</i> shop.",CR)+sh(697,1304,280)+fig("arms",545,780,h=524)+t(90,1180,400,38,"Lift it up and look.",f="M"),"")
X["M2"]=(BO,f"<div class=C style='position:absolute;left:30px;top:1285px;font-size:150px;line-height:1;color:{WI};white-space:nowrap;transform-origin:0 0;transform:rotate(-90deg);letter-spacing:.01em'>THE FIRST LINE</div>"+sheet(torn(290,170,700,340,"b",5),CA)+t(332,296,640,64,"Welcome to our website")+line("M325 338C420 326 520 342 618 330",16)+fig("hand",602,20,w=485)+sheet(torn(290,570,800,280,"b",9),WI)+t(335,628,720,82,"Haircuts near the<br>station, until <i class=g>nine</i>.",CR,lh=1.02)+t(290,925,680,37,"Read your first line aloud. If it fits any other business too, write what you sell, where, and until when.",f="M"),"")
def cd(x,y,n,a,b,s): return sheet(torn(x,y,760,225,"r",s),BO,5,12,12)+t(x+36,y+52,80,104,f"<i>{n}</i>",WI)+t(x+130,y+42,600,58,a,e="font-weight:600")+t(x+130,y+118,600,32,b,f="M")
X["M3"]=(IN,t(90,85,600,116,"Three<br>answers,<br>in <i class=g>order</i>",CR,lh=.95)+cd(90,480,1,"What you do","In words a child would use.",2)+cd(160,735,2,"Who it is for","So the right person stays.",7)+cd(230,990,3,"What to do next","One button: call, book or write.",11)+im(S/"hand-wax.webp",520,112,w=600,e="transform:scaleX(-1);filter:drop-shadow(0 14px 12px #0008);"),"")
lay=lambda y,x0,x1:sheet(f"M{x0} {y+6}Q420 {y-4} {x1} {y+4}Q{x1+16} {y+22} {x1-4} {y+42}Q400 {y+50} {x0+4} {y+44}Q{x0-14} {y+24} {x0} {y+6}Z",WI,4,10,8)
X["M4"]=(BO,t(90,95,930,112,"WANT TO KNOW",e="letter-spacing:-.01em")+t(90,215,930,140,"what <i>they</i> see?",WI)+photo("chess.png",715,455,290,350,4,True)+sh(430,1146,760)+lay(1090,96,770)+lay(1050,110,752)+lay(1010,92,762)+fig("sit",330,656,h=380)+t(90,1185,680,37,MS,f="M"),"")
ff=lambda n,w,f,s="normal":f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url('{F}/{f}')}}"
css=ff("Bo",500,"bodoni-moda-500.ttf")+ff("Bo",500,"bodoni-moda-500i.ttf","italic")+ff("Co",500,"cormorant-garamond-500.ttf")+ff("Co",500,"cormorant-garamond-500i.ttf","italic")+ff("Co",600,"cormorant-garamond-600.ttf")+ff("Ma",400,"manrope-400.ttf")+ff("Ma",600,"manrope-600.ttf")+f"body{{margin:0}}.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}.C{{font:500 1px/1.05 Co;letter-spacing:-.012em}}.D{{font:500 1px/1.05 Bo;letter-spacing:-.02em}}.M{{font:400 1px/1.45 Ma}}.T{{font:600 1px/1 Ma;letter-spacing:.06em}}i{{color:{WI}}}i.g{{color:#E3C9A0}}"
flt="<svg width=0 height=0 style='position:absolute'><filter id=wax x='-20%' y='-60%' width='140%' height='220%'><feTurbulence type='fractalNoise' baseFrequency='.09' numOctaves='3' seed='2' result='n'/><feDisplacementMap in='SourceGraphic' in2='n' scale='13' result='d'/><feTurbulence type='fractalNoise' baseFrequency='.05 .42' numOctaves='2' seed='8'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 5.6' result='g'/><feComposite in='d' in2='g' operator='in'/></filter><filter id=edge><feTurbulence type='fractalNoise' baseFrequency='.04' numOctaves='3' seed='4'/><feDisplacementMap in='SourceGraphic' scale='5'/></filter><filter id=grain><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3' seed='6'/><feColorMatrix values='0 0 0 0 .1 0 0 0 0 .07 0 0 0 0 .06 0 0 0 .55 -.2'/></filter></svg>"
grain="<svg width='1080' height='1350' style='position:absolute;left:0;top:0;mix-blend-mode:multiply;opacity:.55'><rect width='1080' height='1350' filter='url(#grain)'/></svg>"
with sync_playwright() as p:
    b=p.chromium.launch(channel="chromium"); g=b.new_page(viewport={"width":1080,"height":1350})
    for k,(bg,v,js) in X.items():
        if only and k not in only and k[0] not in only: continue
        f=O/f"{k}.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{flt}<div class=s style='background:{bg}'>{v}{grain}</div>",encoding="utf-8"); g.goto(f.as_uri()); g.evaluate("document.fonts.ready")
        if js: g.evaluate(f"()=>{{const i=document.getElementById('i'),big=document.getElementById('big'),fig=document.getElementById('fig');{js}}}")
        g.screenshot(path=str(O/f"{k}.jpg"),type="jpeg",quality=93)
    b.close()
s=Image.new("RGB",(4*500,3*625),"#444")
for r,q in enumerate("KLM"):
    for n in range(4): s.paste(Image.open(O/f"{q}{n+1}.jpg").resize((492,615),Image.LANCZOS),(n*500,r*625))
s.save(O/"view.jpg",quality=90)
