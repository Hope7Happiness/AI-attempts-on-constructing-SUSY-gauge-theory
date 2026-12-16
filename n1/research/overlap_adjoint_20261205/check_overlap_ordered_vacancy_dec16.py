"""Rational tests of (1)-(7) in overlap_ordered_vacancy_dec16.md."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod
from random import Random


def sample(v, s, x, l, K, eta):
    assert list(v) == sorted(v) and len(v) >= K + l
    a = [t + s*s*(1-t) for t in v]
    b = [x*(x+2*s)*(1-t) for t in v]

    def changed(start, j):
        return prod(a[:start] + b[start:start+j] + a[start+j:])

    p = prod(a)
    first = [changed(0, j) for j in range(2*l+1)]
    late = [changed(K, j) for j in range(l+1)]
    assert first[0] == late[0] == p
    z = [t/r for t, r in zip(b, a)] if p else []
    weights = [(eta*first[j], late[j]) for j in range(1, l+1)]
    total = sum(comb(l, j)*(j*f+g) for j, (f, g) in enumerate(weights, 1))

    def density(c):
        raw = [p]+[c**j*max(f, g) for j, (f, g) in enumerate(weights, 1)]
        return max(raw)

    h1 = density(F(1))
    assert h1-p <= total
    if not p:
        assert not any(late)
        assert bool(h1) == (v.count(0) <= l)
    return p, z, h1, first, late, density, total


def verify():
    rng = Random(107701)
    points = (F(0), F(1, 17), F(1, 5), F(1, 2), F(1))
    strengths = tuple(map(F, ('1/8', '1/2', '1', '2', '4')))
    cases = zeros = ties = mixtures = comparison = 0
    for l, s, eta in product((1, 2, 3), (F(0), F(1, 7)), (F(1, 4), F(1))):
        K, x = 2*l, F(1, 2)
        data = []
        for v in combinations_with_replacement(points, K+l):
            row = sample(v, s, x, l, K, eta)
            data.append(row)
            p, z, h1, first, late, density, total = row
            if not p:
                zeros += 1
            cap = F(1, 4)
            clipped = prod(max(t+s*s*(1-t), cap) for t in v)
            small = sum(t+s*s*(1-t) <= cap/2 for t in v)
            cmax = cap/(x*(x+2*s))
            assert density(cmax)*2**max(0, small-l) <= clipped
            for c in strengths:
                h = density(c)
                short = prod(max(F(1), c*t) for t in z[:l])
                event = bool(p and eta*short <= 1 and sum(c*t > 1 for t in z) <= K)
                assert event == (0 < p == h)
                if p:
                    assert h == p*max(eta*short,
                                      prod(max(F(1), c*t) for t in z[K:K+l]))
                    ties += (eta*short == 1 or c*z[K] == 1)
                if c <= 1:
                    assert c**l*h1 <= h <= h1
                    assert event or h <= c*h1
                assert total <= h*sum(comb(l, j)*(1+j)/c**j for j in range(1, l+1))
                cases += 1
        for _ in range(48):
            rows = rng.choices(data, k=8)+[data[-1]]
            masses = [F(rng.randint(1, 11)) for _ in rows]

            def integral(read):
                return sum(w*read(row) for w, row in zip(masses, rows))

            Z = integral(lambda row: row[0])
            W1 = integral(lambda row: row[2])
            c = Z/(2*W1)
            W = integral(lambda row: row[5](c))
            vac = integral(lambda row: row[0] if row[0] == row[5](c) else 0)
            assert W/2 <= vac <= Z and W1*vac*c**l <= W*Z
            M = integral(lambda row: max(row[3]))/Z
            for h in strengths[:3]:
                P = integral(lambda row: row[0] if sum(t > h for t in row[1]) > K else 0)/Z
                for j in range(1, l+1):
                    val = integral(lambda row: row[4][j])/Z
                    assert max(F(0), val-h**j)**(2*l) <= M**j*P**(2*l-j)
                    comparison += 1
            mixtures += 1
    assert ties and zeros
    print("PASS", cases, "event and cost checks,", zeros, "singular inputs,",
          ties, "ties,", mixtures, "mixtures,", comparison, "count comparisons")


if __name__ == "__main__":
    verify()
