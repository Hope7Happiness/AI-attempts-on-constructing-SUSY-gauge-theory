import sys, os, numpy as np, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE]
import w39_cert as W
rng=np.random.default_rng(2)
for b,B in ((1,256),(3,8)):
    lev=W.Level(b); k=np.sort(rng.uniform(0.1,3,(B,4)),1)
    t=time.time(); ok,inf=W.box_test(lev,0.1,k-0.005,k+0.005); dt=time.time()-t
    print(b,'per box ms',1000*dt/B,'cert frac',ok.mean(), 'eps/hw median',np.median(inf['eps'])/0.005, 'marg median',np.median(inf['marg']),flush=True)
