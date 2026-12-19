"""Exact checks of the moving word, the transverse residues and all powers."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from random import Random
from runpy import run_path

alg = run_path(str(Path(__file__).with_name("check_overlap_collective_opening_dec19.py")))
iid, plus, mul, inv = (alg[k] for k in ("iid", "plus", "matmul", "inverse"))
qt = alg["quat"]
rng = Random(301905)
checks = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    checks[key] += 1


def det(a):
    rows = [list(map(F, r)) for r in a]
    v = F(1)
    for i in range(len(rows)):
        found = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if found is None:
            return F(0)
        if found != i:
            rows[i], rows[found] = rows[found], rows[i]
            v *= -1
        v *= rows[i][i]
        for j in range(i+1, len(rows)):
            if rows[j][i]:
                z = rows[j][i]/rows[i][i]
                rows[j] = [x-z*y for x, y in zip(rows[j], rows[i])]
    return v


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def smul(x, a):
    return [[x*y for y in row] for row in a]


def mat(n, m, d):
    return [[F(rng.randrange(-d, d+1), d) for _ in range(m)] for _ in range(n)]


def orbit():
    # Exact normalized velocities, before the common square root.
    for n in range(1, 10):
        for _ in range(20):
            d = [rng.randrange(1, 64) for _ in range(n)]
            omega = sum(F(1, x) for x in d)
            a = [F(1, x) for x in d]
            check("word norm", sum(x*y*y for x, y in zip(d, a))/(1+omega) ==
                  omega/(1+omega) < 1)
            check("angular gain", omega < 1 or omega**2/(1+omega) >= omega/2)
            # E_f log d_e with sum_f |E_f log d_e|^2/d_f <= n.
            L = mat(n, n, 5)
            wprime = [-sum(a[i]*L[i][j] for i in range(n)) for j in range(n)]
            T = [[-a[i]*(L[i][j]+wprime[j]/(2*(1+omega))) for j in range(n)]
                 for i in range(n)]
            hs = sum(d[i]*T[i][j]**2/d[j] for i, j in product(range(n), repeat=2))
            check("weighted velocity derivative", hs/(1+omega) <= 4*n*omega/(1+omega))
            for i in range(n):
                for j in range(n):
                    check("normalized derivative", T[i][j]*(1+omega) ==
                          -(a[i]*L[i][j])*(1+omega)-a[i]*wprime[j]/2)
    # Factor out a generic fixed-action volume-one differential. Products
    # in the two determinant orders have different dimensions.
    for n, c in product(range(1, 6), (1, 3)):
        m = 3*n+c
        for _ in range(5):
            A = mat(m, n, 7)
            V = mat(n, m, 9)
            L = mat(m, m, 5)
            L = [[x if i < j else F(i == j) for j, x in enumerate(row)]
                 for i, row in enumerate(L)]
            T = mul(V, A)
            U = mul(A, V)
            for t in (F(-1, 200), F(1, 200), F(0)):
                physical = mul(L, plus(iid(m), smul(t, U)))
                check("volume determinant", det(physical) == det(plus(iid(n), smul(t, T))) > 0)
                check("linear volume derivative", trace(T) == trace(U))
                check("log Hessian", trace(mul(T, T)) == trace(mul(U, U)))
    # Noncommuting quaternion slots. Recompute prefixes between actions.
    qm, qa, sc = qt["mul"], qt["add"], qt["scale"]
    conj, star, power = qt["conjugate"], qt["dagger"], qt["power"]
    identity = qt["one"]
    for X in qt["axes"]:
        r = qa(sc(F(3, 5), identity), sc(F(4, 5), X))
        for n in (2, 3, 5, 9):
            base = [qa(sc(F(5, 13), identity), sc(F(12, 13), rng.choice(qt["axes"])))
                    for _ in range(n)]

            def apply(old, steps):
                prefix = identity
                new = []
                for x, a in zip(old, steps):
                    new.append(qm(conj(star(prefix), power(r, a)), x))
                    prefix = qm(prefix, x)
                return new

            for _ in range(5):
                a, b = [[rng.randrange(4) for _ in range(n)] for _ in range(2)]
                combined = apply(base, [x+y for x, y in zip(a, b)])
                check("torus slots", apply(apply(base, a), b) == combined ==
                      apply(apply(base, b), a))


def columns():
    for n in range(2, 9):
        for _ in range(10):
            K = [[F(rng.randrange(5), 16*n) if j+1 < n else F(0)
                  for j in range(n)] for i in range(n)]
            check("combined site and link columns", max(map(sum, zip(*K))) <= F(1, 4))
            v = [[rng.randrange(21)] for _ in range(n)]
            u = mul(inv(plus(iid(n), smul(-1, K))), v)
            check("positive fixed point", u == plus(v, mul(K, u)) and
                  all(s[0] >= t[0] for s, t in zip(u, v)))
            check("Neumann mass", 3*sum(x[0] for x in u) <= 4*sum(x[0] for x in v))
            P = v
            for j in range(12):
                check("Neumann tail", 4**j*sum(x[0] for x in P) <= sum(x[0] for x in v))
                P = mul(K, P)
    # Multi-insertion weighted Cauchy over repeated links, not over subsets.
    for n, order in product(range(1, 5), range(1, 6)):
        d = [rng.randrange(1, 17) for _ in range(n)]
        z = [F(rng.randrange(-2, 3), 2*n*x) for x in d]
        mass = sum(x*y*y for x, y in zip(d, z))
        total = sum(prod(d[i]*z[i]**2 for i in path)
                    for path in product(range(n), repeat=order))
        check("repeated labels", total == mass**order <= 1)


def runs(width, target):
    y = [0]*4
    path = []
    scale = width
    while scale > 1:
        scale //= 3
        for i in range(4):
            for _ in range((target[i]//scale) % 3):
                path.append((tuple(y), i, scale))
                y[i] += scale
    return path


def projection(x, i, r):
    return tuple(a % r for j, a in enumerate(x) if i != j)


def scales(width):
    while width:
        yield width
        width //= 3


def suffix_geometry():
    for b in (3, 9, 27, 81, 243):
        for trial in range(300):
            x = tuple(rng.randrange(b) for _ in range(4))
            path = runs(b, x)
            check("ternary step length", sum(r for _, _, r in path) == sum(x))
            if not path:
                continue
            j = rng.randrange(len(path))
            start, axis, length = path[j]
            skip = rng.randrange(length)
            shift = [rng.randrange(b) for _ in range(4)]
            m = [1]*4
            for k, (pos, i, r) in enumerate(path):
                if k < j:
                    continue
                u = r-skip if k == j else r
                witness = next(t for t in scales(r) if t <= u)
                z = [a+s for a, s in zip(pos, shift)]
                z[i] += skip if k == j else 0
                check("partial suffix scale", witness <= u < 3*witness and r % witness == 0)
                for t in scales(witness):
                    check("transverse divisor witness", projection(z, i, t) == projection(shift, i, t))
                m[i] = max(m[i], witness)
            for i in range(4):
                displacement = x[i]-start[i]-skip*(i == axis)
                check("directed width", 0 <= displacement < 6*m[i])


def residues():
    # Small periodic grid. Test every transverse residue and all angular
    # starts, with a mixture of high-cost lines and ordinary sites.
    for b in (3, 9):
        origin = list(product(range(b), repeat=4))
        for case in range(4):
            costs = {}
            for x in origin:
                for i in range(4):
                    hot = sum(k == 0 for k in projection(x, i, b)) >= case
                    costs[x, i] = rng.choice((6, 12, 24)) if hot else rng.choice((1, 2))
            total = sum(v**2 for v in costs.values())
            widths = []
            for i in range(4):
                by_line = defaultdict(dict)
                for x in origin:
                    by_line[projection(x, i, b)][x[i]] = costs[x, i]
                hits = defaultdict(set)
                for line, row in by_line.items():
                    for r in scales(b):
                        for start in range(b):
                            ds = [row[(start+k) % b] for k in range(r)]
                            # Use 24 units for one full length and a unit threshold.
                            length = sum(24//d for d in ds)
                            check("inverse convexity", sum(d*d for d in ds)*length**2 >= r**3*24**2)
                            if length <= 24:
                                hits[r].add(tuple(k % r for k in line))
                for r in scales(b):
                    check("disjoint strings", len(hits[r])*r**3 <= total)
                    for t in scales(r):
                        check("residue descent", all(tuple(v % t for v in u) in hits[t]
                                                       for u in hits[r]))
                def width(s):
                    return max([1]+[r for r in scales(b) if projection(s, i, r) in hits[r]])

                values = [width(s) for s in origin]
                widths.append(values)
                for r in list(scales(b))[:-1]:
                    check("origin probability", sum(x >= r for x in values)*r**6 <= total*b**4)
                for l in range(1, 5):
                    bound = 1+sum(r**(3*l)*min(F(1), F(total, r**6))
                                  for r in scales(b) if r**3 <= total)
                    check("transverse moment", sum(x**(3*l) for x in values) <= b**4*bound)
            for l in range(1, 6):
                lhs = sum(prod(v)**l for v in zip(*widths))
                check("four-axis Holder", lhs**3 * b**4 <=
                      prod(sum(x**(3*l) for x in values) for values in widths))

def exponent(p, eta, l):
    p, eta = F(p), F(eta)
    a = (4+eta)/(p+4)
    c = min(F(1), (4+eta)/(p+1))
    gamma = 4*l*(1-a)-F(4, 3)*max(0, 3*l-p-4)*(c-a)
    # Independently evaluate the two affine pieces at all possible extrema.
    rhs = 4*l-F(4, 3)*max(3*l*t+min(F(0), 4+eta-(4+p)*t) for t in (0, a, c))
    check("scale maximization", rhs == gamma >= 4*l*(1-c))
    return gamma


def powers():
    for p, eta, l in product((F(1, 4), F(4, 3), F(3, 2), F(31, 20),
                              2, 3, 4, 5, 6, 12, 66, 101), (0, F(1, 10), F(1, 2)),
                             range(1, 65)):
        if eta >= p:
            continue
        gamma = exponent(p, eta, l)
        if eta == 0 and p == F(1, 4):
            check("no extra moment", gamma == (F(4, 17) if l == 1 else F(1, 3)))
        if eta == 0 and l <= 2 and p > F(3, 2):
            check("one quartet", gamma > l)
        if p == 2 and l <= 2:
            check("fourth trace", gamma == l*(4-2*F(eta))/3)
        if 3*(p+1) > 4*(4+eta):
            check("arbitrary fixed neutral cluster", gamma > l)
    for d, k, j in product(range(2, 20), range(1, 12), range(12)):
        delta = F(1, d)
        p = 32*d+4
        c = F(4, p+1)
        l = 2*k+j
        h = 2*k
        gamma = exponent(p, 0, l)
        check("charged power", (10-delta)*k+l-2*h-gamma <=
              -(delta-8*c)*k-(3-4*c)*j < 0)
    for j, k in product(range(1, 33), range(24)):
        alpha = F(k, 60)
        theta = (alpha+F(1, 2)-alpha/4)/2
        epsilon = (theta-alpha)/2
        check("trace window", max(2*theta-1+alpha/2, alpha+epsilon-theta,
                                   (epsilon-theta)/4) < 0)
        kappa = F(k, 192*j)
        eps = (F(1, 2)-4*j*kappa)/3
        theta = 4*j*kappa+2*eps
        check("shrinking gap", max(2*theta-1, j*kappa+(eps-theta)/4) < 0)
    check("balanced contact", 1-2*F(4, 9) == F(4, 9)/4 == F(1, 9))


def cycles():
    # Cyclic partner constraint, including groups of odd size and repeated marks.
    for n in range(2, 10):
        p = [rng.randrange(5) for i in range(n)]
        for r in range(1, n+1):
            K = [[p[j] if abs(i-j) <= r else 0 for j in range(n)] for i in range(n)]
            T = mul(K, K)
            m = trace(T)
            check("pair count", m == sum(p[i]*p[j] for i, j in product(range(n), repeat=2)
                                          if abs(i-j) <= r))
            for k in range(2, 12):
                check("cycle bound", trace(T)**2 <= m**k)
                T = mul(T, K)


if __name__ == "__main__":
    orbit()
    columns()
    suffix_geometry()
    residues()
    powers()
    cycles()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
