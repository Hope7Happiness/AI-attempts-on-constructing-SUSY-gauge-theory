"""Exact free four-bilinear cumulant using crossing parity and color graph components.
Independent of recursive Pfaffian and explicit 3-color assignment loops.
"""
import sympy as S
from itertools import combinations
I=S.I;Z=S.zeros(2);Id=S.eye(2);e=S.Matrix([[0,1],[-1,0]])
pa=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.diag(1,-1)]
G=[Z.row_join(Id).col_join(Id.row_join(Z))]+[(Z.row_join(I*p)).col_join((-I*p).row_join(Z)) for p in pa]
C=S.diag(-e,e);Ci=C.inv()
for m in range(4):
 assert C*G[m]==(C*G[m]).T
 for n in range(4):assert G[m]*G[n]+G[n]*G[m]==2*int(m==n)*S.eye(4)
Xs=[(0,0,0,0),(0,1,0,0),(0,0,1,0),(1,0,0,1)]
spin=[(0,1),(2,3),(0,1),(2,3)]
W={}
for i,j in combinations(range(4),2):
 d=[a-b for a,b in zip(Xs[i],Xs[j])];r2=sum(a*a for a in d)
 W[i,j]=S.Rational(36,r2*r2)*sum((a*g for a,g in zip(d,G)),S.zeros(4))*Ci
 W[j,i]=-W[i,j].T
def pairs(A):
 if not A:
  yield ()
  return
 i,*rest=A
 for j in rest:
  for r in pairs([k for k in rest if k!=j]):yield ((i,j),)+r
def expectation(vs):
 rows=[(v,k) for v in vs for k in spin[v]]
 s=0
 for p in pairs(list(range(len(rows)))):
  if any(rows[a][0]==rows[b][0] for a,b in p):continue
  crossings=sum(a<c<b<d or c<a<d<b for (a,b),(c,d) in combinations(p,2))
  par={v:v for v in vs}
  def find(v):
   while par[v]!=v:v=par[v]
   return v
  val=(-1)**crossings
  for a,b in p:
   i,k=rows[a];j,l=rows[b];val*=W[i,j][k,l];par[find(i)]=find(j)
  nc=len({find(i)for i in vs})
  s+=val*3**nc
 return S.simplify(s*(-1)**sum(v%2==0 for v in vs))
full=expectation([0,1,2,3])
disc=[expectation([a,b])*expectation([c,d])for a,b,c,d in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]]
val=S.Rational(full-sum(disc),36**4)
assert (full,disc,val)==(656100,[559872,0,236196],-S.Rational(1,12)),(full,disc,val)
print("PASS exact independent matchings/color-component counting",full,disc,val)
