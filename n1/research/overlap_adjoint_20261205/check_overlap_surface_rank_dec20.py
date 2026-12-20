"""Issue #305. Exact graph capacity, roots, all-rank width selection.
Li Botao, operator. OpenAI Codex GPT-6. Does not check the integral itself.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt

hits = Counter()


def test(label, flag):
    if not flag:
        raise AssertionError(label)
    hits[label] += 1


def capacity():
    for d in range(2, 18, 2):
        for k in range(d+1):
            dim = sum(comb(d, j)**2 for j in range(k+1))
            # The d labels on either end consist of d/2 positive and d/2 negative.
            per_end = sum(comb(d//2, j) for j in range(min(d//2, k)+1))**2
            test("two ends", dim <= per_end**2)
            test("capacity", per_end <= (d+1)**(2*k))
            if d <= 8:
                for j in range(k+1):
                    for a in combinations(range(d), j):
                        for b in combinations(range(d), j):
                            for p in (0, 1):
                                test("end retained", sum(i % 2 == p for i in a)
                                     <= k and sum(i % 2 == p for i in b) <= k)
    for n in (32, 96, 288, 864, 2592, 7776):
        for s in (1, 2, 4, n//2):
            l = n//(2*s)
            if l*2*s != n:
                continue
            test("cut count", 3*2*s*n**3 == 3*n**4//l)
            test("vacuum root", sum(F(1, 2*s) for _ in range(2*s)) == 1)
            test("seam signs", all(((s-1)*k*k+2*(s-1)*k*(12-k)+
                                 s*(12-k)+k) % 2 == 0 for k in range(13)))
            test("padded error", 4*n**5 < n**80//2)
            test("excluded overlap", 16*(n**5)**2 <= n**20)


def widths():
    for i in range(2, 22):
        n = 32*3**i
        v = n**4
        for t, c in product((n.bit_length(), 2*n.bit_length(), 4*n.bit_length()),
                            (1, 3, 12)):
            rs = {1, n, n**2, n**3, 12*v}
            for l in [3**j for j in range(i+1)]:
                v0 = v*t//(l*l)
                rs.update(j for j in (v0-1, v0, v0+1) if 1 <= j <= 12*v)
            for r in rs:
                m = min(n//32, isqrt(v*t//r))
                if m < 3*c*t:
                    if n//32 >= 3*c*t:
                        test("small-width branch", v < 9*c*c*r*t)
                    continue
                l = max(3**j for j in range(i+1) if 3**j <= m)
                test("allowed width", l >= c*t and n % (2*l) == 0)
                test("dyadic-free selection", 3*l > m)
                test("rank price", (r*l*t)**2 <= v*r*t**3)
                if m == n//32:
                    test("cap price", v*t*t <= 32*l*n**3*t*t)
                else:
                    test("free price", (v*t*t)**2 < 9*l*l*v*r*t**3)
                test("absorb smaller price", r*t*t <= r*l*t)
                test("rank bookkeeping", (v*t//l+r*t)*t <=
                     v*t*t//l+r*l*t)


if __name__ == '__main__':
    capacity()
    widths()
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')
