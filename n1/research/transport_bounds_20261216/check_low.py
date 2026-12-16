"""Exact finite examples for low.md, adjoint overlap #305.
OpenAI Codex GPT-6 /root/overlap under Li Botao (李博滔).
Tests combinatorics and inequalities, with no simulation of the gauge law.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random


def check_geometry():
    offsets = list(product(range(9), repeat=4))
    usable = [y for y in offsets if all(x // 3 and x % 3 for x in y)]
    assert len(usable) == 256
    rho = F(len(offsets) - len(usable), len(offsets))
    for depth in range(1, 20):
        assert sum(256 * rho**j / 9**4 for j in range(depth)) + rho**depth == 1
    # Actual increasing-axis path, two consecutive ternary digits.
    length = 27
    side = length // 3
    period = 9 * length
    count = 0
    for y in usable:
        path, vertex = [], [0] * 4
        for step in (3, 1):
            for axis, coord in enumerate(y):
                for _ in range(((coord // step) % 3) * step):
                    path.append((axis, tuple(vertex)))
                    vertex[axis] += 1
        assert tuple(vertex) == y
        for axis in range(4):
            edge = [start for mu, start in path if mu == axis][-1]
            assert edge[axis] + 1 == y[axis]
            assert all(3 <= edge[i] <= 8 for i in range(4) if i != axis)
            segment = set(range(edge[axis] * length + side, y[axis] * length))
            assert len(segment) == 2 * length // 3
            for z in range(side):
                start = edge[axis] * length + z
                assert segment <= set(range(start, start + length))
                lower = {(y[axis] * length + z + j) % period for j in range(length)}
                assert not segment.intersection(lower)
                for j in range(4):
                    if j != axis:
                        assert not (0 <= (edge[j] * length + z) % period < side)
                count += 1
    # Separate transverse residues modulo the child width.
    for residue in range(3):
        for a, b in combinations(range(residue, side, 3), 2):
            assert min(b - a, length - (b - a)) >= 3
    return count


def check_shadows():
    # All binary subsets in a 2^4 cube. A point toggles one bit in each
    # of the four coordinate shadows. Raise the geometric bound to power 3.
    shadows = [[1 << ((point % (1 << j)) + ((point >> (j + 1)) << j))
                for point in range(16)] for j in range(4)]
    totals = [[0] * (1 << 16) for _ in range(4)]
    for subset in range(1, 1 << 16):
        parent = subset & (subset - 1)
        point = (subset - parent).bit_length() - 1
        for j in range(4):
            totals[j][subset] = totals[j][parent] | shadows[j][point]
        assert subset.bit_count()**3 <= prod(t[subset].bit_count() for t in totals)
    # Nonbinary probabilities which are exact cubes.
    rng = Random(305)
    for _ in range(200):
        roots = {p: F(rng.randrange(11), 10) for p in product(range(3), repeat=4)}
        means = []
        for j in range(4):
            maxima = {}
            for p, x in roots.items():
                key = p[:j] + p[j+1:]
                maxima[key] = max(maxima.get(key, 0), x**3)
            means.append(sum(maxima.values()) / 27)
        assert (sum(x**4 for x in roots.values()) / 81)**3 <= prod(means)
    return 2**16 + 200


def check_spectral_bounds():
    # Squared fine frequencies u=(1-v)/v at x=1 are rational squares.
    # Add v=0 separately to exercise the saturated sectors.
    rank, num = 4, 6
    roots = (F(0), F(1, 3), F(1), F(2), F(5))
    values = (F(0),) + tuple(1 / (1 + x*x) for x in reversed(roots))
    inverse = {1 / (1 + x*x): x for x in roots}
    cases = 0
    for v in combinations_with_replacement(values, num):
        zeros = v.count(F(0))
        p0 = prod(v)
        for delta in (F(1, 9), F(1), F(3)):
            cap = prod(max(x, (1-x)/delta) for x in v[:rank]) * prod(v[rank:])
            if p0:
                later = inverse[v[rank]]
                assert p0 * ((later**2)/delta)**rank <= cap
            window = [F(0)] * (rank + 1)
            for j in range(rank+1):
                for chosen in combinations(range(num), j):
                    if all(1-v[i] > delta*v[i] for i in chosen):
                        window[j] += prod(1-x if i in chosen else x for i, x in enumerate(v))
                if not j:
                    assert window[0] == p0
                    continue
                leading = prod(1-x for x in v[:j]) * prod(v[j:])
                assert leading <= cap * delta**j
                assert leading <= sum(delta**(j-q) * window[q] for q in range(j+1))
                if p0:
                    assert p0 * later**(2*j) <= p0 * delta**j + window[j]/comb(rank+1, j)
                for t in (F(0), F(1, 7), F(1)):
                    if not zeros:
                        start = [inverse[x] for x in v[:j]]
                        upper = [min(x, t*x + later) for x in start]
                        assert prod(upper) <= later**j + j*t*prod(start)
                    elif zeros <= j:
                        assert comb(rank-zeros, j-zeros)*t**(2*zeros) <= comb(rank, j)*t**2
                    else:
                        assert leading == 0
                    cases += 1
    return cases


def check_gaussian():
    # Real two-by-two off-diagonal blocks tensored with a spin pair.
    # The corresponding full complex skew matrices have dimension eight.
    # det(1+T* T) = 1+sum(T_ij^2)+det(T)^2 for a 2x2 real matrix T.
    def determinant(t):
        a, b, c, d = t
        return 1 + a*a + b*b + c*c + d*d + (a*d-b*c)**2

    rng = Random(598)
    cases = 0
    for kappa in (F(1), F(6, 5), F(2), F(8)):
        shift = kappa - 1/kappa
        scores = []
        for _ in range(90):
            short = [F(rng.randint(-20, 20), 7) for _ in range(4)]
            extra = [shift*F(rng.randint(-8, 8), 16) for _ in range(4)]
            assert sum(a*a for a in extra) <= shift**2
            full = [x+y for x, y in zip(short, extra)]
            p = 1/determinant(full)
            g = 1/determinant(short)**4
            assert kappa**(-16)*g <= p**4 <= kappa**16*g
            assert kappa**(-4)*g <= p
            scores.append((p, g))
            cases += 1
        # Include positive top with zero vacuum. Fields of zero top
        # have zero probability in this average.
        scores += [(F(0), F(0))] * 10
        average = sum(x for x, _ in scores) / len(scores)
        q = sum(y for _, y in scores) / len(scores)
        assert kappa**(-4)*q <= average
        assert average**4 <= kappa**16*q
    return cases


if __name__ == "__main__":
    assert F(3, 50)*F(4, 3) == F(2, 25)
    assert F(3, 50)*F(2, 3) == F(1, 25)
    assert F(12, 7) - F(1, 2) > F(9, 8)
    print("Geometric, shadow, ordered and Gaussian checks:",
          check_geometry(), check_shadows(), check_spectral_bounds(), check_gaussian())
