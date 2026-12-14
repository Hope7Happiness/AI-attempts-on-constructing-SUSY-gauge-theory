"""Exact determinant bounds and direct joint Berezin coefficients for #305."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from sympy import Matrix, Rational as F, diag, eye, zeros, kronecker_product

counts = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


for s, x, t in product((0, F(1, 39), F(1, 2), 1, 3, 20),
                       [F(i, 20) for i in range(21)],
                       [F(i, 11) for i in range(32)]+[50, 10**8]):
    a = (s+x*t)**2+s**2*(1-x)**2*t**2
    b = (1-s*(1-x)*t)**2+(s+t)**2
    check("contact", b == 1+s**2+t**2+2*s*x*t+s**2*(1-x)**2*t**2)
    check("contraction", a <= (s+x)**2*b)
    check("prefactor", b <= (1+t**2)*(1+s**2+s*x))

for n, seed in product(range(2, 7), range(6)):
    y = Matrix(n, n, lambda i, j: ((5*i+7*j+seed*i*j+seed) % 11-5)/F(9))
    y = y-y.T
    a = Matrix(n, n, lambda i, j: ((i+seed+3*j*i) % 7-3)/F(5))
    u = a*a.T
    w = a.T*(eye(n)+y).inv()*a
    d = (eye(n)+(u+y).T*(u+y)).det()
    check("both signs", d == (eye(n)+(u-y).T*(u-y)).det())
    check("Schur", d == (eye(n)+y.T*y).det()*(eye(n)+w.T*w).det())
    check("lower", d >= (eye(n)+y.T*y).det())

# Directly integrate the four fine coordinates and leave both tag lists.
# The independent zero-mass auxiliary factors exactly. Squared radii
# are applied after integration. Each residual pair is kept separately.
J = Matrix([[0, 1], [-1, 0]])
C = diag(J, -J)
Dlist = [diag(0, 0, 0, 0), eye(4), diag(0, 0, 1, 1)]
for z in (F(3, 4), F(-2), F(8)):
    Dlist.append(kronecker_product(Matrix([[1, z], [-z, 1]])/(1+z*z), eye(2)))
for D in Dlist:
    check("circle", D+D.T == 2*D.T*D)
    check("charge", D.T*C == C*D)
    for Q, root in product((eye(4), eye(4)[:2, :], eye(4)[2:, :]), (1, 3)):
        n = Q.rows
        b = root**2
        x = F(2, b+1)
        c = F(b-1, 2*b)
        sb = F(b+1, 2*b)
        P = Q.T*Q
        L = eye(4).col_join(Q/root)
        B = zeros(8+n)
        B[:4, :4] = C*D
        B[4:, :4] = L
        B[:4, 4:] = -L.T
        B[8:, 8:] = c*Q*C.inv()*Q.T
        check("skew", B.T == -B)

        @cache
        def pf(seq):
            if not seq:
                return 1
            return sum((-1)**(k+1)*B[seq[0], seq[k]]
                       *pf(seq[1:k]+seq[k+1:])
                       for k in range(1, len(seq)) if B[seq[0], seq[k]])

        coeff = Counter()
        for size in range(0, n+5, 2):
            for tags in combinations(range(4, 8+n), size):
                nf = sum(j < 8 for j in tags)
                coeff[nf, size-nf] += pf(tuple(range(4))+tags)**2
        pf.cache_clear()
        for s, t in product((0, F(1, 79), F(1, 3), 1, 2),
                            (0, F(1, 13), 1, 4, 100)):
            sq = sum(v*s**f*(t/sb)**r for (f, r), v in coeff.items())
            # p(M)^4, without any inverse or charge orientation choice.
            target = (D+(eye(4)-D)*(s*eye(4)+x*P)).det()**2
            d = (1-s*(1-x)*t)**2+(s+t)**2
            factor = (1+s*s)**(4-n)*d**n
            check("joint upper", sq**2 <= factor*target)
            if t == 1:
                check("joint lower", sq**2 >= target)
            if D == zeros(4) and s == 0:
                check("kernel", bool(sq) == (n == 4 and t > 0))
            if D.det():
                # Independent Gaussian with both mixed contact blocks.
                covariance = L*D.inv()*L.T + diag(zeros(4), c*eye(n))
                weights = diag(s*eye(4), (t/sb)*eye(n))
                check("joint Gaussian", sq**2 == D.det()**2 *
                      (eye(4+n)+covariance.T*weights*covariance*weights).det())
print(dict(counts))
print('Overlap joint contact:', sum(counts.values()), 'exact checks passed')
