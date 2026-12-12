"""Exact Fourier determinants and the second-order temporal unfolding."""

from fractions import Fraction
from itertools import product


def det_squared(p1, p2, p3, temporal):
    previous = (1, 0)
    current = (p3, temporal - 4)
    transverse = p1*p1 + p2*p2
    diagonals = [(-p3, temporal - 4), (p3, temporal), (-p3, temporal),
                 (p3, temporal + 4), (-p3, temporal + 4)]
    for (real, imag), hop in zip(diagonals, [transverse, 3, transverse, 3, transverse]):
        # Leading determinants of a tridiagonal matrix, stored in Z[i].
        next_real = real*current[0] - imag*current[1] - hop*previous[0]
        next_imag = imag*current[0] + real*current[1] - hop*previous[1]
        previous, current = current, (next_real, next_imag)
    return current[0]**2 + current[1]**2


def temporal_resolvent(temporal, wave):
    return sum(Fraction(w, (w-1)*(w-3)) for w in (temporal-wave, temporal+wave))


if __name__ == "__main__":
    momenta = [p for p in product(range(-6, 7, 2), range(-6, 7, 2),
                                  range(-6, 7, 2), range(-7, 8, 2))
               if sum(v*v for v in p) <= 49]
    zeros = [p for p in momenta if det_squared(*p) == 0]
    assert len(momenta) == 816
    assert zeros == [(0, 0, 0, p) for p in (-3, -1, 1, 3)]
    assert min(det_squared(*p) for p in momenta if p not in zeros) == 1684**2
    first, third = (temporal_resolvent(p, 8) for p in (1, 3))
    assert first == Fraction(1, 10) and third == Fraction(1, 30)
    assert (first - third)/2 == Fraction(1, 30)
    assert (temporal_resolvent(1, 16)-temporal_resolvent(3, 16))/2 == Fraction(1, 126)
    shifts = []
    for temporal in (1, 3):
        squared = Fraction(3, temporal**2)
        shifts.append(temporal**3*squared*(1-squared+squared**2)/6)
    assert shifts == [Fraction(7, 2), Fraction(7, 6)]
    spatial_shift = (shifts[1]-shifts[0]) / (2-Fraction(2, 3))
    assert spatial_shift == Fraction(-7, 4) and 2*spatial_shift+shifts[0] == 0
    print("PASS: 816 exact Fourier determinants, Hessian coefficients 1/30 and 1/126,"
          " spatial shift -7/4 and zero quadratic temporal shift")
