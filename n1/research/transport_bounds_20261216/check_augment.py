"""Independent small combinatorial fixtures for the all-order and trace proofs."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb
from random import Random

rng = Random(1701)


def constants():
    assert (2*F(37, 5)**2) > 8*12
    assert 1999**2 > 2*1413**2
    total = 0
    for k in range(2, 302, 2):
        for m in range(1, k):
            # tau_{m+1} cancels. No underflow even at the large degrees.
            assert 2*m*(7*k+6) <= 20*k*k
            assert 20*2000 < 10**6
            assert 6*m*m < (3*k)**2
            total += 1
    return total


def moves():
    # Explore every branch of the exchange rule on random signed minors.
    # Three colors per site, fixed rank k, no assumption of a spectral gap.
    count = 0
    for k in (2, 3, 4, 5, 6):
        for _ in range(8):
            rows = [[rng.randint(-1, 1) if rng.randrange(3) else 0
                     for _ in range(k)] for _ in range(3*(k-1))]

            @lru_cache(None)
            def det(idx):
                if not idx:
                    return 1
                return sum((-1)**(i+len(idx)-1)*rows[x][len(idx)-1]*
                           det(idx[:i]+idx[i+1:]) for i, x in enumerate(idx))

            def search(path, old, selected):
                nonlocal count
                diagonals = []
                for step, (site, idx) in enumerate(path):
                    assert idx.count(old[site]) == 1
                    assert sum(i//3 == site for i in idx) > 1
                    col = tuple(i for i in idx if i != old[site])
                    for s, _ in path[step+1:]:
                        assert det(col+(old[s],)) == 0
                    diagonals.append(abs(det(col+(old[site],))))
                assert min(diagonals) > 0
                count += 1
                if len(path) == len(old):
                    return
                # Retain one successful continuation per newly reached site.
                for s in set(old)-selected:
                    for site, idx in path:
                        col = tuple(i for i in idx if i != old[site])
                        new = next((col+(j,) for j in range(3*s, 3*s+3)
                                    if det(col+(j,))), None)
                        if new is not None:
                            search(path+[(s, new)], old, selected | {s})
                            break

            for initial in combinations(range(len(rows)), k):
                if not det(initial):
                    continue
                old = {i//3: i for i in initial}
                duplicate = next(s for s in old if sum(i//3 == s for i in initial) > 1)
                search([(duplicate, initial)], old, {duplicate})
            det.cache_clear()
    return count


def supports():
    # Multiplicities in the fixed-support summation. Each possible restored
    # tuple is counted once at the set level for each admissible new site.
    n = 0
    for size in range(1, 10):
        for q in range(1, size+1):
            plus, minus = {}, {}
            for t in combinations(range(size), q):
                a = set(t)
                for y in range(size):
                    if y in a:
                        b = tuple(sorted(a-{y}))
                        minus[b] = minus.get(b, 0)+1
                    else:
                        b = tuple(sorted(a | {y}))
                        plus[b] = plus.get(b, 0)+1
            assert all(v == q+1 for v in plus.values())
            assert len(plus) == comb(size, q+1)
            assert all(v == size-q+1 for v in minus.values())
            assert len(minus) == comb(size, q-1)
            n += len(plus)+len(minus)
    return n


def quadratic():
    # Each entry v is a squared overlap singular value on a complete quartet.
    # The retained contact-normalized body is polynomial in t = r^2.
    # Test a gauge mixture with several kernels, including all-forced marks.
    tests = 0
    for k in range(1, 5):
        fields = list(product([F(0), F(1, 5), F(3, 5), F(1)], repeat=k))
        for x in (F(1, 2), F(1, 7), F(1, 31)):
            for r in (F(1), F(1, 2), F(1, 11)):
                coefficients = [F(0)]*(k+1)
                vacuum = body = deficit = F(0)
                for field in fields:
                    a = [F(rng.randrange(1, 6))]
                    trace = 0
                    for v in field:
                        w = (x*r)**2*(1-v)
                        trace += 4*w/(v+w)
                        a = [v*t+w*s for t, s in zip(a+[0], [0]+a)]
                    assert trace*sum(a) == 4*sum(j*t for j, t in enumerate(a))
                    vacuum += a[0]
                    body += sum(a)
                    deficit += trace*sum(a)
                    coefficients = [u+v for u, v in zip(coefficients, a)]
                    tests += 1
                assert body == sum(coefficients)
                assert 4*(body-vacuum) <= deficit <= 4*k*(body-vacuum)
                assert deficit == 4*sum(j*t for j, t in enumerate(coefficients))
                assert 0 < vacuum <= body
                tests += 1
    return tests


if __name__ == "__main__":
    print("threshold estimates", constants())
    print("exchange paths", moves())
    print("support multiplicities", supports())
    print("quadratic trace fixtures", quadratic())
