"""Exact exterior and marked-profile tests in the two-block algebra."""
from functools import lru_cache
from itertools import combinations, product
from math import comb
import sympy as s

count = 0


def check(ok):
    global count
    assert ok
    count += 1


def adj(A):
    return A.conjugate().T


def pf(A):
    @lru_cache(None)
    def rec(I):
        if not I:
            return s.Integer(1)
        return s.expand(sum((-1)**(j-1)*A[I[0], I[j]]*rec(I[1:j]+I[j+1:])
                            for j in range(1, len(I))))
    return rec(tuple(range(A.rows)))


def even(I):
    for k in range(0, len(I)+1, 2):
        yield from combinations(I, k)


def parity(I, L):
    return (-1)**sum(i > j for i in I for j in L)


def minor(A, I):
    return A.extract(I, I)


def rotation(c, d):
    return s.Matrix([[c, d], [-d, c]])


R = s.Rational
J = rotation(0, 1)
C = s.diag(-J, J, -J, J)
I = s.eye(8)
chir = s.diag(1, 1, -1, -1, 1, 1, -1, -1)
slots = tuple(range(8))
subsets = list(even(slots))
pairs = list(zip(slots[::2], slots[1::2]))
charge = {L: pf(minor(-C, L)) for L in subsets}
rots = [s.eye(2), rotation(R(3, 5), R(4, 5)), rotation(R(5, 13), -R(12, 13))]
twist = s.kronecker_product(rots[1], s.diag(1, 1, 0, 0))
twist += s.kronecker_product(rots[2], s.diag(0, 0, 1, 1))


def block(t, B):
    if t is None:
        return s.zeros(4)
    K = s.zeros(4)
    K[:2, 2:] = t*B
    K[2:, :2] = -t*adj(B)
    return (s.eye(4)-K)/(1+t*t)


def coefficients(D):
    A = C*D
    raw = {}
    for L in subsets:
        rest = tuple(i for i in slots if i not in L)
        raw[L] = parity(L, rest)*pf(minor(A, rest))
    doubled = {}
    for L in subsets:
        total = 0
        for S in even(L):
            rest = tuple(i for i in L if i not in S)
            total += parity(rest, S)*raw[rest]*charge[S]
        doubled[L] = s.expand(total)
    # Independent mass evaluation by the additive congruence in (1).
    p = {}
    for marks in range(5):
        for S in combinations(range(4), marks):
            L = tuple(i for j in S for i in pairs[j])
            a = sum(j < 2 for j in S)
            b = marks-a
            val = raw[L]*pf(minor(C, L))
            for u, w in product(range(3-a), range(3-b)):
                idx = a+u, b+w
                p[idx] = p.get(idx, 0)+val*(-1)**(u+w)*comb(2-a, u)*comb(2-b, w)
            check(s.expand(pf(minor(C, L))*doubled[L]).is_real)
    p = {key: s.expand(x) for key, x in p.items()}
    for (a, b), val in p.items():
        check(val >= 0 and ((a+b) % 2 == 0 or val == 0))
        check(val == s.expand(sum(pf(minor(C, L))*doubled[L] for L in subsets
                                  if len(L) == 2*(a+b) and
                                  sum(i < 4 for i in L) == 2*a and
                                  all((i in L) == (j in L) for i, j in pairs))))
    for a, b in product(range(5), repeat=2):
        value = sum(x*s.conjugate(x) for L, x in doubled.items()
                    if sum(i < 4 for i in L) == a and len(L) == a+b)
        check(s.expand(value) == sum(x*p.get((a-u, b-w), 0) for (u, w), x in p.items()))
    for x, y in product([0, R(2, 5), 1], repeat=2):
        val = sum(v*x**a*y**b for (a, b), v in p.items())
        M = s.diag(*([x]*4+[y]*4))
        check(val**2 == (D+(I-D)*M).det(method='domain-ge'))
    for stop in [4, 8]:
        c = [sum(v for (a, b), v in p.items() if a+b == j and (stop == 8 or b == 0))
             for j in range(7)]
        for h in range(0, stop+1, 2):
            v = s.expand(sum(x*s.conjugate(x) for L, x in doubled.items()
                             if len(L) == h and all(i < stop for i in L)))
            check(v <= (h//2+1)*c[2*(h//4)]*c[2*((h+2)//4)])
            if h % 4 == 0:
                check(v >= c[h//2]**2)
    return p


for a, b in [(R(1, 3), R(3, 4)), (0, R(1, 2)), (None, R(2, 3)),
             (None, None), (0, 0), (R(1, 3), R(1, 3)), ('charged', 0)]:
    if a == 'charged':
        D0 = (I-chir)/2
        projectors = [(0, (I+chir)/2), (1, (I-chir)/2)]
    else:
        D0 = s.diag(block(a, J), block(b, s.diag(s.I, -s.I)))
        projectors = [(0 if t is None else 1/(1+s.Integer(1)*t*t),
                       s.diag(*[int(i//4 == j) for i in slots])) for j, t in enumerate([a, b])]
    for O in rots:
        T = s.kronecker_product(O, s.eye(4))*twist
        D = s.expand(T*D0*T.T)
        check(T*T.T == I)
        check(D.T*C == C*D)
        check(adj(D) == chir*D*chir)
        check(s.expand(D+adj(D)-2*adj(D)*D) == s.zeros(8))
        pc = coefficients(D)
        for j in [1, 2]:
            total = sum(v for (u, w), v in pc.items() if u+w == 2*j)
            marked = sum(u*v for (u, w), v in pc.items() if u+w == 2*j)
            mass = s.zeros(8)
            for i, (v, Pi) in enumerate(projectors):
                z = projectors[1-i][0]
                weight = (1-v)*(z if j == 1 else 1-z)
                check(0 <= weight <= total)
                mass += weight*T*Pi*T.T
            check(mass.trace() == 4*j*total)
            check(mass[:4, :4].trace() == 2*marked)
            check(2*j*pc.get((2*j, 0), 0) <= marked <= 2*j*total)

# Independent exact convolution and pair decoration on larger lists.
for values in combinations(range(14), 6):
    t = [v//3 for v in values]
    poly = [1]
    for v in t:
        poly = [v*x+(4-v)*y for x, y in zip(poly+[0], [0]+poly)]
    for h in range(13):
        norm = sum(x*poly[h-i] for i, x in enumerate(poly) if 0 <= h-i < len(poly))
        check(poly[h//2]*poly[(h+1)//2] <= norm <=
              (h+1)*poly[h//2]*poly[(h+1)//2])
print(f"{count} exact assertions")
