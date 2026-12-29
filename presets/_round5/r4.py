import sys,math,random
from pathlib import Path
T=Path(__file__).parent; sys.path.insert(0,str(T))
src=(T/"r3.py").read_text(encoding="utf-8"); exec(src[:src.index("X={}")]); tail=src[src.index("ff=lambda"):src.index("with sync_playwright")]; exec(tail)
from fx import *
from PIL import ImageDraw,ImageFont
S=K/"brand/assets/site"; RU,OL="#B25A29","#8A7A2C"; F_=K/"brand/assets/fonts"
MS="Message us for a clear report on what works and what does not."
def put(m,n,cx,cy):
    p=O/f"_{n}.png"; m.save(p); return im(p,cx-m.width/2,cy-m.height/2,w=m.width)
def figst(n,h,edge=10,mir=False,**k):
    m=Image.open(G/f"{n}.png").convert("RGBA"); m=m.resize((round(m.width*h/m.height),h),Image.LANCZOS); m=ImageOps.mirror(m) if mir else m; return sticker(m,edge,**k)
def rot(d,cx,cy,b): return f"<div style='position:absolute;inset:0;transform-origin:{cx}px {cy}px;transform:rotate({d}deg)'>{b}</div>"
def rect(x,y,w,h): return f"M{x} {y}H{x+w}V{y+h}H{x}Z"
def cut(txt,size,col,x,base,n="",e=""): return f"<div class=D id='{n}' style='position:absolute;left:{x}px;top:{base-size*.857}px;font-size:{size}px;line-height:1;white-space:nowrap;color:{col};{e}'>{txt}</div>"
def key(L,col):   # flat key, bow left, centre 0,0
    s=L/400; return f"<g transform='scale({s})' fill='{col}'><path fill-rule='evenodd' d='M-200 0a78 78 0 1 1 150 -26H190Q200 -26 200 -16V60H160V26H132V74H92V26H-50A78 78 0 0 1 -200 0ZM-158 0a36 36 0 1 0 72 0a36 36 0 1 0 -72 0Z'/></g>"
def keyat(L,col,x,y,r,sh=(24,28)): return svg(f"<g transform='translate({x+sh[0]} {y+sh[1]}) rotate({r})' opacity='.5'>{key(L,IN)}</g><g transform='translate({x} {y}) rotate({r})'>{key(L,col)}</g>")
def wline(d,col=WI,w=22,e=""): return svg(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' filter='url(#wax)'/>",e)
def envelope(x,y,w,h,r,q,a):
    fl=f"<path d='M{x} {y}L{x+w/2} {y+h*.0+34}L{x+w} {y}' fill='none' stroke='#181310' stroke-opacity='.0'/>"
    b=sheet(rect(x,y,w,h),CA,0,0,0)+svg(f"<path d='M{x+w-150} {y}L{x+w-60} {y+h/2}L{x+w-150} {y+h}' fill='none' stroke='{IN}' stroke-opacity='0'/><path d='M{x+w} {y}L{x+w-128} {y+h/2}L{x+w} {y+h}Z' fill='{BO}' stroke='{IN}' stroke-opacity='.28' stroke-width='2.5'/>")
    b+=t(x+42,y+48,w-180,58,f"<i>{q}</i>",WI)+t(x+42,y+132,w-175,32,a,f="M",lh=1.35)
    return svg(f"<path d='{rect(x,y,w,h)}' transform='rotate({r} {x+w/2} {y+h/2}) translate(20 24)' fill='{IN}' opacity='.5'/>")+rot(r,x+w/2,y+h/2,b)
X={}; J={}
SIT=lambda cx,seat,h,mir="":fig("sit",cx-.394*h*317/376*.0-.31*h,seat-.945*h,h=h,e=mir)
hx0="left:0"
# ---- K
hh=lambda col,sha="": cut("h",1080,col,0,1230,"H",sha)
J["h"]="const H=document.getElementById('H');const c=document.createElement('canvas').getContext('2d');c.font='500 1080px Bo';const m=c.measureText('h');document.querySelectorAll('#H').forEach(e=>e.style.left=(90+m.actualBoundingBoxLeft)+'px')"
X["K5"]=(BO,svg(f"<path d='{rect(50,50,980,1180)}' fill='{RU}' filter='url(#edge)'/>")+f"<div style='position:absolute;left:0;top:0;width:1030px;height:1230px;overflow:hidden'>{hh(CR,f'text-shadow:16px 0 0 {WI}')}</div>"+SIT(500,730,380)+t(90,82,900,140,"Still waiting<br>for <i class=k>hello</i>.",CR,lh=.95)+t(90,1258,900,34,"A message at night is a person on a chair.",f="M"),J["h"])
arm=lambda y,x1:f"<path d='{rect(300,y,x1-300,14)}' fill='{WI}'/>"
it=lambda y,a,b:t(362,y-150,560,62,a,WI,e="font-weight:600")+t(362,y-70,560,33,b,f="M")
X["K6"]=(BO,t(90,75,930,104,"Three things on<br>the <i>front</i> shelf",lh=.98)+svg(f"<g filter='url(#edge)'><path d='{rect(110,480,205,780)}' fill='{WI}'/><path d='M70 480H330V494H70ZM70 1246H330V1260H70Z' fill='{WI}'/>{arm(480,960)}{arm(863,900)}{arm(1246,960)}</g>")+it(700,"Your hours","Holidays too.").replace("","")+it(863+0,"","")+"".join(())+fig("stand",790,204,h=280),"")
# boards carry a text: hours on board 2, number on board 3, door under the top is empty -> four boards
bd=(480,740,1000,1246)
X["K6"]=(BO,t(90,75,930,104,"Three things on<br>the <i>front</i> shelf",lh=.98)+svg(f"<g filter='url(#edge)'><path d='{rect(110,480,205,780)}' fill='{WI}'/><path d='M64 480H330V494H64ZM64 1246H330V1260H64Z' fill='{WI}'/>{''.join(arm(y,x) for y,x in zip(bd,(960,880,880,960)))}</g>")+it(bd[1]-14,"Your hours","Holidays too.")+it(bd[2]-14,"Your number","One tap, and it rings.")+it(bd[3]-14,"Your door","A photo helps to find it.")+fig("stand",770,204,h=280),"")
def floor(hy,vy,col1,col2,cell=250):
    b=f"<rect x='0' y='{hy}' width='1080' height='{1350-hy}' fill='{col2}'/>"; 
    ys=[hy]; d=26
    while ys[-1]<1350: ys.append(ys[-1]+d); d*=1.5
    px=lambda u,y:540+u*(y-vy)/(1350-vy)
    for r in range(len(ys)-1):
        for c in range(-14,14):
            if (r+c)%2: b+=f"<path d='M{px(c*cell,ys[r]):.1f} {ys[r]:.1f}L{px((c+1)*cell,ys[r]):.1f} {ys[r]:.1f}L{px((c+1)*cell,ys[r+1]):.1f} {ys[r+1]:.1f}L{px(c*cell,ys[r+1]):.1f} {ys[r+1]:.1f}Z' fill='{col1}'/>"
    return svg(b)
X["K7"]=(WI,t(90,72,940,108,"They cannot <i class=g>find</i> you.",CR)+t(90,212,700,35,"Same name, same hours, same number: on the map, on your page, on the door.",CR,"M")+floor(736,470,CR,"#4a1620")+cut("F<span style='display:inline-block;width:175px'></span>ND",480,CR,0,738,"B")+put(sticker(ink("king-light",640),16,shadow=(26,30),rot=-78,sop=150),"king",470,1040)+put(figst("arms",330,10,shadow=(14,10),sop=130),"arms",935,1000),"const B=document.getElementById('B');B.style.left=(540-B.getBoundingClientRect().width/2)+'px'")
X["K8"]=(BO,hh(WI)+t(90,82,950,112,"Somebody said <i>hello</i>.<br>The chair is free.",lh=.98)+t(470,500,545,36,MS,f="M"),J["h"])
# ---- L
clk=Image.open(S/"clock.webp").convert("RGBA").resize((1800,1130),Image.LANCZOS); d=ImageDraw.Draw(clk)
def hand(cx,cy,a,L,w):
    a=math.radians(a); ex,ey=cx+L*math.sin(a),cy-L*math.cos(a); bx,by=cx-30*math.sin(a),cy+30*math.cos(a); nx,ny=math.cos(a)*w/2,math.sin(a)*w/2
    d.polygon([(bx-nx,by-ny),(bx+nx,by+ny),(ex+nx*.5,ey+ny*.5),(ex-nx*.5,ey-ny*.5)],fill="#000")
FC=((484,620),(1310,620)); hand(*FC[0],331,165,44); hand(*FC[0],12,240,30); d.ellipse((484-30,590,514,650),fill="#000")
ck=ink(clk.crop(clk.getchannel("A").point(lambda v:255*(v>40)).getbbox()),740,(.2,.6),(IN,WI,CR),.8)
ckm=sticker(ck,15,off=(20,14),offcol=IN,rot=12); 
spr="M905 742C880 700 950 672 985 716C1022 770 950 838 884 806C806 764 838 640 930 622C1010 606 1040 560 1012 510C985 465 1040 440 1100 448"
X["L5"]=(OL,cut("<i style='color:inherit'>late</i>",860,"#9c8b38",-60,700,"",f"transform:rotate(-8deg)")+put(ckm,"clock",655,840)+wline(spr,CR,40)+wline(spr)+t(90,80,900,150,"You closed.<br>They <i class=k>wrote</i>.",CR,lh=.95)+rot(-3,840,1255,sheet(torn(690,1205,310,96,"r",4,6,10),BO,10,12,0)+t(726,1234,300,40,"[ 11:02 pm ]",f="T")),"")
X["L6"]=(BO,t(90,75,930,104,"Write these <i>three</i><br>answers today",lh=.98)+wline("M-20 470C80 440 180 420 330 440C560 470 860 560 800 690C740 860 260 860 260 1010C260 1120 600 1190 760 1190C900 1190 980 1170 1100 1180")+keyat(300,IN,985,420,-32,(12,14))+envelope(60,345,650,240,-3,"How much is it?","A price to start from.")+envelope(372,635,650,240,2,"Are you open?","Hours for today and tomorrow.")+envelope(70,925,650,240,-2,"Can I come Friday?","One link or number to book."),"")
ld="M-20 1190C160 1190 300 1150 430 1110C540 1076 640 1068 742 1072"; bor=lambda y:380+(1350-y)*700/1100
X["L7"]=(BO,svg(f"<path d='M1090 234L1090 1360L374 1360Z' fill='{IN}'/>")
  +svg(f"<path d='{rect(776,560,234,500)}' fill='{BO}' filter='url(#edge)'/><path d='{rect(800,586,186,205)}M800 826H986V1036H800Z' fill='none' stroke='{IN}' stroke-opacity='.3' stroke-width='4' filter='url(#edge)'/><circle cx='802' cy='812' r='13' fill='{IN}'/>")
  +rot(-4,893,690,sheet(rect(812,655,162,66),CA,4,6,3)+t(812,674,162,32,"MOVED",f="T",e="text-align:center"))
  +wline(ld,WI,22,f"clip-path:polygon(0 0,1080px 0,1080px 250px,380px 1350px,0 1350px)")+wline(ld,CR,22,f"clip-path:polygon(1080px 250px,1080px 1350px,380px 1350px)")
  +put(figst("umb",460,12),"umb",585,852)+t(90,82,950,140,"They came.<br>You had <i>moved</i>.",lh=.95)+t(90,385,560,35,"New address, new hours, new number: change them on the map first, then on the door.",f="M"),"")
X["L8"]=(BO,wline("M-20 1050C200 1046 500 1040 820 1042C900 1042 960 1046 985 1030C1010 1008 975 985 960 1010C948 1036 990 1062 1016 1046")+im(S/"sofa-cream.webp",450,786,w=540)+fig("sit",560,914-.945*300+18,h=300)+im(S/"snail.webp",50,942,w=155,e="transform:scaleX(-1);")+t(90,100,950,122,"Good night.<br>Somebody <i>answers</i>.",lh=.98)+t(90,1140,660,37,MS,f="M"),"")
# ---- M
kn=ink("knight-wine-lg",930); al=kn.getchannel("A")
def patch(cx,cy,w,h,seed,paint,r=0):
    s=random.Random(seed); m=Image.new("L",kn.size,0); n=26; P=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1/max(abs(math.cos(a)),abs(math.sin(a)))**.75; P.append((cx+w/2*k*math.cos(a)*s.uniform(.9,1.05),cy+h/2*k*math.sin(a)*s.uniform(.9,1.05)))
    ImageDraw.Draw(m).polygon(P,fill=255); e=m.filter(ImageFilter.MaxFilter(13)); inn=al
    white=Image.new("RGBA",kn.size,"#FDFBF5"); kn.paste(white,(0,0),ImageChops.multiply(e,inn))
    L=Image.new("RGBA",kn.size,"#FDFBF5"); g=ImageDraw.Draw(L); paint(g); kn.paste(L.rotate(r,Image.BICUBIC,center=(cx,cy),fillcolor="#FDFBF5"),(0,0),ImageChops.multiply(m,inn))
fo=lambda n,s:ImageFont.truetype(str(F_/n),s)
def price(g,x=112,y=212):
    g.text((x+22,y),"PRICE",font=fo("manrope-700.ttf",46),fill=IN)
    for i in range(4): g.line((x-40,y+74+i*40,x+330,y+74+i*40),fill=WI if i==0 else "#8d857a",width=4)
def checks(g):
    for i in range(16):
        for j in range(24): g.rectangle((i*46,j*46,i*46+45,j*46+45),fill=WI if (i+j)%2 else CR)
def form(g):
    for j in range(7):
        for i in range(8): x,y=i*92-20,720+j*56; g.rectangle((x,y,x+34,y+34),outline=IN,width=4); g.line((x+44,y+32,x+80,y+32),fill="#8d857a",width=4)
W,H=kn.size
patch(W*.44,H*.265,W*.52,H*.16,3,price,-14); patch(W*.62,H*.52,W*.5,H*.17,8,checks,12); patch(W*.72,H*.89,W*.5,H*.17,5,form,-4)
X["M5"]=(IN,put(sticker(kn,16,off=(-24,10),offcol=RU,rot=-9),"knight",720,845)+t(90,78,900,134,"Lovely page.<br>Where is<br>the <i class=g>price</i>?",CR,lh=.95)+t(90,1130,260,36,"If they have<br>to ask, some<br>will not.",CR,"M"),"")
li=lambda y,a,b:t(140,y,560,62,a,WI,e="font-weight:600")+t(140,y+76,520,33,b,f="M")
X["M6"]=(BO,sheet("M90 -30H710V1130L90 1130Z",CA,16,14,12)+sheet("M90 1130H710L930 1176L280 1184Z","#ded9cb",10,12,8)+sheet("M280 1184L930 1176L905 1190L917 1201L893 1213L903 1226L880 1240L250 1246Z",CA,12,14,10)+svg(f"<path d='M140 292H660' stroke='{WI}' stroke-width='3'/>")+t(140,80,560,92,"Say it <i>before</i><br>they ask",lh=.98)+li(345,"What it costs","“From” is fine. Silence is not.")+li(585,"What is in it","The time, the material, the second visit.")+li(870,"How to book it","Right beside the price.")+sh(800,1166,150)+fig("stand",712,838,h=330,e="transform:scaleX(-1);")+f"<div class=C style='position:absolute;left:890px;top:770px;font-size:128px;line-height:1;color:{WI};white-space:nowrap;transform-origin:0 0;transform:rotate(-90deg);letter-spacing:.01em'>PRICE LIST</div>","")
X["M7"]=(WI,rot(9,720,830,svg(f"<path d='{torn(400,455,760,760,'b',6)}' fill='{IN}' opacity='.5' transform='translate(26 24)'/>")+sheet(torn(400,455,760,760,"b",6),BO,0,0,0)+t(462,520,480,38,"Nobody tells you why.<br>So ask the next one<br>who stayed.",f="M"))+keyat(430,"#E3C9A0",850,1262,24)+put(sticker(ink("king-light",690),0,shadow=(26,32),rot=-100,sop=150),"king2",445,965)+t(90,78,950,156,"They looked.<br>They <i class=g>left</i>.",CR,lh=.95),"")
def perf(x,y,w,h,r=7,st=18):
    p="".join(f"<circle cx='{a}' cy='{b}' r='{r}' fill='{CA}'/>" for a in range(x,x+w+1,st) for b in (y,y+h))+"".join(f"<circle cx='{a}' cy='{b}' r='{r}' fill='{CA}'/>" for b in range(y,y+h+1,st) for a in (x,x+w)); return f"<path d='{rect(x,y,w,h)}' fill='{WI}'/>{p}"
X["M8"]=(BO,sh(660,1262,720,.4)+sheet(torn(300,900,500,300,"b",3),"#ded9cb",3,5,5)+sheet(rect(330,850,660,400),CA,6,10,12)+svg(perf(838,884,126,162))+im(S/"pawn-light.webp",851,882,w=100)+svg(f"<path d='M392 1236H760' stroke='{IN}' stroke-opacity='0'/>")+fig("sit",400,850-.945*290,h=290)+t(90,100,950,136,"What does your<br>page <i>leave out</i>?",lh=.98)+t(388,1010,440,37,MS,f="M"),"")
# ---- N
from solid import *; from facet import relief
def sh3(m,n,cx,cy,rt=0,f=1): return put(m.rotate(-rt,Image.BICUBIC,expand=True),n,cx,cy).replace("style='","style='"+("filter:drop-shadow(20px 26px 9px #0a0304b8);" if f else ""))
def plate(w,h,cols,seed=1,th=14,side="#a69a85"):
    q=random.Random(seed); P=[(0,0),(w,0),(w,h),(0,h)]; a,b=(w*q.uniform(.3,.45),0),(w*q.uniform(.55,.75),h); c=(w,h*.4)
    F=[((0,0),a,(0,h)),(a,b,(0,h)),(a,(w,0),c,b),(c,(w,h),b)]; m=Image.new("RGBA",(w+th,h+th)); d=ImageDraw.Draw(m)
    d.polygon([(0,h),(w,h),(w+th,h+th),(th,h+th)],fill=side); d.polygon([(w,0),(w+th,th),(w+th,h+th),(w,h)],fill="#cfc4ae" if side!="#000000" else "#000")
    for f,cc in zip(F,cols): d.polygon(f,fill=cc)
    return m
def signn(w=700,h=420):
    m=plate(w,h,("#f7f2e6","#efe7d8","#f4eddd","#e4dac6"),2); d=ImageDraw.Draw(m)
    for x in (.12,.88): d.ellipse((w*x-14,26,w*x+14,54),fill=IN)
    return m
def phone_(w=170,h=340):
    m=plate(w,h,("#241c17","#120d0a","#1a1410","#0d0907"),3,16,"#000000"); d=ImageDraw.Draw(m); a,b,c,e=14,34,w-14,h-34
    d.polygon([(a,b),(c,b),(a,e)],fill="#f4eddd"); d.polygon([(c,b),(c,e),(a,e)],fill="#d5cab5"); d.polygon([(c,b),(c,b+90),(a+60,e),(a,e)],fill="#e6ddcb"); return m
def env_(w=300,h=190):
    m=plate(w,h,("#f4eddd","#e6ddcb","#efe7d8","#d8cdb8"),5,10); d=ImageDraw.Draw(m); d.polygon([(0,0),(w,0),(w*.5,h*.58)],fill="#cf9f56"); d.polygon([(w*.5,0),(w,0),(w*.5,h*.58)],fill="#a87632"); return m
def scis():
    B=lambda sg:[(0,-.12*sg),(3.1,.0),(3.0,.06*sg),(0,.22*sg),(-1.0,.12*sg),(-1.0,-.1*sg)]
    def ring(cx,cy,R=.52,r=.32,n=10):
        F=[]; 
        for i in range(n):
            a,b=i*2*np.pi/n,(i+1)*2*np.pi/n; g=lambda q,t:(cx+q*np.cos(t)*1.25,cy+q*np.sin(t)); F+=extrude([g(r,a),g(R,a),g(R,b),g(r,b)],.2,GOLD)
        return F
    out=[]
    for sg in (1,-1):
        p=B(sg); p=p if sg>0 else p[::-1]; F=extrude([p[0],p[1],p[2]] if sg>0 else [p[-1],p[-3],p[-2]],.12,GOLD)+[]
        x=B(sg); quad=lambda L:extrude(L if sg>0 else L[::-1],.13,GOLD,.02*sg)
        F=quad([x[0],x[1],x[2],x[3]])+quad([x[5],x[0],x[3],x[4]])+ring(-1.55,-.32*sg+.33*sg)
        M=Rm(0,0,17*sg); out+=[(tuple(M@np.array(v) for v in P),q) for P,q in F]
    return render(out+lathe([(.13,.1),(.13,.2),(.05,.24)],7,BLK,0),340,rot=(-14,8,0),seed=3)
def cup_(size):
    s_,f_,i_=cup(("#8f8371","#b5a993","#cfc4ae","#e0d6c3","#efe7d8","#fffaf0")); k=dict(rot=(-20,0,25),light=(-.8,.75,.42),noise=.03); return render(s_+f_+i_,size,**k)
KN=relief("knight-wine-lg",1080)
W1,W2,W3="#3f0d18","#54131f","#8a2a3c"
cloth=svg("".join(f"<rect x='{x}' y='-50' width='{w}' height='1450' fill='{c}' opacity='{o}'/>" for x,w,c,o in ((-20,150,W1,.75),(190,26,W3,.8),(330,210,W2,.8),(640,120,W1,.8),(790,20,W3,.8),(900,130,W2,.9)))+"".join(f"<rect y='{y}' x='-50' height='{w}' width='1200' fill='{c}' opacity='{o}'/>" for y,w,c,o in ((40,160,W1,.45),(250,22,W3,.6),(470,240,W2,.6),(800,130,W1,.6),(960,18,W3,.6),(1080,200,W1,.5)))+"".join(f"<path d='M{x} 0V1350' stroke='{W3}' stroke-width='3' opacity='.5'/>" for x in range(560,632,14))+"<rect width='1080' height='1350' filter='url(#grain)' opacity='.9'/>")
def on(cx,cy,w,h,r,b): return f"<div style='position:absolute;left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;transform:rotate({r}deg)'>{b}</div>"
X["N1"]=(WI,cloth+sh3(render(bell(BLK),190,rot=(-48,0,0)),"bellb",945,135,18)+wline("M50 690C40 520 250 430 420 520C520 572 600 560 610 590",IN,9)+sh3(signn(),"sign",330,830,-11)+on(330,830,700,420,-11,t(62,40,470,168,"BACK<br>SOON",WI,lh=.9,e="font-weight:600"))+sh3(env_(),"env",395,1200,14)+sh3(KN,"kn",835,800,13)+sh3(phone_(),"ph",118,1205,-24)+sh3(scis(),"sc",505,600,72)+sh3(cup_(320),"cup",985,1220)+t(90,78,700,128,"You do it all.<br>They see <i class=g>this</i>.",CR,lh=.98),"")
X["N2"]=(BO,t(90,78,930,108,"Take three things<br>off the <i>table</i>",lh=.98)+"".join(t(90,y,560,62,a,WI,e="font-weight:600")+t(90,y+80,500,34,b,f="M") for y,a,b in ((400,"The first reply","A short text that sends itself."),(680,"The opening hours","Kept in one place, always right."),(960,"The same old questions","Answered once, on your page.")))+sh(850,1282,260)+sh3(phone_(200,400).rotate(90,expand=True),"phl",850,765,5,0)+fig("arms",850-140,825,h=460),"")
def ghost(m,n,cx,cy,rt): 
    z=Image.new("RGBA",m.size,(*(int(v) for v in hx("#2f0911")),0)); z.putalpha(m.getchannel("A").point(lambda v:v*200//255)); return put(z.rotate(-rt,Image.BICUBIC,expand=True),n,cx,cy)
X["N3"]=(WI,cloth+ghost(phone_(),"g1",130,1150,-24)+ghost(env_(),"g2",395,1200,14)+ghost(scis(),"g3",505,560,72)+sh3(render(bell(GOLD),200,rot=(-48,0,0)),"bellg",940,170)+wline("M84 640C84 560 330 545 350 545C370 545 616 560 616 640",IN,9)+sh3(signn(),"sign2",350,820)+on(350,820,700,420,0,t(66,130,520,176,"OPEN",WI,lh=1,e="font-weight:600"))+sh3(KN,"kn2",850,840,0)+sh3(cup_(300),"cup2",195,1180)+t(90,75,780,104,"Less on the table.<br>More at the <i class=g>door</i>.",CR,lh=.98)+t(90,292,620,34,"You still do the work. The reply and the hours no longer wait for you.",CR,"M"),"")
def frame(w,h,b=26):
    m=Image.new("RGBA",(w,h),"#FDFBF5"); d=ImageDraw.Draw(m); q=random.Random(4); C=("#a87632","#cf9f56","#e6c587","#6b451b","#f4eddd","#b98a48")
    def strip(L,f):
        x=0; up=True
        while x<L: s_=q.uniform(50,110); d.polygon([f(x,0),f(x+s_,b),f(x-10,b)],fill=q.choice(C)); d.polygon([f(x,0),f(x+s_+4,0),f(x+s_,b)],fill=q.choice(C)); x+=s_
    strip(w,lambda a,c:(a,c)); strip(w,lambda a,c:(a,h-c)); strip(h,lambda a,c:(c,a)); strip(h,lambda a,c:(w-c,a)); return m
X["N4"]=(BO,t(90,95,930,140,"What do <i>they</i><br>see now?",lh=.96)+wline("M150 700C170 640 300 560 405 540C520 565 640 640 660 700",WI,10)+svg(f"<circle cx='405' cy='540' r='15' fill='{IN}'/>")+f"<div style='filter:drop-shadow(8px 14px 12px #18131055)'>{put(frame(640,370),'fr',405,870)}</div>"+t(142,775,540,44,"Message us for a clear report on what works and what doesn’t.",f="M")+sh(885,1282,220)+fig("umb",885-125,790,h=495),"")
css+="i.k{color:#181310}"
grain=grain.replace(".55'",".5'")
with sync_playwright() as p:
    b=p.chromium.launch(channel="chromium"); g=b.new_page(viewport={"width":1080,"height":1350})
    for k,(bg,v,js) in X.items():
        if only and k not in only and k[0] not in only: continue
        f=O/f"{k}.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{flt}<div class=s style='background:{bg}'>{v}{grain}</div>",encoding="utf-8"); g.goto(f.as_uri()); g.evaluate("document.fonts.ready")
        if js: g.evaluate(f"()=>{{{js}}}")
        g.screenshot(path=str(O/f"{k}.jpg"),type="jpeg",quality=93)
    b.close()
s=Image.new("RGB",(4*560,4*700),"#444")
for r,q in enumerate("KLMN"):
    for n in range(4): s.paste(Image.open(O/f"{q}{n+(1 if q=='N' else 5)}.jpg").resize((552,690),Image.LANCZOS),(n*560,r*700))
s.save(O/"view.jpg",quality=88)
