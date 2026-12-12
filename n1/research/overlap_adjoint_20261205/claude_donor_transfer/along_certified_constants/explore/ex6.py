import sys, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.dirname(HERE))
ROUTE=sys.argv[1]; sys.argv=[sys.argv[0],ROUTE,'1','0.1']
import w39_free_cert as W
orig=W.inertia_cert
def ic(K):
    Kc=(K.re.l+K.re.u)/2+1j*(K.im.l+K.im.u)/2
    rad=np.hypot((K.re.u-K.re.l)/2,(K.im.u-K.im.l)/2)
    e,V=np.linalg.eigh(0.5*(Kc+np.conj(np.swapaxes(Kc,1,2))))
    print(' eig Kc',np.round(e[0],4)); print(' |rad|_2<=',np.linalg.norm(rad[0],2), 'max rad', rad[0].max())
    print(' max |Kc|', np.abs(Kc[0]).max())
    return orig(K)
W.inertia_cert=ic
lev=W.Level(1)
k=np.array([0.9,1.3,1.8,2.4])
for hw in (1e-3,1e-2):
    ok,d=W.box_test(lev,0.2,(k-hw)[None],(k+hw)[None]); print(hw,ok)
