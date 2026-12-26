import numpy as np
from itertools import product
axes=range(4)
pairs=[(i,j) for i in axes for j in range(i,4)]
idx={}
for k,(i,j) in enumerate(pairs):idx[i,j]=idx[j,i]=k
# Equation (10), for one R component: p_m k_r (g_mn;rs - g_rs;mn + p_l d_lmn;rs - k_l d_lrs;mn).
# g is expanded in P_l R; d is symmetric in its first two derivative indices.
def D(l,m,n,r,s):return (idx[l,m]*4+n)*10+idx[r,s]
def G(l,m,n,r,s):return 400+(l*10+idx[m,n])*10+idx[r,s]
rows={}
def add(n,s,pidx,kidx,Pidx,c,sgn):
    for choices in product((False,True),repeat=len(kidx)):
        p=tuple(sorted([*pidx,*[a for a,t in zip(kidx,choices) if t]]))
        P=tuple(sorted([*Pidx,*[a for a,t in zip(kidx,choices) if not t]]))
        key=(n,s,p,P)
        row=rows.setdefault(key,np.zeros(800,dtype=np.int64))
        row[c]+=sgn*(-1)**sum(choices)
for l,m,n,r,s in product(axes,repeat=5):
    add(n,s,[m,l],[r],[],D(l,m,n,r,s),1)
    add(n,s,[m],[r],[l],G(l,m,n,r,s),1)
    add(n,s,[m],[r,l],[],D(l,r,s,m,n),-1)
    add(n,s,[m],[r],[l],G(l,r,s,m,n),-1)
S_low=np.stack([row for (n,s,p,P),row in rows.items() if len(P)<=1]);S_full=np.stack(list(rows.values()))
# Twice the coefficient map of u(p,k)=p b + k b^T; symmetrize d on l,m.
R=np.zeros((800,400),dtype=np.int64)
for l,m,n in product(axes,repeat=3):
    for r,s in pairs:
        w=2 if l==m else 1
        R[D(l,m,n,r,s),G(l,m,n,r,s)-400]+=w
        R[D(l,m,n,r,s),G(l,r,s,m,n)-400]-=w
        R[G(l,m,n,r,s),G(l,r,s,m,n)-400]=2
assert np.array_equal(R[400:]@R[400:].T,4*np.eye(400,dtype=np.int64))
assert np.all(S_low@R==0) and np.all(S_full@R==0)
def modrank(a,p):
    a=a.copy()%p
    r=0
    for c in range(a.shape[1]):
        v=np.flatnonzero(a[r:,c]);
        if not len(v):continue
        i=r+int(v[0]);a[[i,r]]=a[[r,i]]
        a[r,c:]=a[r,c:]*pow(int(a[r,c]),-1,p)%p
        ix=np.flatnonzero(a[r+1:,c])+r+1
        a[ix,c:]=(a[ix,c:]-a[ix,c,None]*a[r,c:])%p
        r+=1
        if r==a.shape[0]:break
    return r
print('low/full matrix sizes',S_low.shape,S_full.shape,'exact integer null map verified; lower block twice permutation')
for q in [1009,1013]:
    r=modrank(S_low,q);print('rank low mod',q,'=',r);assert r==400
print('rank over Q exactly 400 from modular lower bound + independent 400-dimensional rational kernel. Full constraints annihilate kernel.')
