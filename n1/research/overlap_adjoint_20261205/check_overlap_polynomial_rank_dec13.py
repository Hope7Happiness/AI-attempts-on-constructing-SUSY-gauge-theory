"""Polynomial ranks on overlap frames. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def steps(y, order):
    point = [0]*4
    route = []
    for scale in [3, 1]:
        for mu in order:
            for _ in range((y[mu]//scale % 3)*scale):
                route.append((tuple(point), mu))
                point[mu] += 1
    check(tuple(point) == y)
    return route


def torus(x, n):
    return min(x % n, -x % n)


for order in [(0, 1, 2, 3), (3, 2, 1, 0)]:
    bad = good = 0
    for Y in product(range(9), repeat=4):
        word = steps(Y, order)
        if sum(y != 0 for y in Y) < 2:
            bad += 1
            continue
        good += 1
        start, mu = word[-1]
        check(Y[mu] == start[mu]+1)
        check(all(start[i] == Y[i] for i in order if i != mu))
        check(any(start[i] > 0 for i in order if i != mu))
        check(all(x[mu] < start[mu] for x, k in word[:-1] if k == mu))
        check(len(set(word)) == sum(Y))
        # Include the wrap when the nearest coarser line is in the next cell.
        for ell in (3, 9, 27):
            gap = max(torus(ell*start[i], 9*ell) for i in order if i != mu)
            check(gap-(ell-3) >= 3)
            check((Y[mu]-1)*ell+ell == Y[mu]*ell)
    check(bad == 33)
    check(good == 9**4-33)

for ell in [3, 9, 27]:
    for x, y in product(range(0, ell, 3), repeat=2):
        if x != y:
            check(torus(x-y, ell) >= 3)
    period = 2*9*ell
    for base in [0, 1, period-1, period-ell+1]:
        for q in range(1, 9):
            selected = {(base+i*9*ell+(q-1)*ell+z) % period
                        for i in range(2) for z in range(ell)}
            lower = {(base+i*9*ell+q*ell+z) % period
                     for i in range(2) for z in range(ell)}
            check(len(selected) == len(lower) == 2*ell)
            check(selected.isdisjoint(lower))

for t in range(10):
    rho = F(33, 9**4)**t
    check(rho**2 * 9**(4*t) == F(33, 81)**(2*t))
    check(sum(F(9**4-33, 9**4)*F(33, 9**4)**i for i in range(t))+rho == 1)
    check(sum(F(33, 81)**i for i in range(t)) < F(81, 81-33))
    for w, n, u in product([3, 27], [32, 96], [1, 3, 9]):
        ell = 9**t*w
        a = 9*ell*u
        N = a*n
        V = N**4
        p = (ell//3)**3
        D = u**4
        M = p*n**4*D
        check(27*9**4*ell*M == V)
        check(F(ell, a)**4 == F(1, 81**2*D))
        check(rho*M/(81**2*D*p*12*n**4) == rho/(81**2*12))
        check(F(D, M) == F(27, n**4*ell**3))
        check(F((N//ell)**4, (N//w)**4) == F(1, 9**(4*t)))

# Keep exponents as rational powers of N; check exact integer ternary choices.
for eps in [F(1, 10), F(2, 7), F(1), F(2), F(29, 10)]:
    check((1+eps)/4-eps/6 == F(1, 4)+eps/12)
    check(eps/6 > eps/7)
    for i in [420, 630, 840]:
        b = 3**i
        N = 32*b
        K = N**(3*eps.denominator-eps.numerator)
        down = 0
        while 3**(6*eps.denominator*(down+1)) <= N**eps.numerator:
            down += 1
        check(3**(7*eps.denominator*down) >= N**eps.numerator)
        a = b
        count = 0
        while (N//a)**(4*eps.denominator) < 10*K:
            w = a//3**down
            check((w//3)**(6*eps.denominator)*N**eps.numerator < a**(6*eps.denominator))
            check(w**(6*eps.denominator)*N**eps.numerator >= a**(6*eps.denominator))
            check(w < a)
            check(w**4 >= N)
            check(((N//a)**4*w**3)**(2*eps.denominator) >=
                  N**(6*eps.denominator-eps.numerator))
            count += 1
            a = w
        check(count*eps <= 7+eps)
print("Overlap polynomial rank:", checks, "exact checks")
