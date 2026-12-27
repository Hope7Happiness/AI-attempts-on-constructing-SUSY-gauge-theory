"""Finite author checks for R6. Assertions are required, with no network inputs."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, prod
from random import Random

import mpmath as mp
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions required")
rng = Random(908_06)


def hardy():
    # Check the inverse weight price allowing every possible subset size.
    cases = 0
    for n in (4, 6, 8, 12, 16):
        tot = Q(0)
        count = 0
        for radius in range(n//2+1):
            width = min(2*radius+1, n)
            size = width**4-count
            assert size == sum(max(min(i, n-i) for i in t) == radius
                               for t in product(range(n), repeat=4))
            tot += Q(size, 1+radius**2)
            count += size
            assert tot <= 20*width**2
            cases += 1
        assert count == n**4
    # The precise weighted Cauchy defect, with complex coefficients.
    I = sp.I
    for n in range(2, 12):
        u = [sp.Rational(1, i*i+1) for i in range(n)]
        z = [rng.randrange(9)+I*rng.randrange(9) for _ in u]
        sq = lambda x: sp.expand(x*x.conjugate())
        lhs = sum(u)*sum(sq(x)/w for x, w in zip(z, u))-sq(sum(z))
        rhs = sum(sq(z[i]*u[j]-z[j]*u[i])/(u[i]*u[j])
                  for i, j in combinations(range(n), 2))
        assert lhs == rhs and lhs >= 0
    print("PASS exact four-dimensional torus shells", cases,
          "and complex weighted Cauchy defects", 10)


def conditional():
    # Finite factor graph only. One common record and wall, two interiors
    # (two variables each), with zeros and a sign. K may depend on the record.
    rows = []
    for t, wall in product((0, 1), repeat=2):
        k = 2+t-wall
        table = []
        for a, b, c, d in product((0, 1), repeat=4):
            left = (1+a+t*b)*(2+(a == b))*(1+wall*a)*(a or b or wall)
            right = (1+d+t*c)*(3+(c == d))*(1+wall*d)*(c or d or t)
            f = 4*t+3*wall+a-2*b
            z = -5*t+6*wall+2*d-c
            table.append((left*right, f, z))
        mass = sum(u for u, _, _ in table)
        assert mass > 0
        mean = lambda g: sum(Q(u, mass)*g(f, z) for u, f, z in table)
        fm, zm = mean(lambda f, z: f), mean(lambda f, z: z)
        assert mean(lambda f, z: f*k*z) == fm*k*zm
        assert mean(lambda f, z: (f-fm)*(z-zm)) == 0
        # Adjacent columns that depend on one interior cannot be factored.
        assert mean(lambda f, z: (f-fm)**2) > 0
        assert mean(lambda f, z: (f*k*z-fm*k*zm)**2) <= 2*k*k*(
            mean(lambda f, z: (f-fm)**2*z*z)+fm*fm*mean(lambda f, z: (z-zm)**2))
        rows.append((t, wall, mass, fm, zm))
    for index in (0, 1):
        for bit in (0, 1):
            pair = [x for x in rows if x[index] == bit]
            mass = sum(x[2] for x in pair)
            ex = lambda fn: sum(Q(u, mass)*fn(f, z) for _, _, u, f, z in pair)
            assert ex(lambda f, z: f*z) != ex(lambda f, z: f)*ex(lambda f, z: z)
    parallel = lambda a, b: Q(a*b, a+b) if a+b else Q(0)
    assert (parallel(1, 0)+parallel(0, 1))/2 == 0
    assert (parallel(1, 1)+parallel(0, 0))/2 == Q(1, 4)
    print("PASS exact conditional factorization 4 fibers / 64 assignments,"
          " rejected removal of tag or wall and marginal substitution")


def parallel_gram():
    # Complex rank-one tensor directions, including zero, without pseudoinverse
    # regularization. Use a separate finite rational observation matrix.
    I = sp.I
    eye = sp.eye(2)
    vectors = [sp.Matrix(x) for x in ((1, I), (1, 0), (1+I, 1), (0, 0))]
    bases, blocks = [], []
    for j, (a, b) in enumerate(((0, 2), (2, 1), (1, 0), (3, 2), (1, 3))):
        f, z = vectors[a], vectors[b].H
        u, v = (f.H*f)[0].expand(), (z*z.H)[0].expand()
        L = sp.kronecker_product(eye, f*f.H)
        R = sp.kronecker_product((z.H*z).T, eye)
        h = sp.kronecker_product(z.T, f)
        assert L*R == R*L
        A = (h*h.H/(u+v)).applyfunc(sp.expand)
        blocks.append(A)
        assert ((L+R)*A-L*R).applyfunc(sp.expand).is_zero_matrix
        assert (A*h-h*(u*v/(u+v))).applyfunc(sp.expand).is_zero_matrix
        if j == 0:
            wrong = sp.kronecker_product(z.H*z, eye)
            assert not ((L+wrong)*A-L*wrong).applyfunc(sp.expand).is_zero_matrix
        if A.rank():
            bases.append((j, h, u+v))
        else:
            assert A.is_zero_matrix
    assert not (blocks[0]*blocks[1]-blocks[1]*blocks[0]).applyfunc(sp.expand).is_zero_matrix
    D = sp.diag(*blocks)
    coeff = lambda row: sp.kronecker_product(sp.Matrix([row]), sp.eye(4))
    M = coeff([1]*5).col_join(coeff([0, -1, -2, 0, -1]))
    W = coeff([1, I, -1, 0, I])
    B = W*D*M.H*(sp.eye(M.rows)+M*D*M.H).inv()
    J = W-B*M
    R = (J*D*J.H+B*B.H).applyfunc(sp.expand)
    assert (B-J*D*M.H).applyfunc(sp.expand).is_zero_matrix
    assert (R-W*D*J.H).applyfunc(sp.expand).is_zero_matrix
    # Independently restrict to the three nonzero one-dimensional supports.
    H = sp.zeros(20, len(bases))
    for i, (j, h, uv) in enumerate(bases):
        H[4*j:4*j+4, i] = h
    G = sp.diag(*(uv for j, h, uv in bases))+H.H*M.H*M*H
    assert (W*H*G.inv()*H.H*W.H-R).applyfunc(sp.expand).is_zero_matrix
    assert not (R-J*D*J.H).applyfunc(sp.expand).is_zero_matrix
    # Omitting either the total or the second measurement changes the result.
    for obs in (M[:4, :], M[4:, :]):
        gram = sp.diag(*(uv for j, h, uv in bases))+H.H*obs.H*obs*H
        assert not (W*H*gram.inv()*H.H*W.H-R).applyfunc(sp.expand).is_zero_matrix
    print("PASS exact complex tensor parallel sums, support compression, ridge fit,"
          " transpose and 3 observation/penalty mutations, trace", sp.trace(R))


def rank_change():
    """Independent numerical HS perturbation test with changing ranks."""
    gen = np.random.default_rng(173)
    norm = np.linalg.norm
    H = lambda M: M.conj().T

    def root(f, z):
        # SVD of endpoints directly instead of squaring nearly singular arrays.
        U, u, _ = np.linalg.svd(f, full_matrices=False)
        _, v, Vh = np.linalg.svd(z, full_matrices=False)
        ev = [x*y/np.hypot(x, y) if x or y else 0 for y in v for x in u]
        T = np.kron(Vh.T, U)
        return (T*np.array(ev))@H(T)

    def pair():
        return gen.normal(size=(2, 3))+1j*gen.normal(size=(2, 3))

    for j in range(120):
        f, z = pair(), H(pair())
        f[1] = f[0]
        if j % 2:
            z[:, 1] = 0
        if j % 3 == 0:
            f *= 0
        eps = [1, .1, 1.e-4, 1.e-7][j % 4]
        a, b = f+eps*pair(), z+eps*H(pair())
        S, T = root(f, z), root(a, b)
        cost = 2*(norm(f-a)+norm(z-b))
        assert norm(S-T) <= cost+2.e-13
        assert np.linalg.matrix_rank(S, tol=1.e-11) < 4
        assert np.linalg.matrix_rank(T, tol=1.e-11) == 4
    print("PASS numerical HS square-root transfer through 120 rank changes")


def packing():
    # Exact interval convention and packing on a finite grid. A global
    # greedy maximal net covers; retain the event on ALL active separated sets.
    cases = 0
    for mask in range(1 << 10):
        X = [i for i in range(10) if mask >> i & 1]
        for gap, H, m in ((1, 5, 2), (0, 3, 2), (2, 9, 3)):
            event = any(S[-1]-S[0] <= H and
                        all(b-a > gap for a, b in zip(S, S[1:]))
                        for S in combinations(X, m+1))
            scan = False
            for x in X:
                block = []
                for y in X:
                    if x <= y <= x+H and (not block or y-block[-1] > gap):
                        block.append(y)
                scan |= len(block) > m
            assert scan == event
            net = []
            for y in X:
                if not net or y-net[-1] > gap:
                    net.append(y)
            assert all(any(abs(x-y) <= gap for y in net) for x in X)
            Y = sorted({0, *net, *(-x for x in net)})
            if not event:
                assert all(sum(x <= y <= x+H for y in Y) <= 2*m+1 for x in Y)
            cases += 1
    # Crowding need not be detected by one greedy net near interval ends.
    net = [0, 5]
    assert 5-2 > 2 and 5-2 <= 3 and net[1]-net[0] > 3
    # Newton values even when two points differ only at the 80th decimal.
    t = Q(1, 10**80)
    for n in range(2, 9):
        xs = [Q(1)+t*i for i in range(n)]
        ys = [sum(j*x**j for j in range(n)) for x in xs]
        for k in range(1, n):
            ys = [(ys[i+1]-ys[i])/(xs[i+k]-xs[i]) for i in range(len(ys)-1)]
        assert ys == [n-1]
    # Check actual exponents before absorbing the logarithms.
    count = 0
    for b, m, sigma in product(range(1, 11), range(1, 6), (Q(1, 7), Q(1), Q(19, 10))):
        s = b+3
        T = s*2*m+2
        B, P = T+b+3, T+2
        A = ceil(4*(T+b+5)*max(1, 1/sigma))+1
        powers = [2*T-2*P, b+2-2*s, b+2*T-2*B,
                  2*T+b+2-A*sigma, b+1+P+Q(b, 2)-A]
        assert max(powers) <= -4
        count += 1
    print("PASS exact packing grids", cases, "Newton tests", 7, "exponent sets", count)


def interpolant():
    # Direct implementation of the finite products in (14), with centers
    # both far apart and 10^(-25) apart. Test even extension and anchoring.
    with mp.workdps(120):
        M = 5
        lam = mp.mpf(1)/(32*M)
        H = 101/lam
        step = mp.mpf("1e-25")
        L = [mp.mpf(1), 1+step, H+4, H+4+step, 2*H+12]
        X = sorted([mp.mpf(0)]+L+[-u for u in L])
        assert all(sum(x <= y <= x+H for y in X) <= M for x in X)
        g = lambda x: mp.sin(mp.mpf(x)/7)**2
        groups = []
        for x in X:
            if not groups or x-groups[-1][-1] >= 1/(100*M):
                groups.append([])
            groups[-1].append(x)

        def piece(group):
            z = group[0]
            k = lambda x: mp.sinc(lam*x)**2
            near = [x for x in X if abs(x-z) < H/3 and x not in group]
            far = []
            for j in range(M):
                centers = [z]+[x for x in X[j::M] if abs(x-z) >= H/3]
                K = mp.matrix([[k(x-y) for y in centers] for x in centers])
                b = mp.lu_solve(K, mp.matrix([1]+[0]*(len(centers)-1)))
                assert sum(map(abs, b)) <= mp.mpf(100)/99
                far.append((centers, b))

            def G(x):
                return (prod(mp.sin((x-y)/(4*H)) for y in near)*
                        prod(sum(c*k(x-y) for y, c in zip(nodes, cs))
                             for nodes, cs in far))
            v = lambda x: mp.sin(lam*(x-z))
            nodes = list(map(v, group))
            a = [g(x)/G(x) for x in group]
            coefs = [a[0]]
            for i in range(1, len(nodes)):
                a = [(a[j+1]-a[j])/(nodes[j+i]-nodes[j]) for j in range(len(a)-1)]
                coefs.append(a[0])
            return lambda x: G(x)*sum(c*prod(v(x)-y for y in nodes[:j])
                                      for j, c in enumerate(coefs))
        pieces = [piece(group) for group in groups]
        p = lambda x: sum(piece(x)+piece(-x) for piece in pieces)/2
        err = max(abs(p(x)-g(x)) for x in X)
        assert err < mp.mpf("1.e-76")
        assert abs((p(1)+1)-(p(0)+1)-g(1)) < mp.mpf("1.e-76")
        assert abs((p(1)+1)-g(1)) > mp.mpf(".99")
        print("PASS high-precision cardinal interpolation", len(X), "nodes,"
              " max residual", mp.nstr(err, 6), "anchor mutation rejected")


def axial():
    """Factorized 4D AP axial fibers. Small radix diagnostics only."""
    m, eps = 64, .073
    signs = np.array([1, -1])
    phi = np.array([np.pi-eps, np.pi, np.pi, np.pi])
    gamma = np.roll(np.eye(4), 2, axis=1)
    eye = np.eye(4)
    cases = 0
    prices = []
    for M in (9, 27, 81, 243):
        n, h = m*M, 3
        rho = h/n
        # Independently construct all radix-three digit sums.
        digits = np.array([0])
        while digits.size < M:
            digits = (3*digits[:, None]+np.arange(-1, 2)).ravel()
        assert np.array_equal(digits, np.arange(-(M//2), M//2+1))
        counts = np.ones(M, dtype=np.int64)
        for _ in range(3):
            counts = np.convolve(counts, np.ones(M, dtype=np.int64))
        assert int(sum(counts)) == M**4
        offsets = np.arange(-2*(M-1), 2*(M-1)+1)
        measure = counts/M**4
        assert np.max(measure) <= 1/M

        def ratio(k, x):
            # AP eigenmode and signed path combine on a lift with phase exp(i*k*u).
            z = measure*np.exp(1j*k*offsets)
            labels = ((M*x+offsets) % n)//h
            cells = np.zeros(n//h, dtype=complex)
            np.add.at(cells, labels, z)
            assert abs(cells.sum()-z.sum()) < 2.e-14
            denom = np.vdot(cells, cells).real
            assert denom <= h/M+2.e-15
            return abs(z.sum())**2/denom

        transverse = [ratio(0, x) for x in range(m)]
        assert np.ptp(transverse) < 1.e-11
        for l in range(4):
            k = (2*np.pi*l-eps)/n
            c = abs(np.sin(k/2))
            r = np.sin(M*k/2)/(M*np.sin(k/2))
            assert abs(sum(measure*np.exp(1j*k*offsets))-r**4) < 2.e-14
            for charge in signs:
                p = charge*(np.array([k, 0, 0, 0])-phi/n)
                assert np.max(abs(np.exp(1j*n*p)+1)) < 2.e-14
                # Test all four boundary crossings as well as ordinary hops.
                for axis in range(4):
                    y = np.array([0, n-1])
                    hop = (np.where(y == n-1, -1, 1)*
                           np.exp(1j*(p[axis]*((y+1) % n)+charge*phi[axis]/n)))
                    expected = np.exp(1j*(p[axis]*y+(charge*k if axis == 0 else 0)))
                    assert np.max(abs(hop-expected)) < 2.e-14
                    assert abs(-hop[-1]-expected[-1]) > 1.9
                D = ((1-np.cos(k))*eye+1j*gamma*np.sin(charge*k))/2
                assert np.max(abs(D.conj().T@D-c*c*eye)) < 1.e-15
                K = np.linalg.inv(D)-eye
                cot = 1/np.tan(charge*k/2)
                assert np.max(abs(K+1j*gamma*cot))/abs(cot) < 1.e-10
                assert np.max(abs((2*D).conj().T@(2*D)-c*c*eye)) > c*c
                for x in (0, m//8):
                    actual = ratio(charge*k, x)*transverse[0]**3
                    assert r**8*(M/h)**4*(1-1.e-10) <= actual <= rho**(-4)
                    prices.append(actual*rho**4)
                    cases += 1
    assert min(prices) > .8/m**4
    print("PASS finite AP plane and tile tests", cases,
          "min/max rho^4 times ratio", min(prices), max(prices),
          "seam and double-D mutations rejected")


if __name__ == "__main__":
    for test in (hardy, conditional, parallel_gram, rank_change, packing,
                 interpolant, axial):
        test()
    print("PASS joint_concentration finite tests only")
