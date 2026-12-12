"""Exact second jets of four-leaf ghost variations and the Wilson polar factor."""

from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


GAMMA, _, CHARGE = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
PAULI = (sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))
GEN = tuple(-sp.I * matrix / 2 for matrix in PAULI)
ZERO, UNIT = sp.zeros(2), sp.eye(2)
ORIGIN = (0, 0, 0, 0)
STEP = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
# A_mu(x) is affine; the adjoint field is quadratic and varies in all directions.
CONNECTION = (GEN[0], GEN[1], GEN[2], GEN[0] - GEN[1])
D_CONNECTION = tuple(tuple((1 + (i+j) % 3)*GEN[(i+2*j) % 3] for j in range(4)) for i in range(4))
FIELD = GEN[0] + 2*GEN[1] - GEN[2]
D_FIELD = tuple((i+1)*GEN[(i+1) % 3] for i in range(4))
DD_FIELD = tuple(tuple((1 + i*j)*GEN[(i+j) % 3] for j in range(4)) for i in range(4))


def comm(a, b):
    return a*b-b*a


def triple_add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def triple_scale(a, coefficient):
    return tuple(coefficient*x for x in a)


def triple_product(a, b):
    return tuple(sum((a[j]*b[n-j] for j in range(n+1)), ZERO).applyfunc(sp.expand) for n in range(3))


def triple_adjoint(a):
    return tuple(x.H for x in a)


def adjacent(site, step):
    axis, sign = abs(step)-1, 1 if step > 0 else -1
    return tuple(x+sign*offset for x, offset in zip(site, STEP[axis]))


@cache
def edge(site, step):
    """Transport from the adjacent fiber back to the current site."""
    i, s = abs(step)-1, 1 if step > 0 else -1
    A = CONNECTION[i]
    linear = sum((site[j]*D_CONNECTION[j][i] for j in range(4)), ZERO)
    return (UNIT, s*A, s*linear + (D_CONNECTION[i][i]+A*A)/2)


@cache
def field(site):
    return (FIELD, sum((site[i]*D_FIELD[i] for i in range(4)), ZERO),
            sum((site[i]*site[j]*DD_FIELD[i][j]/2 for i,j in product(range(4), repeat=2)), ZERO))


def coefficients(matrix):
    return tuple(sp.expand(-2*(t*matrix).trace()) for t in GEN)


def clover_tangent(rho, sigma, direction):
    """Positive and inverse edge tangents, including both endpoint gluinos."""
    total = (ZERO, ZERO, ZERO)
    for p, q in ((rho, sigma), (sigma, -rho), (-rho, -sigma), (-sigma, rho)):
        site = ORIGIN
        hol, variation = (UNIT, ZERO, ZERO), (ZERO, ZERO, ZERO)
        for step in (p, q, -p, -q):
            end = adjacent(site, step)
            U = edge(site, step)
            dU = (ZERO, ZERO, ZERO)
            if abs(step) == direction:
                s = 1 if step > 0 else -1
                dU = triple_scale(triple_add(triple_product(field(site), U),
                                             triple_product(U, field(end))), sp.Rational(s, 2))
            variation = triple_add(triple_product(variation, U), triple_product(hol, dU))
            hol = triple_product(hol, U)
            site = end
        assert site == ORIGIN
        # The varied field is su(2)-valued, so the inverse leaf varies by the adjoint.
        total = triple_add(total, triple_add(variation, triple_scale(triple_adjoint(variation), -1)))
    return triple_scale(total, sp.Rational(1, 8))


def check_clover():
    first = tuple(D_FIELD[i]+comm(CONNECTION[i], FIELD) for i in range(4))
    tangents = {}
    for rho, sigma in combinations(range(4), 2):
        for k in range(4):
            raw = clover_tangent(rho+1, sigma+1, k+1)
            expected = int(k == sigma)*first[rho] - int(k == rho)*first[sigma]
            assert raw[0] == raw[2] == ZERO and (raw[1]-expected).applyfunc(sp.expand) == ZERO
            tangents[rho,sigma,k] = coefficients(raw[1])
    axes = sp.eye(4)
    for plus, minus in product((0,1), (2,3)):
        xi, eta = axes[:,plus], axes[:,minus]
        v = [(xi.T*CHARGE*g*eta)[0] for g in GAMMA]
        slash_v = sum((x*g for x,g in zip(v, GAMMA)), sp.zeros(4))
        for color in range(3):
            bracket = sp.zeros(4)
            for (rho,sigma,k), clr in tangents.items():
                # Transpose the first gluino's spin coefficient only, in the donor convention.
                spin = eta*(xi.T*CHARGE*GAMMA[k]) + xi*(eta.T*CHARGE*GAMMA[k])
                bracket += 2*clr[color]*GAMMA[rho]*GAMMA[sigma]*spin
            translation = 4*sum(v[i]*coefficients(first[i])[color] for i in range(4))
            slash_f = sum((coefficients(first[i])[color]*GAMMA[i] for i in range(4)), sp.zeros(4))
            assert bracket+translation*axes == slash_v*slash_f


@cache
def path_source(site, path):
    hol = (UNIT, ZERO, ZERO)
    for step in path:
        hol = triple_product(hol, edge(site, step))
        site = adjacent(site, step)
    transported = triple_product(triple_product(hol, field(site)), triple_adjoint(hol))
    return tuple(coefficients(m) for m in transported)


def wilson_stencil(adjoint):
    eye = sp.eye(4)
    result = [((), 3*eye)]
    for i, gamma in enumerate(GAMMA):
        for sign in (-1,1):
            result.append(((sign*(i+1),), (-eye+(-1 if adjoint else 1)*sign*gamma)/2))
    return result


def apply_stencil(stencil, site):
    result = [[sp.zeros(4) for color in range(3)] for order in range(3)]
    for path, spin in stencil:
        value = path_source(site, path)
        for order in range(3):
            for color in range(3):
                if value[order][color]:
                    result[order][color] += value[order][color]*spin
    return result


def check_polar():
    # Use actual short link paths for W and T=W^*W-1, including every mixed second derivative.
    eye = sp.eye(4)
    wilson = wilson_stencil(False)
    T = [(left+right, m*n) for left,m in wilson_stencil(True) for right,n in wilson] + [((),-eye)]
    T0 = apply_stencil(T, ORIGIN)
    assert all(m == sp.zeros(4) for row in T0[:2] for m in row)
    for i in range(4):
        for s in (-1,1):
            assert apply_stencil(T, adjacent(ORIGIN,s*(i+1))) == T0
    # Thus W*T=-T and T*T=0 through degree two; the zeroth stencil of W is -1.
    W0 = apply_stencil(wilson, ORIGIN)
    first = [D_FIELD[i]+comm(CONNECTION[i],FIELD) for i in range(4)]
    second = [[DD_FIELD[i][j] + comm(D_CONNECTION[i][j],FIELD)
               + comm(CONNECTION[j],D_FIELD[i]) + comm(CONNECTION[i],D_FIELD[j])
               + comm(CONNECTION[i],comm(CONNECTION[j],FIELD))
               for j in range(4)] for i in range(4)]
    curvatures = []
    for i, j in combinations(range(4), 2):
        curvature = D_CONNECTION[i][j] - D_CONNECTION[j][i] + comm(CONNECTION[i], CONNECTION[j])
        on_field = comm(curvature, FIELD).applyfunc(sp.expand)
        assert (second[i][j]-second[j][i]-on_field).applyfunc(sp.expand) == ZERO
        curvatures.append(on_field)
    assert any(m != ZERO for m in curvatures)
    for c in range(3):
        L = sum((coefficients(first[i])[c]*GAMMA[i] for i in range(4)), sp.zeros(4))
        L2 = sum((coefficients(second[i][j])[c]*GAMMA[i]*GAMMA[j]
                  for i,j in product(range(4),repeat=2)), sp.zeros(4))
        assert coefficients(FIELD)[c]*eye+W0[0][c] == sp.zeros(4)
        assert W0[1][c] == L
        assert W0[2][c]+T0[2][c]/2 == -L2/2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_clover()
    check_polar()
    print("Verified all 24 clover tangent jets and 12 mixed Weyl/color spin matrices.")
    print("Verified second-order Wilson polar jets on a varying noncommuting connection and quadratic adjoint field.")
