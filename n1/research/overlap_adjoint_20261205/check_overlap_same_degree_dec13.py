"""Exact same-degree tests with a real and imaginary rational part."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


one = (F(1), F())
zero = (F(), F())


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def norm(z):
    return z[0]**2+z[1]**2


def scale(c, z):
    return c*z[0], c*z[1]


def divide(z, w):
    return scale(1/norm(w), mul(z, (w[0], -w[1])))


def det(A):
    n = len(A)
    z = zero
    for p in permutations(range(n)):
        w = one
        for i, j in enumerate(p):
            w = mul(w, A[i][j])
        parity = sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        z = add(z, scale((-1)**parity, w))
    return z


def compress(rows, diag):
    # The same isometry on each member of a skew charge pair.
    out = []
    for u in rows:
        line = []
        for v in rows:
            z = zero
            for i, value in enumerate(diag):
                z = add(z, scale(u[i]*v[i], value))
            line.append(z)
        out.append(line)
    return out


def projection(rows, n):
    return [[sum((r[i]*r[j] for r in rows), F()) for j in range(n)]
            for i in range(n)]


def test_determinants():
    # D_j=i*t_j/(1+i*t_j), doubled in each eigenline. The two factors
    # of a charge pair are identical, so the full determinant is squared.
    a, b = F(3, 5), F(4, 5)
    q1 = (a, b, F(), F())
    q2 = (F(), F(), a, b)
    q3 = tuple(a*x+b*y for x, y in zip(q1, q2))
    q4 = (-b*b, a*b, a*b, -a*a)
    saturated = 0
    for u, v in product((F(0), F(1, 7), F(-3)), (F(1, 5), F(-3, 2))):
        poles = [u, v, -u, -v]
        for d in (1, 3, 27):
            sd, x = F(d+1, 2*d), F(2, d+1)
            for rows in ([], [q1], [q2], [q3], [q1, q2], [q3, q4]):
                h = len(rows)
                for i, r in enumerate(rows):
                    for j, w in enumerate(rows):
                        check(sum(e*f for e, f in zip(r, w)) == int(i == j))
                P = projection(rows, 4)
                for i, j in product(range(4), repeat=2):
                    check(sum(P[i][l]*P[l][j] for l in range(4)) == P[i][j])
                last = F()
                for m in (F(), F(1, 4096), F(1, 13), F(1, 2), F(1)):
                    # Clear prod(1+i*t) and keep the physical sd^h.
                    base = [(m, t) for t in poles]
                    Y = [[(m*int(i == j)+(1-m)*x*P[i][j],
                           poles[i] if i == j else F()) for j in range(4)]
                         for i in range(4)]
                    word = scale(sd**h, det(Y))
                    check(norm(word) >= last)
                    last = norm(word)
                    if not m and not u and norm(word):
                        saturated += 1
                    if all(norm(z) for z in base):
                        inv = [divide((F(1), t), z) for t, z in zip(poles, base)]
                        phys = compress(rows, inv)
                        vac = one
                        for z in base:
                            vac = mul(vac, z)
                        cb = F(d-1, 2*d)
                        G = [[add((cb*int(i == j), F()), scale(F(1, d), phys[i][j]))
                              for j in range(h)] for i in range(h)]
                        check(mul(vac, det(G)) == word)
                        if not m:
                            resp = [divide(one, z) for z in base]
                            scaled = [[scale(F(1, d), w) for w in r]
                                      for r in compress(rows, resp)]
                            for i, j in product(range(h), repeat=2):
                                check(scaled[i][j][0] == -scaled[j][i][0])
                                check(scaled[i][j][1] == scaled[j][i][1])
                            if h == 1 and rows[0] == q3:
                                amps = [norm(add((sd, F()), scale(F(1, d),
                                          compress([r], resp)[0][0]))) for r in (q1, q2)]
                                check(norm(word) <= norm(vac)*max(amps))
    check(saturated > 0)


def test_noise():
    # Nested aligned rows with fields temporarily multiplied by sqrt(d).
    # Subtraction in these coordinates is just a first difference.
    for bits in range(1, 128):
        widths = [3**i for i in range(7) if bits & (1 << i)]
        for resp in (F(), F(1, 3), F(7)):
            def block(i, j):
                if min(i, j) < 0:
                    return F()
                return F(min(widths[i], widths[j])+1, 2)+resp
            for i, d in enumerate(widths):
                for j, e in enumerate(widths):
                    entry = block(i, j)-block(i-1, j)-block(i, j-1)+block(i-1, j-1)
                    if i != j:
                        check(entry == 0)
                    elif not i:
                        check(entry == F(d+1, 2)+resp)
                    else:
                        check(entry/d == (1-F(widths[i-1], d))/2)
    # Exact product of independent block amplitudes, counted once per pair.
    for factors in ((F(2), F(1, 3)), (F(1, 5), F(1), F(3, 8))):
        for noise in ((F(1, 3),), (F(4, 9), F(1, 3))):
            for h in range(len(factors)+len(noise)+1):
                check(prod(sorted(factors+noise, reverse=True)[:h]) ==
                      max(prod(sorted(factors, reverse=True)[:i])*
                          prod(sorted(noise, reverse=True)[:h-i])
                          for i in range(len(factors)+1) if 0 <= h-i <= len(noise)))


if __name__ == "__main__":
    test_determinants()
    test_noise()
    print("Overlap same degree:", count, "exact assertions")
