"""Rational tests of overlap phase variation and two-positive-mass control."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1])


def scale(c, a):
    return (c*a[0], c*a[1])


def star(a):
    return (a[0], -a[1])


def norm(a):
    return mul(a, star(a))[0]


def times(A, B):
    return [[plus(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j]))
             for j in range(2)] for i in range(2)]


def adj(A):
    return [[star(z) for z in col] for col in zip(*A)]


def trace(A):
    return plus(A[0][0], A[1][1])


def two_lines():
    # Duplicate both eigenlines for the charge pairs. Clear the common
    # factors 1 +/- i*u of D. P has rank one in the undoubled space.
    # The squared norm of the full ordered word is then a positive
    # scalar times |det(diag(iu,-iu)+Y)|^2.
    angular = saturated = 0
    for u, d, w in product((F(), F(1, 19), F(-1, 5), F(2)),
                           (1, 3, 9, 27), (F(), F(9, 25), F(1), F(25, 169))):
        x = F(2, d+1)
        g = {F(): F(), F(9, 25): F(12, 25), F(1): F(), F(25, 169): F(60, 169)}[w]
        check(g*g == w*(1-w))
        P = [[w, g], [g, 1-w]]
        J = [[(F(int(i == j))-x*P[i][j], F()) for j in range(2)] for i in range(2)]
        # det = r^2*(1-x)+r*x+u^2+i*u*x*(1-r)*(1-2*w)
        c = u*x*(1-2*w)
        coeff = [u**4+c*c, 2*u*u*x-2*c*c, x*x+2*u*u*(1-x)+c*c, 2*x*(1-x), (1-x)**2]
        check(min(coeff) >= 0)
        previous = coeff[0]
        for r in (F(1, 4096), F(1, 91), F(1, 3), F(1, 2), F(1)):
            Y = [[F(int(i == j))*r+x*(1-r)*P[i][j] for j in range(2)] for i in range(2)]
            A = [[(Y[0][0], u), (Y[0][1], F())], [(Y[1][0], F()), (Y[1][1], -u)]]
            det = plus(mul(A[0][0], A[1][1]), scale(-1, mul(A[0][1], A[1][0])))
            check(det == (r*r*(1-x)+r*x+u*u, c*(1-r)))
            q = norm(det)
            check(q == sum(a*r**j for j, a in enumerate(coeff)))
            check(q >= previous)
            previous = q
            qhalf = sum(a*(r/2)**j for j, a in enumerate(coeff))
            check(q-coeff[0] <= 2*(q-qhalf))
            saturated += int(coeff[0] == 0 and q > 0)
            inv = [[A[1][1], scale(-1, A[0][1])], [scale(-1, A[1][0]), A[0][0]]]
            K = [[scale(1/q, mul(a, star(det))) for a in row] for row in inv]
            # Trace and HS norm of the sandwiched T without taking a root.
            tr = scale(2*r, trace(times(K, J)))
            hs = scale(2*r*r, trace(times(times(K, J), times(adj(K), J))))
            check(hs[1] == 0 and 0 <= hs[0] <= tr[0])
            qp = sum(j*a*r**(j-1) for j, a in enumerate(coeff) if j)
            slope = (2*r*(1-x)+x, -c)
            check(tr == scale(2*r/q, mul(slope, star(det))))
            check(tr[0] == r*qp/q)
            check(tr[1]**2 <= 8*tr[0])
            check(mul(slope, star(det))[1]**2 <= 2*qp*q/r)
            angular += int(tr[1] != 0)
    check(min(angular, saturated) > 0)


def rank():
    # Diagonal slots, paired by chirality with opposite poles and then
    # doubled for charge. Rank test on T-Gamma*T^dagger*Gamma.
    seen = 0
    for mask, d, r in product(range(64), (1, 9), (F(1, 31), F(2, 3))):
        x = F(2, d+1)
        values = []
        fine = []
        h = 0
        for j, u in enumerate(map(F, (1, -1, 0, 0, 3, -3))):
            a = (mask >> j) & 1
            h += a
            y = r+(1-r)*x*a
            values.append(scale(r*(1-x*a)/(y*y+u*u), (y, -u)))
            fine.append(scale(r/(r*r+u*u), (r, -u)))
        check(all(v == star(fine[i ^ 1]) for i, v in enumerate(fine)))
        check(2*sum(v != w for v, w in zip(values, fine)) <= 4*h)
        rankdiff = 2*sum(v != star(values[i ^ 1]) for i, v in enumerate(values))
        check(rankdiff <= 8*h)
        im = 2*sum(z[1] for z in values)
        re = 2*sum(z[0] for z in values)
        check(im*im <= rankdiff*2*sum(norm(z) for z in values) <= 8*h*re)
        seen += int(im != 0)
    check(seen > 0)


def bounds():
    for n in range(1, 25):
        check(1 <= 2*(1-F(1, 2)**n))
        check(1 <= F(4, 3)*(1-F(1, 2)**(2*n)))
        # Two oppositely ordered factors on a grid.
        for i in range(1, 8):
            a = F(i*i, 64)
            b = F((i+1)**2, 64)
            check((b**(n-1)-a**(n-1))*(F(8, i+1)-F(8, i)) <= 0)
    for v in (F(), F(1, 71), F(1, 8), F(1, 4)):
        z = 1-F(4, 3)*v
        check(z >= F(2, 3) and (1-z)/z**2 <= 3*v)
        for a, t in product((F(), F(1, 11), F(4)), (F(), F(1, 7), F(1))):
            b = a*t
            check(a-b <= abs(a-b/(1-v))+F(4, 3)*v*a)
            check(2*(a*a-b*b) <= 4*a*(a-b))


if __name__ == "__main__":
    two_lines()
    rank()
    bounds()
    print("Overlap two-mass test:", count, "exact assertions")
