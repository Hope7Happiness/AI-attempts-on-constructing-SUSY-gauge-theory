import numpy as np, itertools, sys
sys.path.insert(0,'.')
from fsym import *
for b in (1,3,9):
    m=12; amin=9; lmin=9
    for idx in itertools.combinations_with_replacement(range(m+1),4):
        k=np.array(idx)*np.pi/m
        P=(k[None,:]+TP*LS)/3; v=v_b(P,b).real
        a=1/(1+np.sum(v*v,-1))
        amin=min(amin,a[1:].min())
        X,d=XK_dense(k+1e-6*np.array([1,1.3,1.7,2.1]),b)
        lmin=min(lmin,np.linalg.eigvalsh((X+X.conj().T)/2).min())
    print(b,'min alpha_l (l!=0)',amin,'min lam(ReX)',lmin)
