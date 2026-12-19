"""Exact finite checks of the line sign, site potential, cuts and endpoint.

These tests concern finite identities, bounds on individual words and power
counting. They do not certify a path integral, a continuum limit or a grade.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

counts = Counter()


def test(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def scale(a, x):
    return tuple(a*i for i in x)


def sub(x, y):
    return add(x, scale(-1, y))


def dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def sq(x):
    return dot(x, x)


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b*f-c*e, c*d-a*f, a*e-b*d


def mul(p, q):
    a, x = p[0], p[1:]
    b, y = q[0], q[1:]
    return (a*b-dot(x, y), *add(scale(a, y), scale(b, x), cross(x, y)))


def inv(q):
    return q[0], -q[1], -q[2], -q[3]


def rotate(q, x):
    return mul(mul(q, (0, *x)), inv(q))[1:]


def unit(x):
    d = 1+sq(x)
    return (F(1-sq(x), d), *scale(F(2, d), x))


identity = (1, 0, 0, 0)
zero = (0, 0, 0)
units = [unit(x) for x in product(range(-1, 2), repeat=3)]
units.extend([unit((2, 1, 0)), unit((1, 2, 3)), inv(unit((3, 0, 1))),
              (-1, 0, 0, 0)])


def crossing():
    # Both signs, both seam representatives and noncommuting products.
    beta = 17
    axes = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 2)]
    for X, Y in product(units, repeat=2):
        U = mul(Y, inv(X))
        v = U[1:]
        test("deficit", sq(sub(X, Y)) == 2*(1-U[0]))
        for k in axes:
            R = unit(scale(F(1, 16), k))
            t = scale(-beta, R[1:])
            test("rotation", sq(R) == 1 and 4*sq(t) <= beta**2)
            ratio = beta*(dot(X, mul(R, Y))-dot(X, Y))
            test("tilt sign", ratio == dot(t, v)+beta*(R[0]-1)*dot(X, Y))
            test("tilt loss", ratio >= dot(t, v)-sq(t)/beta)
            y = rotate(U, k)
            linear = scale(2, cross(v, k))
            formula = add(k, scale(U[0], linear), scale(2, cross(v, cross(v, k))))
            test("adjoint", y == formula)
            test("quadratic", sq(sub(sub(y, k), linear)) <= 36*(1-U[0])**2*sq(k))
            test("reversal", rotate(inv(U), k) == sub(formula, scale(2*U[0], linear)))


def based_faces():
    # The four starts of a face with arbitrary wrap in either direction.
    # Every spin sign on the torus is independent of the color transports.
    for i in range(4):
        for j in range(i+1, 4):
            for wrap_i, wrap_j in product(range(2), repeat=2):
                a, b, c, d = [units[h] for h in (27, 28, 29, i+3*j)]
                face = mul(mul(a, b), inv(mul(d, c)))
                for signs in product((-1, 1), repeat=4):
                    x, y = signs[i]**wrap_i, signs[j]**wrap_j
                    A, B, C, D = scale(x, a), scale(y, b), scale(x, c), scale(y, d)
                    rows = [(identity, mul(A, B), mul(D, C), face),
                            (D, mul(C, inv(B)), mul(inv(D), A), inv(face)),
                            (A, mul(inv(A), D), mul(B, inv(C)), inv(face)),
                            (mul(A, B), mul(inv(C), inv(D)), mul(inv(B), inv(A)), face)]
                    for anchor, first, second, expected in rows:
                        for left, right, holonomy in ((first, second, expected),
                                                       (second, first, inv(expected))):
                            v = mul(anchor, left)
                            w = mul(anchor, right)
                            test("anchored seam", mul(v, inv(w)) == holonomy)
                            test("difference at anchor", sub(v, w) ==
                                 mul(sub(holonomy, identity), w))


def prefixes(line):
    out = []
    q = identity
    acc = zero
    for transport, v in line:
        acc = add(acc, rotate(q, v))
        out.append(acc)
        q = mul(q, transport)
    return out, q


def statistic(S):
    d = len(S)
    return (d*sq(S[-1])+sum(map(sq, S)))*F(1, d*d)


def line_forms():
    # Independent link sections allowed on either side of every split.
    # z and w are separate test lists for a nonzero polarized cross term.
    for shift in range(9):
        data = [(units[(3*i+shift+1) % len(units)],
                 units[(7*i+shift+4) % len(units)][1:]) for i in range(17)]
        for d in range(1, 18):
            line = data[:d]
            S, O = prefixes(line)
            Y = statistic(S)
            M2 = max(map(sq, S))
            test("statistic range", 0 <= Y <= 2*M2/d <= 2*d and sq(O) == 1)
            P = [zero]+[sub(v, scale(F(i, d), S[-1])) for i, v in enumerate(S, 1)]
            test("centered prefixes", P[-1] == zero and sum(map(sq, P)) <= 4*d*d*Y)
            z = [(i-2, (i+shift) % 5, (-1)**i) for i in range(d)]
            w = [(i*i+1, i-3, (2*i+shift) % 3) for i in range(d)]
            left = sum(dot(z[j], cross(sub(P[j+1], P[j]), w[j])) for j in range(d))
            right = sum(dot(sub(z[j], z[j+1]), cross(P[j+1], w[j])) +
                        dot(z[j+1], cross(P[j+1], sub(w[j], w[j+1])))
                        for j in range(d-1))
            test("summation by parts", left == right)
            energy = sum(sq(sub(z[i+1], z[i])) for i in range(d-1))
            test("line sup", max(map(sq, z))*d <= 2*sum(map(sq, z))+2*d*d*energy)
            for a in range(1, d):
                A, q = prefixes(line[:a])
                B, _ = prefixes(line[a:])
                b = d-a
                tail = [add(A[-1], rotate(q, v)) for v in B]
                test("ordered prefix merge", A+tail == S)
                rhs = (d*sq(tail[-1])+sum(map(sq, A))+b*sq(A[-1]) +
                       2*dot(A[-1], rotate(q, add(*B)))+sum(map(sq, B)))
                test("rank data", rhs == d*d*Y)
                test("rare side", Y <= 5*(statistic(A)+statistic(B)))
                test("prefix charge", M2 <= d*(max(map(sq, A))/a+max(map(sq, B))/b))


def adaptive():
    # The sign forest on collinear data with both cancellation and alignment.
    def forest(row):
        d = len(row)
        M2 = max(sum(row[:j])**2 for j in range(1, d+1))
        if d*d*M2 <= 1:
            test("leaf", d*(M2/d**2+M2**2) <= 2*M2/d)
            return F(M2, d), 1
        x, m = forest(row[:d//2])
        y, n = forest(row[d//2:])
        test("parent charge", x+y >= F(M2, d) > F(1, d**3))
        return x+y, m+n

    for numerators in product((-1, 0, 1), repeat=8):
        row = [F(a, 4) for a in numerators]
        X, k = forest(row)
        test("entropy", k-1 <= F(8, 7)*len(row)**3*X)

    # Unequal halves, orientations and odd periods for the site potential.
    for N in (31, 32, 33, 49, 72, 201, 511, 1025):
        for s in (2, 4, 8, 16):
            starts = list(range(0, N-s+1, s))
            spans = list(zip(starts, starts[1:]+[N]))
            test("unrestricted partition", all(s <= r-l < 2*s for l, r in spans))
            all_leaves = []
            overlap = Counter()
            at = Counter()
            while spans:
                left, right = spans.pop()
                d = right-left
                overlap.update(range(left, right))
                at[left] += 1
                if d == 1:
                    all_leaves.append(left)
                    continue
                mid = (left+right)//2
                test("child length", d <= 3*min(mid-left, right-mid))
                spans.extend(((left, mid), (mid, right)))
            test("singleton support", sorted(all_leaves) == list(range(N)))
            test("node depth", max(max(overlap.values()), max(at.values())) <=
                 2+s.bit_length())
    for numerator in range(1, 101):
        E = F(numerator, 50)
        test("singleton high", 2*(1-(1-E)**2) <= 4*E)


def convolution(u, v):
    out = [F(0)]*(len(u)+len(v)-1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            out[i+j] += a*b
    return out


def polynomial(u, t):
    return sum(a*t**i for i, a in enumerate(u))


def chebyshev(n):
    # Shifted T_n in the monomial basis.
    a, b = [1], [-1, 2]
    if n == 0:
        return a
    for _ in range(n-1):
        c = convolution([-2, 4], b)
        for j, z in enumerate(a):
            c[j] -= z
        a, b = b, c
    return b


def interpolation():
    # Exact normal forms modulo T_n(2t-1).  The average of T_k on
    # its n roots is zero for 1<=k<2n.  This verifies the evaluation
    # rule even when the interpolation nodes are irrational.
    for n in range(1, 17):
        T = [chebyshev(k) for k in range(2*n)]
        for t in (F(0), F(1), F(3, 7), F(5, 19)):
            for k in range(n):
                row = T[k]
                quotient = row[1:]
                test("constant plus activation", polynomial(row, t) ==
                     row[0]+t*polynomial(quotient, t))
                test("interpolation slope", abs(polynomial(quotient, t)) <= 2*k*k)
        for j, k in product(range(n), repeat=2):
            coeffs = convolution(T[j], T[k])
            rhs = list(map(F, T[j+k]))
            for p, v in enumerate(T[abs(j-k)]):
                rhs[p] += v
            test("cosine product", [2*v for v in coeffs] == rhs)
            # Sum T_j T_k over the n roots by reflecting root index.
            # Trace of multiplication on the quotient ring computes it
            # over Q without evaluating a root.
            tr = F(0)
            if n > 9:
                continue
            for i in range(n):
                a = [F(0)]*i+coeffs
                while len(a) > n:
                    v = a.pop()/T[n][-1]
                    for p, w in enumerate(T[n][:-1]):
                        a[len(a)-n+p] -= v*w
                tr += a[i]
            test("cosine nodes", 2*tr == (n*(1+(k == 0)) if k == j else 0))

    # A shared filter appears in two different cells.  One interpolation
    # is applied to the product, and its inactive value is restored.
    for m1, m2 in product(range(1, 7), repeat=2):
        f = convolution(chebyshev(m1), chebyshev(m2))
        n = len(f)
        nodes = [F(i, n+1) for i in range(1, n+1)]
        for t in (F(0), F(1), F(2, 5)):
            value = f[0]
            for j, x in enumerate(nodes):
                l = [F(1)]
                for k, y in enumerate(nodes):
                    if k != j:
                        l = convolution(l, [-y/(x-y), 1/(x-y)])
                value += t*polynomial(l[1:], t)*polynomial(f, x)
            test("one shared label", value == polynomial(chebyshev(m1), t) *
                 polynomial(chebyshev(m2), t))


def binomial():
    for n, cut in ((53, 6), (201, 24), (96, 12)):
        for p in (F(0), F(1), F(1, 24), F(1, 3), F(1, 2)):
            terms = [comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1)]
            upper = sum(terms[cut:])
            test("binomial range", sum(terms) == 1 and 0 <= upper <= 1)
            test("upper tilt", upper*F(4, 3)**cut <= (1+p/3)**n)
            test("lower tilt", (1-upper)*F(3, 4)**cut <= (1-p/4)**n)


def grid():
    for s in (1, 2, 3, 4, 8, 9, 16):
        D = 16*s
        for offset, d in product(range(D), range(1, 2*s+1)):
            test("strict interior", any(0 < (offset-o) % D < D-d for o in (0, D//2)))
            for start in (offset, offset-D, D+offset):
                end = start+d
                walls = [w for w in range(0, 3*D, D) if start < w < end]
                test("at most one longitudinal cut", len(walls) <= 1)
                if walls:
                    x = walls[0]
                    test("short sides contained", start >= x-D and end <= x+D)
        for L in (D, 2*D, 4*D):
            for j in range(2, 9):
                N = 2*j*L+s+1
                n = 2*(N//(2*L))
                test("rounded slabs", N-2*L < n*L <= N and n*L % (2*D) == 0)
                test("all slab rows", F(1, n)*n == 1)
    for i in range(1, 19):
        W = 32*(i+1)*2**i
        u = 32*i*2**(i-1)
        test("child bands", W-2*u == 32*2**i > 2*3*2**(i-1)+2*6+2)

    for exponent in range(2, 7):
        for B in (3, 6):
            beta = 5
            for m in (1, 7, 100, 2**20):
                v = F(exponent*m, beta**B)
                test("unbounded reuse", (1+m)**exponent <=
                     beta**(exponent*B)*(1+v/exponent)**exponent)


def budgets():
    alpha = F(2, 3)
    q = F(4, 9)
    test("spectral remainder", 4*q == 1+q*F(7, 4) > 1+alpha)
    test("clip pressure", 2*q < 1 and F(4, 3)-F(221, 220) < 1)
    test("new threshold", alpha-F(251, 450) == F(49, 450))
    # For m=-u the lower gap follows by comparing the two affine
    # bounds on the squared length.  At m=+u the real part costs u.
    for den in (2592, 8192, 65536, 10**8):
        u = F(1, den)
        for sign in (-1, 1):
            m = sign*u
            test("mass interpolation", u*u == u+(1-u)*0-u*(1-u)
                 and 2*(1+m) >= 1)
            if sign == -1:
                v = F(3, 4)*u/129
                test("affine gap", 1-F(1, 2000)*(2*u+v)-121*v > 1-u+7*v)
                test("global weight", v/2 >= u/512)
            else:
                test("positive mass floor", (1+m)**2-1 >= 2*u > u/512)
    test("early separation", (4*F(1, 6), 4*(-2)) == (alpha, -8))

    # Track powers (beta, ell) lexicographically on both edges of the
    # whole mass interval.  Every exponent below is affine along it.
    for u in ((F(-1, 2), 0), (-alpha, 8)):
        def power(beta, ell, u_power):
            return beta+u_power*u[0], ell+u_power*u[1]

        test("s/r", power(-1, 2, F(-3, 2)) < (0, 0))
        test("s^3 ell^4/beta", power(-4, 10, -6) < (0, 0))
        test("s ell^2/(beta u)", power(-2, 4, -3) < (0, 0))
        test("short pressure", power(-5, 8, -7) < (0, 0))
        test("large pressure", power(-2, 20, -3) < (0, 0))
        test("restored endpoints", power(-3, 4, -4) < (0, 0))
        test("longitudinal high faces", power(-1, 2, -1) < (0, 0))
        test("dyadic divisibility", power(F(-4, 3), 2, -2) < (0, 0))
        test("slab spacing", power(-1, 5, -1) < (0, 0))
    for i in range(1, 501):
        sigma = F(i, 10001)
        A = max(10**8, 1000/sigma)
        test("tilt reserve", (1-sigma/2)*(1-sigma/50)-(1-sigma)**2 > sigma)
        test("residual tail", A*(F(1, 40000)-F(1, 50000)) > 4)
        test("residual sum", min(5*sigma*A, 3*A/F(200000)) > 103)
        test("parity slack", 1-8*sigma > 1-16*sigma > 0)
    for i in range(1, 151):
        x = F(i, 500)
        test("odd probability", x/(2-3*x) <= x)


if __name__ == "__main__":
    crossing()
    based_faces()
    line_forms()
    adaptive()
    interpolation()
    binomial()
    grid()
    budgets()
    print(dict(counts))
    print("total", sum(counts.values()))
