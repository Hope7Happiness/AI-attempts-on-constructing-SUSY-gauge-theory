"""Exact arithmetic for the ordered-product and spectral-window estimates."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, prod


def verify():
    total = 0
    size = 6
    k = 3
    # The rational lower envelope of chi suffices.  Nx can attain 48
    # on the first grid, and the limiting upper bound used in the proof is 64.
    for n in (96, 288):
        x = F(64, n + 32)
        threshold = x**2 / (1 + x**2)
        points = (F(0), F(1, n*n), threshold/2, threshold,
                  (threshold + 1)/2, F(1))
        for v in combinations_with_replacement(points, size):
            p = prod(v)
            u = [x**2*(1-y) for y in v]
            chi = [1 if n*n*y <= 1 else 1/(n*n*y)**2 for y in v]
            flags = [u[i] > v[i] for i in range(size)]
            window = [p]
            weighted = [p]
            for j in range(1, 4):
                window.append(F())
                weighted.append(F())
                first = prod(u[:j])*prod(v[j:])
                later = F()
                for marked in combinations(range(size), j):
                    term = prod(u[i] if i in marked else v[i] for i in range(size))
                    if all(flags[i] for i in marked):
                        window[j] += term
                    weighted[j] += term*prod(chi[i] for i in marked)
                    if marked[0] >= k:
                        later = max(later, term)
                q = sum(flags[:j])
                assert first <= window[q]
                assert later <= p + window[j] / comb(k+1, j)
                assert first**3 <= 64**(12*j)*weighted[q]**2*weighted[j]
                if later and v[k]:
                    w = u[k]*chi[k]/v[k]
                    assert p*comb(k+1, j)*w**j <= weighted[j]
                    assert later**3 <= 64**(12*j)*p**3*max(w**(3*j), w**j)
                total += 1
    # Test strict hits at three moving thresholds without rescaling
    # the actual sea. Include nontrivial mixtures of marked and zero labels.
    for delta in (F(1, 31), F(1), F(37)):
        for a in (F(1, 11), F(1), F(7)):
            for y in (F(0), F(1, 100), x*x/(x*x+delta), F(1, 2), F(1)):
                assert (x*x*(1-y) > delta*y) == ((a*x)**2*(1-y) > a*a*delta*y)
                assert (x*x*(1-y) > delta*y) == (y < x*x/(x*x+delta))
                total += 1
    print(f"PASS: {total} exact window and ordered-product cases")


if __name__ == "__main__":
    verify()
