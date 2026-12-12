"""Independent finite sign check for the overlap reflected tangent kernels."""
from itertools import combinations, product
from math import isqrt
from sympy import I, Matrix, diag, eye, zeros

# YM/CF/Lattice/Cliff.lean, original Nov. convention.
pauli = [Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), diag(1,-1)]
gamma = [zeros(2).row_join(-I*s).col_join((I*s).row_join(zeros(2))) for s in pauli]
gamma.append(zeros(2).row_join(eye(2)).col_join(eye(2).row_join(zeros(2))))
charge = diag(-I*pauli[1], I*pauli[1])
chirality = diag(1,1,-1,-1)
assert gamma[0]*gamma[1]*gamma[2]*gamma[3] == chirality
assert charge.H == -charge == charge.inv()
reflection = charge * gamma[3]
assert reflection.T == reflection and reflection**2 == eye(4)
planes = list(combinations(range(4),2))
parity = diag(*[-1 if j==3 else 1 for _,j in planes])
count = 3
directions = 0
for tup in product(range(-4,5), repeat=3):
    p = Matrix(tup)
    w = isqrt(int(p.dot(p)))
    if not w or w*w != p.dot(p):
        continue
    directions += 1
    dot = sum((gamma[i]*p[i] for i in range(3)), zeros(4))
    spin = reflection * (-gamma[3] - I*dot/w) * charge
    assert spin == charge*(eye(4) + I*gamma[3]*dot/w)*charge.H
    assert spin.H.expand() == spin.expand()
    assert (spin**2 - 2*spin).expand() == zeros(4)
    assert spin.trace() == 4
    # Derivatives in the first (reflected) argument, before vector parity.
    d = (I*p).col_join(Matrix([w]))
    curl = Matrix.vstack(*[d[i]*eye(4)[j,:] - d[j]*eye(4)[i,:] for i,j in planes])
    reflected = -parity * curl * curl.T
    transverse = eye(3) - p*p.T/(w*w)
    waves = parity*curl[:,0:3]*transverse
    assert reflected == waves*waves.H
    assert reflected.H == reflected
    assert reflected.rank() == 2
    # Color-independent clover-current polarization on a spinor pair.
    for mu in range(4):
        rows = Matrix.hstack(*[gamma[i]*gamma[j]*gamma[mu] for i,j in planes])
        amp = sum((waves[slot,0]*rows[:,4*slot:4*slot+4].conjugate()
                   for slot in range(6)),zeros(4))
        assert (amp*spin*amp.H - (amp*spin)*(amp*spin).H/2).expand() == zeros(4)
    count += 11

# Test the creator wave and the vacuum matrix before the angular integral.
# n and q are independent rational unit directions. Test both polarizations.
for numer in ((1,0,0),(0,0,1),(0,1,0),(2,-2,1),(-3,4,0),(4,-4,7)):
    n = Matrix(numer)
    n = n/isqrt(int(n.dot(n)))
    axis = min(range(3), key=lambda j: abs(n[j]))
    e = n.cross(eye(3)[:,axis])
    e = e/e.norm()
    def slash(v):
        return sum((gamma[j]*v[j] for j in range(3)),zeros(4))
    def proj(v):
        return eye(4)-I*gamma[3]*slash(v)
    for q in (n,-n, Matrix([1,2,2])/3,Matrix([-4,0,-3])/5):
        gram = charge*(eye(4) + I*gamma[3]*slash(q))*charge.H
        assert (gram.T-proj(q)).expand()==zeros(4)
        count += 1
        for pol in (e, n.cross(e)):
            wave = slash(pol) - I*slash(n)*slash(pol)*gamma[3]
            assert (wave - slash(pol)*proj(n)).expand() == zeros(4)
            assert (wave.H*wave - 2*proj(n)).expand() == zeros(4)
            assert (wave*gram.T*wave.H - 2*(1+n.dot(q))*proj(n)).expand() == zeros(4)
            count += 3
print(directions, 'exact reflected directions,', count, 'checks passed')
