from itertools import permutations, product
from fractions import Fraction

def parity(p):
    return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])

def wedge(pair,p,s):
    i,j=pair
    return tuple(sorted((p[i],p[j]))), s[i]*s[j]*(1 if p[i]<p[j] else -1)

def chars(p,s,h):
    cols=[((0,1),(2,3),h),((0,2),(1,3),-h),((0,3),(1,2),h)]
    rows=[(0,1),(0,2),(0,3)]
    mat=[[0]*3 for _ in rows]
    for k,(a,b,c) in enumerate(cols):
        for pair,m in [(a,1),(b,c)]:
            q,v=wedge(pair,p,s)
            if q in rows: mat[rows.index(q)][k]+=m*v
    assert all(sum(abs(x) for x in r)==1 for r in mat)
    assert all(sum(abs(mat[i][j]) for i in range(3))==1 for j in range(3))
    tr=sum(mat[i][i] for i in range(3))
    tr2=sum(mat[i][j]*mat[j][i] for i in range(3) for j in range(3))
    e=sum(mat[i][i]**2 for i in range(3))-1
    return e,(tr*tr+tr2)//2-1-e

def group(thermal):
    for p in permutations(range(4)):
        if thermal and p[0]!=0: continue
        for s in product((-1,1),repeat=4):
            if parity(p)*s[0]*s[1]*s[2]*s[3]!=1: continue
            tr=sum(s[i] for i in range(4) if p[i]==i)
            tr2=sum(s[i]*s[p[i]] for i in range(4) if p[p[i]]==i)
            e,t=chars(p,s,1); em,tm=chars(p,s,-1)
            yield e,t,em,tm,(tr*tr+tr2)//2-1,1

for thermal,count,expect in [
    (False,192,(1,0,0,0,0,0)),(True,48,(1,1,1,1,0,0))]:
    g=list(group(thermal))
    pairs=((0,2),(1,3),(0,4),(1,4),(0,5),(1,5))
    got=tuple(Fraction(sum(row[i]*row[j] for row in g),len(g)) for i,j in pairs)
    assert len(g)==count and got==expect, (count,got,expect)
    print(count, tuple(int(v) for v in got))
