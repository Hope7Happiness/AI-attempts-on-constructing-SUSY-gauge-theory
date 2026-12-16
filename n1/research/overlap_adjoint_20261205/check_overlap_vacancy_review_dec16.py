"""Mean-square predictor budgets, including mixtures and non-diagonal predictors."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt, prod

# Four quartets. On quartet i the two-by-two circle block is duplicated.
# It has rows (q_i^2,q_i), (-q_i,q_i^2), divided by 1+q_i^2.
# Predictor rows (1,-r_i),(r_i,1) on each block, plus off-diagonal
# s_i times the identity from block i to i+1 cyclically.
def row(q, r, s):
    ell2 = 1 + r*r + s*s
    vac = q*q/(1+q*q)
    h = ((1-r*q)**2+s*s*q*q)/(1+q*q)
    # Independent matrix evaluation for the diagonal block of 1 - BA.
    diag = 1-(q*q+r*q)/(1+q*q)
    off = -(q-r*q*q)/(1+q*q)
    assert diag*diag + off*off + s*s*vac == h
    return vac, h, ell2


def history(qs, rfactor, s):
    entries = [row(q, rfactor/q if q else Q(0), s) for q in qs]
    return (prod(v for v, _, _ in entries), sum(h for _, h, _ in entries),
            sum(l for _, _, l in entries)/4)


def check(vac, d, ell2, power):
    if d >= 1:
        return 0
    # Exact lower rounding of sqrt(d) followed by an upper rational bound
    # on exp(-2 sqrt(d)). Both substitutions increase the right side.
    scale = 10**15
    a = Q(isqrt((d.numerator*scale**2)//d.denominator), scale)
    assert a*a <= d < (a+Q(1,scale))**2
    polynomial = sum((2*a)**j/factorial(j) for j in range(12))
    assert vac * ell2**4 * polynomial >= (1-a)**power
    return 1


def main():
    qlist = [(Q(0), Q(1), Q(2), Q(3)), (Q(1,50), Q(1), Q(5), Q(10)),
             (Q(1,2), Q(2,3), Q(7,3), Q(8)), (Q(1),)*4, (Q(8),)*4]
    cases = [history(*args) for args in product(
        qlist, [Q(0), Q(1,3), Q(9,10), Q(1), Q(6,5)], [Q(0), Q(1,8), Q(1)])]
    single = sum(check(*case, 2) for case in cases)
    mixed = saturated = 0
    for a, b in product(cases, repeat=2):
        if a[2] == b[2]:
            continue
        values = [(x+6*y)/7 for x, y in zip(a,b)]
        count = check(*values, 5)
        mixed += count
        saturated += count * int(not a[0] or not b[0])
    assert single and mixed and saturated
    print(f"PASS {single} fixed budgets, {mixed} unequal budgets, "
          f"{saturated} mixtures including a vanishing vacuum")


if __name__ == '__main__':
    main()
