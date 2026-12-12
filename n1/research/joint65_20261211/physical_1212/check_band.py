"""Finite overlap algebra, including exact saturation. Run python3 -I -B check_band.py.

These are algebraic quaternionic fixtures. They do not sample gauge links
or test smooth dependence of a sharp spectral projection.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import lcm
from random import Random
import sympy as sp

counts = Counter()


def check(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1


def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def pfaffians(matrix):
    """Principal Pfaffians by matching the first position."""
    @lru_cache(None)
    def entry(mask):
        if mask == 0:
            return 1
        i = (mask & -mask).bit_length()-1
        rest = mask ^ (1 << i)
        return sum((-1)**j * matrix[i][k] * entry(rest ^ (1 << k))
                   for j, k in enumerate(positions(rest)) if matrix[i][k])
    return entry


def integrated(matrix, rows):
    """Coefficient of the top word in (ordered rows) exp(+lambda M lambda/2).

    Expand each row by a left exterior product, then take the unoccupied
    Pfaffian. No inverse is used for the original or the residual integral.
    """
    n = len(matrix)
    pf = pfaffians(matrix)
    available = [sum(1 << i for i, a in enumerate(row) if a) for row in rows]

    @lru_cache(None)
    def coefficient(fields, sources):
        if sources == 0:
            return pf(fields)
        i = (sources & -sources).bit_length()-1
        rest = sources ^ (1 << i)
        result = 0
        for j in positions(fields & available[i]):
            sign = (-1)**((fields & ((1 << j)-1)).bit_count())
            result += sign * rows[i][j]*coefficient(fields ^ (1 << j), rest)
        return result
    return lambda mask: coefficient((1 << n)-1, mask)


def integer_matrix(M):
    if not all(x.is_Integer for x in M):
        raise ArithmeticError("uncleared denominator")
    return [[int(x) for x in row] for row in M.tolist()]


def fixture(rotations, ell, power, h, mixed):
    """One 4d real rotation block per quaternionic spin pair."""
    n = 4*len(rotations)
    I = sp.eye(n)
    eps = sp.Matrix([[0, 1], [-1, 0]])
    J = sp.kronecker_product(sp.eye(n//2), eps)
    gamma = sp.diag(*([1, 1, -1, -1]*len(rotations)))
    C = -J*gamma
    V = sp.diag(*[sp.kronecker_product(sp.Matrix([[a, b], [-b, a]])/c,
                                       sp.eye(2)) for a, b, c in rotations])
    D = (I-V)/2
    check("unitary", V.H*V == I)
    check("quaternionic", J*J.conjugate() == -I and J*D.conjugate() == D*J)
    check("GW", D*gamma+gamma*D == 2*D*gamma*D and D.H == gamma*D*gamma)
    check("skew", C*C == -I and C.T == -C and (C*D).T == -C*D)
    square = D.H*D
    check("spectral blocks", square.is_diagonal())
    zero = sp.diag(*[int(d == 0) for d in square.diagonal()])
    cut = sp.diag(*[int(bool(d <= h*h)) for d in square.diagonal()])
    R = (sum((V**i for i in range(ell)), sp.zeros(n))/ell)**power
    S = R*cut
    # Evaluate (1-R^2)/D by a polynomial, including its limit at zero.
    divided = sum(((ell-1-i)*V**i for i in range(ell-1)), sp.zeros(n))*2/ell
    average = sum((V**i for i in range(ell)), sp.zeros(n))/ell
    low = divided*sum((average**i for i in range(2*power)), sp.zeros(n))
    K = cut*low + (I-cut)*(D+zero).inv()
    check("kernel", S*zero == zero and K*zero == 2*power*(ell-1)*zero)
    check("split", D*K == I-S*S and S*D == D*S)
    check("transpose", S*C == C*S.T and (K*C).T == -K*C)
    if R != R.T and S != S.T:
        check("not adjoint", D*K != I-S*S.H)
    rows = sp.eye(n)
    if mixed:
        rng = Random(4271+n)
        for _ in range(3*n):
            i, j = rng.sample(range(n), 2)
            rows[i, :] = rows[i, :] + rng.choice([-1, 1])*rows[j, :]
    M = C*D
    hard = rows*K*C*rows.T
    soft = rows*S
    # Scale to integral arithmetic. For 2k slots and d hard pairs,
    # multiplying the hard pair by q^2/m balances the d extra powers
    # of m in the residual field Pfaffian, where M was multiplied by m.
    m = lcm(*(int(x.q) for x in M))
    q = m*lcm(*(int(x.q) for x in list(soft)+list(hard)))
    body = integer_matrix(m*M)
    original = integrated(body, integer_matrix(rows))
    retained = integrated(body, integer_matrix(q*soft))
    hard_pf = pfaffians(integer_matrix((sp.Integer(q)**2/m)*hard))
    active = set()
    crossing = 0
    nullity = int(zero.trace())
    for mask in range(1 << n):
        degree = mask.bit_count()
        if degree % 2:
            continue
        left = original(mask)*q**degree
        right = 0
        pairs = mask
        while True:
            remaining = mask ^ pairs
            if pairs.bit_count() % 2 == 0:
                term = hard_pf(pairs)*retained(remaining)
                if term:
                    active.add((degree, pairs.bit_count()))
                    inversions = sum((remaining & ((1 << j)-1)).bit_count()
                                     for j in positions(pairs))
                    crossing += inversions % 2
                    right += (-1)**inversions*term
            if pairs == 0:
                break
            pairs = (pairs-1) & mask
        check("all source minors", left == right)
        if degree < nullity:
            check("unsaturated", left == 0)
    check("every degree", {d for d, _ in active} == set(range(nullity, n+1, 2)))
    if nullity:
        check("saturation", original((1 << nullity)-1) != 0 and original(0) == 0)
        check("contact with kernel", (nullity+2, 2) in active)
    if mixed:
        check("odd shuffle", crossing > 0)
    if not mixed and nullity and S.rank() < n:
        # Two kernel rows taken by a hard pair would leave unsaturated
        # zero components. At least one nonzero hard pair survives above.
        check("kernel pair killed", retained(((1 << nullity)-1) ^ 3) == 0)


def scalar():
    """Exact points on the unit circle, represented over rational pairs."""
    for a, b, c in [(1, 0, 1), (-1, 0, 1), (0, 1, 1), (3, 4, 5),
                    (-3, 4, 5), (7, -24, 25), (15, 8, 17)]:
        x, y = Fraction(a, c), Fraction(b, c)
        d2 = (1-x)/2
        for ell, r in product((1, 2, 3, 5, 12), (1, 2, 4)):
            re, im = Fraction(1), Fraction(0)
            u, v = Fraction(0), Fraction(0)
            for _ in range(ell):
                u, v = u+re/ell, v+im/ell
                re, im = x*re-y*im, y*re+x*im
            re, im = Fraction(1), Fraction(0)
            for _ in range(r):
                re, im = u*re-v*im, v*re+u*im
            norm2 = re*re+im*im
            check("Fejer", norm2 <= 1 and (ell*ell*d2)**r*norm2 <= 1)
            diff2 = (1-re*re+im*im)**2+(2*re*im)**2
            check("polynomial contact bound", diff2 <= (2*r*(ell-1))**2*d2)


if __name__ == "__main__":
    unit, low, high, end = (1, 0, 1), (7, 24, 25), (-3, 4, 5), (-1, 0, 1)
    fixture((low, high), 1, 1, sp.Rational(3, 5), True)
    fixture((unit, end), 3, 2, sp.Rational(1, 2), False)
    fixture((unit, low, high), 3, 2, sp.Rational(3, 5), True)
    fixture((unit, low, high), 4, 3, sp.Rational(1), False)
    fixture((low, high), 2, 3, sp.Rational(0), False)
    scalar()
    print(dict(counts))
    print("passed", sum(counts.values()))

