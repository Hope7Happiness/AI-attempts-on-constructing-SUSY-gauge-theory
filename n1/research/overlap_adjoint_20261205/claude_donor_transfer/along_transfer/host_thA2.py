import warnings; warnings.filterwarnings('ignore')
import numpy as np, scipy.linalg as sl
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'host_thA.py')).read().split('for trial')[0])
rng=np.random.default_rng(11)
def mixed_eps(N,kp,km,npos_rest):
    h=N//2; I=np.eye(N)
    Vp=np.zeros((N,kp),complex); Vp[:h]=np.linalg.qr(rng.normal(size=(h,kp))+1j*rng.normal(size=(h,kp)))[0]
    Vm=np.zeros((N,km),complex); Vm[h:]=np.linalg.qr(rng.normal(size=(h,km))+1j*rng.normal(size=(h,km)))[0]
    V=np.hstack([Vp,Vm]); Pk=V@V.conj().T
    Cperp=sl.null_space(V.conj().T)
    m=Cperp.shape[1]; U,_=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    d=np.array([1.]*npos_rest+[-1.]*(m-npos_rest)); R=Cperp@(U*d)@U.conj().T@Cperp.conj().T
    return -Vp@Vp.conj().T+Vm@Vm.conj().T+R
import types
for (N,n,kp,km,npr,s) in [(16,8,1,2,7,1.),(20,8,2,1,9,0.6),(24,12,2,2,10,1.5)]:
    h=N//2; chi=np.diag([1.]*h+[-1.]*h); hc=n//2; chic=np.diag([1.]*hc+[-1.]*hc)
    eps=mixed_eps(N,kp,km,npr); D=0.5*(np.eye(N)+chi@eps)
    Q=np.zeros((n,N),complex); Q[:hc,:h]=coiso(hc,h); Q[hc:,h:]=coiso(hc,h)
    P=Q.conj().T@Q; I=np.eye(N); Ic=np.eye(n)
    G=np.linalg.inv(D+s*P); Dp=Ic-s*Q@G@Q.conj().T; Dc=(1+s)*Dp; epsp=chic@(2*Dc-Ic)
    epsW=Q.conj().T@epsp@Q+chi@(I-P); frD=Q.conj().T@Dc@Q+I-P
    KD=ker(D); KDc=ker(Dc)
    X0=frD.conj().T@D+Q.conj().T@proj(KDc)@Q@proj(KD)
    sv=np.linalg.svd(X0,compute_uv=False)
    svD=np.linalg.svd(D,compute_uv=False); sf=svD[svD>1e-9].min(); svc=np.linalg.svd(Dc,compute_uv=False); sc=svc[svc>1e-9].min()
    k0=np.linalg.svd(Q@KD,compute_uv=False).min()
    print((N,n,kp,km,s),'gw',np.abs(Dc+Dc.conj().T-2*Dc.conj().T@Dc).max(),'ker',KD.shape[1],KDc.shape[1],
      'chi_f',np.round(np.linalg.eigvalsh(KD.conj().T@chi@KD),8),'chi_c',np.round(np.linalg.eigvalsh(KDc.conj().T@chic@KDc),8),
      'tr',np.round([np.trace(eps).real,np.trace(epsp).real,np.trace(epsW).real],8),
      'X0eps',np.abs(X0@eps-epsW@X0).max(),'norm',sv.max(),'smin',sv.min(),'>=',k0*sf*sc)
# (4.1): eps'' random involution, art = eps''+Delta hermitian
for n,dn in [(10,0.3),(12,0.8),(14,0.95)]:
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); e2=(U*np.array([1.]*(n//2)+[-1.]*(n-n//2)))@U.conj().T
    Dl=herm(n); Dl*=dn/np.linalg.norm(Dl,2); art=e2+Dl
    w,V=np.linalg.eigh(art); ea=(V*np.sign(w))@V.conj().T
    d=np.linalg.norm(0.5*(ea-e2),2); print('4.1',n,dn,d,'<=',dn/(2-dn),d<=dn/(2-dn))
