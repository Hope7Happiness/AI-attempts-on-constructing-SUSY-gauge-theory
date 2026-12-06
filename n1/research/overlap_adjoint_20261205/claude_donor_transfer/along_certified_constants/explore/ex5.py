import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE,'1','0.1']
import w39_free_cert as W
lev=W.Level(1)
k=np.array([0.9,1.3,1.8,2.4])
for hw in (1e-6,1e-4,1e-3,1e-2,3e-2,0.1):
    lo=(k-hw)[None]; hi=(k+hw)[None]
    ok,d=W.box_test(lev,0.2,lo,hi)
    al=d['al']; alc=d['alc']
    print(hw, ok, 'max wid alpha_l', (al.u-al.l).max(), 'wid alc',(alc.u-alc.l), 'dr_min',d['dr_min'])
