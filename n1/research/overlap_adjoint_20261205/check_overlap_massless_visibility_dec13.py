"""Exact split of the physical ordered insertion and soft coefficient costs."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial
import sympy as s

count = 0


def check(ok):
    global count
    assert ok
    count += 1


@lru_cache(maxsize=None)
def even(indices):
    return [js for a in range(0, len(indices)+1, 2) for js in combinations(indices, a)]


def split(js, left):
    right = tuple(i for i in js if i not in left)
    return right, (-1)**sum(i > j for i in left for j in right)


def pfaffians(A):
    @lru_cache(None)
    def pf(js):
        if not js:
            return s.Integer(1)
        i = js[0]
        return sum((-1)**(k-1)*A[i, js[k]]*pf(js[1:k]+js[k+1:]) for k in range(1, len(js)))
    return pf


def raw(A, slots):
    pf = pfaffians(A)
    return {js: sign*pf(rest) for js in even(slots) for rest, sign in [split(slots, js)]}


def gaussian(data, covariance, power):
    # All orders. Each original mean slot is multiplied by sqrt(power).
    pf = pfaffians(covariance)
    return {js: sum(sign*data[left]*power**(len(left)//2)*pf(right)
                    for left in even(js) for right, sign in [split(js, left)])
            for js in data}


J = s.Matrix([[0, 1], [-1, 0]])
C = s.diag(-J, J, -J, J)
K = s.zeros(4)
K[:2, 2:] = s.eye(2)
K[2:, :2] = -s.eye(2)
slots = tuple(range(8))
small = tuple(range(4))
c = C[:4, :4]
R = s.Rational


def block(u):
    return s.zeros(4) if u is None else (s.eye(4)-u*K)/(1+u*u)


for u, v, z in product([None, R(4), R(-2)], [R(0), R(1, 3), R(-1)], [0, R(3, 5), 1]):
    # Threshold h=1/2. The first quartet is low, the second high.
    w = s.sqrt(1-z*z)
    O = s.kronecker_product(s.Matrix([[z, w], [-w, z]]), s.eye(4))
    D = O*s.diag(block(u), block(v))*O.T
    Dl = O*s.diag(block(u), s.eye(4))*O.T
    high = O*s.diag(s.zeros(4), K*v)*O.T
    p = 1/(1+v*v)
    check(D.T*C == C*D and D+D.T == 2*D.T*D)
    check(Dl.T*C == C*Dl and Dl+Dl.T == 2*Dl.T*Dl)
    full = raw(C*D, slots)
    low = {js: a*p for js, a in raw(C*Dl, slots).items()}
    check(full[()] == low[()])
    psi = gaussian(full, -C, 1)
    psi_l = gaussian(low, -C, 1)
    check(psi == gaussian(psi_l, high*C, 1))
    # Compute the retained terminal coefficient directly by complementary minors.
    for b in [3, 9, 27]:
        xb, db, cb = R(2, b+1), R(b+1, 2*b), R(b-1, 2*b)
        check(db == cb+R(1, b) and xb*db == R(1, b))
        all_fields = gaussian(full, cb*C, R(1, b))
        rebuilt = gaussian(psi_l, db*C+high*C/b, R(1, b))
        for js in even(slots):
            check(all_fields[js] == rebuilt[js])
        # Rank four: Pf(C)=-1 in this spin order. Normalize the top by Pf(C).
        coeff = pfaffians(c)(small)*psi_l[small]
        check(coeff == (p if u is None else p*u**2/(1+u*u))*z**4)
        check(0 <= coeff <= (p if u is None else p*u**2/(1+u*u))*z**2)
        f = full[()]+xb**2*coeff
        check(sum(xb**len(js)*psi_l[js]**2 for js in even(small)) == f*f)
        check(sum(R(1, b)**len(js)*psi_l[js]**2
                  for js in even(small) if js) <= f*f-full[()]**2)
        direct = (1-xb)**2*pfaffians(C*(D+xb/(1-xb)*s.diag(s.eye(4), s.zeros(4))))(slots)
        check(-all_fields[small] == db**2*direct)
        check(direct >= full[()])
        # Determinant Lipschitz comparison with an explicit polynomial multiplier.
        check(f <= (1+xb*abs(v))**2*direct)
        check(direct <= (1+xb*abs(v))**2*f)


def masses(v, h):
    a = [Q(1)]
    for x in v:
        a = [x*c+((1-x) if x <= h*h else 0)*d for c, d in zip(a+[0], [0]+a)]
    return a


for values in combinations_with_replacement(range(6), 5):
    v = tuple(Q(t, 5) for t in values)
    allp = masses(v, 1)
    for h in [Q(1, 3), Q(1, 2), Q(3, 4), Q(1)]:
        restricted = masses(v, h)
        check(restricted[0] == allp[0])
        odds = sum(1/x-1 for x in v if 0 < x <= h*h)
        check(restricted[1] == (restricted[0]*odds if 0 not in v else allp[1]))
        for j in range(1, 6):
            check(0 <= restricted[j] <= allp[j])
            check(allp[j] <= sum(restricted[t]*(5/(h*h))**(j-t)/factorial(j-t)
                                 for t in range(j+1)))
            for xb in [Q(1, 3), Q(2, 7)]:
                check(sum(xb**(2*i)*allp[i] for i in range(j+1)) <=
                      (1+5*xb**2/(h*h))**j*
                      sum(xb**(2*i)*restricted[i] for i in range(j+1)))
for r in range(1, 81):
    for j in range(1, r+1):
        check(comb(r, j)*factorial(j) >= 1)
print(f"{count} exact assertions")
