import sys, os, numpy as np, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE]
import w39_cert as W
from fsym import XK_dense
rng=np.random.default_rng(1)
for b in (1,3):
    lev=W.Level(b)
    ks=[np.sort(rng.uniform(0,np.pi,4)) for _ in range(3)]+[np.zeros(4),np.array([0,0,0,2.78]),np.array([.3355,.3355,.3355,np.pi-0.01])]
    for NS in (1,4,8):
        lev.NS=NS
        for k in ks:
            X,_=XK_dense(k+1e-7*np.array([1,1.3,1.7,2.1]),b); lam=np.linalg.eigvalsh((X+X.conj().T)/2).min()
            r=[bool(W.box_test(lev,lam+d,k[None].copy(),k[None].copy())[0][0]) for d in (-1e-4,1e-4)]
            mu=0.7*lam if b==1 else 0.5*lam; out=[]
            for hw in (1e-3,1e-2):
                lo=np.maximum(k-hw,0)[None]; hi=np.minimum(k+hw,np.pi)[None]
                t=time.time(); ok,inf=W.box_test(lev,mu,lo,hi)
                out.append((hw,bool(inf['mv'][0]),round(float(inf['marg'][0]),4),round(float(inf['eps'][0]),4)))
            print(b,NS,np.round(k,3),round(lam,5),'OK' if r==[True,False] else 'MISMATCH', out, flush=True)
