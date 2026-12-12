"""Exact independent matrix, radial integral, and rational mass certificate."""
import itertools
import sympy as sy

I = sy.I
eye = sy.eye(2)
pauli = [sy.Matrix([[0,1],[1,0]]), sy.Matrix([[0,-I],[I,0]]), sy.diag(1,-1)]
gamma = [sy.kronecker_product(pauli[0],eye),
         sy.kronecker_product(pauli[1],eye),
         sy.kronecker_product(pauli[2],pauli[0]),
         sy.kronecker_product(pauli[2],pauli[1])]
unit = sy.eye(4)
for i,j in itertools.product(range(4),repeat=2):
    assert gamma[i]*gamma[j]+gamma[j]*gamma[i]==2*int(i==j)*unit
a,*b=sy.symbols("a b0 b1 b2 b3",real=True)
L = a*unit+I*sum((b[i]*gamma[i] for i in range(4)),sy.zeros(4))
V = I*gamma[2]
assert sy.expand(-sy.trace(L*V*L*V)-4*(a**2+sum(q*q for q in b)-2*b[2]**2))==0
m=sy.Symbol("m",positive=True)
p=sy.symbols("p:4",real=True)
d=m*m+sum(t*t for t in p)
aa=-2*m*p[1]/d**2
bb=[-int(i==1)/d+2*p[1]*p[i]/d**2 for i in range(4)]
assert sy.cancel(aa**2+sum(t**2 for t in bb)-1/d**2)==0
assert sy.cancel(4*(aa**2+sum(t*t for t in bb)-2*bb[2]**2)-4*(1/d**2-8*p[1]**2*p[2]**2/d**4))==0
v=sy.Symbol("v",positive=True)
i3=sy.integrate(v/2,(v,0,1))
i7=sy.integrate(v**3/2,(v,0,1))
assert (i3,i7)==(sy.Rational(1,4),sy.Rational(1,8))
assert (-4*i3+sy.Rational(64,24)*i7)/2==-sy.Rational(1,3)
assert sum(q*q for q in (-2,0,2))==8
m0=sy.Rational(1,2**24)
assert m0<sy.Rational(1,2592)
assert 16*3**5*(5*3+4*2)<90000
assert 2*16*3**5<8000
assert m0*(90000*25+8000)<sy.Rational(4,3)
assert -16*6*3*sy.Rational(1,3)==-96
print("16 Euclidean Clifford entries, 3 symbolic radial/spin identities, 2 exact radial integrals, and the preassigned rational mass margin passed")
