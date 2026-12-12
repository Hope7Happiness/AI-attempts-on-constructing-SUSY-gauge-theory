"""Numerical (float64, NOT certified) kernel moments of E_b = F^{-1} eps_b on an N^4 grid.
usage: python3 -I w26_moments.py b N [K]   (b=0 means b->infinity with alias cutoff |l_mu|<=K)
eps_b from [BASC] T2(b) form (alpha,beta); grid p_n=(2n+1-N)pi/N; symmetry reduction to sorted |p|.
Outputs JSON line: m0, m1, M2, 6 m1^2, K1 over ball |z_i|_1<=R (R=6), alias-error proxy."""
import numpy as np, itertools, sys, json, time
TWO_PI=2*np.pi
b=int(sys.argv[1]); N=int(sys.argv[2]); K=int(sys.argv[3]) if len(sys.argv)>3 else None
binf=(b==0)
def sincf(z): return np.where(np.abs(z)<1e-14,1.0,np.sin(z)/np.where(np.abs(z)<1e-14,1.0,z))
if binf:
    r=np.arange(-K,K+1)
else:
    h=(b-1)//2; r=np.arange(-h,h+1)
L=np.stack(np.meshgrid(r,r,r,r,indexing='ij'),-1).reshape(-1,4)
L=L[np.any(L!=0,axis=1)].astype(float)
def alpha_beta(p):
    """p: (P,4) real. returns alpha (P,), beta (P,4)"""
    if binf:
        P=p.copy(); a=2*np.prod(sincf(p/2)**2,-1); bth=2.0
    else:
        z=p/b; P=b*np.sin(z); w0=np.prod((sincf(p/2)/sincf(z/2))**2,-1)
        u=1-np.cos(z); U=u.sum(-1); e=U**2-(u**2).sum(-1); a=w0*(np.sqrt(1+e)-U+1); bth=2*b/(b+1)
    rho=np.zeros_like(p)
    CH=max(1,300000//len(p))
    for i in range(0,len(L),CH):
        q=p[:,None,:]+TWO_PI*L[None,i:i+CH,:]
        if binf:
            w=np.prod((2*np.sin(p/2)[:,None,:]/q)**2,-1)
            g=2*q/(q*q).sum(-1)[...,None]
        else:
            t=q/b
            w=np.prod((np.sin(q/2)/(b*np.sin(t/2)))**2,-1)
            u=1-np.cos(t); U=u.sum(-1); e=U**2-(u**2).sum(-1)
            g=np.sin(t)/(np.sqrt(1+e)+U-1)[...,None]/b
        rho+=(w[...,None]*g).sum(1)
    Sig=(P*P).sum(-1); Nt=a**2+2*a*(P*rho).sum(-1)+Sig*(rho*rho).sum(-1)
    f=Sig+bth**2*Nt
    return (Sig-bth**2*Nt)/f, 2*bth*(a[:,None]*P+Sig[:,None]*rho)/f[:,None]
t0=time.time()
pg=(2*np.arange(N)+1-N)*np.pi/N
half=N//2
# unique sorted index tuples of |p| (indices into pg[half:])
reps=np.array(list(itertools.combinations_with_replacement(range(half),4)))
pr=pg[half:][reps]
al_r=np.empty(len(reps)); be_r=np.empty((len(reps),4))
B=64
for i in range(0,len(reps),B):
    a_,b_=alpha_beta(pr[i:i+B]); al_r[i:i+B]=a_; be_r[i:i+B]=b_
t1=time.time()
# reconstruct full grid
idx=np.arange(N); m=np.where(idx>=half,idx-half,half-1-idx); sg=np.where(idx>=half,1.,-1.)
G=np.stack(np.meshgrid(idx,idx,idx,idx,indexing='ij'),-1).reshape(-1,4)
M=m[G]; S=sg[G]
order=np.argsort(M,axis=1,kind='stable'); Ms=np.take_along_axis(M,order,1)
# rank of sorted tuple
lut={tuple(r):k for k,r in enumerate(reps)}
code=((Ms[:,0]*half+Ms[:,1])*half+Ms[:,2])*half+Ms[:,3]
codes_r=((reps[:,0]*half+reps[:,1])*half+reps[:,2])*half+reps[:,3]
pos=np.searchsorted(codes_r,code)
alpha=al_r[pos]
inv=np.argsort(order,axis=1)  # original axis mu sits at sorted position inv[mu]
beta=np.take_along_axis(be_r[pos],inv,1)*S
del G,M,Ms,code,pos
alpha=alpha.reshape(N,N,N,N); beta=beta.reshape(N,N,N,N,4)
# E_N(z)=N^-4 sum eps(p_n) e^{-i p_n z}; p_n=(2n+1-N)pi/N -> phase factor
def ft(f):
    F=np.fft.fftn(f,axes=(0,1,2,3))/N**4
    z=np.fft.fftfreq(N,1/N).astype(int)
    ph=np.exp(-1j*(1-N)*np.pi/N*z)
    for ax in range(4):
        sh=[1]*f.ndim; sh[ax]=N; F=F*ph.reshape(sh)
    return F,z
Ah,z=ft(alpha); Bh=np.stack([ft(beta[...,mu])[0] for mu in range(4)],-1)
del alpha,beta
nE=np.abs(Ah.real)+np.abs(Ah.imag)*0+0  # alpha-hat real up to roundoff
nE=np.sqrt(Ah.real**2+Ah.imag**2)+np.sqrt((np.abs(Bh)**2).sum(-1))
Z=np.stack(np.meshgrid(z,z,z,z,indexing='ij'),-1)
aZ=np.abs(Z).astype(float)
s2=sum(aZ[...,i]*aZ[...,j] for i in range(4) for j in range(i+1,4))
m0=nE.sum(); m1=(nE*aZ[...,0]).sum(); M2=(nE*s2).sum()
imax=max(np.abs(Ah.imag).max(), np.abs(Bh.real).max())
# K1 over ball |z|_1<=R using exact 4x4 products: E=alpha Gamma0 + beta.Gamma, Gamma Hermitian Clifford
R=6
l1=aZ.sum(-1); sel=l1<=R
zs=Z[sel]; As=Ah[sel].real; Bs=Bh[sel].imag  # E = As G0 + i Bs.G
# Clifford rep: Gamma_a for a=0..4, 4x4 Hermitian anticommuting
s0=np.eye(2);sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);szm=np.array([[1,0],[0,-1]])
Gm=[np.kron(sx,s0),np.kron(sy,s0),np.kron(szm,sx),np.kron(szm,sy),np.kron(szm,szm)]
Es=As[:,None,None]*Gm[0]+1j*sum(Bs[:,mu,None,None]*Gm[mu+1] for mu in range(4))
az=np.abs(zs).astype(float)
K1b=0.
for i in range(len(Es)):
    pr_=np.einsum('ij,njk->nik',Es[i],Es)
    nrm=np.linalg.norm(pr_,ord=2,axis=(1,2))
    cross=(az[i][None,:]*0+0)
    w=sum(az[:,mu]*az[i,nu] for mu in range(4) for nu in range(4) if mu!=nu)
    K1b+=0.5*(nrm*w).sum()
out=dict(b=('inf' if binf else b),N=N,K=K,m0=float(m0),m1=float(m1),M2=float(M2),six_m1sq=float(6*m1**2),K1_ball6=float(K1b),
         maxE_far=float(nE[np.abs(Z).max(-1)>=N//2-1].max()),imag_residual=float(imax),n_aliases=int(len(L)),t_eval=t1-t0,t_total=time.time()-t0)
print(json.dumps(out))
