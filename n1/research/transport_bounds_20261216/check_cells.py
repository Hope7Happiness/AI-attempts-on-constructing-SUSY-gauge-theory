"""Exact finite tests for cells.md. Run with python3 -I -B check_cells.py."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def powers():
    # The beta exponent of B is gamma. d=N^(-1/3) beta^(-delta).
    n = 0
    for sigma, gamma, delta in (
        (F(8, 3), F(2, 25), F(33, 100)),
        (F(3), F(3, 40), F(397, 1200)),
        (F(4), F(3, 50), F(1, 3)),
    ):
        assert F(3, 50) * min(F(4, 3), 2 - sigma / 4) == gamma
        assert gamma - F(103, 50) + 6 * delta == 0
        for k in range(2, 100, 2):
            c = F(1, 64 * k)
            assert -F(1, 8) + 4 * k * c == -F(1, 16)
            assert F(1, 8) + 4 * c < F(12, 7) - F(1, 2)
            assert F(3, 50) * min(F(4, 3), 1 + (k - 1) * (1 - sigma/4)) >= gamma
            n += 1
    return n


def shells():
    # Positive Taylor series 2 atanh(1/3), with geometric bound on remainder.
    lo = sum(F(2, (2*j+1) * 3**(2*j+1)) for j in range(12))
    hi = lo + F(9, 8) * F(2, 25 * 3**25)
    assert F(693, 1000) < lo < hi < F(694, 1000)
    # Test logarithmic shells at rational multiples of log(2).
    n = 0
    for origin, scale in product([F(0), F(7, 3), F(12), F(157, 4), F(60)], [1, 7, 4096]):
        last_lo = last_hi = F(1)
        tail = F(0)
        for j in range(1, 81):
            def weight(log_two):
                return min((1+j*log_two)**2, scale*(1+abs(j-origin)*log_two)**2) / 16**j
            low, high = weight(lo), weight(hi)
            assert F(1, 16**j) <= low <= high
            assert high * 4 <= last_lo and low * 64 >= last_hi
            tail += F(1, 16**j) / low
            last_lo, last_hi = low, high
            n += 1
        assert tail < 8
    # a=2^(-12r) gives rational roots for both nonintegral powers.
    for r in range(25):
        a = F(1, 2**(12*r))
        log_sum = sum(min(1, a * 16**j) / (1 + lo*j)**2 for j in range(160))
        assert log_sum * (1 + 12*r*hi) <= 16
        for sigma3 in (6, 8, 9, 11):
            # Each third dyadic shell. Intervening finite shells are within
            # an absolute factor of one of the two neighboring samples.
            cost = sum(min(F(1, 2**(12*j)), a) * 2**(sigma3*j) for j in range(50))
            assert cost <= 4 * F(1, 2**((12-sigma3)*r))
            n += 1
    return n


def blocks():
    # Three 2-line cells. P projects onto the constant vector in each.
    # Conditional energies are checked before discarding origin dependence.
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))

    def project(v):
        return [F(v[i//2*2]+v[i//2*2+1], 2) for i in range(6)]

    rows = [[F(1, 4) if (j-y) % 6 < 4 else 0 for j in range(6)] for y in range(6)]
    # Bound (1-P)H(1-P) by three times largest cell residual trace.
    tr = [sum(sum((r[i]-project(r)[i])**2 for i in (2*c, 2*c+1))
              for r in rows)/len(rows) for c in range(3)]
    n = 0
    for v in product((-1, 0, 1), repeat=6):
        orth = [x-y for x,y in zip(v, project(v))]
        assert sum(dot(orth, r)**2 for r in rows)/len(rows) <= 3 * max(tr) * dot(v,v)
        n += 1
    # Restricted tuple expansion tested on a two-column bilinear reading.
    for y, z, radius in product(range(6), range(6), (0, 1)):
        r, u = rows[y], rows[z]
        p, q = project(r), project(u)
        def form(v, w, far):
            return sum(v[i]*(3*i-2*j+1)*w[j] for i,j in product(range(6), repeat=2)
                       if (abs(i//2-j//2)>radius) == far)
        e = [v-w for v,w in zip(r,p)]
        f = [v-w for v,w in zip(u,q)]
        assert form(r,u,True) == form(p,q,True)+form(e,u,True)+form(p,f,True)
        assert form(r,u,True)+form(r,u,False) == sum(
            r[i]*(3*i-2*j+1)*u[j] for i,j in product(range(6), repeat=2))
        n += 1
    return n


if __name__ == "__main__":
    print({"exponent checks": powers(), "shell bounds": shells(), "cell identities and bounds": blocks()})
