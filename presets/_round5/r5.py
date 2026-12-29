import sys,math,random
from pathlib import Path
T=Path(__file__).parent; s4=(T/"r4.py").read_text(encoding="utf-8")
a=s4.index("X={}; J={}"); n0=s4.index("# ---- N\n"); n1=s4.index('X["N1"]='); n2=s4.index("def ghost("); e0=s4.index('css+="i.k{')
exec(s4[:a].replace("Path(__file__).parent","T")); exec(s4[n0:n1].replace('KN=relief("knight-wine-lg",1080)','')); exec("\n".join(s4[e0:].split("\n")[:2])); X={}
def hgt(n): return Image.open(G/f"{n}.png").size
def man(n,cx,feet,h,mir=False,edge=0,shw=True):
    W,H=hgt(n); w=W*h/H
    b=sh(cx,feet+2,w*.75) if shw else ""
    if edge: return put(figst(n,h,edge,mir),f"m_{n}",cx,feet-h/2)
    return b+fig(n,cx-w/2,feet-h,h=h,e="transform:scaleX(-1);" if mir else "")
def head(x,y,s,txt,col=IN,lh=.98): return t(x,y,960,s,txt,col,lh=lh)
item=lambda y,a,b,w=560,x=90: t(x,y,w,62,a,WI,e="font-weight:600")+t(x,y+76,w,34,b,f="M")
rep=lambda x,y,w,s=36: t(x,y,w,s,MS,f="M")
def ball(cx,cy,R,seed=2):
    q=random.Random(seed); b=f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#4a0f1d' filter='url(#edge)'/>"
    for i in range(46):
        a=q.uniform(0,360); k=q.uniform(-.85,.85); r=R*math.sqrt(1-k*k)*.99; y=k*R; bend=q.uniform(-.35,.35)*R*(1-abs(k))
        b+=f"<path d='M{-r:.0f} {y:.0f}Q0 {y+bend*2:.0f} {r:.0f} {y:.0f}' transform='translate({cx} {cy}) rotate({a:.0f})' fill='none' stroke='{q.choice((WI,'#7f2438','#94344a','#5a1626'))}' stroke-width='11' stroke-linecap='round' filter='url(#edge)'/>"
    return svg(b)
# ---- P the lamp
sd=render(lathe([(.3,-.35),(.42,-.3),(.42,0),(.62,.12),(1.45,1.5),(1.5,1.62)],15,GOLD,.02,4)[:-15]+[(p,("#fff3cf",)*4+("#fffbe9","#ffffff")) for p,_ in lathe([(1.3,1.45),(1.36,1.5)],15,BONE,0,1)[-15:]],600,rot=(60,0,0),turn=-30,light=(-.6,.6,.7))
def bar(x1,y1,x2,y2,w,c):  # facet arm
    d=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/d*w/2,(x2-x1)/d*w/2; mx,my=(x1+x2)/2,(y1+y2)/2
    P=lambda *p:"M"+"L".join(f"{a:.0f} {b:.0f}" for a,b in p)+"Z"
    return f"<path d='{P((x1+nx,y1+ny),(x2+nx,y2+ny),(x2,y2),(x1,y1))}' fill='{c[0]}'/><path d='{P((x1,y1),(x2,y2),(x2-nx,y2-ny),(x1-nx,y1-ny))}' fill='{c[1]}'/><path d='{P((x1+nx,y1+ny),(mx,my),(x1,y1))}' fill='{c[2]}'/>"
pcord="M1046 250C1010 420 1075 560 1040 720C1005 900 1070 1010 1100 1180"
X["P1"]=(IN,svg(f"<path d='M600 520L960 690L1030 1370L-270 1370Z' fill='{BO}' filter='url(#edge)'/>")+wline(pcord,CR,38)+wline(pcord)+svg(bar(1140,170,900,262,44,("#e6c587","#a87632","#fbf0cf")))+sh3(sd,"shade",835,478)+man("juggle",690,1285,520)+head(90,78,116,"Eleven at night.<br>Still <i class=g>posting</i>.",CR)+t(90,1165,330,36,"Nobody hired you for the night shift.",f="M"),"")
sn="M-20 1180C200 1172 500 1186 640 1180C760 1174 770 1100 700 1050C600 985 200 905 60 890C10 884 0 860 60 878C200 894 520 880 660 880C790 876 800 790 700 745C560 690 200 610 70 590C10 580 20 560 80 578C260 592 560 574 760 580C900 588 930 760 938 1000"
sn="M-20 1182C250 1174 480 1188 640 1180C735 1172 742 1040 640 1030C480 1016 150 1030 70 1000"  # replaced below
def snake():
    return "M-20 1194C200 1186 480 1200 690 1192C782 1186 782 1052 690 1040C560 1028 280 1046 190 1020C40 970 -10 886 70 876C240 866 480 882 690 874C782 868 782 734 690 722C560 710 280 726 190 700C40 650 -10 566 70 556C260 546 560 562 740 554C880 550 948 690 946 960"
X["P2"]=(BO,head(90,75,112,"Three posts that<br>need no <i>night</i>")+wline(snake(),WI,18)+item(408,"Today’s work","One photo, when it is done.",640)+item(733,"A question you hear a lot","Your answer is the post.",640)+item(1051,"What is new this week","New hours, new dish, new chair.",640)+man("wind",890,1295,480),"")
def plug():
    B=BLK; f=extrude([(-1,-.55),(.55,-.62),(.95,-.3),(.95,.3),(.55,.62),(-1,.55),(-1.25,.3),(-1.25,-.3)],.62,B); pin=lambda y:extrude([(.95,y-.09),(1.85,y-.09),(1.95,y),(1.85,y+.09),(.95,y+.09)],.16,GOLD,.22)
    return render(pin(.27)+pin(-.27)+f+extrude([(-1.75,-.16),(-1.25,-.2),(-1.25,.2),(-1.75,.16)],.36,B,.12)+extrude([(-.7,-.3),(.3,-.34),(.3,.34),(-.7,.3)],.14,("#2a221d","#3d322b","#5a4d43","#7c6d60","#a3937f","#e6ddcb"),.62),330,rot=(-22,16,0),light=(-.5,.7,.5))
oc="M585 1118C640 1165 700 1075 806 1005"
X["P3"]=(RU,cut("OFF",640,CR,-34,905,"",f"text-shadow:14px 0 0 {WI};letter-spacing:-.065em")+svg(f"<path d='M158 636H184V728H158ZM246 636H272V728H246Z' fill='{IN}' filter='url(#edge)'/>")+sh3(plug(),"plug",400,1040,-145+180+180)+man("pull",855,1300,470,True,10)+wline("M530 1128C640 1180 780 1060 902 958",CR,36)+wline("M530 1128C640 1180 780 1060 902 958")+svg("<path d='M884 938Q908 926 922 944Q930 968 906 978Q886 974 884 938Z' fill='#C8432B' filter='url(#edge)'/>")+head(90,75,150,"Pull the <i class=k>plug</i>.<br>Sleep.",CR,.95),"")
lampink=f"<g fill='{IN}' filter='url(#edge)'><path d='M110 1268H262V1250H196V1130L250 1082L238 1068L176 1122V1250H110Z'/><path d='M196 1040L262 1100L318 1090L262 1010Z'/></g>"
lampink=f"<g fill='{IN}' filter='url(#edge)'><path d='M96 1268H270V1246H194V1120H176V1246H96Z'/><path d='M150 1030H220L268 1128H102Z'/></g>"
X["P4"]=(BO,sh(745,1268,420)+sh(185,1270,220)+svg(lampink)+wline("M270 1258C400 1240 480 1276 640 1258",WI,16)+ball(745,1105,163)+fig("sleep",628,582,h=455)+head(90,95,116,"The light is off.<br>Your page is <i>awake</i>.")+rep(90,360,640),"")
# ---- Q the same street
def shopf(x,y,w=385,h=440,c=IN,b=BO,sign=True):
    f=f"<path d='{rect(x,y+34,w,h-34)}M{x-14} {y+34}V{y+6}H{x+w+14}V{y+34}Z' fill='{c}'/>"
    if b: f+=f"<path d='{rect(x+26,y+52,w-52,68)}{rect(x+28,y+150,200,190)}{rect(x+262,y+150,95,290)}' fill='{b}'/><path d='M{x+128} {y+150}V{y+340}M{x+28} {y+246}H{x+228}' stroke='{c}' stroke-width='9'/><circle cx='{x+276}' cy='{y+300}' r='8' fill='{c}'/>"
    return f
wel=lambda x,y:t(x+26,y+68,333,37,"WELCOME",f="T",e="text-align:center;letter-spacing:.14em")
sq=[(-60+i*400,y) for y in (395,872) for i in range(3)]
X["Q1"]=(OL,svg("<g filter='url(#edge)'>"+"".join(shopf(x,y) for x,y in sq)+"</g>")+"".join(wel(x,y) for x,y in sq)+svg(f"<g transform='translate(716 836) rotate(9)'><path d='M-15 -262H15V0H-15Z' fill='{WI}' stroke='{CR}' stroke-width='7' filter='url(#edge)'/><path d='M-6 -250V-14M5 -240V-30' stroke='#a8485c' stroke-width='3'/></g>")+man("run",520,1338,350,False,12)+head(90,72,150,"Which one<br>is <i class=k>yours</i>?",CR,.95),"")
def rollfig():   # the long cloth: figure keeps its own piece, we make it longer behind
    return man("roll",600,1300,440)
X["Q2"]=(BO,head(90,75,116,"What nobody<br>can <i>copy</i>")+item(370,"Your hands","Show yourself at work, not a borrowed smile.",860)+item(560,"Your words","Write it as you say it at the counter.",860)+item(750,"Your street","The real door, in the real light.",860)+man("roll",600,1310,410),"")
def awn3(w0,w1,n,z0=.5,y0=.35,z1=1.35,y1=-.12):
    F=[]
    for i in range(n):
        r=WINE if i%2==0 else BONE; f=lambda k,a,b:a+(b-a)*k/n; A=(f(i,w0,w1),y0,z0); B=(f(i+1,w0,w1),y0,z0); e=.06; C=(f(i+1,w0-e*2,w1+e*2),y1,z1); D=(f(i,w0-e*2,w1+e*2),y1,z1)
        P=[np.array(v,float) for v in (A,B,C,D)]; F+=[((P[3],P[2],P[0]),r),((P[2],P[1],P[0]),r)]
        cx,rad=(C[0]+D[0])/2,(C[0]-D[0])/2; arc=[np.array((cx+rad*math.cos(t_),y1-.02-rad*1.1*abs(math.sin(t_)),z1+.01)) for t_ in np.linspace(math.pi,2*math.pi,6)]; F.append((tuple(arc),r))
    return F
def house():
    G_=GOLD; DK=("#120805","#1c0d07","#2a150b","#3c2012","#5c3520","#a87848"); LI=("#e8b64c","#f0c765","#f7d98a","#fbe6ac","#fff3cf","#fffbe9")
    F=[]; body=[(-1.2,-1.5),(1.2,-1.5),(1.2,1.0),(-1.2,1.0)]; F+=extrude(body,1.0,BONE,-.5); roof=[(-1.4,1.0),(1.4,1.0),(0,2.15)]; F+=extrude(roof,1.2,G_,-.6)
    F+=box(.75,1.75,0,.3,.8,.3,WINE)
    F+=[(P,r,2) for P,r in box(-.5,-.55,.55,1.02,.95,.05,LI)]+[(P,r,3) for P,r in box(-.5,-.55,.6,.06,.95,.03,DK)+box(-.5,-.55,.6,1.02,.06,.03,DK)]; F+=[(P,r,2) for P,r in box(.62,-.7,.55,.72,1.6,.06,WINE)]+[(P,r,4) for P,r in box(.85,-.7,.62,.1,.1,.1,GOLD)]+[(P,r,1) for P,r in box(0,-1.56,.3,2.8,.14,1.3,GOLD)]
    F+=[(P,r,2) for P,r in box(0,.74,.55,1.9,.34,.06,GOLD)]
    return F+[(P,r,5) for P,r in awn3(-1.3,1.3,9,.52,.52,1.1,.16)]
hs=render(house(),900,rot=(12,-24,0),light=(-.45,.6,.75),persp=8)
X["Q3"]=(IN,svg("<g filter='url(#edge)'>"+"".join(shopf(x,470,250,330,"#3e3833","#181310") for x in (-120,160,440,720,1000))+f"<path d='M0 800H1080' stroke='#3e3833' stroke-width='8'/></g>")+put(sticker(hs,15,rot=-4),"house",735,850)+man("paste",235,1310,470,False,10)+head(90,66,166,"Ah.<br><i class=g>That</i> one.",CR,.92)+t(90,392,560,36,"Your own door, your own words.",CR,"M"),"")
aw="".join(f"<path d='M{i*120} -10H{i*120+120}V150A60 58 0 0 1 {i*120} 150Z' fill='{WI if i%2==0 else CA}'/><path d='M{i*120+8} -10H{i*120+30}V176L{i*120+8} 160Z' fill='#fff' opacity='{.09 if i%2==0 else 0}'/>" for i in range(9))
X["Q4"]=(BO,svg(f"<path d='M0 0H1080V150"+"".join(f"A60 58 0 0 1 {1080-(i+1)*120} 150" for i in range(9))+f"Z' fill='{IN}' opacity='.3' transform='translate(0 26)'/><g filter='url(#edge)'>{aw}</g><rect width='1080' height='46' fill='{IN}' opacity='.16'/>")+head(90,560,118,"Now stand in front<br>of <i>your</i> page.")+rep(90,1130,660),"")
# ---- R the star
def star(ramp=GOLD,h=.55,seed=1,r_=.42):
    q=np.random.default_rng(seed); P=[np.array((math.cos(math.radians(90+i*36))*(1 if i%2==0 else r_),math.sin(math.radians(90+i*36))*(1 if i%2==0 else r_),0)) for i in range(10)]; c=np.array((0,0,h)); F=[]
    for i in range(10):
        a,b=P[i],P[(i+1)%10]; m=a*.52+c*.48+np.append(q.normal(0,.03,2),q.normal(0,.03)); m2=b*.5+c*.5+np.append(q.normal(0,.02,2),q.normal(0,.03)); g=(a+b+c)/3+np.array((0,0,.05))+q.normal(0,.02,3)
        ring=[a,b,m2,c,m]
        # shared points: spine points must match between neighbours, so keep them exact
        m=a*.5+c*.5+np.array((0,0,.02)); m2=b*.5+c*.5+np.array((0,0,.02)); ring=[a,b,m2,c,m]
        for j in range(5): F.append(((ring[j],ring[(j+1)%5],g),ramp))
        F.append(((np.array((a[0],a[1],-.14)),np.array((b[0],b[1],-.14)),b,a),ramp))
    return F
def starimg(size,ramp=GOLD,**k): return render(star(ramp),size,**{**dict(rot=(-6,10,0),light=(-.62,.6,.5),noise=.05),**k})
shp="M235 545L1052 432L1150 1160C900 1190 700 1218 560 1236C470 1240 440 1190 404 1120C372 1060 322 1040 282 1046Z"
X["R1"]=(IN,sh3(starimg(1080),"star",715,850,12)+svg(f"<path d='{shp}' fill='#000' opacity='.55' transform='translate(26 30)'/>")+sheet(shp,BO,0,0,0)+svg(f"<path d='M282 1046C322 1040 372 1060 404 1120C440 1190 470 1240 560 1236C500 1190 520 1110 470 1060C420 1010 340 1020 282 1046Z' fill='#cbbfa8' filter='url(#edge)'/><path d='M300 1036C400 1000 500 1060 540 1200' fill='none' stroke='{IN}' stroke-opacity='.22' stroke-width='20' style='filter:blur(10px)'/>")+man("kneel",205,1318,330,False,10)+rot(-8,650,820,t(400,690,520,48,"Praise at the counter stays at the counter.",f="M",lh=1.35))+head(90,75,144,"They loved it.<br><i class=g>Nobody</i> knows.",CR,.95),"")
X["R2"]=(BO,head(90,75,116,"Ask while they<br>still <i>smile</i>")+item(365,"Ask at the thank-you","That minute, not next month.")+item(560,"Send one link","Nobody likes to search.")+item(755,"Ask one question","What was it like before, and now?",620)+wline("M150 1190C400 1212 700 1210 960 1196")+rot(-5,170,1175,svg(f"<path d='{rect(60,1105,220,146)}' fill='{IN}' opacity='.4' transform='translate(10 14)'/><path d='{rect(60,1105,220,146)}' fill='{CA}' filter='url(#edge)'/><path d='M60 1105L170 1192L280 1105' fill='none' stroke='{IN}' stroke-opacity='.45' stroke-width='4'/>"))+sh3(starimg(210),"star2",968,1160,8)+fig("step",615,1207-440,h=440),"")
def bottle():
    B=lathe([(.62,0),(.68,.1),(.68,1.7),(.6,2.0),(.3,2.45),(.26,3.0)],12,WINE,.015,3); L=lathe([(.7,.55),(.7,1.45)],12,BONE,0,3); return B+[(P,r,1) for P,r in L]+lathe([(.34,2.95),(.34,3.35),(.3,3.42)],10,GOLD,0,2)
def keys():
    Q=[]; n=10
    for i in range(n):
        a,b=i*2*math.pi/n,(i+1)*2*math.pi/n; g=lambda q,t_:(q*math.cos(t_),2.2+q*math.sin(t_)); Q+=extrude([g(.42,a),g(.8,a),g(.8,b),g(.42,b)],.26,GOLD)
    return Q+extrude([(-.17,-1.6),(.17,-1.6),(.17,1.45),(-.17,1.45)],.26,GOLD)+extrude([(.17,-1.5),(.72,-1.5),(.72,-1.15),(.17,-1.15)],.24,GOLD)+extrude([(.17,-.9),(.55,-.9),(.55,-.6),(.17,-.6)],.24,GOLD)
def scl():
    o=[]
    for sg in (1,-1):
        q=lambda L:extrude(L if sg>0 else L[::-1],.14,GOLD,.03*sg); o+=q([(.02*sg,0),(.2*sg,.0),(.06*sg,2.6),(.0,2.7)])+q([(.02*sg,0),(-.02*sg,-.5),(.3*sg,-1.0),(.42*sg,-.8),(.2*sg,0)][::1])
        for i in range(10):
            a,b=i*2*math.pi/10,(i+1)*2*math.pi/10; g=lambda r,t_:(.52*sg+r*math.cos(t_),-1.5+1.25*r*math.sin(t_)); o+=extrude([g(.3,a),g(.5,a),g(.5,b),g(.3,b)],.22,GOLD)
    return o+lathe([(.12,.1),(.12,.24),(.04,.28)],7,BLK,0)
CX,CY=560,815
def ray(m,n,ang,mid=335): a=math.radians(ang); return sh3(m,n,CX+mid*math.sin(a),CY-mid*math.cos(a),ang)
X["R3"]=(WI,cloth+ray(render(scl(),500,rot=(-10,8,0),light=(-.5,.6,.6)),"rs",0)+ray(render(pencil(L=4.4),500,rot=(-84,0,0)),"rp",72)+ray(render(bottle(),500,rot=(-84,0,0),light=(-.6,.4,.7)),"rb",144)+ray(render(keys(),500,rot=(-10,10,180),light=(-.5,.6,.6)),"rk",216)+ray(phone_(215,440),"rph",288)+sh3(cup_(330),"rc",CX,CY)+head(90,72,132,"Stars are made<br>of <i class=g>this</i>.",CR,.95),"")
sx,sy,R=745,1040,290
X["R4"]=(BO,sh(sx,1282,460)+put(render(star(GOLD,seed=5),552,rot=(0,0,0),light=(-.62,.6,.5)),"star4",sx,1272-262)+fig("ledge",455,945-.70*345,h=345)+head(90,95,140,"What do they<br><i>say</i> about you?")+rep(90,415,660),"")
with sync_playwright() as p:
    b=p.chromium.launch(channel="chromium"); g=b.new_page(viewport={"width":1080,"height":1350})
    for k,(bg,v,js) in X.items():
        if only and k not in only and k[0] not in only: continue
        f=O/f"{k}.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>{flt}<div class=s style='background:{bg}'>{v}{grain}</div>",encoding="utf-8"); g.goto(f.as_uri()); g.evaluate("document.fonts.ready"); g.screenshot(path=str(O/f"{k}.jpg"),type="jpeg",quality=93)
    b.close()
s=Image.new("RGB",(4*560,3*700),"#444")
for r,q in enumerate("PQR"):
    for n in range(4): s.paste(Image.open(O/f"{q}{n+1}.jpg").resize((552,690),Image.LANCZOS),(n*560,r*700))
s.save(O/"view.jpg",quality=88)
