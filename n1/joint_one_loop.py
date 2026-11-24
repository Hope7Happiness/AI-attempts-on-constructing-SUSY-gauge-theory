"""Exact Gaussian factorization, flat holonomy determinants and heat traces."""

from itertools import combinations, product

from sympy import I, Matrix, Rational, diag, diff, eye, kronecker_product, log, pi, simplify, symbols, zeros
from sympy.physics.matrices import msigma


def check_schur(kinetic, block, precision):
    fine = kinetic + block.H * precision * block
    coarse = precision - precision * block * fine.inv() * block.H * precision
    assert coarse.inv() == precision.inv() + block * kinetic.inv() * block.H
    assert fine.det() * coarse.det() == kinetic.det() * precision.det()
    return fine, coarse


def check_two_images(gamma):
    # Exact two-image specialization of the determinant identity. The two
    # momenta are noncollinear so the two Dirac numerators do not commute.
    block = Matrix([[Rational(3, 5), Rational(4, 5)]])
    momenta = ((1, 2, 0, 0), (1, 0, 3, 0))
    scalar = diag(*(sum(k*k for k in mode) for mode in momenta))
    spin = diag(*(I*sum((k*g for k, g in zip(mode, gamma)), zeros(4))
                  for mode in momenta))
    fine_scalar, coarse_scalar = check_schur(scalar, block, 6*eye(1))
    fine_spin, coarse_spin = check_schur(spin, kronecker_product(block, eye(4)), 2*eye(4))
    assert spin.det() == scalar.det()**2
    # Squared real one-loop weight for one adjoint color. The constant
    # precision is retained on both sides of the exact Gaussian identity.
    combined = (fine_scalar.det()*coarse_scalar.det())**2 / (fine_spin.det()*coarse_spin.det())
    assert combined == Rational(6**2, 2**4)


def check_one_site(gamma):
    h = symbols("h", positive=True)
    coarse_scalar = 1 / (Rational(1, 6) + 1/h**2)
    coarse_spin = (eye(4)/2 - I*gamma[3]/h).inv()
    weight = 3*(h**2+4)/(2*(h**2+6))
    assert (coarse_scalar**2 / coarse_spin.det() - weight**2).cancel() == 0
    coarse_ratio = (weight.subs(h, 1) / weight.subs(h, 2))**2
    # The same comparison from the fine Hessians in the two charged colors.
    fine_weight_squared = (6+h**2)**2 / (2*eye(4) + I*h*gamma[3]).det()
    fine_ratio = fine_weight_squared.subs(h, 1) / fine_weight_squared.subs(h, 2)
    assert (coarse_ratio, fine_ratio, coarse_ratio*fine_ratio) == (
        Rational(625, 784), Rational(784, 625), 1)
    return coarse_ratio, fine_ratio


def check_heat_traces(gamma):
    tensor_basis = []
    for i, j in combinations(range(4), 2):
        two_form = zeros(4)
        two_form[i, j], two_form[j, i] = 1, -1
        spin_endomorphism = (gamma[i]*gamma[j] - gamma[j]*gamma[i])/2
        tensor_basis.append((two_form, spin_endomorphism))
    for (a, spin_a), (b, spin_b) in product(tensor_basis, repeat=2):
        contraction = (a.T*b).trace()
        assert (2*a*2*b).trace() == -4*contraction
        assert (spin_a*spin_b).trace() == -2*contraction
    color_basis = [eye(3)[:, i] for i in range(3)]
    adjoint = [Matrix.hstack(*(v.cross(w) for w in color_basis)) for v in color_basis]
    assert Matrix(3, 3, lambda i, j: (adjoint[i]*adjoint[j]).trace()) == -2*eye(3)
    assert all((u*(v*w+w*v)).trace() == 0 for u, v, w in product(adjoint, repeat=3))
    vector, ghost, spin = Rational(4,12)-2, Rational(1,12), Rational(4,12)-1
    combined = vector/2 - ghost - spin/4
    assert combined == -Rational(3,4)
    assert 4*(-2)*combined == 6
    return vector, ghost, spin, combined


def check_cutoff_ghost_bracket():
    basis = eye(3)
    for cutoff in (1, 3, 8):
        def bracket(left, right):
            p, u = left
            q, v = right
            value = u.cross(v) if abs(p+q) <= cutoff else zeros(3, 1)
            return p+q, value

        x, y, z = (cutoff, basis[:, 0]), (cutoff, basis[:, 1]), (-cutoff, basis[:, 0])
        terms = [bracket(bracket(u, v), w) for u, v, w in ((x, y, z), (y, z, x), (z, x, y))]
        assert terms == [(cutoff, zeros(3, 1)), (cutoff, -basis[:, 1]), (cutoff, zeros(3, 1))]


def check_canonical_running():
    adjoint_casimir = 2
    one_loop = 3*adjoint_casimir/(16*pi**2)
    two_loop = 6*adjoint_casimir**2/(16*pi**2)**2
    reciprocal, bare_constant = symbols("u K", positive=True)
    log_coefficient = two_loop/one_loop
    primitive = reciprocal - log_coefficient*log(reciprocal + log_coefficient)
    reciprocal_beta = 2*one_loop + 2*two_loop/reciprocal
    assert simplify(diff(primitive, reciprocal)*reciprocal_beta) == 2*one_loop
    assert 2*one_loop == 3/(4*pi**2)
    assert log_coefficient == 1/(4*pi**2)
    assert log_coefficient/(2*one_loop) == Rational(1, 3)
    inferred_power = 1-1/(2*one_loop*bare_constant)
    assert simplify(inferred_power - (1-4*pi**2/(3*bare_constant))) == 0


if __name__ == "__main__":
    gamma = [kronecker_product(msigma(2), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(1), eye(2)))
    check_two_images(gamma)
    print("Scalar and noncommuting two-image Dirac Schur determinants passed.")
    print("Flat one-site charged holonomies: coarse and fine ratios", check_one_site(gamma))
    print("Gauge, ghost, squared Majorana and weighted heat coefficients", check_heat_traces(gamma))
    print("Pure SU(2) one-loop beta coefficient = 6.")
    check_cutoff_ghost_bracket()
    print("Fine Fourier Jacobi defect = -T2 at the cutoff mode; 27 local anomaly traces vanish.")
    check_canonical_running()
    print("Published pure SU(2) two-loop running: reciprocal log log coefficient 1/(4 pi^2), scale exponent 1/3.")
