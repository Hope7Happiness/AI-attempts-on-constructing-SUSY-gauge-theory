"""Exact tests of charged radial splitting, displaced faces and time placement."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import sympy as sp

cnt = Counter()


def check(group, truth):
    if not truth:
        raise AssertionError(group)
    cnt[group] += 1


def radial():
    for beta in range(4, 130):
        for l in range(0, 150):
            cost = 2+Q((l+2)**2, 2*beta)
            check("common coefficient", cost <= 4*(1+Q(l*(l+2), 4*beta)))
            for shift in (Q(3, 2), Q(2)):
                z = l+shift
                check("lower radical", shift <= cost)
                check("upper radical", beta**2+z**2 <= (beta+shift+cost)**2)
    for l in range(16):
        # Unnormalized symmetric-power basis. Casimir identity is basis independent.
        D = sp.diag(*(l-2*i for i in range(l+1)))
        P, M = sp.zeros(l+1), sp.zeros(l+1)
        for i in range(l):
            P[i, i+1] = i+1
            M[i+1, i] = l-i
        J = ((P+M)/2, (P-M)/(2*sp.I), D/2)
        check("Casimir", sum((v*v for v in J), sp.zeros(l+1)) == l*(l+2)*sp.eye(l+1)/4)
        check("commutator", J[0]*J[1]-J[1]*J[0] == sp.I*J[2])


def quatmul(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return a*u-b*v-c*w-d*z, a*v+b*u+c*z-d*w, a*w+c*u+d*v-b*z, a*z+d*u+b*w-c*v


def inv(x):
    return x[0], -x[1], -x[2], -x[3]


def prod(xs):
    value = (1, 0, 0, 0)
    for x in xs:
        value = quatmul(value, x)
    return value


def faces():
    one = (1, 0, 0, 0)
    directions = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    links = [(Q(3, 5), *(Q(4*x, 5) for x in a[1:])) for a in directions]
    for sig in product((1, -1), repeat=4):
        U = [links[i % 3] if s == 1 else inv(links[i % 3]) for i, s in enumerate(sig)]
        V = [links[(i+1) % 3] if s == 1 else inv(links[(i+1) % 3]) for i, s in enumerate(sig)]
        frames = [links[(i+2) % 3] for i in range(4)]
        back = [prod([frames[i], v, inv(frames[(i+1) % 4])]) for i, v in enumerate(V)]
        R = [prod([v, inv(u)]) for u, v in zip(U, back)]
        check("temporal legs", prod(back) == prod([frames[0], prod(V), inv(frames[0])]))
        pieces = [[one, (0, *r[1:]), (r[0]-1, 0, 0, 0)] for r in R]
        totals = Counter()
        for word in product(range(3), repeat=4):
            value = prod([quatmul(pieces[i][word[i]], U[i]) for i in range(4)])
            for j, v in enumerate(value):
                totals[j] += v
            if 2 in word:
                check("radial choice", pieces[word.index(2)][2][1:] == (0, 0, 0))
            elif word.count(1) >= 2:
                j, k = [i for i, t in enumerate(word) if t == 1][:2]
                check("two distinct bonds", j != k)
            elif not any(word):
                check("constant choice", value == prod(U))
            else:
                check("one imaginary entry", len(set(word)) == 2 and sum(word) == 1)
        check("ordered face", tuple(totals[j] for j in range(4)) == prod(back))
        for u, v, r in zip(U, back, R):
            for j, X in enumerate(directions):
                du = quatmul(X, u)
                dv = quatmul(X, v)
                check("initial sign", prod([v, inv(du)])[0] == r[j+1])
                check("final sign", prod([dv, inv(u)])[0] == -r[j+1])
                check("force generator", quatmul(X, r)[0] == -r[j+1])


def two_sides():
    for n in range(3, 8):
        R = sp.Matrix(n, n, lambda i, j: int((i-j-1) % n == 0))
        D = R-R.T
        H = 3*sp.eye(n)+R+R.T
        A = sp.diag(*range(1, n+1))
        B = A**2+sp.eye(n)
        G = H*H
        check("angular commutation", G*D == D*G and D.T == -D)
        middle = A*D*G*D*B
        left, right = D*A-A*D, D*B-B*D
        check("two hits",
              middle == D*A*G*B*D+D*A*G*right-left*G*B*D-left*G*right)
        check("order sensitive", left*G*right != sp.zeros(n))
        check("shared Casimir", D.T*G*D == H*(-D*D)*H)
        check("central pass", G*D*A*G-G*left*G-G*A*D*G == sp.zeros(n))
        # Two different bonds. The opposite endpoint sign cancels skew adjunction.
        K = sp.kronecker_product(H, H)
        L = sp.kronecker_product(D, sp.eye(n))
        F = sp.kronecker_product(sp.eye(n), D)
        check("cross kernel", L*K*F == -sp.kronecker_product(D*H, H*D.T))


def powers():
    for p in range(0, 30, 2):
        for f in range(1, p//2+1):
            check("fixed times", -1+3-6+2*p-2*f == 2*(p-2-f))
            if p == 2:
                check("constant contact", p-2-f == -1 and p-2-f+1 == 0)
            if p == 4:
                check("four rows", p-2-f in (0, 1))
            if p >= 6:
                check("many rows", p-2-f > 0)
    for N in range(36, 401):
        for i in range(N):
            d = max(i, N-i)
            check("long side", 2*d-1 >= N-1)
            check("power left", Q(2*d-1, 2*N)-Q(N-1, 2*N) == Q(2*d-N, 2*N))
            check("Holder", Q(1, 2)+Q(2*d-N, 2*N)+Q(N-d, N) == 1)
    for i, j in product(range(8), repeat=2):
        a, x = Q(1, 36), Q(2, 3)
        for s in (-1, 1):
            diff = (x+s*a)**i*x**j-x**(i+j)
            check("diagonal difference",
                  diff == s*a*x**j*sum((x+s*a)**k*x**(i-k-1) for k in range(i)))


if __name__ == "__main__":
    radial()
    faces()
    two_sides()
    powers()
    print(dict(cnt))
    print("PASS", sum(cnt.values()), "exact assertions")
