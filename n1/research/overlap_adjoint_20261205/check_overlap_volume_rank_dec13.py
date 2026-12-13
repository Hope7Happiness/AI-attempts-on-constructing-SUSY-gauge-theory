"""Traces below volume rank. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


# Residues are read on the original torus before changing the base origin.
for ell in [3, 9, 27, 81]:
    s = ell//3
    N = 3*9*ell
    for y, root in product(range(1, 9), [0, 1, N-1, N-ell//3]):
        chosen = {(root+(y-1)*ell+d) % N for d in range(s, ell)}
        check(len(chosen) == 2*ell//3)
        supports = []
        for i in range(3):
            a = (root+9*ell*i) % N
            supports.append({(a+y*ell+d) % N for d in range(ell+s-1)})
            check(chosen.isdisjoint(supports[-1]))
        check(sum(map(len, supports)) == len(set.union(*supports)))
        for z in range(s):
            edge = {(root+(y-1)*ell+z+d) % N for d in range(ell)}
            check(chosen <= edge)
            parent = {(root+z+d) % N for d in range(9*ell)}
            check(chosen <= parent)


def top(spectrum, k):
    result = F(0)
    for v in sorted(spectrum, reverse=True):
        result += v*min(1, k)
        k = max(k-1, 0)
    return result


# H' with two-dimensional blocks, using a rational orthogonal change
# inside each block. Each word has separate input support.
basis = [(F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5))]
for i, row in enumerate(basis):
    for j, col in enumerate(basis):
        check(sum(a*b for a, b in zip(row, col)) == (i == j))

for e in product(range(3), repeat=4):
    vectors = [[a*x for x in basis[i % 2]] for i, a in enumerate(e)]
    vals = [e[0]**2+e[2]**2, e[1]**2+e[3]**2]
    for h in [F(1, 5), F(1), F(5, 2), F(8)]:
        choose = [v > h for v in vals]
        lost = sum(v*c for v, c in zip(vals, choose))
        check(sum(choose)*h <= sum(vals))
        check(lost == top(vals, sum(choose)))
        check(max([0]+[v for v in vals if v <= h]) <= h)
        for g in [(1, -1, 1, 0), (F(1, 3), -1, F(3, 7), 1)]:
            norm = sum((z*sum(x*y for x, y in zip(v, u)))**2
                       for z, v in zip(g, vectors)
                       for u, c in zip(basis, choose) if c)
            check(norm <= lost)
    for k in [F(1, 5), F(1), F(7, 4), F(2)]:
        check(top(vals, k) <= sum(top([a*a], k) for a in e))

for w, n, u, t in product([3, 9, 27], [32, 96], [3, 9], range(6)):
    ell = 9**t*w
    a = 9*ell*u
    N = a*n
    s = ell//3
    p = s**3
    D = u**4
    M = p*n**4*D
    rho = F(33, 9**4)**t
    check(27*9**4*ell*M == N**4)
    check(s*p*n**4 <= N**4)
    check(s*rho*M/(81**2*D*12*s*p*n**4) == rho/(81**2*12))
    check(t == 0 and 3*s == w or t > 0 and s % w == 0)
    check(rho*33**t == F(33, 81)**(2*t))
    for K, multiplier in [(1, 10), (N**3, 25), (N**4, 100)]:
        Kp = K*multiplier
        h = F(12*M, Kp)
        check(h*K/M == F(12, multiplier))
        check(F(Kp, p*n**4*w) <= F(27*Kp, n**4*w**4))

for eps in [F(1, 10), F(1, 2), F(1), F(37, 10), F(39, 10)]:
    check(0 < eps/4 < 1)
    check(eps/4-eps/12 > eps/8)
    check(4*eps/12+eps/4-eps == -5*eps/12)
    for i in range(1, 100):
        width = F(i, 100)
        if width < eps/4:
            check(4*(1-width) > 4-eps)
            continue
        w = width-eps/12
        check(w > eps/8)
        check(width-w > eps/13)
        check(4*(1-width)+4*w == 4-eps/3)
print("Overlap volume rank:", checks, "exact checks")
