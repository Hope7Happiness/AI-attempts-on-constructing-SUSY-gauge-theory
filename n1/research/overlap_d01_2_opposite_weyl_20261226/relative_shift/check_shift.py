"""Finite regressions for relative_shift. Exact tests followed by a numerical AP test."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, prod

import numpy as np
import sympy as sy

if not __debug__:
    raise RuntimeError("Assertions required")


def ordered_covers():
    # Independently generate all ordered components by list cuts, then forget
    # the order BETWEEN components. Compare with successor strings.
    counts = []
    for k in range(1, 7):
        covers = set()
        for order in permutations(range(k)):
            for cuts in product((0, 1), repeat=k-1):
                breaks = [0] + [i+1 for i, b in enumerate(cuts) if b] + [k]
                covers.add(tuple(sorted(order[i:j] for i, j in zip(breaks, breaks[1:]))))
        enc = {}
        for paths in covers:
            w = [k]*k
            for path in paths:
                for i, j in zip(path, path[1:]):
                    w[i] = j
            assert tuple(w) not in enc
            enc[tuple(w)] = paths
        # Stop weight 1 after multiplying every row by 2^k.
        def price(i, j):
            return 2**(k-abs(i-j)) if j < k else 2**k

        choices = [[j for j in range(k+1) if i != j] for i in range(k)]
        total = restricted = 0
        for word in product(*choices):
            term = prod(price(i, j) for i, j in enumerate(word))
            total += term
            if word in enc:
                restricted += term
        assert restricted == sum(prod(price(i, j) for i, j in enumerate(w)) for w in enc)
        assert restricted <= total == prod(sum(price(i, j) for j in row)
                                            for i, row in enumerate(choices))
        assert total <= (3*2**k)**k
        assert sum(factorial(len(p)) for p in covers) == factorial(k)*2**(k-1)
        counts.append(len(enc))
    assert counts == [1, 3, 13, 73, 501, 4051]
    print("PASS exact ordered partitions, injection, weighted cost", counts)


def add(x, d, n):
    return tuple((z+int(i == d)) % n for i, z in enumerate(x))


def plaquette(x, i, j, n):
    return ((x, i), (x, j), (add(x, j, n), i), (add(x, i, n), j))


def geometry():
    # Translation invariance of sets of edges reduces the starting point to 0.
    zero = (0,)*4
    planes = [(0, 1), (2, 3)]
    cases = 0
    for n in (5, 6, 7, 8):
        for h in product(range(n), repeat=4):
            if h == zero:
                continue
            chosen = []
            for i, j in planes:
                a, b = plaquette(zero, i, j, n), plaquette(h, i, j, n)
                assert len(set(a) & set(b)) <= 1
                chosen.append(next(e for e in a[2:] if e not in b))
            (x, mu), (y, nu) = chosen
            assert mu != nu and not {x, add(x, mu, n)} & {y, add(y, nu, n)}
            cases += 1
    # A crossing in the displaced axis depends only on that coordinate.
    # Check all values and forward/backward orientations on all four axes.
    signs = 0
    for n in (5, 6, 7, 8, 32):
        for _, x, h, step in product(range(4), range(n), range(n), (-1, 1)):
            def s(a, b):
                return (-1)**(((a+b)//n) % 2)
            assert s(x, step)*s((x+step) % n, h) == s(x, h)*s((x+h) % n, step)
            signs += 1
    print("PASS exact displacements and staple edges", cases, "seam ratios", signs)


def rotation(axis, j):
    # SU(2) Cayley parameter j/10^5, then the adjoint map.
    t = sy.Rational(j, 100000)
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    u, v = (axis+1) % 3, (axis+2) % 3
    r = sy.eye(3)
    r[u, u] = r[v, v] = a*a-b*b
    r[v, u], r[u, v] = 2*a*b, -2*a*b
    assert r.T*r == sy.eye(3) and r.det() == 1 and 2*(1-a) < sy.Rational(1, 240**2)
    return r


def local_algebra():
    eye = sy.eye(3)
    a = [rotation(0, 1), rotation(1, 2)]
    b = [rotation(2, 3), rotation(0, 4)]
    def test(left, right):
        return sy.Matrix.vstack(*(sy.kronecker_product(v, eye)-sy.kronecker_product(eye, w.T)
                                  for v, w in zip(left, right)))
    assert sy.Matrix.vstack(*(v-eye for v in a)).rank() == 3
    assert test(a, a).rank() == 8
    assert test(a, a)*sy.Matrix(9, 1, list(eye)) == sy.zeros(18, 1)
    assert test(a, b).rank() == 9
    assert test([a[0], rotation(0, 7)], [b[0], rotation(2, 8)]).rank() == 8
    # Explicit source Pfaffian and line sign, with both matches present.
    for u, v in product(range(5), repeat=2):
        x, y = u+sy.I*v, u-v+sy.I*(v+1)
        pf = -x*sy.conjugate(x)+y*(-sy.conjugate(y))
        assert sy.expand(-pf-abs(x)**2-abs(y)**2) == 0
    eps = Q(1, 10**9)
    assert 1-(3-2*eps)/4-Q(13, 50) < 0
    assert Q(3, 2)*Q(13, 50)+eps-Q(1, 2) < 0
    assert 2*Q(3, 8) < 1 < 4*Q(3, 8)
    assert (3+Q(13, 7))**2/(4*13) == Q(289, 637)
    assert (1-Q(289, 637))*Q(64, 63) < Q(3, 5)
    assert 5-Q(302, 100)-4*Q(49, 100) == Q(2, 100)
    assert 10-4-8*Q(75, 100) == 0
    print("PASS exact rotation ranks 3/8/9/8, 25 Pf signs and rational exponents")


def exterior():
    # Formal six-slot model testing the contact algebra independently of
    # any invertible-field expansion. First four slots are zero modes at
    # t=0 in the singular test. Four commuting square-zero direction labels.
    from functools import cache
    from itertools import combinations
    slots = tuple(range(6))
    edges = tuple(combinations(slots, 2))
    def sign(word):
        return (-1)**sum(i > j for i, j in combinations(word, 2))

    def pf(word, entry):
        if not word:
            return 1
        return sum((-1)**(j-1)*entry(word[0], word[j])
                   *pf(word[1:j]+word[j+1:], entry)
                   for j in range(1, len(word)) if entry(word[0], word[j]))

    def contact(i, j):
        return int(i//2 == j//2)*((i < j)-(i > j))*(-1)**(i//2)

    def add_contact(word, take, base):
        out = 0
        for size in range(0, len(word)+1, 2):
            for pairs in combinations(range(len(word)), size):
                rest = tuple(i for i in range(len(word)) if i not in pairs)
                c = pf(pairs, lambda i, j: take(i, j)*contact(word[i], word[j]))
                if c:
                    out += sign(pairs+rest)*c*base(tuple(word[i] for i in rest))
        return out

    def parts(mask):
        if not mask:
            yield ()
        else:
            for chunk in range(1, mask+1):
                if chunk & mask == chunk and chunk & (-mask & mask):
                    for other in parts(mask ^ chunk):
                        yield (chunk,)+other
    tests = nonzero = 0
    for rank in (2, 6):
        def a(i, j, mask):
            if mask == 0:
                return int(j == i+1 and i % 2 == 0 and i >= 6-rank)
            return ((i+3)*(mask+2)+(j+2)**2*mask) % 7-3

        @cache
        def coeff(rest, mask):
            # Coefficient of a square-free monomial in the Pfaffian
            # of the complementary skew submatrix.
            if not rest:
                return int(mask == 0)
            return sum((-1)**(j-1)*a(rest[0], rest[j], m)
                       *coeff(rest[1:j]+rest[j+1:], mask ^ m)
                       for j in range(1, len(rest)) for m in range(mask+1)
                       if m & mask == m)

        def raw(w, mask):
            if len(set(w)) != len(w):
                return 0
            tail = tuple(i for i in slots if i not in w)
            return (-1)**(len(w)//2)*sign(w+tail)*coeff(tail, mask)

        @cache
        def centered(w, mask):
            if len(set(w)) != len(w):
                return 0
            return add_contact(w, lambda i, j: -1, lambda s: raw(s, mask))

        @cache
        def mixed(w, n):
            # Expansion back into centered words. The only removed
            # contact block is original-original.
            return add_contact(w, lambda i, j: int(j >= n), lambda s: centered(s, 0))

        @cache
        def insert(w, n, partition):
            if not partition:
                return mixed(w, n)
            return -sum(a(i, j, partition[0])*insert(w+(i, j), n, partition[1:])
                        for i, j in edges if i not in w[n:] and j not in w[n:])

        for w in ((), (0, 1), (1, 2), (3, 0, 2, 1)):
            for mask in range(16):
                lhs = centered(w, mask)
                rhs = sum(insert(w, len(w), p) for p in parts(mask))
                assert lhs == rhs
                tests += 1
                nonzero += int(lhs != 0)
        assert centered((), 0) == int(rank == 6)
        if rank == 2:
            assert centered((0, 1), 0) == 0 and centered((0, 1, 2, 3), 0) == 1
    print("PASS exact mixed contacts, derivative directions and singular top", tests, nonzero)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def adj(axis, angle):
    axis = axis / np.linalg.norm(axis)
    cr = np.cross(axis, np.eye(3)).T
    return np.eye(3)+np.sin(angle)*cr+(1-np.cos(angle))*(cr@cr)


def toron32():
    # Independent Fourier calculation at n>4, all charges and AP momenta.
    n = 32
    phi = np.array([np.pi-.12]+[np.pi]*3)
    p = (2*np.arange(n)+1)*np.pi/n
    near = []
    for charge in (-1, 0, 1):
        waves = [p+charge*f/n for f in phi]
        grid = np.ix_(*waves)
        x = 3-sum(np.cos(t) for t in grid)
        s2 = sum(np.sin(t)**2 for t in grid)
        v = np.sqrt(x*x+s2)
        h2 = (1+x/v)/2
        assert v.min() > 1-1e-12 and h2.min() > 0
        near.extend(h2[h2 < (.1/n)**2])
    check(near, np.full(2, np.sin(.12/(2*n))**2))
    # A nonconstant periodic conjugate. x+h winds in all coordinate directions.
    h = np.array([2, 11, 13, 17])
    frames = [adj(np.array([i+1, 2, 1.5]), .19*i) for i in range(n)]
    bare = [adj(np.array([0, 0, 1]), -f/n) for f in phi]
    def frame(x):
        return frames[int(x@[1, 3, 5, 7]) % n]
    def f(x):
        return (-1)**int(((x+h)//n).sum())*frame(x)@frame((x+h) % n).T
    def hop(x, d):
        return (-1)**int(x[d] == n-1)*frame(x)@bare[d]@frame((x+unit[d]) % n).T
    unit = np.eye(4, dtype=int)
    tests = 0
    for x in product((0, 1, 15, 30, 31), repeat=4):
        x = np.array(x)
        for d in range(4):
            check(hop(x, d)@f((x+unit[d]) % n), f(x)@hop((x+h) % n, d))
            tests += 1
    print("PASS numerical AP n=32 toron, 3*32^4 momenta and", tests, "copy identities")


def finite_ap():
    # A short torus for matrix diagnostics only. The probabilistic argument
    # requires n>4 and then increasing n. Here the two oriented links between
    # neighbors at n=2 must be included separately.
    rng = np.random.default_rng(908)
    n = 2
    sites = list(product(range(n), repeat=4))
    V = len(sites)
    I = np.eye(12*V)
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    gamma = [np.kron(-pauli[1], p) for p in pauli]+[np.kron(pauli[0], np.eye(2))]
    chir = np.kron(np.diag([1, 1, -1, -1]), np.eye(3*V))
    J = np.kron(np.kron(np.eye(2), 1j*pauli[1]), np.eye(3*V))
    C = -J@chir

    def hops(perturb):
        out = []
        for mu, phi in enumerate([np.pi-.12]+[np.pi]*3):
            step = np.zeros((3*V, 3*V))
            for i, x in enumerate(sites):
                j = sites.index(add(x, mu, n))
                err = adj(rng.normal(size=3), perturb)
                # U_mu = exp(i phi sigma_3 / (2 n)), all AP cuts at n-1.
                step[3*i:3*i+3, 3*j:3*j+3] = ((-1)**x[mu])*err@adj(np.array([0, 0, 1]), -phi/n)
            check(step.T@step, np.eye(3*V))
            out.append(step)
        # Each fundamental error has chord <= perturb/2 so all four-link
        # plaquettes lie in the strictly positive inner collar.
        assert 4*perturb/2 < 1/240
        return out

    def overlap(steps):
        T = [np.kron(np.eye(4), t) for t in steps]
        X = 3*I.astype(complex)
        for t, g in zip(steps, gamma):
            X -= np.kron((np.eye(4)-g)/2, t)+np.kron((np.eye(4)+g)/2, t.T)
        H = chir@X
        check(H, H.conj().T)
        eig, vec = np.linalg.eigh(H)
        assert min(abs(eig)) > .7
        D = (I+chir@(vec*np.sign(eig))@vec.conj().T)/2
        check(D+D.conj().T, 2*D.conj().T@D)
        check((C@D).T, -C@D)
        K = np.linalg.inv(D)-I
        check(K@chir, -chir@K)
        check((K@C.T).T, -K@C.T)
        heights, basis = np.linalg.eigh(D.conj().T@D)
        low = heights < (1/8)**2
        E = basis[:, low]@basis[:, low].conj().T
        assert low.sum() == 8 and heights.min() > 0
        return T, K, E, np.sqrt(heights[low])

    # Flat axial support example of R4, at a side for the symbol only.
    flat = hops(0)
    T0, K0, E0, cs = overlap(flat)
    check(cs, np.full(8, np.sin(.12/(2*n))))
    check(np.linalg.norm(E0@K0)**2, 8/np.tan(.12/(2*n))**2)
    for t in T0:
        check(E0@t, t@E0)
    steps = hops(.0005)
    T, K, E, _ = overlap(steps)
    # Diagonalize every off-site restriction directly on its 3 x 3 fibers.
    gaps = []
    for h in sites[1:]:
        def plus(x):
            return tuple((u+v) % n for u, v in zip(x, h))
        p = .5*np.eye(9*V)
        for d, step in enumerate(steps):
            hop = np.zeros_like(p)
            for i, x in enumerate(sites):
                j = sites.index(add(x, d, n))
                a, b = sites.index(plus(x)), sites.index(plus(sites[j]))
                left = step[3*i:3*i+3, 3*j:3*j+3]
                right = step[3*a:3*a+3, 3*b:3*b+3]
                hop[9*i:9*i+9, 9*j:9*j+9] = np.kron(left, right)
            check(hop.T@hop, np.eye(9*V))
            p += (hop+hop.T)/16
        vals = np.linalg.eigvalsh(p)
        assert vals[0] >= -1e-11 and vals[-1] < 1-1e-11
        gaps.append(1-vals[-1])
    def lazy(m):
        return m/2+sum((t@m@t.T+t.T@m@t)/16 for t in T)
    def sq(m):
        return np.vdot(m, m).real
    check(16*np.vdot(E, E-lazy(E)), sum(sq(t@E-E@t) for t in T))
    leak = sum(sq((I-E)@t@E) for t in T)
    check(2*leak, sum(sq(t@E-E@t) for t in T))
    assert 2*leak >= 16*min(gaps)*.4*8
    # Site block indices in spin,site,color order.
    ix = np.arange(12*V).reshape(4, V, 3).transpose(1, 0, 2).reshape(V, 12)
    assert max(np.linalg.eigvalsh(E[np.ix_(b, b)])[-1] for b in ix) < .6
    # Unfiltered and split propagation, dense disjoint rows, charge metric.
    f, g = np.zeros((2, len(I)), complex), np.zeros((2, len(I)), complex)
    for end, take in ((f, ix[:V//2, :6]), (g, ix[V//2:, 6:])):
        end[:, take.ravel()] = rng.standard_normal((2, take.size))+1j*rng.standard_normal((2, take.size))
    z = C.T@g.T
    m = E@K
    alt = K-m
    check(lazy(K), lazy(m)+lazy(alt))
    check(f@K@z-f@lazy(lazy(K))@z, sum(f@(v-lazy(v))@z for v in (m, alt, lazy(m), lazy(alt))))
    hw, hv = m@z, alt@z
    cross = np.vdot(f@hw, f@hv)
    assert abs(cross) > 1e-6
    terms = np.array([[np.vdot(f[:, x]@hw[x], f[:, y]@hv[y]) for y in ix] for x in ix])
    check(cross, terms.sum())
    price = max(sq(f[:, x]) for x in ix)*sq(K@z)
    for h in sites:
        idx = [sites.index(tuple((u+v) % n for u, v in zip(x, h))) for x in sites]
        assert sum(abs(terms[i, j]) for i, j in enumerate(idx)) <= price
    direct = sq(f@hw)/2+sum((sq(f@t@hw)+sq(f@t.T@hw))/16 for t in T)
    check(direct, np.trace(hw.conj().T@lazy(f.conj().T@f)@hw))
    print("PASS numerical AP n=2, flat plus perturbed, ranks 8, 15 gaps, masks and path identities")
    print("diagnostics min_gap %.6g leakage %.6g cross_modulus %.6g" % (min(gaps), leak, abs(cross)))


if __name__ == "__main__":
    ordered_covers()
    geometry()
    local_algebra()
    exterior()
    toron32()
    finite_ap()
