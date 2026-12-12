import warnings; warnings.filterwarnings("ignore")
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(7)
def herm(n): A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return (A+A.conj().T)/2
def sgn_with(n,npos):
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    d=np.array([1.]*npos+[-1.]*(n-npos)); return (U*d)@U.conj().T
def coiso(m,n):
    A=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n)); u,s,vh=np.linalg.svd(A,full_matrices=False); return u@vh
def ker(A,tol=1e-9):
    u,s,vh=np.linalg.svd(A); return vh[(s<tol).sum() and len(s)-(s<tol).sum():].conj().T if (s<tol).any() else np.zeros((A.shape[1],0))
def proj(B): return B@B.conj().T
def run(N,n,npos,s,trial):
    h=N//2; chi=np.diag([1.]*h+[-1.]*h); hc=n//2; chic=np.diag([1.]*hc+[-1.]*hc)
    eps=sgn_with(N,npos); D=0.5*(np.eye(N)+chi@eps)
    Q=np.zeros((n,N),complex); Q[:hc,:h]=coiso(hc,h); Q[hc:,h:]=coiso(hc,h)
    P=Q.conj().T@Q; I=np.eye(N); Ic=np.eye(n)
    M=D+s*P; G=np.linalg.inv(M); Dp=Ic-s*Q@G@Q.conj().T; Dc=(1+s)*Dp; epsp=chic@(2*Dc-Ic)
    r={}
    r['gw_s']=np.abs(Dp+Dp.conj().T-(2+2*s)*Dp.conj().T@Dp).max()
    r['gw_c']=np.abs(Dc+Dc.conj().T-2*Dc.conj().T@Dc).max()
    r['epsp_herm_inv']=max(np.abs(epsp-epsp.conj().T).max(),np.abs(epsp@epsp-Ic).max())
    frD=Q.conj().T@Dc@Q+I-P; fr2=I+s*P-s*(1+s)*P@G@P
    r['frakD_form']=np.abs(frD-fr2).max()
    epsW=Q.conj().T@epsp@Q+chi@(I-P)
    r['frakD_epsW']=np.abs(frD@epsW-chi@frD).max()
    KD=ker(D); KDc=ker(Dc); r['dimker']=(KD.shape[1],KDc.shape[1])
    if KD.shape[1]:
        QK=Q@KD; r['kerDc=QkerD']=np.abs(proj(np.linalg.qr(QK)[0])-proj(KDc)).max() if KDc.shape[1]==KD.shape[1] else 'dim mismatch'
        r['chi_ker_f']=np.round(np.linalg.eigvalsh(KD.conj().T@chi@KD),9).tolist()
        r['chi_ker_c']=np.round(np.linalg.eigvalsh(KDc.conj().T@chic@KDc),9).tolist() if KDc.shape[1] else []
    r['tr']=(np.trace(eps).real,np.trace(epsp).real,np.trace(epsW).real)
    Pf=proj(KD); Pc=proj(KDc)
    X0=frD.conj().T@D+Q.conj().T@Pc@Q@Pf
    r['X0_intertw']=np.abs(X0@eps-epsW@X0).max()
    sv=np.linalg.svd(X0,compute_uv=False); r['X0_norm']=sv.max(); r['X0_smin']=sv.min()
    svD=np.linalg.svd(D,compute_uv=False); sf=svD[svD>1e-9].min()
    svc=np.linalg.svd(Dc,compute_uv=False); sc=svc[svc>1e-9].min()
    k0=np.linalg.svd(Q@KD,compute_uv=False).min() if KD.shape[1] else 1.
    r['bound_k0sfsc']=k0*sf*sc; r['smin_ok']=bool(sv.min()>=k0*sf*sc*(1-1e-10))
    # Dc normal, ||D'_s||<=1/(1+s)
    r['Dc_normal']=np.abs(Dc@Dc.conj().T-Dc.conj().T@Dc).max(); r['normDp_x(1+s)']=np.linalg.norm(Dp,2)*(1+s)
    # (3.11)
    for u in (1,-1):
        Pu=0.5*(I+u*eps); Wu=0.5*(I+u*epsW); Xi=np.linalg.inv(X0)
        lake=X0@Pu; pine=Pu@Xi@Wu
        r[f'along{u}']=max(np.abs(pine@lake-Pu).max(),np.abs(lake@pine-Wu).max(),np.abs(Wu@X0@Pu-lake).max(),np.abs(Xi@Wu-pine).max())
    # (3.12)
    U0=X0@np.linalg.inv(sl.sqrtm(X0.conj().T@X0)); r['U0']=max(np.abs(U0.conj().T@U0-I).max(),np.abs(U0@eps-epsW@U0).max())
    return r
for trial,(N,n,npos,s) in enumerate([(12,4,7,1.),(12,4,8,0.5),(16,8,10,2.),(16,4,9,1.),(20,8,13,0.3)]):
    print((N,n,npos,s),run(N,n,npos,s,trial))
# (3.13): invertible D, two steps
N,n,m=16,8,4; h=N//2
chi=np.diag([1.]*h+[-1.]*h); eps=sgn_with(N,8); D=0.5*(np.eye(N)+chi@eps)
print('detD',abs(np.linalg.det(D)))
Q=np.zeros((n,N),complex); Q[:4,:8]=coiso(4,8); Q[4:,8:]=coiso(4,8)
Q1=np.zeros((m,n),complex); Q1[:2,:4]=coiso(2,4); Q1[2:,4:]=coiso(2,4)
def step(D,Q,s):
    G=np.linalg.inv(D+s*Q.conj().T@Q); return (1+s)*(np.eye(Q.shape[0])-s*Q@G@Q.conj().T)
s,s1=0.7,1.9; t=s/(1+s); t1=s1/(1+s1); t01=t*t1; s01=t01/(1-t01)
Dcc=step(step(D,Q,s),Q1,s1); D01=step(D,Q1@Q,s01)
print('compose',np.abs(Dcc-D01).max(), 'inv form',np.abs(np.linalg.inv(step(D,Q,s))-((1-t)*np.eye(n)+t*Q@np.linalg.inv(D)@Q.conj().T)).max())
