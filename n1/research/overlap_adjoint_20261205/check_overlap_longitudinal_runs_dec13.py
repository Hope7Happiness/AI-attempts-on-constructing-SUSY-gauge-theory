"""Longitudinal runs of overlap cells. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def last_edge(steps, mu):
    for i in range(len(steps)-1, -1, -1):
        if steps[i] != mu:
            return i
    return -1


def path(y, order, levels):
    return [i for h in reversed(range(levels)) for i in order
            for _ in range(y[i]//3**h % 3)]


# If two transverse directions occur, the final transverse step has a
# preceding displacement in a different direction. Test all paths through length seven.
for mu in range(4):
    for count in range(1, 8):
        for v in product(range(4), repeat=count):
            j = last_edge(v, mu)
            if len(set(v)-{mu}) >= 2:
                check(j > 0 and any(t != v[j] for t in v[:j]))
                check(all(t == mu for t in v[j+1:]))

# Exhaust all remaining candidates for exceptionality at radix 81.
B = 81
for mu, order in product(range(4), [(0, 1, 2, 3), (3, 2, 1, 0)]):
    d = 4*B-3
    for nu in range(4):
        if nu == mu:
            continue
        for x, y in product(range(1, B), repeat=2):
            offset = [0]*4
            offset[mu] = x
            offset[nu] = y
            steps = path(offset, order, 4)
            j = last_edge(steps, mu)
            check(steps[j] == nu)
            if mu in steps[:j]:
                check(all(t == mu for t in steps[j+1:]))
                continue
            d += 1
            loc = 4-next(h for h in range(4) if y//3**h % 3)
            check(x < 3**(5-loc) and y % 3**(4-loc) == 0)
    check(1 <= d <= 40*B < B**2)
    for t in range(6):
        check(F(d, B**4)**t*d**t == F(d, B**2)**(2*t))

for ell in [3, 9, 27]:
    a = B*ell
    for z0 in [0, 1, ell-1, a-1, a-ell//3]:
        shifts = [(z0+v) % a for v in range(0, ell, 3)]
        check(len({v % ell for v in shifts}) == ell//3)
        for u, v in product(shifts, repeat=2):
            check((u-v+ell) % a <= 2*ell)
            if u != v:
                check(3 <= (u-v) % ell <= ell-3)
    # For each added shift the cyclic average still visits every position.
    for v in range(0, ell, 3):
        check(Counter((z+v) % a for z in range(a)) == Counter(range(a)))

for w, cells in product([1, 3, 9], [3, 9, 27]):
    N = cells*w
    for start in [0, 1, N-1]:
        unions = [{(start+i*w+z+s) % N for z in range(w) for s in range(w)}
                  for i in range(cells)]
        counts = Counter(x for u in unions for x in u)
        check(max(counts.values()) <= 2)
        check(all(len(u) == 2*w-1 for u in unions))
        f = [F((17*x+5) % 19, 19) for x in range(N)]
        traces = [sum(f[i] for i in u) for u in unions]
        check(sum(traces) <= 2*sum(f))
        for kp in [F(1, 7), F(1), F(9, 2)]:
            check(kp*sum(t > kp for t in traces) <= 2*sum(f))

for w, n, t, k in product([3, 27], [32, 96], range(4), [F(1, 2), F(7, 3), F(11)]):
    J = 4
    a = B**J*w*9
    ell = B**t*w
    V = (n*a)**4
    D = (a//(B*ell))**4
    Dmin = (a//(B**J*w))**4
    p = (ell//3)**3
    M = n**4*p*D
    K = n**4*(ell//3)**2*k
    check(M*(27*B**4*ell) == V)
    check(K*D/M == 3*k/ell)
    check(1 <= K <= 12*V)
    check(F(ell, a)**4 == F(1, B**4*D))
    eta = F(1, 20)
    kp = k/(Dmin*eta)
    check(k/(D*kp) <= eta)
    check(kp/w == k/a*B**(4*J)/eta*F(w, a)**3)
    check(kp < k)
print("Overlap longitudinal runs:", checks, "exact checks")
