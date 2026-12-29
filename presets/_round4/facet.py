import sys
from pathlib import Path
T=Path(__file__).parent; sys.path[:0]=[str(T),str(T/"lib")]
from fx import *
from scipy.spatial import Delaunay
from PIL import ImageDraw
def facet(n,h,pts=230,ramp=None,seed=4,power=1.0,stretch=1.0):
    """drawn piece cut in flat planes. ramp = colours dark to light, or None for its own colours"""
    m=load(n) if isinstance(n,str) else n; W=round(m.width*h/m.height); m=m.resize((W,h),Image.LANCZOS); rng=np.random.default_rng(seed)
    A=np.asarray(m.getchannel("A").filter(ImageFilter.GaussianBlur(3)),float)>128; rgb=np.asarray(m.convert("RGB").filter(ImageFilter.GaussianBlur(h/170)),float); g=rgb@[.3,.59,.11]
    gy,gx=np.gradient(np.asarray(Image.fromarray(g.astype("uint8")).filter(ImageFilter.GaussianBlur(h/120)),float)); e=np.hypot(gx,gy); e[~A]=0; ins=A.copy()
    b=A&~(np.roll(A,3,0)&np.roll(A,-3,0)&np.roll(A,3,1)&np.roll(A,-3,1)); P=[]
    def take(mask,w,k,dmin):
        ys,xs=np.nonzero(mask); 
        if w is None: q=None
        else: q=w[ys,xs]**1.0+1e-3; q=q/q.sum()
        for i in rng.choice(len(ys),min(len(ys),k*30),replace=False if q is None else True,p=q):
            c=(xs[i],ys[i])
            if all((c[0]-a)**2+(c[1]-d)**2>dmin**2 for a,d in P): P.append(c)
            if len(P)>=take.n+k: break
        take.n=len(P)
    take.n=0; take(b,None,round(pts*.42),h/42); take(ins,e,round(pts*.38),h/34); take(ins,None,round(pts*.2),h/16)
    P=np.array(P,float); s=2; out=Image.new("RGBA",(W*s,h*s)); d=ImageDraw.Draw(out); lo,hi=np.percentile(g[A],(3,97)); R=[np.array(hx(c),float) for c in ramp] if ramp else None
    for tri in Delaunay(P).simplices:
        q=P[tri]; c=q.mean(0); xs=[int(min(max(v,0),W-1)) for v in (*q[:,0]*.6+c[0]*.4,c[0])]; ys=[int(min(max(v,0),h-1)) for v in (*q[:,1]*.6+c[1]*.4,c[1])]
        if A[ys,xs].sum()<3: continue
        col=np.mean([rgb[y,x] for x,y in zip(xs,ys) if A[y,x]],0); v=np.clip((np.mean([g[y,x] for x,y in zip(xs,ys) if A[y,x]])-lo)/(hi-lo),0,1)**power; v=np.clip(v+rng.normal(0,.09),0,1)
        if R is not None: k=v*(len(R)-1); i=min(int(k),len(R)-2); col=R[i]+(R[i+1]-R[i])*(k-i)
        else: col=np.clip(col*(1+rng.normal(0,.1)),0,255)
        d.polygon([tuple(p*s) for p in q],fill=tuple(int(x) for x in col)+(255,),outline=tuple(int(x) for x in col)+(255,))
    return out.resize((W,h),Image.LANCZOS)
GOLD=("#3a2412","#7a5426","#b98a48","#dcb878","#f6e6bf"); WINE=("#24080f","#5a1626","#8a2438","#b8465a","#e2a19a"); BONE=("#5d5548","#a79c88","#d8cfbd","#f7f2e6"); BLK=("#080605","#1c1613","#3a312b","#6a5f55","#b9ab9a")
def relief(n,h,ramp=("#080504","#2a180c","#6b451b","#a87632","#cf9f56","#ecd09a","#fdf6e2"),seed=5):
    """swollen shape: planes follow the drawn edges, lit from the upper left"""
    from scipy.ndimage import distance_transform_edt as dt,gaussian_filter as gf
    m=load(n); W=round(m.width*h/m.height); m=m.resize((W,h),Image.LANCZOS); rng=np.random.default_rng(seed)
    A=gf(np.asarray(m.getchannel("A"),float),3)>128; g=gf(np.asarray(m.convert("L"),float),h/260); lo,hi=np.percentile(g[A],(3,98)); tone=np.clip((g-lo)/(hi-lo),0,1)
    D=dt(A); R=h*.17; H=R*np.sqrt(1-(1-np.clip(D/R,0,1))**2); H=gf(H,4)+gf(tone,6)*h*.035
    e=np.hypot(*np.gradient(gf(tone,2.5))); e[D<h/60]=0; P=[]
    def add(ys,xs,q,k,r):
        c=0
        for i in rng.choice(len(ys),min(len(ys),20000),replace=False,p=q):
            if all((xs[i]-a)**2+(ys[i]-b)**2>r*r for a,b in P):
                P.append((xs[i],ys[i])); c+=1
                if c>=k: return
    ys,xs=np.nonzero(A&(D<2.2)); add(ys,xs,None,170,h/60)
    ys,xs=np.nonzero(e>np.percentile(e[A],88)); q=e[ys,xs]**2; add(ys,xs,q/q.sum(),330,h/62)
    ys,xs=np.nonzero(A); add(ys,xs,None,60,h/20)
    P=np.array(P,float); Z=np.array([H[int(y),int(x)] for x,y in P]); L=np.array((-.5,-.62,.6)); L/=np.linalg.norm(L); s=2; out=Image.new("RGBA",(W*s,h*s)); d=ImageDraw.Draw(out); C=[np.array(hx(c),float) for c in ramp]
    for t in Delaunay(P).simplices:
        q=P[t]; c=q.mean(0); pts=[(q[i]*.6+c*.4) for i in range(3)]+[c]; ok=[(int(y),int(x)) for x,y in pts if A[min(int(y),h-1),min(int(x),W-1)]]
        if len(ok)<3: continue
        p=np.c_[q,Z[t]]; nn=np.cross(p[1]-p[0],p[2]-p[0]); nn/=np.linalg.norm(nn)+1e-9; nn*=np.sign(nn[2]) or 1
        v=.5*max(0,nn@L)+.55*np.mean([tone[a] for a in ok])**.9+.35*max(0,nn@L)**6-.05+rng.normal(0,.05); k=min(max(v,0),.999)*(len(C)-1); i=int(k); col=tuple(int(x) for x in C[i]+(C[i+1]-C[i])*(k-i))
        z=[tuple(a*s) for a in q]; d.polygon(z,fill=col+(255,)); d.line(z+[z[0]],fill=col+(255,),width=2)
    return out.resize((W,h),Image.LANCZOS)
if __name__=="__main__":
    out=Image.new("RGB",(2100,1150),"#6E1C2E"); x=10
    for m in (facet("knight-wine-lg",1080,300,GOLD),facet("king-light",900,240,GOLD),facet("rook-dark",700,200,BLK),facet("queen-light",800,240,BONE)): out.paste(m,(x,40),m); x+=m.width+20
    out.save(sys.argv[1])
