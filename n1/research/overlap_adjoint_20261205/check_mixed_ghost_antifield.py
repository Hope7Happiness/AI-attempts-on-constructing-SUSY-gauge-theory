"""Exact even-antifield, transported odd moment and ordered Majorana contact tests."""

from itertools import product
from pathlib import Path
from runpy import run_path

import sympy as sp


def check_even_hessian():
    # The antifields conjugate to odd gluinos are commuting coordinates.
    coordinates = sp.Matrix(sp.symbols("a:4", commutative=True))
    coefficient = sp.Matrix(4, 4, lambda i, j: (i + 1)**2 + 3*j)
    action = (coordinates.T*coefficient*coordinates)[0]/2
    assert sp.hessian(action, coordinates) == (coefficient + coefficient.T)/2


def check_transport():
    x = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    t = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    # One temporal seam crossing on each of the two length-two paths.
    path1, path2 = -x*t, -t*x
    assert path1 != path2
    forward = (path1 + path2)/2
    reverse = (-t.T*x.T - x.T*t.T)/2
    assert reverse == forward.T
    spin1 = sp.eye(4) + sp.eye(4)[:, 0]*sp.eye(4)[:, 1].T
    spin2 = sp.diag(1, 2, 3, 4)
    color1, color2 = path1, x
    kernel = sp.kronecker_product(spin1, color1) + sp.kronecker_product(spin2, color2)

    def contracted(block, transport):
        return sp.Matrix(4, 4, lambda i, j: sp.trace(block[3*i:3*i+3, 3*j:3*j+3]*transport.T))

    read = contracted(kernel, forward)
    read_reverse = contracted(kernel.T, reverse)
    assert read_reverse == read.T
    # p4=pi, N=4, offsets with temporal entries +/-1.
    moment = sp.I*sp.sin(sp.pi/4)*(read - read_reverse)
    assert moment.T == -moment and moment != sp.zeros(4)
    same_order = contracted(kernel, path1) - contracted(kernel.T, path2.T)
    assert same_order + same_order.T != sp.zeros(4)
    gx, gy = sp.kronecker_product(sp.eye(4), x), sp.kronecker_product(sp.eye(4), t)
    assert contracted(gx*kernel*gy.T, x*forward*t.T) == read


def check_spin(gamma, chir, charge):
    eye, ci = sp.eye(4), charge.inv()
    for i, j in product((0, 1), (2, 3)):
        v = [(eye[:, i].T*charge*g*eye[:, j])[0] for g in gamma]
        slash = sum((a*g for a, g in zip(v, gamma)), sp.zeros(4))
        for mu, g in enumerate(gamma):
            # The original minus in the reading is included, the final C is omitted.
            reading = slash*g*ci
            scalar = v[mu]*ci
            bivector = (slash*g - g*slash)*ci/2
            assert reading == scalar + bivector
            assert scalar.T == -scalar and bivector.T == bivector
            for sign in (1, -1):
                proj = (eye + sign*chir)/2
                assert proj*reading*proj.T == proj*(scalar + bivector)*proj.T
                if (i, j, mu) == (0, 2, 3):
                    k = 0 if sign == 1 else 2
                    assert 3*sp.pi*sp.I*proj*reading*proj.T == -6*sp.pi*sp.I*eye[:, k]*eye[:, k].T
                    assert scalar == sp.zeros(4)


def check_subtraction(gamma, chir, charge):
    """One-axis half-overlap toron fibres; the other three shifts equal identity."""
    read_gaussian = run_path(str(Path(__file__).with_name("check_chiral_ghost_link_square.py")))["gaussian_reading"]
    eye = sp.eye(12)
    charge12 = sp.kronecker_product(charge, sp.eye(3))
    chir12 = sp.kronecker_product(chir, sp.eye(3))
    # Adjoint of the rational fundamental toron (3 - 4i sigma3)/5.
    toron = sp.Matrix([[-7, -24, 0], [24, -7, 0], [0, 0, 25]])/25
    assert toron*toron.T == sp.eye(3) and toron.det() == 1
    xi, eta = sp.eye(4)[:, 0], sp.eye(4)[:, 2]
    v = [(xi.T*charge*g*eta)[0] for g in gamma]
    slash = sum((a*g for a, g in zip(v, gamma)), sp.zeros(4))
    slash12 = sp.kronecker_product(slash, sp.eye(3))
    checked = 0
    for holonomy, phase in product((toron, toron.T), (1, -1)):
        shift = phase*holonomy
        central = (shift - shift.T)/2
        cosine = (shift + shift.T)/2
        # For one nontrivial shift the donor Wilson polar denominator is one.
        fine = (eye - sp.kronecker_product(sp.eye(4), cosine)
                + sp.kronecker_product(gamma[0], central))/2
        quadratic = charge12*fine
        assert quadratic.T == -quadratic
        assert chir12*fine + fine*chir12 == 2*fine*chir12*fine
        # All transverse clover factors in (2) equal one. A includes +4v.grad.
        coeff = sum((gamma[0]*g*slash*g for g in gamma[1:]), sp.zeros(4))
        a = sp.kronecker_product(coeff + 4*v[0]*sp.eye(4), central)
        assert a == sp.kronecker_product(slash*gamma[0], central)
        assert a*chir12 == chir12*a and a*fine != fine*a
        before = a - 2*slash12*fine
        after = a*(eye - fine) - 2*slash12*fine
        read = read_gaussian(quadratic)
        vacuum = read()
        raw = sp.Matrix(12, 12, lambda i, j: read(eye.row(i), eye.row(j)))
        if phase == 1:
            assert 12 - fine.rank() == 4 and vacuum == 0
            assert read(*(eye.row(3*j + 2) for j in range(4))) != 0
        else:
            assert fine.rank() == 12 and vacuum != 0
        assert raw*fine.T == -vacuum*charge12.inv()
        assert -after*raw*fine.T == vacuum*after*charge12.inv()
        for sign in (1, -1):
            projection = (eye + sign*chir12)/2
            expected = vacuum*projection*a*charge12.inv()*projection.T
            assert -projection*before*raw*projection.T == expected
            assert -projection*after*raw*projection.T == sp.zeros(12)
            if phase == -1:
                assert expected != sp.zeros(12)
            checked += 1
    return checked


if __name__ == "__main__":
    gamma, chir, charge = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
    check_even_hessian()
    check_transport()
    check_spin(gamma, chir, charge)
    count = check_subtraction(gamma, chir, charge)
    print("Verified even Hessian symmetry, reciprocal adjoint transport, odd sine, and both pre-C Weyl witnesses.")
    print(f"Verified {count} projected toron contacts from undivided integrals, including four zero modes.")
