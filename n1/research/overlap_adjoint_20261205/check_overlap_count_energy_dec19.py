"""Exact finite checks for overlap_link_fisher and overlap_count_energy."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

checks = 0


def verify(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


def shift(x, axis):
    return tuple((v + (axis == i)) % 3 for i, v in enumerate(x))


# Real edge-to-face curl. The four columns have a common tail.
origin = (0,) * 4
axes = range(4)
cols = [dict() for i in axes]
for x in product(range(3), repeat=4):
    for i, k in combinations(axes, 2):
        for tail, axis, sign in [(x, i, 1), (shift(x, i), k, 1),
                                 (shift(x, k), i, -1), (x, k, -1)]:
            if tail == origin:
                cols[axis][(x, i, k)] = sign
for i, k in product(axes, repeat=2):
    verify(sum(v * cols[k].get(face, 0) for face, v in cols[i].items())
           == 7 * (i == k) - 1)
for vel in product(range(-3, 4), repeat=4):
    norm = sum(t*t for t in vel)
    verify(7*norm - sum(vel)**2 >= 3*norm)


# Curl symbol tested with genuine complex entries represented by pairs.
def add(*z):
    return sum(w[0] for w in z), sum(w[1] for w in z)


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[1]*w[0]+z[0]*w[1]


units = [(0, 0), (-1, 1), (-2, 0), (-1, -1)]
for d in product(units, repeat=4):
    d2 = sum(x*x+y*y for x, y in d)
    gram = [[add((d2 * (i == k), 0), mul(d[i], (-d[k][0], d[k][1])))
             for k in axes] for i in axes]
    for i, k in product(axes, repeat=2):
        verify(add(*(mul(gram[i][j], gram[j][k]) for j in axes))
               == mul((d2, 0), gram[i][k]))


def count_law(q):
    a = [Q(1)]
    for v in q:
        a = [x*(1-v)+y*v for x, y in zip(a+[0], [0]+a)]
    return a


def expectation(w, f):
    return sum(v*f(j) for j, v in enumerate(w))


fixtures = [Q(0), Q(1, 11), Q(2, 5), Q(6, 7), Q(1)]
for q in product(fixtures, repeat=3):
    pi = count_law(q)
    verify(sum(pi) == 1)
    # The log derivatives are arbitrary on every positive count.
    for R in [[2, -1, 7, 0], [-1, 1, 3, 5], [9, 9, 9, 9]]:
        r0 = expectation(pi, lambda j: R[j])
        F0 = expectation(pi, lambda j: (R[j]-r0)**2)
        for u in [Q(1), Q(1, 2), Q(1, 19), Q(1, 1000)]:
            b = [v*u**j for j, v in enumerate(pi)]
            g = sum(b)
            g2 = sum(v*u**(2*j) for j, v in enumerate(pi))
            nu = [v/g for v in b]
            qt = [u*v/(1-v+u*v) for v in q]
            verify(nu == count_law(qt))
            m = expectation(nu, lambda j: j)
            r = expectation(nu, lambda j: R[j])
            V = expectation(nu, lambda j: (j-m)**2)
            F = expectation(nu, lambda j: (R[j]-r)**2)
            M = expectation(nu, lambda j: (j-m)*(R[j]-r))
            verify(m == sum(qt))
            verify(V == sum(v*(1-v) for v in qt))
            verify(M*M <= V*F <= m*F)
            for drift in [-31, 0, Q(2, 3)]:
                # Density powers and all common gauge forces cancel in F.
                verify(g*F == expectation(b, lambda j: (R[j]+drift)**2)
                       - expectation(b, lambda j: R[j]+drift)**2/g)
            cost = expectation(nu, lambda j: j*(R[j]-r)**2)
            # Differentiate the two raw terms in g F independently.
            verify(g*cost == expectation(b, lambda j: j*R[j]**2)
                   - 2*r*expectation(b, lambda j: j*R[j]) + g*m*r*r)
            first = sum(w*(j-m)*(R[j]-r) for j, w in enumerate(nu) if j)
            second = -m*nu[0]*(R[0]-r)
            verify(first+second == M)
            factor = sum(w*(j-m)**2/j for j, w in enumerate(nu) if j)
            verify(first*first <= factor*cost)
            verify(factor <= m)
            if m:
                verify(expectation(nu, lambda j: Q(1, j+1)) <= 1/m)
                verify(factor <= 2+2/m)
            if pi[0]:
                verify((R[0]-r)**2 <= F0*(1/pi[0]-2/g+g2/g**2)
                       <= F0*(1-nu[0])/pi[0])
                verify(g*second**2 <= F0*m*m*nu[0]*(1-nu[0]))
            else:
                verify(second == 0)
            verify(nu[0] == prod(1-v for v in qt))

# Along a common-zero approach p=x^2+y^2, m=x^2/p, X=d/dx.
# The weighted first derivative is bounded. The square-Hessian majorant
# can have a logarithmically divergent integral in two real dimensions.
for k in range(1, 40):
    x = Q(1, 2**k)
    for y in [x, 2*x, 3*x, Q(0), Q(1)]:
        p = x*x+y*y
        m = x*x/p
        dx = 2*x*y*y/p**2
        dxx = 2*y*y*(y*y-3*x*x)/p**3
        verify(p*dx*dx <= 1)
        verify(p*dxx == 2-2*m-4*x*dx)
        if x == y:
            verify(p*dxx*dxx == 1/(2*x*x))
print(f"{checks:,} exact assertions passed")
