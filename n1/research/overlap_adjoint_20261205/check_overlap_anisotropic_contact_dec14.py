"""Direct finite Berezin tests for deterministic pair boosts, #305.

OpenAI Codex GPT-6 /root under Li Botao.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import prod
from sympy import I, Rational as F, Matrix, eye, diag, expand, conjugate, kronecker_product

counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


n = 4
P = diag(1, 1, 0, 0)
E = eye(n)
J = Matrix([[0, 1], [-1, 0]])
C = kronecker_product(2*P-E, J)
cinv = C.inv()
s, m = F(3, 4), F(3, 5)
pairs = range(n)
masks = range(1 << n)


def slots(a):
    return sum(3 << (2*i) for i in pairs if a >> i & 1)


def weight(t, y):
    return prod(y[i]**((t >> (2*i)) & 3).bit_count() for i in pairs)


def physical(D):
    # All unscaled physical tag coefficients in one ordered bordered form.
    B = C*kronecker_product(D, eye(2))
    M = B.row_join(-eye(2*n)).col_join(eye(2*n).row_join(eye(2*n)*0))
    check("skew", M == -M.T)

    @cache
    def pf(L):
        if not L:
            return 1
        j = L[0]
        return sum((-1)**(k+1)*M[j, L[k]]*pf(L[1:k]+L[k+1:])
                   for k in range(1, len(L)) if M[j, L[k]])

    c = {t: pf(tuple(range(2*n))+tuple(2*n+i for i in range(2*n) if t >> i & 1))
         for t in range(1 << (2*n)) if t.bit_count() % 2 == 0}
    pf.cache_clear()
    return c


def adjust(coeffs, shifts):
    # An adjacent pair has even degree. Moving past other tags has sign +1.
    c = coeffs.copy()
    for i in pairs:
        d = 3 << (2*i)
        for t in c:
            if t & d == d:
                c[t] += shifts[i]*cinv[2*i, 2*i+1]*c[t ^ d]
    return c


def occupation(D):
    a = {}
    for t in masks:
        M = Matrix.vstack(*(E[i, :]-D[i, :] if t >> i & 1 else D[i, :] for i in pairs))
        a[t] = M.det()
        check("positive", a[t] >= 0)
    check("mass one", sum(a.values()) == 1)
    return a


def calc(Pi):
    D = P*Pi+(E-P)*(E-Pi)
    check("circle", D+D.T == 2*D.T*D)
    c = physical(D)
    a = occupation(D)
    sea = {t: p*m**t.bit_count() for t,p in a.items()}
    z = sum(sea.values())
    q = (1+s*s)**n*z**2
    check("homogeneous", q == sum(v*v*s**t.bit_count() for t,v in c.items()))
    for r in masks:
        taken = slots(r)
        mark = sum(p for t,p in sea.items() if t & r == r)/z
        centered = adjust(c, [-(r >> i & 1) for i in pairs])
        top = sum(v*v*s**t.bit_count() for t,v in centered.items() if t & taken == taken)
        check("full extraction", q*mark**2 == top)
        if r.bit_count() == 1:
            triple = [(1-mark)**2, 2*mark*(1-mark), mark**2+s*s]
            for deg in (0, 1, 2):
                cost = sum(v*v*s**t.bit_count() for t,v in c.items()
                           if (t & taken).bit_count() == deg)
                check("local sectors", cost*(1+s*s) == q*triple[deg])
    for k in range(12):
        S = [F((k+i**2+2*i) % 9+1, i+1) for i in pairs]
        H = [F((k+3*i) % 5, 2) for i in pairs]
        U = S if k % 2 else [F((k+4*i) % 7, 3) for i in pairs]
        h2 = sum(prod(H[i]**2 for i in pairs if r >> i & 1) for r in masks)
        check("auxiliary", h2 == prod(1+h**2 for h in H))
        f = adjust(c, [U[i]/S[i]-1 for i in pairs])
        norm = h2*sum(v*v*weight(t,S) for t,v in f.items())
        M = diag(*(S[i]/(1+I*(2*P[i,i]-1)*U[i]) for i in pairs))
        p = expand((D+M*(E-D)).det())
        rhs = h2*prod(1+u*u for u in U)*expand(p*conjugate(p))
        check("two full lists", norm == rhs)
        if not D.det():
            check("saturation", norm > 0 and not c[0])
    for w in product((1, 4, 9), repeat=n):
        L = prod(w)
        for t,v in c.items():
            if v:
                boost = weight(t, [int(u**F(1,2)) for u in w])
                check("increment", (boost-1)**2*(L+1) <= (boost**2-1)*(L-1))


def costs():
    for n0 in range(2, 9):
        for a in range(1, 1 << n0):
            # Mean one by nonempty probability 1/|a| and uniform cyclic rotation.
            for h in range(6):
                w = [1+(i*h+i*i+h) % 5 for i in range(n0)]
                total = sum(prod(w[(i+t) % n0] for i in range(n0) if a >> i & 1)-1
                            for t in range(n0))
                check("one mean share", total <= a.bit_count()*(prod(w)-1))
                check("site price", (1+sum(x*x-1 for x in w))**3 <= prod(w)**6)


if __name__ == "__main__":
    v = Matrix([2, -4, 3, 1])
    W = E-2*v*v.T/v.dot(v)
    for r in masks:
        Q = diag(*[(r >> i) & 1 for i in pairs])
        for A in (E, W):
            calc(A*Q*A.T)
    costs()
    print(dict(counts))
    print("total", sum(counts.values()))
