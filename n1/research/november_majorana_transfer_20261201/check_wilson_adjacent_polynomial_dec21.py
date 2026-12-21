"""Finite algebra for the two shifts, ordered Taylor products and two thermal cuts."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import sympy as sp

counts = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    counts[label] += 1


def coefficient(n, j):
    # Coefficient of beta**j in I_n.
    if j < abs(n) or (j-n) % 2:
        return Q(0)
    return Q(1, 2**j * factorial((j-n)//2) * factorial((j+n)//2))


def shifts():
    for n in range(1, 54):
        for j in range(-1, 114):
            right = coefficient(n, j+1)
            for sign in (1, -1):
                check("Bessel series", coefficient(n+sign, j) == (j+1-sign*n)*right)
        for sign in (1, -1):
            if n+sign == 0:
                continue
            delta = Q((n+sign)**2-n**2, 4)
            check("Casimir jump", delta == Q(1, 4)+Q(sign*n, 2))
            check("shift scalar", -2*delta+Q(1, 2) == -sign*n)
            check("product rule", -1+2*(Q(3, 4)-delta) == -sign*n)

    x = sp.symbols("x0:4")
    # Left multiplication on q0*1 - i*q.sigma by exp(-i t sigma_i/2).
    def deriv(f, i):
        k, m = (i+1) % 3, (i+2) % 3
        return (-x[1+i]*sp.diff(f, x[0])+x[0]*sp.diff(f, x[1+i])
                -x[1+m]*sp.diff(f, x[1+k])+x[1+k]*sp.diff(f, x[1+m]))/2

    def cas(f):
        return -sum(deriv(deriv(f, i), i) for i in range(3))

    for l in range(7):
        f = (x[0]+sp.I*x[1])**l
        check("sphere harmonic", sp.expand(4*cas(f)-l*(l+2)*f) == 0)
        for X in x:
            expr = -2*(cas(X*f)-X*cas(f))+X*f/2
            actual = 4*sum(deriv(X, i)*deriv(f, i) for i in range(3))-X*f
            check("left fields", sp.expand(expr-actual) == 0)
            low = sp.diff(f, X)*sum(y*y for y in x)/(2*(l+1))
            high = X*f-low
            check("projected signs", sp.expand(expr-(l+1)*(low-high)) == 0)


def lists():
    # The finite radial model is used to test order and truncation only.
    beta = 96
    c = [Q(1), Q(3, 2), Q(-7, 5), Q(2, 7)]
    for d in range(1, 6):
        terms = list(product(range(len(c)), repeat=d))
        for r in range(4):
            check("list count", sum(sum(k) <= r for k in terms) == comb(d+r, d))
        for initial in ((1, 1), (2, 4), (3, 2), (7, 4)):
            for jumps in product(((0, 1), (0, -1), (1, 1), (1, -1)), repeat=d):
                labels = list(initial)
                arrays = []
                for e, sign in reversed(jumps):
                    n = labels[e]
                    labels[e] += sign
                    if not labels[e]:
                        break
                    z = Q(n, beta)
                    arrays.append([c[0]-sign*z]+[c[k]*z**(2*k) for k in range(1, 4)])
                else:
                    total, radial, trunc, majorant = Q(1), [Q(1)], [Q(1)], Q(1)
                    for arr in arrays:
                        total *= sum(arr)
                        majorant *= sum(abs(q)*2**k for k, q in enumerate(arr))
                        for poly, cap in ((radial, 3*d), (trunc, 3)):
                            out = [Q(0)]*min(len(poly)+3, cap+1)
                            for j, v in enumerate(poly):
                                for k, q in enumerate(arr):
                                    if j+k < len(out):
                                        out[j+k] += v*q
                            poly[:] = out
                    check("ordered product", sum(radial) == total)
                    check("total Taylor order", radial[:4] == trunc)
                    for r in range(4):
                        check("tail price", abs(total-sum(trunc[:r+1]))*2**(r+1) <= majorant)
                    back = list(labels)
                    for e, sign in jumps:
                        back[e] -= sign
                    check("adjoint path", tuple(back) == initial)
                    check("max shift", max(labels) <= max(initial)+d)


def matrices():
    # Two noncommuting sectors, chosen with rational eigenbases and roots of K.
    L = sp.Matrix([[2, 1], [1, 3]])
    R = sp.Matrix([[3, 0, -1], [0, 2, 1], [-1, 1, 3]])
    u = sp.Matrix([[3, -4], [4, 3]])/5
    v = sp.eye(3)-2*sp.ones(3)/3
    check("isometries", u.T*u == sp.eye(2) and v.T*v == sp.eye(3))
    A = sp.Matrix([[2, -1], [0, 3], [-2, 4]])
    P = sp.Matrix([[1, 2], [-1, 0], [0, 1]])
    C = sp.Matrix([[2, -3, 1], [-1, 2, -2]])
    H = R*A*L.inv()-R.inv()*P*L
    check("order sensitive", R*H != R*A-P*L)
    for n in range(3, 19):
        ls, rs = (2, n), (1, 3, n+1)
        T = u*sp.diag(*ls)*u.T
        S = v*sp.diag(*rs)*v.T
        B = L.inv()*T*L.inv()
        Br = R.inv()*S*R.inv()
        Z = sum(x**n for x in ls)
        orig = sp.trace(T**(n-2)*L*C*(R**2)*A*B*L)/Z
        exact = compressed = error = norm = 0
        for j, l in enumerate(ls):
            w = sp.Rational(l**n, Z)
            Y = L*u[:, j]
            D = (R**2*A*L**-2-P)*Y
            check("input domain", B*Y == l*L.inv()*u[:, j])
            check("residual centering", D == R*H*u[:, j])
            exact += w*(Y.T*C*(R**2)*A*L**-2*Y)[0]/l
            compressed += w*(Y.T*C*P*Y)[0]/l
            error += w*(Y.T*C*D)[0]/l
            norm += w*(D.T*Br*D)[0]/l
        check("adjacent trace", exact == orig == compressed+error)
        check("two cuts", norm == sum(sp.Rational(l**(n-1)*r, Z)*(v[:, i].T*H*u[:, j])[0]**2
                                      for i, r in enumerate(rs) for j, l in enumerate(ls)))
        lower = sum(l**n*(H*u[:, j]).dot(H*u[:, j]) for j, l in enumerate(ls))
        upper = sum(r**n*(H.T*v[:, i]).dot(H.T*v[:, i]) for i, r in enumerate(rs))
        check("Holder", (Z*norm)**n <= lower**(n-1)*upper)


if __name__ == "__main__":
    shifts()
    lists()
    matrices()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
