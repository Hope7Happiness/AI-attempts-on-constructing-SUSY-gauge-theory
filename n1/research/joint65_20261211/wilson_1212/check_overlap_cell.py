"""Exact finite algebra for overlap_cell_obstruction.md. Run with python3 -I -B."""
from sympy import I, Matrix, eye, LeviCivita, kronecker_product, symbols, simplify, zeros

pauli = (Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), Matrix.diag(1,-1))
J = [Matrix(3,3,lambda k,j: I*LeviCivita(i,j,k)) for i in range(3)]
for sign in (1,-1):
    spin = eye(2).col((1-sign)//2)
    v = Matrix([1, I*sign, 0])
    assert J[2]*v == sign*v
    assert (J[0]**2 + J[1]**2)*v == v
    assert (kronecker_product(pauli[0],J[0])+kronecker_product(pauli[1],J[1]))*kronecker_product(spin,v) == zeros(6,1)
a,b = symbols("a b", real=True)
s,c = 2*a/(1+a*a),(1-a*a)/(1+a*a)
t,d = 2*b/(1+b*b),(1-b*b)/(1+b*b)
for i,j in ((0,1),(0,2),(1,2)):
    u,w = eye(3).col(i),eye(3).col(j)
    x,y = c*eye(2)+I*s*pauli[i],d*eye(2)+I*t*pauli[j]
    q = 2*s*t*(c*t*u-s*d*w-c*d*u.cross(w))
    rhs = (1-2*s*s*t*t)*eye(2) + I*sum((q[k]*pauli[k] for k in range(3)),zeros(2))
    assert simplify(x*y*x.H*y.H - rhs) == zeros(2)
print("PASS: 2 spin-color weights and 3 symbolic plaquette pairs")

