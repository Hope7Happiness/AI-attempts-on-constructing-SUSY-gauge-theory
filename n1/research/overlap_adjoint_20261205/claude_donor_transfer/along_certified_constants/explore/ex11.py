import sys, os, numpy as np, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE))
sys.dont_write_bytecode=True
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE]
import w39_cert as W
rng=np.random.default_rng(2)
for b,B in ((1,256),(3,8)):
    lev=W.Level(b); lev.NS=4; k=np.sort(rng.uniform(0.1,3,(B,4)),1)
    t=time.time(); ok,inf=W.box_test(lev,0.07,k-0.01,k+0.01); dt=time.time()-t
    print(b,'NS=4 per box ms %.1f'%(1000*dt/B),flush=True)
