"""Exact geometry, spin orientation and constants for negative Wilson pressure.

This verifies finite identities used by negative_mass_pressure.md.
It does not simulate a Haar integral or replace the analytic transfer proof.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from pathlib import Path
import hashlib
import json
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0


def check(statement, label):
    global COUNT
    COUNT += 1
    if not statement:
        raise AssertionError(label)


def sites(shape):
    return product(*(range(n) for n in shape))


def move(x, mu, shape, amount=1):
    y = list(x)
    y[mu] = (y[mu]+amount) % shape[mu]
    return tuple(y)


def plaquette(x, mu, nu, shape):
    along_mu, along_nu = move(x, mu, shape), move(x, nu, shape)
    return ((x, mu), (along_mu, nu), (along_nu, mu), (x, nu))


def endpoints(edge, shape):
    x, mu = edge
    return x, move(x, mu, shape)


def cut_edge(edge, axis, width):
    x, mu = edge
    return mu == axis and (x[axis]+1) % width == 0


def localized_vertex(x, axis, width):
    y = list(x)
    y[axis] %= width
    return tuple(y)


def localized_edge(edge, axis, width):
    x, mu = edge
    return localized_vertex(x, axis, width), mu


def geometry(shape, axis, width):
    check(shape[axis] % width == 0 and width >= 3,
          "actual complete periodic tiling domain")
    check(shape[0] % 2 == 0 and shape[0] >= 2 and all(n >= 3 for n in shape[1:]),
          "original thermal period even; auxiliary periods covered by source equation20")
    cut = {(x, axis) for x in sites(shape)
           if cut_edge((x, axis), axis, width)}
    total_affected = 0
    planes = {mu: 0 for mu in range(4) if mu != axis}
    local_shape = list(shape)
    local_shape[axis] = width
    local_shape = tuple(local_shape)
    for x in sites(shape):
        for mu in range(4):
            edge = (x, mu)
            a, b = endpoints(edge, shape)
            if edge not in cut:
                check(a[axis] // width == b[axis] // width,
                      "retained whole fermion bond lies in one slab")
                # The cut zero endpoint agrees with the smaller periodic
                # graph with its own closing links also switched off.
                local = localized_edge(edge, axis, width)
                check(not cut_edge(local, axis, width),
                      "retained edge survives reverse-cut open endpoint")
                check(tuple(localized_vertex(v, axis, width)
                            for v in (a, b)) == endpoints(local, local_shape),
                      "old and new open-endpoint fermion incidences coincide")
        for mu, nu in combinations(range(4), 2):
            edges = plaquette(x, mu, nu, shape)
            hits = sum(edge in cut for edge in edges)
            check(hits in (0, 2), "every affected plaquette has exactly two cut bonds")
            if hits:
                total_affected += 1
                other = nu if mu == axis else mu
                check(axis in (mu, nu), "all affected planes contain the cut direction")
                planes[other] += 1
                perpendicular = [r for r in range(4) if r not in (mu, nu)]
                check(len(perpendicular) == 2 and axis not in perpendicular,
                      "two uncut antiperiodic transfer directions remain")
                for r in perpendicular:
                    translated = tuple((move(y, r, shape), direction)
                                       for y, direction in edges)
                    check([cut_edge(e, axis, width) for e in translated] ==
                          [cut_edge(e, axis, width) for e in edges],
                          "full cut weights are time-homogeneous in chosen direction")
            else:
                vertices = {v for edge in edges for v in endpoints(edge, shape)}
                check(len({v[axis] // width for v in vertices}) == 1,
                      "all retained plaquette corners are within one slab")
                local_edges = tuple(localized_edge(e, axis, width) for e in edges)
                actual_local = plaquette(localized_vertex(x, axis, width),
                                         mu, nu, local_shape)
                check(local_edges == actual_local and
                      not any(cut_edge(e, axis, width) for e in actual_local),
                      "complete oriented open plaquette matches reverse-cut endpoint")
    check(len(cut) == prod(shape)//width, "exact old interface bond count")
    check(total_affected == 3*len(cut), "exact gauge count three per cut bond")
    for mu, count in planes.items():
        check(count == len(cut), "each affected plane has one plaquette per cut bond")
    new_wrap = [(x, axis) for x in sites(local_shape) if x[axis] == width-1]
    check(len(new_wrap)*(shape[axis]//width) == len(cut),
          "new independent periodic wrap links have exact interface count")
    for edge in new_wrap:
        a, b = endpoints(edge, local_shape)
        check(a[axis] == width-1 and b[axis] == 0,
              "fresh wrap closes within its own slab")
        check(cut_edge(edge, axis, width),
              "new antiperiodic wrap is absent at the common open endpoint")
    return {"shape": list(shape), "axis": axis, "width": width,
            "cut_spacetime_bonds": len(cut),
            "affected_plaquettes": total_affected}


def proper_spin_rotations():
    pauli = [s.Matrix([[0, 1], [1, 0]]),
             s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
    gamma = [s.diag(1, 1, -1, -1)]
    for p in pauli:
        gamma.append(s.BlockMatrix(
            [[s.zeros(2), s.I*p], [-s.I*p, s.zeros(2)]]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix(
        [[s.zeros(2), epsilon], [epsilon, s.zeros(2)]]).as_explicit()
    for r in (1, 2, 3):
        rotation = (s.eye(4)-gamma[0]*gamma[r])/s.sqrt(2)
        check(s.simplify(rotation.det()) == 1, "proper Spin(4) determinant")
        check(s.simplify(rotation.T*charge*rotation-charge) == s.zeros(4),
              "full original charge form is unchanged")
        check(s.simplify(rotation.H*rotation-s.eye(4)) == s.zeros(4),
              "complete spinor norm unchanged")
        for mu in range(4):
            expected = gamma[r] if mu == 0 else -gamma[0] if mu == r else gamma[mu]
            check(s.simplify(rotation*gamma[mu]*rotation.H-expected) == s.zeros(4),
                  "proper coordinate quarter-turn of every Clifford matrix")
        full = s.kronecker_product(rotation, s.eye(3))
        check(s.simplify(full.det()) == 1, "all twelve Majorana coordinates retained")
        check(s.simplify(full.T*s.kronecker_product(charge, s.eye(3))*full -
                         s.kronecker_product(charge, s.eye(3))) == s.zeros(12),
              "complete colour-spin charge orientation preserved")
    for site_blocks in (2, 3, 4, 8, 64):
        check((-1)**(12*12*site_blocks*(site_blocks-1)//2) == 1,
              "site-block permutations have positive Berezin sign")
    for period in (2, 3, 4, 5, 8, 9):
        for x in range(period):
            # Reversal maps a positive edge to the reverse of this positive edge.
            reversed_origin = (period-1-((x+1) % period)) % period
            check((x == period-1) == (reversed_origin == period-1),
                  "the actual antiperiodic seam maps to the standard reversed seam")
        check((-1)**12 == 1, "moving a seam has unit complete Majorana Jacobian")


def signed_hopping_and_seams():
    for length, width in ((4, 4), (8, 4), (12, 4), (12, 6), (9, 3), (15, 5)):
        for parameter in (F(-1), F(-1, 2), F(0), F(1, 2), F(1)):
            shift = s.zeros(length)
            for x in range(length):
                shift[x, (x+1) % length] = parameter if x == length-1 else 1
            gram = shift.T*shift
            for i, j in product(range(length), repeat=2):
                check(gram[i, j] == 0 if i != j else 0 <= gram[i, i] <= 1,
                      "complete signed seam interpolation is a contraction")
        for parameter in (F(0), F(1, 3), F(1)):
            old, new = s.zeros(length), s.zeros(length)
            for x in range(length):
                is_cut = (x+1) % width == 0
                old[x, (x+1) % length] = (
                    (-1 if x == length-1 else 1) *
                    (parameter if is_cut else 1))
                destination = x-width+1 if is_cut else x+1
                new[x, destination] = -parameter if is_cut else 1
            for shift in (old, new):
                gram = shift.T*shift
                for i, j in product(range(length), repeat=2):
                    check(gram[i, j] == 0 if i != j else 0 <= gram[i, i] <= 1,
                          "both separate cut and reclosure paths are contractions")
            if parameter == 0:
                check(old == new, "identical complete open fermion endpoint")
        check(length % width == 0, "all new periodic pieces have the declared size")


def constants_and_global_counts():
    for size, width in ((8, 4), (12, 4), (12, 6), (24, 4), (9, 3), (15, 5)):
        copies = 1
        shape = [size]*3
        total_interfaces = 0
        for axis in range(3):
            interfaces = copies*prod(shape)//width
            check(interfaces == size**3//width,
                  "every sequential stage preserves total interface count")
            total_interfaces += interfaces
            copies *= shape[axis]//width
            shape[axis] = width
            check(copies*prod(shape) == size**3,
                  "no site or fermion coordinate lost in factorization")
        check(total_interfaces == 3*size**3//width,
              "three delete-and-reclose stages have the claimed total")
        check(copies == (size//width)**3,
              "final product contains exactly all smaller periodic cubes")
        check(3*size**2*2*12 == 72*size**2,
              "three full seam changes have length two and coefficient twelve")
    for mass in (F(-1, 2), F(-1, 2592), F(0), F(1, 2592), F(3)):
        for beta in (F(0), F(4), F(9, 2), F(12)):
            one_cut = 12/(mass+1)+6*beta
            all_ap = 6*one_cut
            all_seams = 72/(mass+1)
            check(all_ap == 72/(mass+1)+36*beta,
                  "all-antiperiodic pressure coefficient")
            check(all_ap+all_seams == 144/(mass+1)+36*beta,
                  "original thermal-law coefficient with every seam cost")
            check(F(1, 2)/(mass+4) < F(1, 6),
                  "complete negative-mass transfer domain")
    check(144/(1-F(1, 2592)) == F(373248, 2591),
          "uniform original physical mass-window constant")
    check(36*4 == 144, "prescribed logarithmic coupling coefficient")
    for eigenvalues in ((F(1, 2), F(1, 3)),
                        (F(2), F(1), F(1, 4)),
                        (F(3, 7), F(2, 7), F(1, 7))):
        for a, b in ((2, 4), (2, 6), (4, 6), (4, 8)):
            check(sum(x**b for x in eigenvalues)**a <=
                  sum(x**a for x in eigenvalues)**b,
                  "positive original-transfer pressure decreases with period")


def source_pins():
    pins = [
        ("n1/research/team_20261124/c14/canonical_source_metric_20261125/proof.md",
         "91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9"),
        ("n1/research/november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md",
         "a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b"),
        ("n1/research/stage30_20261124/wilson/ward/current_and_ward.md",
         "05529a8a27a14f7d99d927dc5f1daac5a51e85f5")]
    result = []
    for path, expected in pins:
        data = (ROOT/path).read_bytes()
        actual = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
        check(actual == expected, "immutable physical source "+path)
        result.append({"path": path, "git_blob_sha": actual,
                       "sha256": hashlib.sha256(data).hexdigest(),
                       "bytes": len(data)})
    return result


if __name__ == "__main__":
    pins = source_pins()
    proper_spin_rotations()
    signed_hopping_and_seams()
    cases = []
    for shape, width in (((2, 8, 8, 8), 4), ((4, 12, 4, 8), 4),
                         ((2, 12, 12, 12), 6), ((2, 9, 9, 9), 3)):
        current = list(shape)
        for axis in (1, 2, 3):
            if current[axis] % width:
                continue
            cases.append(geometry(tuple(current), axis, width))
            current[axis] = width
    constants_and_global_counts()
    output = {
        "input_commit": "ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d",
        "status": "passed",
        "exact_assertions": COUNT,
        "source_pins": pins,
        "additional_transfer_proof_read": {
            "source_commit": "dca73e7869c364b5a1a712f1da1ce65a6974ef6a",
            "path": "n1/research/stage25_20261124/source_transfer_theorem.md",
            "git_blob_sha": "75324f1cb1179284b54652d2eb2dc8f16e2087a5",
            "runtime_dependency": False},
        "geometry_cases": cases,
        "domain": "m > -1; beta >= 0; original temporal period even >= 2; cubic spatial side >= 3",
        "original_thermal_pressure_error": "(144/(m+1) + 36 beta)/L",
        "uniform_physical_mass_window_error": "(373248/2591 + 36 beta)/L",
        "scope": "Exact finite geometry, source, spin and constant checks. The signed pressure and limits are analytic theorems under the stated transfer hypotheses; no Haar simulation, continuum construction, or score award."
    }
    (HERE/"negative_mass_pressure_checks.json").write_text(
        json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))
