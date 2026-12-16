"""Exact finite checks of the Ward-time approximation and moment obstruction."""
from collections import Counter
from fractions import Fraction as Q
from math import comb

checks = Counter()


def check(label, result):
    if not result:
        raise ArithmeticError(label)
    checks[label] += 1


def polynomials(n):
    """T_k(2y-1), then successive binomial truncations in power coefficients."""
    cheb = [[1], [-1, 2]]
    for k in range(2, n + 1):
        row = [0] * (k + 1)
        for j, a in enumerate(cheb[k - 1]):
            row[j + 1] += 4 * a
            row[j] -= 2 * a
        for j, a in enumerate(cheb[k - 2]):
            row[j] -= a
        cheb.append(row)
    a = []
    for k in range(n + 1):
        a.append(Q(0))
        weight = Q(comb(2 * n, n - k) * (1 + (k != 0)), 4 ** n)
        for j, value in enumerate(cheb[k]):
            a[j] += weight * value
        yield tuple(a)


def f(y, s, N):
    return y ** s / (1 + y ** N)


def check_coefficients():
    for n in range(1, 21):
        for d, a in enumerate(polynomials(n)):
            check('power norm', sum(map(abs, a)) <= 7 ** d)
            tail = 1 - sum(a)
            for y in (Q(0), Q(1, 5), Q(1, 2), Q(7, 8), Q(1), Q(9, 8), Q(2)):
                val = sum(c * y ** j for j, c in enumerate(a))
                if y <= 1:
                    check('binomial tail', abs(y ** n - val) <= tail)
                else:
                    check('outer sign', 0 <= val <= y ** n)
        check('complete power', a == (0,) * n + (1,))


def check_stride():
    for N in (36, 57, 84, 123):
        t = N // 3
        for q in (1, 2, 3, 5):
            b = 5 + ((t - 5) % q)
            n = (t - b) // q
            for d, a in enumerate(polynomials(n)):
                if d not in {0, n // 2, n}:
                    continue
                for shift, z in ((Q(5, 6), Q(4, 7)), (Q(7, 6), Q(9, 8)),
                                 (Q(1), Q(1)), (Q(8, 9), Q(11, 12))):
                    # shift = exp(-r), z = exp(-E), both signs of energy.
                    y = (z / shift) ** q
                    for ell in (-1, 0, 1):
                        got = sum(c * shift ** (t - b - q * j) *
                                  f(z, b + q * j + ell, N) for j, c in enumerate(a))
                        prefactor = shift ** (t - b) * f(z, b + ell, N)
                        check('stride', got == prefactor * sum(c * y ** j for j, c in enumerate(a)))
                        exact = f(z, t + ell, N)
                        check('thermal image', exact == f(1 / z, N - t - ell, N))
                        if y > 1:
                            check('low tail', 0 <= got <= exact)
                        if d == n:
                            check('exact time', got == exact)


def nullvector(rows):
    """Normalize a rational kernel vector of a full-row-rank n by n+1 matrix."""
    a = [row[:] for row in rows]
    for i in range(len(a)):
        pivot = a[i][i]
        a[i] = [x / pivot for x in a[i]]
        for j in range(len(a)):
            if j != i:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    z = [-row[-1] for row in a] + [Q(1)]
    return [x / sum(map(abs, z)) for x in z]


def check_gram():
    for N, D in ((36, 3), (54, 4), (90, 5)):
        t = N // 3
        y = [Q(32 - i, 32) for i in range(1, D + 3)]
        H = [[f(v, s, N) - f(1 / v, s, N) for v in y] for s in range(D + 1)]
        nu = nullvector(H)
        for row in H:
            check('short data', sum(x * a for x, a in zip(row, nu)) == 0)
        y.append(Q(N, N + 1))  # rational common symmetric atom
        nu.append(Q(0))
        G = sum(N * (1 / v - v) / 2 * (f(v, t, N) + f(1 / v, t, N)) * a
                for v, a in zip(y, nu))
        check('nonzero witness', G != 0)
        for xi in (Q(-1, 4), Q(0), Q(1, 4)):
            mu, omega = {}, {}
            for v, a in zip(y, nu):
                for z, sign in ((v, 1), (1 / v, -1)):
                    mu[z] = (abs(a) + (v == y[-1])) / N ** 4
                    omega[z] = mu[z] / 2 + sign * xi * a / N ** 4
                    check('Gram', mu[z] ** 2 >= omega[z] ** 2)
            def integral(measure, s, sign):
                return sum(w * f(z ** sign, s, N) for z, w in measure.items())
            def derivative(measure, sign):
                return (integral(measure, t - 1, sign) - integral(measure, t + 1, sign)) / 2
            F = integral(mu, t, 1)
            R = derivative(mu, 1)
            wp, wm = derivative(omega, 1), derivative(omega, -1)
            check('reflection', F == integral(mu, t, -1) and R == derivative(mu, -1))
            check('mixed sign', wp == R / 2 + xi * G / N ** 5 and wm == R / 2 - xi * G / N ** 5)
            det = 2 * F * (wp + wm)
            P = 2 * R * (wm - wp)
            check('determinant', det == 2 * F * R > 0)
            check('residual', N * P / det == -2 * xi * G / (F * N ** 4))


if __name__ == '__main__':
    check_coefficients()
    check_stride()
    check_gram()
    print(dict(checks))
    print(sum(checks.values()), 'exact checks passed')
