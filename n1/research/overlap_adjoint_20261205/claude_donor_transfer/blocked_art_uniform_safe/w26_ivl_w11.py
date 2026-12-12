# minimal rigorous real/complex interval arithmetic on numpy arrays (outward rounding by nextafter;
# libm sin/cos/sinh/cosh widened by 2e-15 rel + 1e-15 abs)
import numpy as np, itertools
INF=np.inf
dn=lambda x: np.nextafter(x,-INF)
up=lambda x: np.nextafter(x,INF)
class R:
    __slots__=('l','u')
    def __init__(s,l,u=None):
        s.l=np.asarray(l,float); s.u=np.asarray(l if u is None else u,float)
    def __add__(a,b):
        b=_r(b); return R(dn(a.l+b.l),up(a.u+b.u))
    __radd__=__add__
    def __sub__(a,b):
        b=_r(b); return R(dn(a.l-b.u),up(a.u-b.l))
    def __rsub__(a,b): return _r(b)-a
    def __neg__(a): return R(-a.u,-a.l)
    def __mul__(a,b):
        b=_r(b); p=np.stack([a.l*b.l,a.l*b.u,a.u*b.l,a.u*b.u])
        return R(dn(p.min(0)),up(p.max(0)))
    __rmul__=__mul__
    def sqr(a):
        l2=a.l*a.l; u2=a.u*a.u
        lo=np.where(a.l>=0,l2,np.where(a.u<=0,u2,0.)); hi=np.maximum(l2,u2)
        return R(dn(lo),up(hi))
    def inv(a):
        bad=(a.l<=0)&(a.u>=0)
        lo=np.where(bad,-INF,dn(1/a.u)); hi=np.where(bad,INF,up(1/a.l))
        return R(lo,hi)
    def __truediv__(a,b): return a*_r(b).inv()
    def __rtruediv__(a,b): return _r(b)*a.inv()
    def sqrt(a):
        lo=np.where(a.l>0,dn(np.sqrt(np.maximum(a.l,0))),0.)
        return R(lo,up(np.sqrt(np.maximum(a.u,0))))
    def mag(a): return np.maximum(np.abs(a.l),np.abs(a.u))
    def wid(a,rel=2e-15,ab=1e-15):
        return R(a.l-np.abs(a.l)*rel-ab, a.u+np.abs(a.u)*rel+ab)
def _r(b): return b if isinstance(b,R) else R(b)
TWOPI=R(dn(2*np.pi),up(2*np.pi)*(1+4e-16))
def _hits(l,u,ph):  # exists k: l <= ph+2pi k <= u (conservative)
    k1=np.ceil((l-ph-1e-9)/(2*np.pi)); k2=np.floor((u-ph+1e-9)/(2*np.pi))
    return k1<=k2
def rcos(a):
    cl=np.cos(a.l); cu=np.cos(a.u)
    lo=np.minimum(cl,cu); hi=np.maximum(cl,cu)
    big=(a.u-a.l)>=6.0
    hi=np.where(big|_hits(a.l,a.u,0.),1.,hi); lo=np.where(big|_hits(a.l,a.u,np.pi),-1.,lo)
    return R(lo,hi).wid()
def rsin(a):
    sl=np.sin(a.l); su=np.sin(a.u)
    lo=np.minimum(sl,su); hi=np.maximum(sl,su)
    big=(a.u-a.l)>=6.0
    hi=np.where(big|_hits(a.l,a.u,np.pi/2),1.,hi); lo=np.where(big|_hits(a.l,a.u,-np.pi/2),-1.,lo)
    return R(lo,hi).wid()
def rsinh(a): return R(np.sinh(a.l),np.sinh(a.u)).wid()
def rcosh(a):
    cl=np.cosh(a.l); cu=np.cosh(a.u)
    lo=np.where(a.l>=0,cl,np.where(a.u<=0,cu,1.)); hi=np.maximum(cl,cu)
    return R(lo,hi).wid()
class C:
    __slots__=('re','im')
    def __init__(s,re,im=None): s.re=_r(re); s.im=_r(0.*np.asarray(s.re.l) if im is None else im)
    def __add__(a,b): b=_c(b); return C(a.re+b.re,a.im+b.im)
    __radd__=__add__
    def __sub__(a,b): b=_c(b); return C(a.re-b.re,a.im-b.im)
    def __rsub__(a,b): return _c(b)-a
    def __neg__(a): return C(-a.re,-a.im)
    def __mul__(a,b):
        if isinstance(b,(R,float,int,np.ndarray)) : b=_r(b); return C(a.re*b,a.im*b)
        return C(a.re*b.re-a.im*b.im, a.re*b.im+a.im*b.re)
    __rmul__=__mul__
    def sqr(a): return C(a.re.sqr()-a.im.sqr(), 2.*(a.re*a.im))
    def abs2(a): return a.re.sqr()+a.im.sqr()
    def inv(a):
        d=a.abs2().inv(); return C(a.re*d,(-a.im)*d)
    def __truediv__(a,b): return a*_c(b).inv()
    def sqrt(a):  # principal; requires re>0 (else returns flag via nan-free inf)
        r=a.abs2().sqrt(); x=((r+a.re)*0.5).sqrt()
        return C(x, a.im*(x*2.).inv())
def _c(b): return b if isinstance(b,C) else C(b)
def ccos(t):
    cx=rcos(t.re); sx=rsin(t.re); ch=rcosh(t.im); sh=rsinh(t.im)
    return C(cx*ch, -(sx*sh))
def csin(t):
    cx=rcos(t.re); sx=rsin(t.re); ch=rcosh(t.im); sh=rsinh(t.im)
    return C(sx*ch, cx*sh)
ALI=[l for l in itertools.product((-1,0,1),repeat=4) if any(l)]
def fine(t):
    c=[ccos(x) for x in t]; s=[csin(x) for x in t]
    b=3.-(c[0]+c[1]+c[2]+c[3]); S=s[0].sqr()+s[1].sqr()+s[2].sqr()+s[3].sqr()
    h=b.sqr()+S
    okh=h.re.l>0
    om=h.sqrt()
    w=None
    for x in c:
        f=((1.+2.*x)*(1/3.)).sqr() if False else (((x*2.)+1.).sqr())
        w=f if w is None else w*f
    w=w*R(dn(1/6561.),up(1/6561.))
    return b,s,S,om,w,okh
def eps_box(pl,pu,yl,yu):
    """p real in [pl,pu] (lists of 4 arrays), Im p in [yl,yu]. returns (alpha,beta[4]) complex intervals, ok flag"""
    P=[C(R(pl[m],pu[m]),R(yl[m],yu[m])) for m in range(4)]
    third=R(dn(1/3.),up(1/3.))
    t0=[x*third for x in P]
    b0,s0,S0,om0,w0,ok=fine(t0)
    r=[None]*4
    for l in ALI:
        t=[(P[m]+TWOPI*float(l[m]))*third if l[m] else t0[m] for m in range(4)]
        b,s,S,om,w,okh=fine(t); ok=ok&okh
        d=om+b; d2=d.abs2(); ok=ok&(d2.l>0)
        f=w*d.inv()
        for m in range(4):
            term=f*s[m]; r[m]=term if r[m] is None else r[m]+term
    a=w0*(om0-b0)
    Nv=[a*s0[m]+S0*r[m] for m in range(4)]
    sr=s0[0]*r[0]+s0[1]*r[1]+s0[2]*r[2]+s0[3]*r[3]
    rr=r[0].sqr()+r[1].sqr()+r[2].sqr()+r[3].sqr()
    Nt=a.sqr()+2.*(a*sr)+S0*rr
    den=S0+Nt*0.25
    dd=den.abs2(); ok=ok&(dd.l>0)
    di=den.inv()
    al=(S0-Nt*0.25)*di; be=[x*di for x in Nv]   # 2*theta=1
    return al,be,ok
def normbound(al,be):
    re=np.sqrt(sum(x.re.mag()**2 for x in [al]+be)); im=np.sqrt(sum(x.im.mag()**2 for x in [al]+be))
    return up(up(re)+up(im))*(1+1e-14)
