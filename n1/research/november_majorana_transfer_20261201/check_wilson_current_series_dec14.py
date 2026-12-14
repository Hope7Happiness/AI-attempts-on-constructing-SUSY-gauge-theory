"""Finite rational checks of Wilson gap bookkeeping and the series bounds.

OpenAI Codex GPT-6 /root under Li Botao, #270. No Haar integration.
"""
from fractions import Fraction as F
from itertools import accumulate, product
from math import comb, factorial, prod


def verify(test):
    if not test:
        raise AssertionError
    global checks
    checks += 1


def budgets():
    # Every placement in half-step units and both orientations of a cut.
    for d in range(3, 65):
        for u, v in product(range(3), repeat=2):
            verify(3 * (2*d + v - u) >= 4*d)
            verify(3 * (2*d - 2 - u) >= 2*d)
            verify(3 * (2*d - 4 + v) >= 2*d >= 6)
    for k in range(2, 7):
        for gaps in product(range(5), repeat=k):
            n = sum(gaps)
            if n < 4 or gaps[-1] != max(gaps):
                continue
            t = tuple(accumulate(gaps, initial=0))[:-1]
            isolated = [min(gaps[i-1], gaps[i]) >= 3 for i in range(k)]
            covered = {(x+j) % n for i, x in enumerate(t) if not isolated[i]
                       for j in (-1, 0, 1)}
            good = [i for i in range(k) if isolated[i]]
            verify(all((t[i]+j) % n not in covered for i in good
                       for j in (-1, 0, 1)))
            verify(3*len(covered) + sum(gaps[i-1]+gaps[i] for i in good)
                   <= 3*n)
            verify(n <= k*gaps[-1] and min(gaps[:-1]) == min(gaps))
            h = sum(x < 3 for x in gaps[:-1])
            verify(k-len(good) <= 2*h and (h == 0) == all(isolated))
            runs = ''.join('L' if x >= 3 else '.' for x in gaps[:-1]).split('.')
            verify(sum(max(0, len(run)-1) for run in runs)
                   == sum(isolated[1:-1]))
            for i in good:
                verify(6 <= gaps[i-1]+gaps[i] <= n)
            # Independent count of the physical transfers between occupied
            # intervals, including the interval across the origin.
            if len(covered) == n:
                verify(not good)
                continue
            for direction in (-1, 1):
                for i in good:
                    gap = gaps[i if direction == 1 else i-1]
                    nxt = (i+direction) % k
                    free = 0
                    while free < n:
                        site = (t[i] + direction*(free+1)) % n
                        if site in covered or site == t[nxt]:
                            break
                        free += 1
                    verify(free == gap - (1 if isolated[nxt] else 2))
                    verify(3*free >= gap*(1+isolated[nxt]))


def chain():
    # 3.14 < pi. Use rational minorants on the RHS.
    p = F(157, 50)
    for n in range(1, 21):
        h = [[F(1, d+e+2) for e in range(n)] for d in range(n)]
        vecs = [[F(1)]*n]
        for _ in range(9):
            vecs.append([sum(a*b for a, b in zip(row, vecs[-1])) for row in h])
        for r in range(1, 11):
            value = sum(vecs[r-1])/n
            verify(value <= p**(r-1))
            for j in range(r):
                partial = F(0)
                for b, (a, c) in enumerate(zip(vecs[j], vecs[r-j-1]), 1):
                    partial += a*c/n
                    verify(partial**2 <= 4*F(b,n)*(2*p*p)**(r-1))
                verify(partial == value)
        if n <= 5:
            for r in range(1, 6):
                direct = sum(prod(h[d][e] for d, e in zip(t,t[1:]))
                             for t in product(range(n),repeat=r))
                verify(direct == sum(vecs[r-1]))


def labelled_times():
    for n in (3, 4, 5, 6):
        for k in range(2, 6):
            counts = {}
            for t in product(range(n), repeat=k):
                order = sorted(range(k), key=lambda i: (t[i], i))
                gaps = [t[b]-t[a] for a, b in zip(order, order[1:])]
                gaps.append(n+t[order[0]]-t[order[-1]])
                i = gaps.index(max(gaps))+1
                gaps = gaps[i:]+gaps[:i]
                order = order[i:]+order[:i]
                xs = list(accumulate(gaps[:-1], initial=t[order[0]]))
                verify(all(t[a] == x % n for a, x in zip(order, xs)))
                key = tuple(gaps[:-1])
                counts[key] = counts.get(key, 0)+1
                d = min((t[a]-t[b]) % n for a in range(k)
                        for b in range(k) if a != b)
                verify(min(key) == d)
            verify(sum(counts.values()) == n**k)
            verify(max(counts.values()) <= n*factorial(k))


def orders():
    for k in range(2, 36):
        for b in (F(0), F(1, 127), F(7, 5), F(31)):
            x = F(66, 7)
            total = sum(comb(k-1,h)*b**h*x**(k-1-h) for h in range(1,k))
            verify(total == (x+b)**(k-1)-x**(k-1))
            verify(total <= (k-1)*b*(x+b)**(k-2))
            # The squared nonnegative coefficients of the majorant.
            a2 = [b**i/factorial(i) for i in range(2, k+1)]
            verify(sum(2**(i+2)*v for i,v in enumerate(a2))
                   == sum((2*b)**i/factorial(i) for i in range(2,k+1)))
        verify(sum(F(1, 2**i) for i in range(k+1)) == 2-F(1, 2**k))


if __name__ == "__main__":
    checks = 0
    budgets()
    chain()
    labelled_times()
    orders()
    print(f"Wilson current series: {checks:,} exact checks passed")
