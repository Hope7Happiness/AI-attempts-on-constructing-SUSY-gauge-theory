"""Exact algebra checks; not an interacting gauge-law verification.
Run: python3 -I -B check_wilson_signed_source_moments_dec12.py
"""
from collections import Counter
from itertools import combinations
import json
import sympy as s

counts = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def pf(matrix):
    """Exact elimination, independent of the source's first-row recursion."""
    a = s.MutableDenseMatrix(matrix)
    if a.rows % 2:
        return s.Integer(0)
    answer = s.Integer(1)
    for i in range(0, a.rows, 2):
        j = next((j for j in range(i+1, a.rows) if a[i, j]), None)
        if j is None:
            return s.Integer(0)
        if j != i+1:
            a.row_swap(i+1, j)
            a.col_swap(i+1, j)
            answer = -answer
        pivot = a[i, i+1]
        answer *= pivot
        for j in range(i+2, a.rows):
            for k in range(j+1, a.rows):
                a[j, k] -= (a[i, j]*a[i+1, k]-a[i, k]*a[i+1, j])/pivot
                a[k, j] = -a[j, k]
    return s.cancel(answer)


eps = s.Matrix([[0, 1], [-1, 0]])
charge4 = s.BlockMatrix([[s.zeros(2), eps], [eps, s.zeros(2)]]).as_explicit()
gamma0 = s.diag(1, 1, -1, -1)
base8 = s.BlockMatrix([[s.Rational(3, 2)*s.eye(4), gamma0],
                      [-gamma0, 2*s.eye(4)]]).as_explicit()


def ordered_cofactors(colors, all_subsets):
    charge = s.kronecker_product(s.diag(charge4, charge4), s.eye(colors))
    lifted = s.kronecker_product(base8, s.eye(colors))
    lowering = s.diag(*([1]*(4*colors)+[0]*(4*colors)))
    n = lifted.rows
    lifted_inverse = lifted.inv()
    lifted_pf = pf(-charge*lifted)
    check("charge unitary", charge.H*charge == s.eye(n))
    check("lift accretivity", ((lifted+lifted.H)/2-s.eye(n)).is_positive_semidefinite)
    check("lift inverse norm", (s.eye(n)-lifted_inverse.H*lifted_inverse).is_positive_semidefinite)
    for q in (s.Rational(1, 4), s.Rational(1, 2), s.Integer(1)):
        for h in (0, q, 2*q):
            target = lifted-h*lowering
            skew = -charge*target
            target_pf = pf(skew)
            check("full skew", skew == -skew.T)
            check("Pfaffian determinant", target_pf**2 == target.det())
            check("vacuum domination", abs(target_pf/lifted_pf) <= 1)
            covariance = (charge*target).inv() if target_pf else None
            for degree in range(0, n+1, 2):
                k = degree//2
                if all_subsets:
                    selections = combinations(range(n), degree)
                else:
                    selections = {tuple(range(degree)), tuple(range(n-degree, n))}
                for rows in selections:
                    rest = [i for i in range(n) if i not in rows]
                    coefficient = (-1)**sum(i-j for j, i in enumerate(rows))*pf(skew.extract(rest, rest))
                    # A stronger rational bound suffices on this fixture:
                    # 5^k < (3+2 sqrt(2))^k for positive k.
                    check("improved full cofactor", (coefficient/lifted_pf)**2 <= 5**k/q**k)
                    if covariance is not None:
                        check("ordered Wick", coefficient == target_pf*pf(covariance.extract(rows, rows)))
                    elif degree < 4*colors:
                        check("below corank", coefficient == 0)
                    elif rows == tuple(range(4*colors)):
                        check("saturated singular source", coefficient != 0)
                    if h == 0:
                        check("good event Gram bound", abs(coefficient/lifted_pf) <= 1)


def scalar_constants():
    z, a, t = s.symbols("z a t", real=True)
    shear = s.Matrix([[1, 2], [0, 1]])
    check("sharp shear characteristic", s.expand((z*s.eye(2)-shear.T*shear).det()) == z*z-6*z+1)
    check("sharp shear root", s.expand((3+2*s.sqrt(2))**2-6*(3+2*s.sqrt(2))+1) == 0)
    check("rational finite bound", 5 < 3+2*s.sqrt(2))
    maximum = s.Rational(27, 2**20)*a**4
    gap = (64*t-3*a)**2*(4096*t*t+128*a*t+3*a*a)/2**20
    check("global quartic maximum", s.expand(maximum-a*t**3+16*t**4-gap) == 0)
    check("quartic maximizing point", s.expand((a*t**3-16*t**4).subs(t, 3*a/64)-maximum) == 0)
    for n in (2, 4, 6, 8, 10, 12):
        squared_l2 = n**4*s.Rational(1, n**5)
        check("physical row l2", squared_l2 == s.Rational(1, n))
        check("physical row l4over3", n**12*s.Rational(1, n**10) == n*n)
        for k in range(1, 7):
            check("physical source degree", squared_l2**k == s.Rational(1, n**k))


if __name__ == "__main__":
    ordered_cofactors(1, True)
    ordered_cofactors(3, False)
    scalar_constants()
    print(json.dumps({"checks": dict(sorted(counts.items())),
                      "total": sum(counts.values()),
                      "scope": "Finite cofactors, singular sources, norm constants and normalization only."},
                     indent=2))
