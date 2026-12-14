"""Check the two-sided fine increment with direct bordered Pfaffians."""
from collections import Counter
from functools import cache
from itertools import combinations, product

from sympy import Matrix, Rational as F, diag, eye, zeros, kronecker_product, symbols

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


def coefficients(D, L, contact):
    """Integrate the first four variables, then retain every residual tag."""
    M = (C*D).row_join(-L.T).col_join(L.row_join(contact))
    check('skew', M.T == -M)

    @cache
    def pf(keys):
        if not keys:
            return 1
        return sum((-1)**(k+1)*M[keys[0], keys[k]]*pf(keys[1:k]+keys[k+1:])
                   for k in range(1, len(keys)) if M[keys[0], keys[k]])

    a = Counter()
    for j in range(0, L.rows+1, 2):
        for tags in combinations(range(4, M.rows), j):
            k = sum(i < 8 for i in tags)
            a[k, j-k] += pf((0, 1, 2, 3)+tags)**2
    pf.cache_clear()
    return a


def value(a, s, x):
    return sum(v*s**j*x**k for (j, k), v in a.items())


J = Matrix([[0, 1], [-1, 0]])
C = diag(J, -J)
cases = [eye(4), zeros(4), diag(eye(2), zeros(2)), diag(zeros(2), eye(2))]
for t in (F(-2), F(1, 7), F(3, 4), F(23)):
    cases.append(kronecker_product(Matrix([[1, t], [-t, 1]])/(1+t*t), eye(2)))
z = symbols('z')
for D in cases:
    check('circle', D.T+D == 2*D.T*D)
    check('charge', D.T*C == C*D)
    for Q in (eye(4), eye(4)[:2, :], eye(4)[2:, :]):
        n = Q.rows
        L = eye(4).col_join(Q)
        P = Q.T*Q
        f = diag(C.inv(), zeros(n))
        term = diag(zeros(4), Q*C.inv()*Q.T)
        mix = L*C.inv()*L.T-f-term
        remove = -f-term-mix
        bare = coefficients(D, L, remove)
        fine = coefficients(D, L, remove+f)
        plus = coefficients(D, L, remove+mix)
        minus = coefficients(D, L, remove-mix)
        full = coefficients(D, L, -term)
        check('both signs', plus == minus)
        check('empty fine', all(full[0, j] == bare[0, j] for j in range(n+1)))
        pstar2 = (D+(eye(4)-D)*z*P).det().expand()
        check('terminal measure', value(bare, 0, z).expand() == pstar2)
        check('vacant slots', sum((n-j)*bare[0, j]*z**j for j in range(n+1))
              == (n*pstar2-z*pstar2.diff(z)).expand())
        for j in range(1, n+1):
            check('one fine tag', full[1, j] == bare[1, j]+(n+1-j)*bare[0, j-1])
        for b in (1, 3, 9, 27):
            x = F(2, b+1)
            # Direct covariance with only the terminal blocking noise.
            restored = coefficients(D, L, (1/x-1)*term)
            for s in (F(0), F(1, 29), F(1, 3), F(1)):
                p2 = (D+(eye(4)-D)*(s*eye(4)+x*P)).det()
                p02 = pstar2.subs(z, x)
                check('mass norm', value(bare, s, x) == p2 >= p02)
                check('fine Schur', p2 <= value(fine, s, x) <= (1+s*s)**2*p2)
                delta = (1+s*s)**2*value(full, s, x)-p02
                first = sum(s*x**j*full[1, j] for j in range(1, n+1))
                B2 = s*x*(n*p02-x*pstar2.diff(z).subs(z, x))
                check('orthogonal', delta >= first >= B2 >= 0)
                check('auxiliary', delta >= 2*s*s*p02)
                if D == zeros(4) and n == 4:
                    check('saturated', B2 == 0 and p02 > 0)
                for h in (F(0), F(1, 5), F(1), F(7), F(10**4)):
                    norm = ((1+s*s)**2*value(restored, s, h*x)
                            - value(restored, 0, h*x))/(1+h*h)**(n//2)
                    check('contact map', 0 <= norm <= 2**(n//2)*delta)
                    if h == 1:
                        check('inverse', delta <= 6**(n//2)*norm)
print(dict(checks))
print('Overlap fine increment:', sum(checks.values()), 'exact checks passed')
