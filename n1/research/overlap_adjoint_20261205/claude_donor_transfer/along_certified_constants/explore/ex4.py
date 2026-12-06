import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE,'1','0.1']
import w39_free_cert as W
from fsym import XK_dense
rng=np.random.default_rng(1)
for b in (1,3):
    lev=W.Level(b); bad=0
    ks=[np.sort(rng.uniform(0,np.pi,4)) for _ in range(12)]+[np.array([0,0,0,0.]),np.array([0,0,0,2.78]),np.array([.3355,.3355,.3355,np.pi]),np.array([0,0,1e-3,1.])]
    for k in ks:
        kk=k+1e-7*np.array([1,1.3,1.7,2.1])
        X,_=XK_dense(kk,b); lam=np.linalg.eigvalsh((X+X.conj().T)/2).min()
        res=[]
        for d in (-1e-3,1e-3):
            ok,_=W.box_test(lev,lam+d,k[None].copy(),k[None].copy())
            res.append(bool(ok[0]))
        print(b,np.round(k,3),round(lam,6),res, 'OK' if res==[True,False] else 'MISMATCH')
