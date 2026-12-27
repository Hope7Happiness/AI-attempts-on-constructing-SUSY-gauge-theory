"""Numerical AP regression with both bonds between coincident neighbors at n=2."""
import itertools
import numpy as np
from scipy.linalg import expm
assert __debug__
rng=np.random.default_rng(619)
n=2
sites=list(itertools.product(range(n),repeat=4))
num=len(sites)
size=num*12
links=list(itertools.product(range(num),range(4)))
def skew(v):
    a,b,c=v
    return np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])
def wrap(x):
    return sites.index(tuple(x%n)), (-1.)**int(sum(x//n))
def flip(i,mu):
    k,s=wrap(-np.array(sites[i])-np.eye(4,dtype=int)[mu])
    return k,np.array([s,s,1])
def inversion(v):
    out=v.copy()
    for i,mu in links:
        k,d=flip(i,mu)
        out[i,mu]=-d*v[k,mu]
    return out
q=[np.eye(2),np.array([[0,1j],[1j,0]]),np.array([[0.,1],[-1,0]]),np.diag([-1j,1j])]
g=[np.kron([[0.,1],[0,0]],u.conj().T)+np.kron([[0.,0],[1,0]],u) for u in q]
G=np.diag([1,1,-1,-1])
assert np.allclose(g[0]@g[1]@g[2]@g[3],G)
grad=np.tile(np.repeat([1,1,-1,-1],3),num)
def block(i):return slice(12*i,12*i+12)
def hlink(i,mu,T):
    k,s=wrap(np.array(sites[i])+np.eye(4,dtype=int)[mu])
    out=-np.kron(G@(np.eye(4)-g[mu]),T@np.diag([1.,1.,s]))/2
    return k,out
def make(v):
    return {(i,mu):expm(skew(v[i,mu])) for i,mu in links}
def operator(rot):
    H=np.diag(3.*grad).astype(complex)
    for i,mu in links:
        k,h=hlink(i,mu,rot[i,mu])
        H[block(i),block(k)]+=h
        H[block(k),block(i)]+=h.conj().T
    e,w=np.linalg.eigh(H)
    D=(np.eye(size)+grad[:,None]*((w*np.sign(e))@w.conj().T))/2
    assert min(abs(e))>.7
    return D,e,w
def panel():
    raw=rng.uniform(-1,1,(num,4,3))*.00031
    v=(raw+inversion(raw))/2
    assert np.allclose(v,inversion(v))
    rot=make(v)
    D,e,w=operator(rot)
    obs=np.zeros_like(D)
    for i,p in enumerate(sites):
        k,s=wrap(-np.array(p))
        obs[block(i),block(k)]=np.tile([1.,1.,s],4)*np.eye(12)
    assert np.linalg.norm(obs@D@obs-D.conj().T)<1e-11
    assert np.linalg.norm(D+D.conj().T-2*D.conj().T@D)<1e-11
    cols=[]
    for sign in [1,-1]:
        P=np.eye(size)[:,grad==sign]
        _,d,V=np.linalg.svd(D@P,full_matrices=False)
        assert sum(d<1e-9)==4 and d[-5]>.2
        cols.append(P@V.conj().T[:,-4:])
    plus,minus=cols
    # Derivative of sign by differences in the Wilson basis.
    diff=np.sign(e[:,None])-np.sign(e)
    weight=np.divide(diff,e[:,None]-e,out=np.zeros_like(diff),where=diff!=0)
    a=-(minus.conj().T@w)/2
    b=w.conj().T@plus
    deriv=[]
    for i,mu in links:
        for unit in np.eye(3):
            k,dh=hlink(i,mu,skew(unit)@rot[i,mu])
            c=w[block(i)].conj().T@dh@w[block(k)]
            opening=a@(weight*(c+c.conj().T))@b
            deriv.append(np.r_[opening.real.ravel(),opening.imag.ravel()])
    deriv=np.array(deriv).T
    vals=np.linalg.svd(deriv,compute_uv=False)
    rank=sum(vals>1e-10)
    print("2^4 full AP inversion kernel 4+4, opening rank",rank,
          "singular 16 and 17",vals[15:17])
    assert rank==16
    speed=rng.normal(size=v.shape)
    ds=deriv@speed.ravel()
    pred=ds[:16].reshape(4,4)+1j*ds[16:].reshape(4,4)
    ss=np.linalg.svd(pred,compute_uv=False)
    assert min(ss)>1e-8 and ss[0]-ss[2]>1e-8
    h=1.e-6
    def opened(step):
        return operator({l:expm(step*skew(speed[l]))@rot[l] for l in links})[0]
    wide=opened(h)
    approx=minus.conj().T@(wide-opened(-h))@plus/(2*h)
    assert np.linalg.norm(approx-pred)<2.e-8
    assert np.linalg.norm(obs@wide@obs-wide.conj().T)>1.e-6
    small=np.linalg.svd(wide,compute_uv=False)[-8:]/h
    print("opening prediction",ss,"actual heights / h",small)
    assert max(abs(small-np.repeat(ss,2)))<2.e-6
    # Independent AP seam check using a distributed fundamental holonomy.
    R=[expm(skew([0,0,np.pi*sum(x)/n])) for x in sites]
    for i,mu in links:
        k,s=wrap(np.array(sites[i])+np.eye(4,dtype=int)[mu])
        gnext=expm(skew([0,0,np.pi*(sum(sites[i])+1)/n]))
        assert np.allclose(s*R[i]@rot[i,mu]@gnext.T@R[k],R[i]@rot[i,mu]@np.diag([1.,1.,s]))
    print("64 signed frame transitions, two-sided derivative and inversion mutation PASS")
if __name__=="__main__":
    panel()
