"""Finite spin characters, length series and restoration, exact arithmetic."""
from itertools import product, combinations
from functools import cache
from sympy import Matrix, eye, chebyshevt, Symbol, Rational as R, Poly, cancel

passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


def char(a, s):
    return (-1)**((a & s).bit_count())


for a, b in product(range(16), repeat=2):
    check(sum(char(a, s)*char(b, s) for s in range(16)) == 16*(a == b))
for N in range(3, 20):
    for a, b in product(range(16), repeat=2):
        check(N*(a ^ b).bit_count() <= N*a.bit_count()+N*b.bit_count())


# A two-dimensional restriction of the doubled torus cover.
for N in [3, 4, 5]:
    sites = list(product(range(N), repeat=2))
    edges = [[] for x in sites]
    for i, x in enumerate(sites):
        for axis, step in product(range(2), (-1, 1)):
            y = list(x)
            y[axis] += step
            seam = (1 << axis) if not 0 <= y[axis] < N else 0
            y[axis] %= N
            edges[i].append((sites.index(tuple(y)), seam))

    def dist(i, j, a):
        displ = [abs(x-y) for x, y in zip(sites[i], sites[j])]
        return sum(N-d if a & (1 << r) else d for r, d in enumerate(displ))

    for i in range(len(sites)):
        d = {(i, 0): 0}
        queue = [(i, 0)]
        for j, a in queue:
            for v, b in edges[j]:
                if (v, a ^ b) not in d:
                    queue.append((v, a ^ b))
                    d[v, a ^ b] = d[j, a]+1
        for j, a in product(range(len(sites)), range(4)):
            check(d[j, a] == dist(i, j, a))

    @cache
    def match(rows, a):
        if not rows:
            return N*a.bit_count()
        return min(dist(rows[0], rows[j], b) +
                   match(rows[1:j]+rows[j+1:], a ^ b)
                   for b in range(4) for j in range(1, len(rows)))

    for base in [(), (0, 1), (0, N-1), (0, 2, N+1, N*N-1)]:
        for a, i in product(range(4), range(len(sites))):
            check(match(base+(i, i), a) == match(base, a))
            for b in range(4):
                check(match(base, a ^ b) <= match(base, a)+N*b.bit_count())
    match.cache_clear()

    powers = []
    for s in range(4):
        A = Matrix.zeros(N*N)
        for i, row in enumerate(edges):
            for j, a in row:
                A[i, j] = char(a, s)
        D = 10*eye(N*N)-A
        power = eye(N*N)
        seq = []
        for k in range(2*N+1):
            seq.append(power)
            power = power*D
        powers.append(seq)
        if N == 3:
            # The unlifted periodic scalar Laplacian has a kernel.
            # Tensoring by a canonical charge pair gives a skew Gaussian.
            original = D-6*eye(N*N)
            check((original.det() == 0) == (s == 0))
            cov = D.inv()
            for extra in [(), (0,), (1, 4), (0, 4, 7)]:
                keep = [i for i in range(N*N) if i not in extra]
                val = sum((-6)**j * cov.extract(extra+subset, extra+subset).det()
                          for j in range(len(keep)+1)
                          for subset in combinations(keep, j))
                check(D.det()*val == original.extract(keep, keep).det())

    for a, k in product(range(4), range(2*N+1)):
        q = sum((char(a, s)*powers[s][k] for s in range(4)), Matrix.zeros(N*N))
        for i, j in product(range(N*N), repeat=2):
            if k < dist(i, j, a):
                check(q[i, j] == 0)
            if k == dist(i, j, a):
                check(q[i, j] != 0)
        if k < N*a.bit_count():
            check(q.trace() == 0)

x = Symbol('x')
for n in [5, 7, 9, 13]:
    r = cancel((-1)**((n-1)//2)*chebyshevt(n, x/14)/(n*x/14))
    check(r.subs(x, 0) == 1 and r.subs(x, -x) == r)
    partial = 0
    for j in range(5):
        term = Poly(cancel((1-r)*r**j/x), x)
        check(term.degree() <= (n-1)*(j+1)-1)
        partial += term.as_expr()
        check(cancel(1-x*partial-r**(j+1)) == 0)
    for i in range(120, 281):
        t = R(i, 20)
        check(abs(r.subs(x, t)) <= R(1, 2))
        check(abs(t*r.subs(x, t)) <= R(14, n))
print(f"{passed} finite assertions passed")
