"""Exact full-field cofactor identities and a neutral matrix-law control.

This checks finite algebra. It does not evaluate the physical Haar integral.
"""

from fractions import Fraction
from itertools import combinations, product
from math import prod

import sympy as sp


counts = {"quartet_identity": 0, "literal_spin": 0,
          "full_sources": 0, "conditional_response": 0,
          "null_fiber_cauchy": 0}


def check(test, group):
    if not bool(test):
        raise AssertionError((group, counts[group]))
    counts[group] += 1


def coefficients(values):
    result = [Fraction(1)]
    for v in values:
        updated = [Fraction(0)] * (len(result) + 1)
        for j, c in enumerate(result):
            updated[j] += c * v
            updated[j + 1] += c * (1 - v)
        result = updated
    return result


def evaluate(coefficients_, x):
    return sum(c * x**j for j, c in enumerate(coefficients_))


for n in range(1, 5):
    for values in product((Fraction(0), Fraction(1, 5),
                           Fraction(1, 2), Fraction(1)), repeat=n):
        cs = coefficients(values)
        derivative = [j * c for j, c in enumerate(cs)][1:]
        second = [j * (j - 1) * c for j, c in enumerate(cs)][2:]
        for x in (Fraction(1, 19), Fraction(1, 3), Fraction(1)):
            p = evaluate(cs, x)
            dp = evaluate(derivative, x)
            ddp = evaluate(second, x)
            repeated = p * sum((1-v)**2 / (v+x*(1-v))**2
                               for v in values)
            check(dp*dp/p == ddp + repeated, "quartet_identity")
            check(cs[1]*cs[1]/p <= ddp + repeated,
                  "quartet_identity")
            check(p == prod(v+x*(1-v) for v in values),
                  "quartet_identity")
        if cs[0]:
            p4 = cs[2] if n >= 2 else Fraction(0)
            repeated0 = sum((1-v)**2/v * prod(
                w for j, w in enumerate(values) if j != i)
                for i, v in enumerate(values))
            check(cs[1]**2/cs[0] == 2*p4+repeated0,
                  "quartet_identity")

# Vacuum-null fine endpoints stay inside a vacuum-positive shared fiber.
# No positive-mass summand is suppressed before applying Cauchy--Schwarz.
spectra = [(Fraction(0), Fraction(0)),
           (Fraction(0), Fraction(1, 3)),
           (Fraction(1, 3), Fraction(1, 2)),
           (Fraction(1), Fraction(1))]
for first, second in product(spectra, repeat=2):
    polys = [coefficients(first), coefficients(second)]
    readings = [Fraction(-2, 3), Fraction(5, 7)]
    z0 = sum(cs[0] for cs in polys)/2
    if not z0:
        continue
    h0 = sum(cs[0]*f for cs, f in zip(polys, readings))/(2*z0)
    for x0 in (Fraction(1, 23), Fraction(1, 5), Fraction(1)):
        px = [evaluate(cs, x0) for cs in polys]
        dp = [cs[1]+2*x0*cs[2] for cs in polys]
        z = sum(px)/2
        a = sum(p*(f-h0) for p, f in zip(dp, readings))/2
        rhs = sum(p*p/w*(f-h0)**2
                  for p, w, f in zip(dp, px, readings))/2
        check(a*a/z <= rhs, "null_fiber_cauchy")
        exact_repeated = [w*sum((1-v)**2/(v+x0*(1-v))**2 for v in vs)
                          for w, vs in zip(px, (first, second))]
        expanded = sum((2*cs[2]+rr)*(f-h0)**2
                       for cs, rr, f in zip(polys, exact_repeated, readings))/2
        check(rhs == expanded, "null_fiber_cauchy")


def pfaffian(matrix):
    """Independent complete recursive pairing, without determinant roots."""
    if matrix.rows == 0:
        return sp.Integer(1)
    result = sp.Integer(0)
    for j in range(1, matrix.rows):
        if matrix[0, j] == 0:
            continue
        remaining = [k for k in range(1, matrix.rows) if k != j]
        result += (-1)**(j+1) * matrix[0, j] * pfaffian(
            matrix.extract(remaining, remaining))
    return result


e = sp.Matrix([[0, 1], [-1, 0]])
spinJ4 = sp.diag(e, e)
chir4 = sp.diag(1, 1, -1, -1)
gamma4 = sp.BlockMatrix([[sp.zeros(2), sp.eye(2)],
                         [sp.eye(2), sp.zeros(2)]]).as_explicit()
C4 = -spinJ4 * chir4
C = sp.diag(C4, C4)
chir = sp.diag(chir4, chir4)
spinJ = sp.diag(spinJ4, spinJ4)
y, m = sp.symbols("y m", real=True)
x = sp.symbols("x", positive=True)
spin0 = (y*y*sp.eye(4)+y*gamma4*chir4)/(1+y*y)
spin1 = (4*y*y*sp.eye(4)+2*y*gamma4*chir4)/(1+4*y*y)
full = [sp.diag(spin0, sp.eye(4)),
        sp.diag(spin1, (sp.eye(4)+gamma4*chir4)/2)]
expected = [(y*y+m*m)/(1+y*y),
            (4*y*y+m*m)*(1+m*m)/(2*(1+4*y*y))]
expected_reading = [sp.Rational(1, 2), (3+m)/(5+2*m+m*m)]


def zero_matrix(matrix):
    return all(sp.cancel(value) == 0 for value in matrix)


check(pfaffian(C) == 1, "literal_spin")
for D, mass_poly, reading in zip(full, expected, expected_reading):
    check(zero_matrix(D+D.T-2*D.T*D), "literal_spin")
    check(zero_matrix(D.T-chir*D*chir), "literal_spin")
    check(zero_matrix(D*spinJ-spinJ*D.conjugate()), "literal_spin")
    check(zero_matrix(D.T*C-C*D), "literal_spin")
    check(sp.trace(chir*(sp.eye(8)-D)) == 0, "literal_spin")
    H = chir*(2*D-sp.eye(8))
    check(zero_matrix(H.T-H), "literal_spin")
    check(zero_matrix(H*H-sp.eye(8)), "literal_spin")
    check(D.subs(y, 0).nullspace().__len__() == 4, "literal_spin")
    Dm = m*sp.eye(8)+(1-m)*D
    check(sp.cancel(pfaffian(C*Dm)-mass_poly) == 0, "literal_spin")
    actual_reading = ((Dm+sp.eye(8)).inv()*C.inv())[4, 5]
    check(sp.cancel(actual_reading-reading) == 0, "literal_spin")
    # Every original source degree is checked at each complete endpoint.
    for value in (sp.Rational(0), sp.Rational(1, 7),
                  sp.Rational(1, 2), sp.Rational(1)):
        A = C*D.subs(y, value)
        all_sources = []
        for degree in range(0, 9, 2):
            for kept_sources in combinations(range(8), degree):
                integrated = [j for j in range(8) if j not in kept_sources]
                coefficient = pfaffian(A.extract(integrated, integrated))
                # The Grassmann shuffle can change only the overall sign.
                check(abs(coefficient) <= 1, "full_sources")
                all_sources.append(coefficient)
        check(len(all_sources) == 128, "full_sources")
        if value == 0:
            check(pfaffian(A) == 0 and
                  pfaffian(A.extract(range(4, 8), range(4, 8))) != 0,
                  "full_sources")
        else:
            check(pfaffian(A) >= 2*value*value/5, "full_sources")

# All zero-mode multiplicities in the same complete quartet algebra.
for zeros in range(1, 5):
    vs = [sp.Integer(0)]*zeros+[sp.Rational(1, 3), sp.Integer(1)]
    px = prod(v+x*(1-v) for v in vs)
    repeated = sp.cancel(px*sum((1-v)**2/(v+x*(1-v))**2 for v in vs))
    if zeros == 1:
        check(sp.limit(x*repeated, x, 0) == sp.expand(px).coeff(x, 1),
              "quartet_identity")
    elif zeros == 2:
        check(sp.limit(repeated, x, 0) == 2*sp.expand(px).coeff(x, 2),
              "quartet_identity")
    else:
        check(sp.limit(repeated, x, 0) == 0, "quartet_identity")

# Independent conditional means from the complete mass polynomials.
cs = [[sp.expand(p).coeff(m, 2*j) for j in range(3)] for p in expected]
f = [r.subs(m, 0) for r in expected_reading]
zs = [sp.factor(sum(c[j] for c in cs)/2) for j in range(3)]
ass = [sp.factor(sum(c[j]*fi for c, fi in zip(cs, f))/2)
       for j in range(3)]
bs = [sp.factor(sum(c[j]*fi*fi for c, fi in zip(cs, f))/2)
      for j in range(3)]
h0, h1 = sp.factor(ass[0]/zs[0]), sp.factor(ass[1]/zs[1])
expected_I = ((y*y+1)*(4*y*y-3)**2*(4*y*y+1)
              /(21600*y*y*(2*y*y+1)**3))
check(sp.factor(zs[1]**2*(h1-h0)**2/zs[0]-expected_I) == 0,
      "conditional_response")
check(sp.limit(y*y*expected_I, y, 0) == sp.Rational(1, 2400),
      "conditional_response")
for j in range(1, 33):
    value = sp.Rational(j, 64)
    check(expected_I.subs(y, value) >= 1/(18225*value*value),
          "conditional_response")
z = sum(x**j*zs[j] for j in range(3))
a = sum(x**j*ass[j] for j in range(3))
b = sum(x**j*bs[j] for j in range(3))
ds = [bs[j]-2*h0*ass[j]+zs[j]*h0*h0 for j in range(3)]
loss = sp.factor((a-z*h0)**2/z)
check(sp.factor(b-a*a/z-sum(x**j*ds[j] for j in range(3))+loss) == 0,
      "conditional_response")
check(sp.factor(loss/x**2-(ass[1]-zs[1]*h0+x*(ass[2]-zs[2]*h0))**2/z) == 0,
      "conditional_response")
t = sp.symbols("t", nonnegative=True)
scaled_integrand = sp.factor(loss.subs(y, sp.sqrt(x)*t)/x)
check(sp.factor(sp.limit(scaled_integrand, x, 0)-1/(1200*(2*t*t+1))) == 0,
      "conditional_response")
check(sp.integrate(1/(1200*(2*t*t+1)), (t, 0, sp.oo))
      == sp.pi/(2400*sp.sqrt(2)), "conditional_response")
expected_P = [(6-sp.pi-sp.atan(2))/8,
              (2+sp.pi)/8, sp.atan(2)/8]
for j in range(3):
    check(sp.simplify(sp.integrate(zs[j], (y, 0, 1))-expected_P[j]) == 0,
          "conditional_response")
check(sum(expected_P) == 1, "conditional_response")
check(sp.integrate(y**(-sp.Rational(2, 5)), (y, 0, 1)) == sp.Rational(5, 3),
      "full_sources")
check(8*156**2 == 194688, "conditional_response")

for group, number in counts.items():
    print(group, number)
print("total", sum(counts.values()), "exact assertions")
