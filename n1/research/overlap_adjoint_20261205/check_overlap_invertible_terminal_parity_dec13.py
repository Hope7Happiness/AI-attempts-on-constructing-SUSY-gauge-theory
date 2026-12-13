"""Finite exact checks of the invertible terminal sign ensembles.

OpenAI Codex GPT-6 /root/audit under Li Botao. Standard library only.
No physical gauge integration or continuum claim.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


count = 0


def check(assertion):
    global count
    if not assertion:
        raise AssertionError("invertible terminal identity failed")
    count += 1


def matrix(n, entry):
    return tuple(tuple(entry(i, j) for j in range(n)) for i in range(n))


def ident(n):
    return matrix(n, lambda i, j: int(i == j))


def transpose(a):
    return tuple(zip(*a))


def multiply(a, b):
    cols = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, col) if x and y)
                       for col in cols) for row in a)


def add(a, b, x=1, y=1):
    return tuple(tuple(x*u + y*v for u, v in zip(r, s)) for r, s in zip(a, b))


def take(a, rows, cols):
    return tuple(tuple(a[i][j] for j in cols) for i in rows)


def det(a):
    if not a:
        return 1
    return sum((-1)**i * v * det(tuple(r[:i]+r[i+1:] for r in a[1:]))
               for i, v in enumerate(a[0]) if v)


def pf(a):
    if not a:
        return 1
    total = 0
    for i, v in enumerate(a[0]):
        if i and v:
            ids = [j for j in range(1, len(a)) if i != j]
            total += (-1)**(i+1)*v*pf(take(a, ids, ids))
    return total


def cycle(signs):
    # Return 2Y as integers. The shift has entries P[i,j] at i=j+1 mod q.
    q = len(signs)//2

    def entry(i, j):
        left = signs[j % q] if i % q == j % q else 0
        right = signs[q + j % q] if (i-j) % q == 1 % q else 0
        return left + (-1)**(i//q+j//q)*right

    return matrix(2*q, entry)


def mixed_coefficients(two_y):
    # The two arguments are kept independent through every minor.
    r = len(two_y)
    q = r//2
    totals = {}
    for k in range(r+1):
        sets = list(combinations(range(r), k))
        for rows in sets:
            a = sum(i < q for i in rows)
            row_sum = 0
            for cols in sets:
                d = det(take(two_y, rows, cols))
                j = a + sum(i < q for i in cols)
                totals[k, j] = totals.get((k, j), 0) + d*d
                row_sum += d*d
            check(row_sum == 4**k)
    return totals


def shell_checks():
    for q in (1, 2, 3):
        r = 2*q
        beta, b = 4, 9
        x = F(2, b+1)
        kappa = beta/x
        alpha = F(2, beta**r)
        bulk_count = r+2
        expected = {}
        swap = matrix(r, lambda i, j: 2*int((i+q) % r == j))
        for signs in [None] + list(product((-1, 1), repeat=r)):
            two_y = cycle(signs) if signs else swap
            check(multiply(two_y, transpose(two_y)) ==
                  matrix(r, lambda i, j: 4*int(i == j)))
            positive = signs is not None and prod(signs) == (-1)**(q-1)
            check(det(take(two_y, range(q), range(q)))**2 == 4*int(positive))
            pieces = mixed_coefficients(two_y)
            for k in range(r+1):
                coeff = [pieces.get((k, i), 0) for i in range(r+1)]
                check(sum(coeff) == 4**k*comb(r, k))
                check(sum(i*v for i, v in enumerate(coeff)) == k*sum(coeff))
            for sign in (1, -1):
                if signs is not None and positive != (sign == 1):
                    continue
                w = alpha / 2**(r-1) if signs else 1-alpha
                for (k, a), v in pieces.items():
                    idx = (sign, k, a)
                    expected[idx] = expected.get(idx, 0) + w*v*F(beta, 2)**(2*k)
        for k in range(r+1):
            for a in range(r+1):
                diff = expected.get((1, k, a), 0) - expected.get((-1, k, a), 0)
                check(diff == F(8, 2**r)*(-1)**a*comb(r, a)*int(k == q))
            for h in range(r):
                check(sum(comb(i, h)*(expected.get((1, k, i), 0)
                                       - expected.get((-1, k, i), 0))
                          for i in range(r+1)) == 0)
        minus_top = sum(expected.get((-1, k, 2*k), 0) for k in range(q+1))
        check(1 <= minus_top <= 1+alpha*(1+beta**2)**(q-1))
        for total in range(r+bulk_count+1):
            marked = [comb(r, k)*comb(bulk_count, total-k)*kappa**(2*k)
                      for k in range(min(r, total)+1)]
            moment = sum(k*v for k, v in enumerate(marked))
            check(bulk_count*moment <= r*kappa**2*(total*sum(marked)-moment))
        for t in (F(0), F(1, 2), F(1), F(2)):
            for s in (F(0), F(1, 3), F(1), t):
                readings = []
                for sign in (1, -1):
                    h = (1+x*x*t*t)**bulk_count * sum(
                        v*s**i*t**(2*k-i) for (s0, k, i), v in expected.items()
                        if s0 == sign)
                    readings.append(h)
                    if s == t:
                        check(h == (1+x*x*t*t)**bulk_count*(1+beta**2*t*t)**r)
                check(readings[0]-readings[1] ==
                      F(8, 2**r)*(1+x*x*t*t)**bulk_count*(s-t)**r)


def full_matrix_checks():
    # Four distinguished spin blocks including two terminal ones.
    # Common bulk factors are tested separately above.
    r = 4
    n = 4*r
    q = r//2
    b, beta = 9, 4
    x, sb, cb = F(2, b+1), F(b+1, 2*b), F(b-1, 2*b)
    kappa = beta/x
    unit = ident(n)
    chir = matrix(n, lambda i, j: int(i == j)*(1 if i < 2*r else -1))
    spin_j = matrix(n, lambda i, j: int((i ^ 1) == j)*(-1)**i)
    charge = multiply(transpose(spin_j), chir)
    terminal = [i for i in range(n) if (i//2) % r < q]
    tc = take(charge, terminal, terminal)
    check(pf(charge) == pf(tc) == 1)
    rows = tuple(tuple(F((i+5)*(j+4) % 23 - 11, 13) for j in range(n))
                 for i in range(6))
    rotation = matrix(2*r, lambda i, j:
                      (F(3, 5) if i == j else
                       F(4, 5)*(-1)**i if (i ^ 1) == j else F(0)))
    check(multiply(rotation, transpose(rotation)) == ident(2*r))
    differences = {}
    for signs in product((-1, 1), repeat=r):
        sign = prod(signs)*(-1)**(q-1)
        y = cycle(signs)

        def jy(i, j):
            if i % 2 != j % 2 or (i < 2*r) == (j < 2*r):
                return F(0)
            if i < 2*r:
                return F(y[i//2][j//2-r], 2)
            return -F(y[j//2][i//2-r], 2)

        jmat = matrix(n, jy)
        d = add(unit, jmat, 1/(1+kappa*kappa), -kappa/(1+kappa*kappa))
        h = multiply(chir, add(d, unit, 2, -1))
        check(multiply(h, h) == unit and h == transpose(h))
        check(multiply(transpose(d), charge) == multiply(charge, d))
        check(multiply(d, spin_j) == multiply(spin_j, d))
        check(multiply(chir, multiply(d, chir)) == transpose(d))
        check(add(d, transpose(d)) == add(multiply(transpose(d), d), unit, 2, 0))
        for m in (F(0), x/beta**2, F(1, 3), F(1)):
            denom = 1+(m*kappa)**2
            dm = add(unit, d, m, 1-m)
            inv = add(unit, jmat, (1+m*kappa**2)/denom, (1-m)*kappa/denom)
            check(multiply(dm, inv) == unit)
            partition = (denom/(1+kappa**2))**r
            check(pf(multiply(charge, dm)) == partition)
            cov = multiply(inv, charge)
            noisy = add(tc, take(cov, terminal, terminal), cb, F(1, b))
            a = 1+(1-m)*x*m*kappa**2/denom
            c = (1-m)*x*kappa/denom
            jj = take(jmat, terminal, terminal)
            check(noisy == multiply(add(ident(2*r), jj, sb*a, sb*c), tc))
            if m <= x/beta**2:
                check(1 <= a <= 2 and 0 <= c <= beta)
            if not m:
                z = take(y, range(q), range(q))
                top = det(add(ident(q), multiply(z, transpose(z)), 1, F(beta, 2)**2))
                check(pf(noisy) == sb**r*top)
            gram = multiply(multiply(rows, cov), transpose(rows))

            def occupied(i, j):
                if (i < r) == (j < r):
                    return int(i == j)*(1 if i < r else (m*kappa)**2)/denom
                v = y[i][j-r] if i < r else y[j][i-r]
                return -m*kappa*v/(2*denom)

            pi = matrix(2*r, occupied)
            check(multiply(pi, pi) == pi and pi == transpose(pi))
            if m == 1:
                check(pi == take(add(unit, h, F(1, 2), F(1, 2)),
                                 range(0, n, 2), range(0, n, 2)))
            rotated = multiply(rotation, multiply(pi, transpose(rotation)))
            for size in range(1, r):
                key = ("word", m, size)
                differences[key] = differences.get(key, 0) + (
                    sign * partition * pf(take(gram, range(2*size), range(2*size))))
                for ids in combinations(range(2*r), size):
                    key = ("occupation", m, ids)
                    differences[key] = differences.get(key, 0) + (
                        sign * det(take(rotated, ids, ids)))
                for ids in combinations(range(2*r), 2*size):
                    key = ("terminal", m, ids)
                    differences[key] = differences.get(key, 0) + (
                        sign * pf(take(noisy, ids, ids)))
    for value in differences.values():
        check(value == 0)


def all_mass_checks():
    # Permute whole four-spin blocks into actual terminal slots on the base.
    # In this order the first two slots originally form a coupled pair
    # and the last two are identity. Charge orientation stays positive.
    y = ((0, 1), (1, 0))
    def entry(i, j):
        if i % 2 != j % 2 or (i < 4) == (j < 4):
            return 0
        if i < 4:
            return y[i//2][j//2-2]
        return -y[j//2][i//2-2]
    kernel = matrix(8, entry)
    terminal = (0, 1, 4, 5)
    order = (8, 9, 2, 3, 10, 11, 6, 7, 0, 1, 4, 5, 12, 13, 14, 15)
    for b in (3, 9, 27):
        x, sb = F(2, b+1), F(b+1, 2*b)
        cb = F(b-1, 2*b)
        check(cb+F(1, b) == sb)
        for beta in (4, 9, 16):
            kappa = beta/x
            for m in (F(0), 1/kappa, F(1, 4), F(1), F(2), F(17)):
                denom = 1+(m*kappa)**2
                a = 1+(1-m)*x*m*kappa**2/denom
                c = (1-m)*x*kappa/denom
                if m <= 1:
                    check(abs(a) <= 1+F(beta, 2) and abs(c) <= beta)
                    check(sb*(abs(a)+abs(c)) <= 3*beta)
                else:
                    check((1+kappa**2)/denom <= 1)
                inv = add(ident(8), kernel, (1+m*kappa**2)/denom,
                          (1-m)*kappa/denom)
                extended = matrix(16, lambda i, j:
                                  inv[i][j] if max(i, j) < 8 else int(i == j))
                swapped = take(extended, order, order)
                check(take(swapped, terminal, terminal) == ident(4))
                check(det(swapped) == ((1+kappa**2)/denom)**4)
                for q in (1, 2, 3):
                    # All distinguished blocks now outside the terminal group.
                    r = 2*q
                    bulk = 2*r-q
                    common = (1+m*m)**bulk * denom**r
                    check(common == (1+m*m)**bulk *
                          sum(comb(r, j)*(m*kappa)**(2*j) for j in range(r+1)))
                    if m == 0:
                        check(common == 1)


if __name__ == "__main__":
    all_mass_checks()
    shell_checks()
    full_matrix_checks()
    print(f"{count} exact invertible terminal checks passed")
