"""Finite arithmetic for the local overlap gauge comparisons, issue #305.

These checks do not integrate the gauge field or certify any uniform bound.
Run with python3 -I -B. No external modules or sampled floating-point data.
"""

from fractions import Fraction as F
from itertools import permutations, product
from math import prod


checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError("failed collar identity")
    checks += 1


def mul(x, y):
    w, i, j, k = x
    a, b, c, d = y
    return (w*a-i*b-j*c-k*d, w*b+i*a+j*d-k*c,
            w*c-i*d+j*a+k*b, w*d+i*c-j*b+k*a)


one = (1, 0, 0, 0)
J = (0, 0, 1, 0)


def adj(x):
    return (x[0], -x[1], -x[2], -x[3])


def sign(x, s):
    return x if s == 1 else adj(x)


def word(*letters):
    out = one
    for x in letters:
        out = mul(out, x)
    return out


def unit(x, y, z):
    r = x*x + y*y + z*z
    return tuple(F(a, 1+r) for a in (1-r, 2*x, 2*y, 2*z))


def leaf_substitution():
    # Two leaves and a middle face with noncentral factors at both ends.
    a, b, c, d, e, f, g, h, i = (
        unit(j, j*j+1, 2-j) for j in range(1, 10))
    check(mul(a, b) != mul(b, a))
    for p, q, r, s in product((-1, 1), repeat=4):
        x = word(a, sign(h, p), b)
        y = word(c, sign(i, q), d)
        z = word(e, sign(h, r), f, sign(i, s), g)
        # Each tuple is the constant before, face variable and constant after.
        def solve(A, B, orientation):
            return (adj(A), adj(B)) if orientation == 1 else (B, A)
        l1, r1 = solve(a, b, p*r)
        l2, r2 = solve(c, d, q*s)
        C1, C2, C3 = word(e, l1), word(r1, f, l2), word(r2, g)
        # z^{-1} C1 x^{pr} C2 y^{qs} C3 = 1.
        def conjugate(P, v):
            return word(P, v, adj(P))
        P = mul(C1, C2)
        Q = adj(mul(P, C3))
        Y = adj(z), conjugate(C1, sign(x, p*r)), conjugate(P, sign(y, q*s))
        check(word(*Y) == Q)
        for t, u in ((one, one), (a, c), (d, b)):
            # Move two interior vertices, leaving both endpoints fixed.
            left = word(Y[0], t)
            middle = word(adj(t), Y[1], u)
            right = word(adj(u), Y[2])
            check(word(left, middle, right) == Q)
            x1 = sign(conjugate(adj(C1), middle), p*r)
            y1 = sign(conjugate(adj(P), right), q*s)
            h1 = sign(word(adj(a), x1, adj(b)), p)
            i1 = sign(word(adj(c), y1, adj(d)), q)
            check(word(a, sign(h1, p), b) == x1)
            check(word(c, sign(i1, q), d) == y1)
            check(word(e, sign(h1, r), f, sign(i1, s), g) == adj(left))
            if t == u == one:
                check((h1, i1) == (h, i))


def normalizer():
    # Each circle element is stored multiplied by its positive denominator.
    circle = ((3, 4, 0, 0), (5, 12, 0, 0), (8, 15, 0, 0))
    den = (5*13*17)**2
    for flip in product((0, 1), repeat=3):
        values = tuple(mul(x, J if f else one) for x, f in zip(circle, flip))
        for letters in sorted(set(permutations((0, 0, 1, 1, 2, 2)))):
            for signs in product((-1, 1), repeat=6):
                total, coeff, direct = 0, [0]*3, one
                for k, s in zip(letters, signs):
                    direct = mul(direct, sign(values[k], s))
                    # (exp(t X) J)^(-1) = exp(t X) J^(-1).
                    coeff[k] += (-1 if total % 2 else 1) * (1 if flip[k] else s)
                    total += s*flip[k]
                check(total % 2 == 0)
                reduced = ((-1 if total % 4 else 1), 0, 0, 0)
                for x, n, scale in zip(circle, coeff, (5, 13, 17)):
                    if n:
                        check(abs(n) == 2)
                        reduced = word(reduced, sign(x, n//2), sign(x, n//2))
                    else:
                        reduced = tuple(v*scale**2 for v in reduced)
                check(reduced == direct)
                if not any(coeff):
                    check(abs(direct[0]) == den and direct[1:] == (0, 0, 0))


def geometry():
    check(8*F(3, 52) == F(6, 13) and F(6, 13)**2 < F(1, 2))
    check(F(7, 5)/F(4, 3) == F(21, 20))
    check(F(1504**2, 480**2-1) < F(333, 106)**2)
    check(F(377, 120) > F(355, 113))
    check(F(8**2, 480**2-1) < F(1, 58)**2)
    # The sine Jacobi recurrence has end determinant sin((n+1)a)/sin(a).
    coscap = 1 - 8*F(1, 480**2)*(1-F(1, 480**2))
    previous, current = F(1), 2*coscap
    for size in range(2, 377):
        previous, current = current, 2*coscap*current-previous
        check((current > 0) if size <= 375 else (current < 0))
    # Rational inner centers converge monotonically to the angular cap.
    last = F(1)
    for k in range(4, 21):
        n = 10**k
        low, high = 0, n
        while high-low > 1:
            pivot = (low+high)//2
            if F(n*n-pivot*pivot, n*n+pivot*pivot) > coscap:
                low = pivot
            else:
                high = pivot
        x = unit(F(low, n), 0, 0)
        check(mul(x, adj(x)) == one)
        check(tuple((a+b)/2 for a, b in zip(x, adj(x))) == (x[0], 0, 0, 0))
        check(coscap < x[0] <= last and x[0]-coscap <= F(2, n))
        last = x[0]
    for margins in product((1, 2, 3, 4), repeat=6):
        third = sorted(margins)[2]
        check(sum(m < third for m in margins) <= 2)
        check(sum(m <= third for m in margins) >= 3)
        d = F(third, 2)
        check(d-4*d/16 == 3*d/4 > 0)


def slots():
    # Paired and forced deletions, including an exactly zero incoming quartet.
    for N in (32, 96, 288, 864):
        V = N**4
        for h, q in product((0, 2, 4), range(4)):
            hard = [F(1, 2*N), F(1, N), F(1, 2), F(1)] * 3
            L = sorted(hard + [F(1)]*(2*h+4*q))
            for j in range(len(L)+1):
                check(prod(L[j:]) <= prod(hard)*(2*N)**j)
            for lows in product((F(0), F(1, V), F(1, 2*N)), repeat=q):
                pairs = sorted([F(0)]*h + list(lows)*2)
                full = prod(t*t+F(1, V) for t in lows)
                for l in range(len(pairs)+1):
                    rem = prod(pairs[l:])
                    if l < h:
                        check(rem == 0)
                    else:
                        check(rem*rem <= V**(l-h)*full*full)
                        check(F(V**(l-h), (N//32)**(2*l)) ==
                              F(32, 1)**(2*l)*F(N, 1)**(2*l-4*h))
                for r in (0, 2*h):
                    image = sorted([F(0)]*r + [F(1, V)]*(2*h+4*q-r) + hard)
                    check(prod(image[r:])/prod(image[r+1:]) == image[r])
        check(F(1, N**12) < F(1, 4*N**10))
        check(F(1, 58)+2*F(1, N**26) < F(1, 55))
        check(8*F(1, N**26) < F(1, 2*N**12))
        for k in range(1, 4*377+1):
            check(F((4*V)**k, (8*V)**k) == F(1, 2**k))
    for eta in (F(0), F(1, 6), F(1, 3), F(49, 100)):
        a = (4+eta)/6
        for l in (1, 2):
            check(4*l*(1-a)-l == l*(1-2*eta)/3 > 0)


if __name__ == "__main__":
    leaf_substitution()
    normalizer()
    geometry()
    slots()
    print(f"{checks} exact checks passed")
