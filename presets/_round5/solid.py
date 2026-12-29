"""small facet renderer: turned and cut solids, flat planes, no gradients"""
import sys,math
from pathlib import Path
T=Path(__file__).parent; sys.path[:0]=[str(T),str(T/"lib")]
import numpy as np
from PIL import Image,ImageDraw
hx=lambda c:np.array([int(c[i:i+2],16) for i in (1,3,5)],float)
GOLD=("#2e1a0a","#6b451b","#a87632","#cf9f56","#e6c587","#fbf0cf"); WINE=("#1f060c","#45101c","#6E1C2E","#8f3044","#b75a68","#e9b7ae"); BONE=("#6b6152","#a69a85","#cfc4ae","#e6ddcb","#f4eddd","#ffffff"); BLK=("#050403","#120d0a","#241c17","#3d322b","#6e6156","#cfc2b0")
def lathe(prof,N=14,ramp=GOLD,jit=.03,seed=1,twist=.5):
    """prof = [(radius,height)...]; list of faces (points 3, ramp)"""
    r=np.random.default_rng(seed); V=[]
    for k,(R,z) in enumerate(prof):
        a=np.arange(N)*2*np.pi/N+(k%2)*np.pi/N*twist; q=np.stack([R*np.cos(a),R*np.sin(a),np.full(N,z)],1)
        V.append(q+r.normal(0,jit,q.shape)*[1,1,.35]*(min(R,1)))
    F=[]
    for k in range(len(prof)-1):
        for i in range(N):
            a,b,c,d=V[k][i],V[k][(i+1)%N],V[k+1][(i+1)%N],V[k+1][i]
            F+=[((a,b,d),ramp),((b,c,d),ramp)] if (i+k)%2 else [((a,b,c),ramp),((a,c,d),ramp)]
    for k,s in ((0,-1),(len(prof)-1,1)):
        c=np.array([0,0,prof[k][1]])
        for i in range(N): F.append(((V[k][i],V[k][(i+1)%N],c) if s>0 else (V[k][(i+1)%N],V[k][i],c),ramp))
    return F
def extrude(poly,h,ramp,z=0,top=None):
    """flat shape with thickness; poly counter-clockwise; ear-free: top drawn as one face"""
    F=[(tuple(np.array([x,y,z+h]) for x,y in poly),top or ramp)]; n=len(poly)
    F.append((tuple(np.array([x,y,z]) for x,y in poly[::-1]),ramp))
    for i in range(n):
        (a,b),(c,d)=poly[i],poly[(i+1)%n]; F.append((tuple(np.array(v,float) for v in ((a,b,z),(c,d,z),(c,d,z+h),(a,b,z+h))),ramp))
    return F
def box(cx,cy,cz,w,d,h,ramp): return extrude([(cx-w/2,cy-d/2),(cx+w/2,cy-d/2),(cx+w/2,cy+d/2),(cx-w/2,cy+d/2)],h,ramp,cz-h/2)
def G_(F,g): return [(P,r,g) for P,r in F]
def Rm(rx,ry,rz):
    x,y,z=np.radians((rx,ry,rz)); cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def render(F,size,rot=(-62,0,0),light=(-.55,.6,.75),persp=9,seed=2,cull=True,noise=.05,turn=0):
    """camera looks down -z; size = longest side in px"""
    r=np.random.default_rng(seed); M=Rm(0,0,turn)@Rm(*rot); L=np.array(light,float); L/=np.linalg.norm(L); H=L+[0,0,1]; H/=np.linalg.norm(H); Q=[]
    for f_ in F:
        P,ramp=f_[0],f_[1]; grp=f_[2] if len(f_)>2 else 0; p=np.array(P)@M.T; n=np.cross(p[1]-p[0],p[2]-p[0]); l=np.linalg.norm(n); 
        if l<1e-9: continue
        n/=l; c=p.mean(0)
        if cull and n@(np.array([0,0,persp])-c)<=0: continue
        v=.16+.62*max(0,n@L)+.5*max(0,n@H)**14+r.normal(0,noise); Q.append(((grp,c[2]),p[:,:2]*(persp/(persp-p[:,2:3])),v,ramp))
    Q.sort(key=lambda q:q[0]); A=np.concatenate([q[1] for q in Q]); lo,hi=A.min(0),A.max(0); s=size/(hi-lo).max()*2; W,Hh=((hi-lo)*s).astype(int)+8
    m=Image.new("RGBA",(int(W),int(Hh))); d=ImageDraw.Draw(m)
    for _,p,v,ramp in Q:
        R=[hx(c) for c in ramp]; k=min(max(v,0),.999)*(len(R)-1); i=int(k); c=tuple(int(x) for x in R[i]+(R[i+1]-R[i])*(k-i)); q=[((x-lo[0])*s+4,Hh-((y-lo[1])*s+4)) for x,y in p]; d.polygon(q,fill=c+(255,)); d.line(q+[q[0]],fill=c+(255,),width=2)
    return m.resize((int(W)//2,int(Hh)//2),Image.LANCZOS)
FOOT=[(1.0,0),(1.05,.16),(.9,.3),(.92,.42),(.74,.56),(.52,.86)]
def king(ramp=GOLD,seed=1):
    F=lathe(FOOT+[(.36,1.5),(.31,2.15),(.34,2.42),(.56,2.5),(.6,2.62),(.42,2.74),(.4,2.86),(.62,3.55),(.56,3.68),(.2,3.92)],13,ramp,.035,seed)
    return F+box(0,0,4.2,.17,.17,.62,ramp)+box(0,0,4.25,.5,.17,.17,ramp)
def queen(ramp=BONE,seed=3):
    F=lathe(FOOT+[(.35,1.5),(.3,2.0),(.33,2.2),(.54,2.28),(.57,2.4),(.38,2.52),(.4,2.7),(.62,3.35),(.3,3.4)],14,ramp,.03,seed)
    for i in range(7):
        a=i*2*np.pi/7; F+=[((q@np.eye(3)+[.52*np.cos(a),.52*np.sin(a),3.34]),ramp) for q,ramp in ((np.array(p),ramp) for p,ramp in lathe([(.13,0),(.17,.14),(.02,.34)],5,ramp,0,i))]
    return F+[((np.array(p)+[0,0,3.4]),rr) for p,rr in lathe([(.2,0),(.22,.2),(.03,.42)],7,ramp,0,2)]
def pawn(ramp=BLK,seed=5): return lathe([(.8,0),(.85,.14),(.7,.28),(.72,.38),(.5,.52),(.28,1.05),(.26,1.3),(.48,1.38),(.48,1.5),(.28,1.56),(.44,1.74),(.5,2.0),(.42,2.26),(.18,2.42)],12,ramp,.03,seed)
def rook(ramp=WINE,seed=6):
    F=lathe(FOOT+[(.42,1.3),(.4,1.85),(.6,1.98),(.64,2.12),(.62,2.45),(.4,2.46)],12,ramp,.03,seed)
    for i in range(6):
        a=i*np.pi/3; c,s=math.cos(a),math.sin(a); P=[(.4,-.17),(.66,-.2),(.66,.2),(.4,.17)]; F+=extrude([(x*c-y*s,x*s+y*c) for x,y in P],.3,ramp,2.44)
    return F
def cup(ramp=BONE,seed=7,coffee=("#120805","#1c0d07","#2a150b","#3c2012","#5c3520","#a87848")):
    F=lathe([(.5,.05),(.56,.1),(.86,.55),(1.0,1.15)],14,ramp,.02,seed)[:-14]; I=lathe([(.93,1.16),(.82,.8)],14,ramp,.0,seed); I=[(p[::-1],r) for p,r in I[:28]]
    rim=[]; n=14
    for i in range(n):
        a,b=i*2*np.pi/n,(i+1)*2*np.pi/n; f=lambda R,t:np.array([R*np.cos(t),R*np.sin(t),1.16]); rim.append(((f(1.0,a),f(1.0,b),f(.92,b),f(.92,a)),("#fff",)*6))
    rim=[(p,("#e6ddcb","#efe7d8","#f7f1e4","#ffffff","#ffffff","#ffffff")) for p,_ in rim]
    cof=[(p,coffee) for p,_ in lathe([(.84,.8),(.84,.84)],14,ramp,.0,3)[-14:]]
    h=[]; 
    for i in range(7):
        a,b=-1.25+i*.36,-1.25+(i+1)*.36; g=lambda t:np.array([1.08+.42*np.cos(t),.42*np.sin(t)]); p,q=g(a),g(b); m=lambda v:(v-[1.08,0])*1.42+[1.08,0]; h+=extrude([tuple(p),tuple(m(p)),tuple(m(q)),tuple(q)],.2,ramp,.55)
    sau=lathe([(.7,0),(1.35,.08),(1.62,.2),(1.58,.24),(1.0,.12),(.6,.1)],16,ramp,.02,9)
    return sau,F+h,I+cof+rim
def bell(ramp=GOLD,seed=8): return lathe([(1.25,0),(1.3,.12),(1.15,.2),(1.18,.34),(1.1,.75),(.85,1.12),(.45,1.32),(.16,1.36),(.16,1.55),(.3,1.6),(.3,1.74),(.12,1.82)],15,ramp,.025,seed)
def pencil(ramp=WINE,L=7): 
    return lathe([(.32,0),(.32,L)],6,ramp,0,1)+[(np.array(p)+[0,0,L],r) for p,r in lathe([(.32,0),(.1,.75)],6,BONE,0,1)]+[(np.array(p)+[0,0,L+.75],r) for p,r in lathe([(.1,0),(.01,.24)],6,BLK,0,1)]
def layers(parts,size,**k):   # parts drawn in order on one canvas
    big=[render(sum(parts,[]),size,**k)]; return big[0]
if __name__=="__main__":
    out=Image.new("RGB",(2200,1500),"#5a1626"); x=10
    s,c,i=cup()
    for m in (render(king(),1000,rot=(-68,0,0)),render(queen(),820,rot=(-60,0,0)),render(rook(),600,rot=(-55,0,0)),render(pawn(),480,rot=(-58,0,0))): out.paste(m,(x,20),m); x+=m.width+30
    x=10
    for m in (render(s+c+i,440,rot=(-30,0,20)),render(bell(),380,rot=(-60,0,0)),render(pencil(),700,rot=(-90,0,0),turn=60)): out.paste(m,(x,1030),m); x+=m.width+40
    out.save(sys.argv[1])
