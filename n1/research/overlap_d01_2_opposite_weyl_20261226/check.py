"""Exact finite diagnostics for issue 908. Run with python3 -I -B -W error check.py."""
from functools import cache
from itertools import product
from fractions import Fraction as F

import sympy as sp

if not __debug__:
    raise RuntimeError("Do not disable assertions")


def pfaffian(a):
    """Expand the exterior coefficient along its first slot, without inversion."""
    size = a.rows
    assert a.is_anti_symmetric() and size % 2 == 0

    @cache
    def expand(indices):
        if not indices:
            return sp.Integer(1)
        i, *rest = indices
        total = sp.Integer(0)
        for k, j in enumerate(rest):
            if a[i, j] != 0:
                total += (-1)**k * a[i, j] * expand(tuple(rest[:k] + rest[k+1:]))
        return sp.expand(total)
    return expand(tuple(range(size)))


def square(f):
    return sp.expand((f * f.H)[0])


N = 12
identity = sp.eye(N)
J = sp.diag(*([sp.Matrix([[0, 1], [-1, 0]])] * 6))
G = sp.diag(*([1] * 6 + [-1] * 6))
C = -J * G
orientation = pfaffian(C)  # relative orientation of this isolated fixture
assert orientation == -1 and C.inv() == -C
m = sp.Symbol("m", real=True)
rational = sp.Rational
block1 = (rational(3, 5), rational(4, 5))
block2 = (rational(5, 13), rational(12, 13))


def fixture(zp, zm, blocks):
    # zp and zm count kernel lines (two complex coordinates per line).
    assert (zp + zm) % 2 == 0 and len(blocks) + max(zp, zm) <= 3
    zero_slots = [*range(2*zp), *range(6, 6+2*zm)]
    D = identity.copy()
    for i in zero_slots:
        D[i, i] = 0
    expected = m**(zp+zm)
    for k, (c, s) in enumerate(blocks):
        assert c*c + s*s == 1
        expected *= c*c + s*s*m*m
        for q in (0, 1):
            i, j = 2*(zp+k)+q, 6+2*(zm+k)+q
            D[i, i] = D[j, j] = c*c
            D[i, j] = c*s
            D[j, i] = -c*s
    assert D.T == G*D*G and D.T*C == C*D
    assert D + D.T == 2*D.T*D and D*D.T == D.T*D
    assert J*D.conjugate() == D*J
    mass = pfaffian(C * (m*identity + (1-m)*D)) / orientation
    assert sp.expand(mass - expected) == 0
    p0, pred = mass.subs(m, 0), mass.coeff(m, zp+zm)
    assert pred > 0

    def source(rows, centered):
        R = sp.Matrix.vstack(*rows)
        bottom = -R*(-C)*R.T if centered else sp.zeros(len(rows))
        a = (C*D).row_join(-R.T).col_join(R.row_join(bottom))
        return pfaffian(a) / orientation

    def partner(f):
        return f.conjugate()*J

    def pair_sum(f, sign):
        total = 0
        for i in range(0, N, 2):
            e = identity[i, :]
            val = sign*G[i, i]*source([f, partner(f), e, partner(e)], True)
            assert val.is_nonnegative, val
            total += val
        return p0*square(f) + total

    # The right hand side of (2), including pure charged four-coordinate tops.
    H2 = sp.zeros(N)
    if not zero_slots:
        H2 = p0 * D.inv() * D.inv().H
    elif len(zero_slots) == 4:
        for i in zero_slots:
            H2[i, i] = pred
    if zero_slots:
        full = source([identity[i, :] for i in zero_slots], True)
        assert abs(full) == pred
        assert full == (-1)**zp * pred
    trace = 0
    for i in range(N):
        term = pair_sum(identity[i, :], G[i, i])
        assert term == H2[i, i]
        trace += term
    assert trace - N*p0 == 4*mass.coeff(m, 2)
    A = sp.Matrix([[1+sp.I, -2, 3*sp.I, 4, -5, sp.I]])
    f = A.row_join(sp.zeros(1, 6))
    g = sp.zeros(1, 6).row_join(A[:, ::-1].conjugate())
    for row, sign in [(f, 1), (g, -1)]:
        assert sp.expand(pair_sum(row, sign) - (row*H2*row.H)[0]) == 0
    DD = D.T*D
    assert DD.is_diagonal()
    heights = sorted(set(DD.diagonal()))
    bands = []
    for c2 in heights:
        E = sp.diag(*[int(x == c2) for x in DD.diagonal()])
        assert E.T*C == C*E and E*G == G*E
        mixed = source([f*E, g], False)
        assert mixed == source([f*E, g], True)
        same = source([f*E, partner(f)], False)
        assert source([f*E, partner(f)], True) == 0
        assert same == sp.expand(p0*(f*E*(-C)*partner(f).T)[0])
        if zero_slots:
            assert mixed == same == 0
        else:
            K = D.inv() - identity
            assert K.T == -K and G*K == -K*G
            assert K*K.H == DD.inv() - identity
            assert mixed == sp.expand(p0*(f*E*K*(-C)*g.T)[0])
        bands.append(mixed)
    assert sum(bands) == source([f, g], False)
    assert bool(any(bands)) == (not zero_slots)
    print(f"kernel ({2*zp},{2*zm}), {len(heights)} heights, p0={p0}, [m^2]={mass.coeff(m, 2)}")


def toron():
    # r = tan(t/2), so all inputs apart from omega are rational functions.
    r = sp.Symbol("r", positive=True)
    sin_t, cos_t = 2*r/(1+r*r), (1-r*r)/(1+r*r)
    k = -1+4*(1-cos_t)
    w = sp.sqrt(k*k+4*sin_t**2)
    c2 = (w+k)/(2*w)
    ratio = (w-k)/(2*sin_t)
    assert sp.simplify(c2*(1+ratio**2)-1) == 0
    assert sp.limit(c2/(2*r)**2, r, 0, dir="+") == 1
    assert sp.limit(2*r*ratio, r, 0, dir="+") == 1
    # b = exp(i eta/2). Color phase, including the fundamental Polyakov product.
    b = sp.Symbol("b", nonzero=True)
    poly = sp.I/b
    amp = sum((poly**j-poly**(-j))/2 * sp.I*j * (sp.I/poly)**j for j in (-1, 1))
    assert sp.simplify(amp + 2*((b+1/b)/2)**2) == 0
    print("toron symbol and color contraction passed")


def shifted_cells():
    # One signed circle in each tensor factor, n=96 and h=3.  z=exp(it).
    # This is a finite algebra test of the shifts and sums, independent of the fit.
    z = sp.Symbol("z", nonzero=True)
    n, h = 96, 3
    coeff = 0
    for j in (-1, 1):
        wave = [sp.exp(-sp.I*sp.pi*j*l/n) for l in range(n)]
        link = sp.exp(sp.I*sp.pi*j/n)*z**(-j)
        for l in range(n):
            nxt = wave[l+1] if l+1 < n else -wave[0]
            assert sp.simplify(link*nxt/wave[l]) == z**(-j)
        assert sp.simplify(link**n) == -z**(-j*n)
        root = n//2
        mean = sum(z**(-j*l) for l in range(h))/h
        for x in [0, root]:
            measured = sum(link**l*wave[x+l] for l in range(h))/h
            assert sp.simplify(measured-wave[x]*mean) == 0
        # Charge-space matrix between x and z cells, returning to x via T^dagger.
        endpoint = sp.simplify(wave[0]/wave[root]/link**root)
        assert endpoint == z**(j*root)
        poly = sp.I*z**(-root)
        generator = (poly**j-poly**(-j))/2
        coeff += sp.I*j*generator*endpoint
    assert sp.simplify(coeff + (z**root+z**(-root))**2/2) == 0
    # The four-dimensional mean is the product of the four one-axis means.
    assert sp.expand(mean**4-sum(z**(-sum(q)) for q in product(range(h), repeat=4))/h**4) == 0
    print("192 AP hops, both charged cell sums, 81 offsets and transported trace passed")


def scales():
    e = F(1, 10**9)
    alpha = 2-4*e
    assert F(3, 2)*(3-2*e) > 4
    assert alpha/4-2*e > F(49, 100)
    assert 1-alpha/2 == 2*e
    # If the powers are H=a^-p, h=a^-q then the worst faces have q=1/3.
    p, q, w = F(1, 2), F(1, 3), F(1, 20)
    assert min(q-w, 3*(p-w)) == F(17, 60)
    growth = [4*(q+1-p)*(1-alpha/4), 4-alpha-(q-w), w*(4-alpha)]
    assert max(growth) < F(7, 4)
    assert 1-F(7, 8)-F(1, 72) == F(1, 9)
    # Actual geometric weights of all shared births.
    for left, right in product(range(8), repeat=2):
        assert 2*sum(3**k for k in range(min(left, right))) == min(3**left, 3**right)-1
    print(f"exponent checks passed, largest growth before logs {max(growth)}")


if __name__ == "__main__":
    fixture(0, 0, [block1, block2])
    fixture(0, 0, [block2, block2, block1])
    for plus, minus in [(2, 0), (0, 2), (1, 1), (2, 2)]:
        fixture(plus, minus, [block1])
    toron()
    shifted_cells()
    scales()
