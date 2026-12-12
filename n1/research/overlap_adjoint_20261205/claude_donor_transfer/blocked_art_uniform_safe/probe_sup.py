# float probe (NOT rigorous): sup over x of |c(x+i eta sigma)|_2, sigma patterns, b in {9,27,inf(K=6)}
import sys,os; sys.path.insert(0,os.getcwd())
import numpy as np, itertools, warnings; warnings.filterwarnings('ignore')
from w26_symbol import pieces
rng=np.random.default_rng(5)
g=np.linspace(0,np.pi,7)
X=np.array(list(itertools.combinations_with_replacement(g,4)))
X=np.concatenate([X,np.sort(rng.uniform(0,np.pi,(600,4)),1)])
SG=[s for s in itertools.product((1.,-1.),repeat=4) if s[0]==1.]
for eta in [float(a) for a in sys.argv[1:]]:
    row=[]
    for b,K in [(9,None),(None,6)]:
        best=0; bx=None
        for sg in SG:
            d=pieces(X+1j*eta*np.array(sg),b,K,budget=200000)
            c=np.concatenate([d['alpha'][:,None],d['beta']],1); v=np.sqrt((np.abs(c)**2).sum(1))
            i=np.nanargmax(v)
            if v[i]>best: best=v[i]; bx=(X[i].round(2),sg)
        row.append((b,round(best,4),bx))
    print(eta,row,flush=True)
