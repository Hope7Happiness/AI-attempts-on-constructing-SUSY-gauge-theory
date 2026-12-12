import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE,'1','0.1']
import w39_free_cert as W
cap={}
def ic(K):
    cap['K']=(K.re.l+K.re.u)/2+1j*(K.im.l+K.im.u)/2; return np.zeros(K.re.l.shape[0],int)
W.inertia_cert=ic
rng=np.random.default_rng(3)
for b in (1,3):
  lev=W.Level(b)
  for kc in (np.array([0.9,1.3,1.8,2.4]),np.array([0.34,0.34,0.34,3.0]),np.array([0.02,0.03,0.05,2.7])):
    W.box_test(lev,0.2,kc[None],kc[None]); K0=cap['K'][0]
    hw=1e-3; rat=[]
    for _ in range(20):
        d=rng.uniform(-hw,hw,4); W.box_test(lev,0.2,(kc+d)[None],(kc+d)[None]); rat.append(np.linalg.norm(cap['K'][0]-K0,2)/hw)
    print(b,kc,'max ||dK||_2/hw_inf',max(rat))
