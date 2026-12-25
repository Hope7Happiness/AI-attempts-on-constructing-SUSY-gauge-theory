"""Finite checks for overlap_antiperiodic_transfer_dec25.md.

1. E01: orbit counts and quotient rank of the dimension 9/2 mixing jets for the
   axis group of the thermal cube and for the hyperoctahedral group.
2. E04: the replacement witness on the all-antiperiodic 2^4 lattice, exactly on
   its momentum block and numerically on all 192 modes.
3. The momentum set used for B08.5.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import log, pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
DONOR = run_path(str(HERE / "verify_overlap.py"))
GAMMA, CHIR, SPINJ = DONOR["spin_matrices"]()
CHARGE = -SPINJ * CHIR
AXES = tuple(range(4))
COUNT = 0


def check(condition, label):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(label)


def multiply(left, right):
    """Matrix product. Some BLAS builds raise spurious flags, so compare with einsum."""
    with np.errstate(all="ignore"):
        out = left @ right
    direct = np.einsum("ij,jk->ik", left, right)
    check(np.isfinite(out).all() and abs(out - direct).max() < 1e-10, "matrix product")
    return out


def pair(left, mat, right):
    return np.einsum("i,ij,j->", left, mat, right)


def rank(rows):
    return sp.Matrix(rows).rank() if rows else 0


def mixing_counts(perms):
    """Counts after averaging over the axis permutations perms.

    Reflections already separate the Clifford blades, so only orbits matter.
    """
    planes = list(combinations(AXES, 2))
    jets = list(product(AXES, planes))
    blades = [(j,) for j in AXES] + planes

    def move(perm, labels):
        return tuple(sorted(perm[j] for j in labels))

    def orbits(items, act):
        left, out = set(items), []
        while left:
            first = min(left)
            orbit = {act(p, first) for p in perms}
            left -= orbit
            out.append(orbit)
        return out

    plane_orbits = orbits(planes, move)
    jet_orbits = orbits(jets, lambda p, it: (p[it[0]], move(p, it[1])))
    blade_orbits = orbits(blades, move)

    def cubic(blade):
        mat = sp.eye(4)
        for j in blade:
            mat = mat * GAMMA[j]
        form = CHARGE * mat
        check(form.T == form, "symmetric bilinear")
        return [form[i, j] * mat[o, k] + form[i, k] * mat[o, j] + form[j, k] * mat[o, i]
                for o in AXES for i, j, k in combinations_with_replacement(AXES, 3)]

    tensors = {b: cubic(b) for b in blades}
    cubic_rank = rank([[sum(col) for col in zip(*(tensors[b] for b in orbit))]
                       for orbit in blade_orbits])

    def average(jet_terms, cubic_terms=()):
        row = [0] * len(jets) + [0] * 80
        for p in perms:
            for sign, j, plane in jet_terms:
                row[jets.index((p[j], move(p, plane)))] += sign
            for sign, k in cubic_terms:
                for pos, val in enumerate(tensors[(p[k],)]):
                    row[len(jets) + pos] += sign * val
        return row

    relations = [average([(1, j, tuple(k for k in t if k != j)) for j in t])
                 for t in combinations(AXES, 3)]
    relations += [average([(-1 if j in pl else 1, j, pl) for j in AXES]) for pl in planes]
    relations += [average([(1, j, tuple(sorted((j, k)))) for j in AXES if j != k], [(-1, k)])
                  for k in AXES]
    quotient = len(jet_orbits) + cubic_rank - rank(relations)
    return len(plane_orbits), len(jet_orbits), cubic_rank, quotient


def exact_witness():
    """Direction-one derivative at p = (pi/2, pi/2, pi/2, pi/2), m = 1/2."""
    q = sp.symbols("q", real=True)
    momenta = [sp.pi / 2 + q, sp.pi / 2, sp.pi / 2, sp.pi / 2]
    scalar = sum(1 - sp.cos(p) for p in momenta) - 1
    slash = sp.zeros(4)
    for g, p in zip(GAMMA, momenta):
        slash += g * sp.sin(p)
    norm2 = scalar ** 2 + sum(sp.sin(p) ** 2 for p in momenta)
    overlap = (sp.eye(4) + (scalar * sp.eye(4) + sp.I * slash) / sp.sqrt(norm2)) / 2
    check(sp.simplify(norm2.subs(q, 0)) == 13, "H squared on the block")
    # A color vector with ad(T3) = i s sees the momentum p_1 + s t.
    slope = overlap.diff(q).subs(q, 0) * (-sp.I)
    entry = -sp.Rational(1, 2) * (CHARGE * slope)[0, 2] * (-1)
    target = 3 * (1 - sp.I) / (52 * sp.sqrt(13))
    check(sp.simplify(entry - target) == 0, "exact derivative")
    singular = sp.simplify(sp.Rational(5, 8) + sp.Rational(3, 8) * scalar.subs(q, 0) / sp.sqrt(13))
    check(sp.simplify(singular - sp.Rational(5, 8) - 9 / (8 * sp.sqrt(13))) == 0, "singular value")
    return complex(target)


def full_lattice(target):
    sites, index = DONOR["SITES"], DONOR["SITE_INDEX"]
    gam = [np.array(g, complex) for g in GAMMA]
    chir = np.kron(np.eye(16), np.kron(np.array(CHIR, complex), np.eye(3)))
    charge = np.kron(np.eye(16), np.kron(np.array(CHARGE, complex), np.eye(3)))
    gen = np.zeros((3, 3))
    gen[0, 1], gen[1, 0] = -1.0, 1.0

    def action(t, links):
        h = -np.eye(192, dtype=complex)
        square = np.diag([-1.0, -1.0, 0.0])
        color = np.eye(3) + np.sin(t) * gen + (1 - np.cos(t)) * square
        for mu in AXES:
            hop = np.zeros((192, 192), complex)
            for x in sites:
                r, c = 12 * index[x], 12 * index[DONOR["neighbor"](x, mu)]
                seam = -1.0 if x[mu] == 1 else 1.0
                link = color if mu == 0 and (links == "all" or x == links) else np.eye(3)
                hop[r:r + 12, c:c + 12] += seam * np.kron(np.eye(4), link)
            g = np.kron(np.eye(16), np.kron(gam[mu], np.eye(3)))
            h += np.eye(192) - (hop + hop.conj().T) / 2 + multiply(g, hop - hop.conj().T) / 2
        vals, vecs = np.linalg.eigh(multiply(chir, h))
        check(abs(vals).min() > 0.5, "spectral gap")
        sign = multiply(vecs * np.sign(vals), vecs.conj().T)
        d = (np.eye(192) + multiply(chir, sign)) / 2
        return multiply(charge, np.eye(192) + d) / 2

    base = action(0.0, "all")
    check(abs(base + base.T).max() < 1e-12, "skew symmetry")
    formula = 48 * log(5 / 8 + 9 / (8 * sqrt(13)))
    # Half the log determinant, from the spectrum of the positive Gram matrix.
    gram = np.linalg.eigvalsh(multiply(base.conj().T, base))
    check(gram.min() > 0 and abs(np.log(gram).sum() / 4 - formula) < 1e-10, "Pfaffian modulus")
    phase = np.array([np.exp(1j * pi / 2 * sum(x)) for x in sites]) / 4
    u = np.kron(phase.conj(), np.kron(np.eye(4)[0], np.eye(3)[0]))
    v = np.kron(phase, np.kron(np.eye(4)[2], np.eye(3)[1]))
    check(abs(pair(u, base, v)) < 1e-12, "vanishing coefficient")
    step = 1e-4
    for links, scale in (("all", 1.0), ((0, 0, 0, 0), 1 / 16), ((1, 0, 1, 1), 1 / 16)):
        diff = (action(step, links) - action(-step, links)) / (2 * step)
        check(abs(-pair(u, diff, v) - scale * target) < 1e-8, f"derivative {links}")


def diagonal_modes():
    for side in (96, 288):
        grid = {2 * k + 1 for k in range(side)}
        factor = side // 96
        modes = {tuple(s * factor for s in signs) for signs in product((1, -1), repeat=4)}
        check(all(c % (2 * side) in grid for m in modes for c in m), "modes on the mesh")
        for axis in AXES:
            check({tuple(-c if j == axis else c for j, c in enumerate(m)) for m in modes} == modes,
                  "reflection")
        check({tuple(-c for c in m) for m in modes} == modes, "reversal")
        check((factor * 1) % (2 * side) in grid and 0 not in grid, "time mode is off the mesh")


def main():
    cube = [p + (3,) for p in permutations(range(3))]
    check(mixing_counts(cube) == (2, 6, 1, 2), "thermal cube, as recorded")
    check(mixing_counts(list(permutations(AXES))) == (1, 2, 0, 0), "hyperoctahedral group")
    full_lattice(exact_witness())
    diagonal_modes()
    print(f"PASS: {COUNT} checks; thermal counts (2, 6, 1, 2), all-antiperiodic (1, 2, 0, 0); "
          "witness 3(1-i)/(52 sqrt 13)")


if __name__ == "__main__":
    main()
