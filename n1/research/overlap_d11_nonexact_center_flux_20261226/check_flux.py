"""Exact finite tests for Issue 907. No random link sampling or floating arithmetic."""
from collections import Counter
from itertools import combinations, product
import json

import sympy as s

I, R = s.I, s.Rational
axes = range(4)
planes = list(combinations(axes, 2))
pauli = (s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -I], [I, 0]]), s.diag(1, -1))
one = s.eye(2)
zero = s.zeros(2)
gamma = [zero.row_join(-I*p).col_join((I*p).row_join(zero)) for p in pauli]
gamma += [zero.row_join(one).col_join(one.row_join(zero))]
chir = s.diag(1, 1, -1, -1)
J = s.Matrix([[0, 1], [-1, 0]])
charge = -s.diag(J, J)*chir


def lift(b):
    a, c, d, e, f, g = b
    x, y = a*g, c*f
    return a, (c if x else -c), (-d if x != y else d), e, f, g


def pf4(w):
    a, b, c, d, e, f = w
    return a*f - b*e + c*d


def step(x, i, n):
    return x[:i] + ((x[i]+1) % n,) + x[i+1:]


def phase(x, i, n, m):
    # In units 2*pi/N^2, omitting the constant flat term which cancels.
    return (sum(m[j, i]*x[j] for j in range(i))
            - n*(x[i] == n-1)*sum(m[i, j]*x[j] for j in range(i+1, 4)))


def abelian():
    counts = Counter()
    curls = 0
    for bits in product(range(2), repeat=6):
        lifted = lift(bits)
        h = pf4(bits) % 2
        assert pf4(lifted) == h and tuple(v % 2 for v in lifted) == bits
        counts[h] += 1
        m = dict(zip(planes, lifted))
        for n in (2, 4, 64):
            # At 64 test the interior and both kinds of wrap, not the whole cube.
            pts = range(n) if n < 64 else (0, 1, n-2, n-1)
            for x in product(pts, repeat=4):
                for a, b in planes:
                    v = (phase(x, a, n, m) + phase(step(x, a, n), b, n, m)
                         - phase(step(x, b, n), a, n, m) - phase(x, b, n, m))
                    assert v == m[a, b]*(1-n*n*(x[a] == x[b] == n-1))
                    curls += 1
    # At N=64 every corrected plaquette has chord <= pi/N^2 < 1/960.
    assert R(22, 7)/64**2 < R(1, 960)
    assert counts == {0: 36, 1: 28}
    return dict(even=counts[0], odd=counts[1], tested_curls=curls)


def adj(q):
    return s.Matrix(3, 3, lambda i, j: s.trace(pauli[i]*q*pauli[j]*q.H)/2)


def flat_anchors():
    a, b = (-I*p for p in pauli[:2])
    assert a*b == -b*a and a*b*a.H*b.H == -one
    assert s.prod(gamma) == chir
    assert charge.T == -charge and charge.H*charge == s.eye(4)
    assert all(g.T*charge == -charge*g for g in gamma)
    for i, j in planes:
        qs = [one]*4
        qs[i], qs[j] = a, b
        for n in (2, 4):
            def link(x, mu):
                return qs[mu] if x[mu] == n-1 else one
            nums = Counter()
            for x in product(range(n), repeat=4):
                for mu, nu in planes:
                    face = (link(x, mu)*link(step(x, mu, n), nu)
                            * link(step(x, nu, n), mu).H * link(x, nu).H)
                    bit = int((mu, nu) == (i, j) and x[mu] == x[nu] == n-1)
                    assert face == (-1)**bit*one
                    nums[mu, nu] += bit
            assert nums[i, j] == n*n and sum(nums.values()) == n*n
    return [a, b, one, one], [a, a, b, b]


def exact_matrix(qs):
    # Construct all spatial shift entries at N=2. Each color subspace is
    # invariant here. No spin, site or color is deleted from the direct sum.
    sites = list(product(range(2), repeat=4))
    twists = [-adj(q) for q in qs]  # AP on each wrap
    assert all(t.is_diagonal() and t*t == s.eye(3) for t in twists)
    nullity, dim, pf = 0, 0, s.Integer(1)
    characters = []
    multiplicities = Counter()
    for color in range(3):
        signs = tuple(t[color, color] for t in twists)
        characters.append("".join("+" if t == 1 else "-" for t in signs))
        shifts, phases = [], []
        for mu in axes:
            t = s.zeros(16)
            for j, x in enumerate(sites):
                t[j, sites.index(step(x, mu, 2))] = signs[mu] if x[mu] == 1 else 1
            assert t.H*t == s.eye(16) and t*t == signs[mu]*s.eye(16)
            shifts.append(t)
            phases.append((1, -1) if signs[mu] == 1 else (I, -I))
        modes = list(product(*phases))
        e = s.Matrix(16, 16, lambda j, k: s.prod(modes[k][i]**sites[j][i] for i in axes))
        assert e.H*e == 16*s.eye(16)
        for mu in axes:
            assert shifts[mu]*e == e*s.diag(*[p[mu] for p in modes])

        # Explicitly assemble the site-spin Wilson operator and verify its
        # conjugate by the full Fourier basis independent of the scalar formula.
        h0 = -s.eye(64)
        for t, g in zip(shifts, gamma):
            h0 += (s.kronecker_product(s.eye(16)-(t+t.H)/2, s.eye(4))
                   + s.kronecker_product((t-t.H)/2, g))
        basis = s.kronecker_product(e, s.eye(4))
        diagonal_blocks = []
        for p in modes:
            real = [s.re(z) for z in p]
            imag = [s.im(z) for z in p]
            b = -1+sum(1-x for x in real)
            r2 = b*b+sum(x*x for x in imag)
            assert r2 == 1+2*sum((1-real[i])*(1-real[j]) for i, j in planes)
            assert r2 >= 1
            block = b*s.eye(4)+sum((I*z*g for z, g in zip(imag, gamma)), s.zeros(4))
            diagonal_blocks.append(block)
            h = chir*block
            assert h.H == h and (h*h).applyfunc(s.expand) == r2*s.eye(4), (h,h.H,h*h,r2)
            polarity = h/s.sqrt(r2)
            d = (s.eye(4)+chir*polarity)/2
            v = (1+b/s.sqrt(r2))/2
            assert (d.H*d-v*s.eye(4)).applyfunc(s.expand) == s.zeros(4)
            assert s.simplify(d.det()-v**2) == 0
            assert ((charge*d).T + charge*d.H).applyfunc(s.simplify) == s.zeros(4)
            assert v >= max(z**2 for z in imag)/4
            multiplicities[str((int(b), int(r2)))] += 1
            nullity += 4*int(v == 0)
            pf *= v
            dim += 4
        assert (h0*basis - basis*s.diag(*diagonal_blocks)).applyfunc(s.expand) == s.zeros(64)
    assert dim == 192
    return dict(dimension=dim, characters=characters, nullity=nullity,
                blocks=dict(multiplicities), oriented_pfaffian=str(s.factor(pf)))


def pf(a):
    # Ordered top coefficient of the positive Grassmann exponential.
    if a.rows == 0:
        return s.Integer(1)
    assert a.rows == a.cols and a.rows % 2 == 0 and a.T == -a
    return s.expand(sum((-1)**(j+1)*a[0, j]*pf(omit(a, 0, j))
                        for j in range(1, a.rows) if a[0, j]))


def omit(a, i, j):
    keep = [k for k in range(a.rows) if k not in (i, j)]
    return a.extract(keep, keep)


def pair(a, i, j):
    if i == j:
        return s.Integer(0)
    if j < i:
        return -pair(a, j, i)
    return (-1)**(i+j+1)*pf(omit(a, i, j))


def forced_slots():
    # Finite skew fixtures. These are not claims of a gauge realization.
    m = s.Symbol("m")
    vals = []
    for q in (2, 6):
        c = s.diag(J, J, J, J)
        k = s.diag(*([0]*q + [1]*(8-q)))
        v = s.Matrix([1, 2, 3, 4])
        o = s.kronecker_product(s.eye(4)-2*v*v.T/v.dot(v), s.eye(2))
        assert o.T*o == s.eye(8) and o.det() == 1 and c*o == o*c
        d = o*k*o.T
        a = c*(m*s.eye(8)+(1-m)*d)
        assert pf(a) == m**(q//2)
        p1 = pf(a).coeff(m, 1)
        a0 = a.subs(m, 0)
        pairs = s.Matrix(8, 8, lambda i, j: pair(a0, i, j))
        assert pairs == -p1*(s.eye(8)-d)*c.inv()
        assert s.trace(c.T*pairs)/2 == p1
        assert pf(a0) == 0 and pf(s.zeros(0)) == 1
        vals.append(dict(q=q, polynomial=str(pf(a)), linear=int(p1)))
    return vals


def fixed_minor():
    # Rank two after two forced zeros. The reference minor can vanish at
    # a real point without extra zeros of the moving low matrix.
    z = s.Symbol("z", real=True)
    v = s.Matrix([1-z, 0, z, 0])
    w = s.Matrix([0, 1-z, 0, z])
    a = v*v.T-2*w*w.T
    f = s.factor(a[:2, :2].det())
    assert s.expand(f+2*(1-z)**4) == 0
    assert a.subs(z, 1).rank() == 2 and f.subs(z, 1) == 0
    for j in range(17):
        x = R(j, 16)
        b = a.subs(z, x)
        spectrum = sorted(abs(y) for y, mult in b.eigenvals().items() for _ in range(mult))
        assert spectrum[:2] == [0, 0] and spectrum[2] > 0
        assert s.prod(spectrum[2:]) >= abs(f.subs(z, x))
    return str(f)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    lifts = abelian()
    single, resonance = flat_anchors()
    full, bad = exact_matrix(single), exact_matrix(resonance)
    assert full["characters"] == ["-+--", "+---", "++--"] and full["nullity"] == 0
    assert bad["characters"] == ["--++", "++--", "++++"] and bad["nullity"] == 4
    print(json.dumps(dict(lifts=lifts, single=full, counterexample=bad,
                          skew=forced_slots(), minor=fixed_minor()), sort_keys=True, indent=2))
