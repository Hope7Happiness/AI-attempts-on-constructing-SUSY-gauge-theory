#!/usr/bin/env python3
"""Finite exact identities; the analytic-integral proof is in the note."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import sympy as s
checks = []
def check(name, claim):
    assert bool(claim), name
    checks.append(name)
one = s.eye(4)
gamma = s.diag(1, 1, -1, -1)
chir = s.zeros(4)
for j in range(2):
    chir[j, j + 2] = chir[j + 2, j] = 1
check('full spin anticommutation', gamma*chir+chir*gamma == s.zeros(4))
check('full spin chirality unitary', chir.T*chir == one)
adj = s.Matrix([[0,-2,0],[2,0,0],[0,0,0]])
zero = s.zeros(12)
marks = []
for order, color, square, trace in [(1, adj, 4, 16),(2,adj**2,16,32)]:
    f = -s.kronecker_product(chir*(one-gamma)/2, color)
    b = -s.kronecker_product(chir*(one+gamma)/2, color.T)
    matrix = zero.row_join(f).col_join(b.row_join(zero))
    marks.append(matrix)
    for seam in [1,-1]:
        m = seam*matrix
        check(f'dimension order{order} seam{seam}', m.shape == (24,24))
        check(f'Hermitian order{order} seam{seam}', m.T == m)
        check(f'rank order{order} seam{seam}', m.rank() == 8)
        eigen = (m.T*m).eigenvals()
        check(f'singular multiplicities order{order} seam{seam}', eigen == {s.Integer(0):16,s.Integer(square):8})
        check(f'trace norm order{order} seam{seam}', sum(s.sqrt(k)*v for k,v in eigen.items()) == trace)
bad = marks[0].copy()
bad[12:24,0:12] = zero
check('omitted reverse hop negative control', bad.T != bad and bad.rank() == 4)
r = s.symbols('r',real=True)
den = 1-115200*(1-s.cos(r))
check('radial second derivative',s.simplify(s.diff(1/den,r,2)-115200*s.cos(r)/den**2-2*115200**2*s.sin(r)**2/den**3)==0)
check('radial first derivative',s.simplify(s.diff(1/den,r)-115200*s.sin(r)/den**2)==0)
check('radial denominator comparison',s.simplify(s.cos(r)-den-115199*(1-s.cos(r)))==0)
c = 1-Q(8,480**2)+Q(8,480**4)
claims = {
 'support radius':Q(1,400)-Q(1,6*400**3)>Q(1,480),
 'cosine support':c>Q(19999,20000),
 'exact tangential curvature':57600*c-1==57597+Q(1,115200),
 'radial curvature':57600-1>57597,
 'radial correction':Q(1,3)/(1-Q(1,60000))**2<1,
 'sign second derivative':16*Q(3,2)+Q(256,3)<128,
 'Pfaffian Hessian':Q(156*128+156**2*3*12,2)==448032,
 'conditional curvature':6*57597+2-448032==-102448,
 'large beta gap':(6*Q(19999,20000)-3)*2**16>102448,
 'all beta oscillation':936*Q(2,100)<19,
 'physical Haar coordinates':324-4==80+240 and 81-1==80,
 'retained derivative':3*156*3==1404,
 'mixed derivative':468<22**2 and 468*22==10296,
 'fine derivative':156**2*3==73008,
 'joint derivative':max(1404+10296,73008+10296)==83304<2**17,
 'source second moment':Q(3*2**34,3*4)==2**32,
 'centered exponential':Q(1,2)*Q(4,3)*2**32==Q(2**33,3),
 'largest centered rho':Q(2**33,3*2**16*16*159**2)==Q(8192,75843)<Q(1,8),
 'complete logarithm':Q(8,7)*Q(2**33,3)==Q(2**36,21),
}
for name,claim in claims.items(): check(name,claim)
raw=Path(__file__).with_name('original_collar_one_link_connected.md').read_bytes()
print(json.dumps({'status':'PASS','assertions':len(checks),'checks':checks,'proof_sha256':hashlib.sha256(raw).hexdigest(),'scope':'Full24-coordinate Wilson marks, symbolic radial derivatives and exact rational constants. No numerical integration or certification of analytic uniformity.'},indent=2))
