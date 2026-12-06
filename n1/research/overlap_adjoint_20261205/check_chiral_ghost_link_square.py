"""Exact two-ghost curvature of the centered bare link variation on a plaquette."""

from functools import cache
from itertools import combinations
from pathlib import Path
from runpy import run_path

import sympy as sp


def vary(terms):
    """Factor out g/2 at each application. L is odd, a transported link is even."""
    out = []
    for coefficient, word in terms:
        sign = 1
        for i, element in enumerate(word):
            if element[0] == "L":
                sign = -sign
                continue  # Q L=0 for the fixed chiral ghost
            _, start, end, direction, orientation = element
            before, after = word[:i], word[i + 1:]
            left = ("L", start, direction)
            right = ("L", end, direction)
            out.append((sign * orientation * coefficient, before + [left, element] + after))
            out.append((sign * orientation * coefficient, before + [element, right] + after))
    return out


def reverse_path(word):
    return [("U", end, start, mu, -orientation)
            for _, start, end, mu, orientation in reversed(word)]


def coefficient_matrices(terms, v, generators, holonomy):
    result = [sp.zeros(2) for _ in range(4)]
    for coefficient, word in terms:
        parts = {0: coefficient * sp.eye(2)}
        for element in word:
            if element[0] == "U":
                _, start, end, _, orientation = element
                link = sp.eye(2)
                if {start, end} == {0, 1}:
                    link = holonomy if orientation == 1 else holonomy.inv()
                parts = {mask: matrix * link for mask, matrix in parts.items()}
                continue
            _, site, direction = element
            if site != 0 or not v[direction]:
                parts = {}
                break
            updated = {}
            for mask, matrix in parts.items():
                for j in range(2):
                    bit = 1 << j
                    if mask & bit:
                        continue
                    sign = (-1)**(mask >> (j + 1)).bit_count()
                    term = sign * v[direction] * matrix * generators[j]
                    updated[mask | bit] = updated.get(mask | bit, sp.zeros(2)) + term
            parts = updated
        for mask, matrix in parts.items():
            result[mask] += matrix
    return [matrix.applyfunc(sp.cancel) for matrix in result]


def gaussian_reading(quadratic):
    """Undivided top coefficient after inserting ordered Grassmann rows."""
    full = (1 << quadratic.rows) - 1

    @cache
    def pf(mask):
        if not mask:
            return 1
        first = mask & -mask
        remaining = mask ^ first
        sign, value = 1, 0
        scan = remaining
        while scan:
            bit = scan & -scan
            entry = quadratic[first.bit_length() - 1, bit.bit_length() - 1]
            if entry:
                value += sign * entry * pf(remaining ^ bit)
            sign = -sign
            scan ^= bit
        return value

    def read(*rows):
        coeffs = {0: 1}
        for row in rows:
            updated = {}
            for j, entry in enumerate(row):
                if not entry:
                    continue
                for mask, coefficient in coeffs.items():
                    bit = 1 << j
                    if mask & bit:
                        continue
                    sign = (-1)**(mask >> (j + 1)).bit_count()
                    updated[mask | bit] = updated.get(mask | bit, 0) + sign*entry*coefficient
            coeffs = updated
        answer = 0
        for mask, coefficient in coeffs.items():
            complement = full ^ mask
            parity = sum((complement & ((1 << j) - 1)).bit_count()
                         for j in range(quadratic.rows) if mask & (1 << j))
            answer += (-1)**parity * coefficient * pf(complement)
        return sp.expand(answer)

    return read


def check_eom(gamma, chir, charge):
    # A colour rotation couples all original colours and preserves the zero subspace.
    rotation = sp.Matrix([[0, 1, -1], [-1, 0, 1], [1, -1, 0]]) / 2
    resolvent = (sp.eye(12) + sp.kronecker_product(gamma[3], rotation)).inv()
    colour = sp.eye(3)
    charge12 = sp.kronecker_product(charge, colour)
    chir12 = sp.kronecker_product(chir, colour)
    pairs = list(combinations(range(3), 2))
    for projection, nullity in ((colour, 0), (colour - sp.ones(3)/3, 4)):
        fine = sp.kronecker_product(sp.eye(4), projection) * resolvent
        quadratic = charge12 * fine
        assert quadratic.T == -quadratic and 12 - fine.rank() == nullity
        assert chir12*fine + fine*chir12 == 2*fine*chir12*fine
        read = gaussian_reading(quadratic)
        vacuum = read()
        if nullity:
            assert vacuum == 0 and read(*(sp.eye(12).row(3*j) for j in range(4))) != 0
        else:
            assert vacuum != 0
        for ghost, row in ((0, 3), (2, 1)):
            xi, r = sp.eye(4)[:, ghost], sp.eye(4)[:, row]
            eom = [sp.kronecker_product(r.T, colour.row(i)) * quadratic for i in range(3)]
            assert all(e != sp.zeros(1, 12) for e in eom)
            for g in gamma:
                dual = charge*g*xi
                kappa = (r.T*dual)[0]
                link = [sp.kronecker_product(dual.T, colour.row(i)) for i in range(3)]
                for i, j in pairs:
                    assert read(link[i], link[j]) == 0
                    for a, b in pairs:
                        expected = -kappa**2 * vacuum if (a, b) == (i, j) else 0
                        assert read(eom[a], eom[b], link[i], link[j]) == expected
    return 2 * 2 * 4 * len(pairs)**2


def check():
    donor = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))
    gamma, chir, charge = donor["donor_spin"]()
    basis = sp.eye(4)
    generators = [-sp.I/2 * x for x in (sp.Matrix([[0, 1], [1, 0]]),
                  sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))]
    assert generators[0]*generators[1] - generators[1]*generators[0] == generators[2]
    # A generic holonomy probes all three colour commutators.
    scalar = sp.Rational(1, 2)
    mixed = scalar*sp.eye(2) + sum(generators, sp.zeros(2))
    assert mixed.det() == 1
    traces = [sp.trace((generators[i]*generators[j] - generators[j]*generators[i]) * mixed)
              for i, j in combinations(range(3), 2)]
    assert sum(abs(sp.expand(t))**2 for t in traces) == 1 - scalar**2
    # Only the outgoing temporal link differs from the identity. u=tan(t/4).
    u = sp.symbols("u", real=True)
    sine, cosine = 2*u/(1 + u**2), (1 - u**2)/(1 + u**2)
    holonomy = cosine*sp.eye(2) + 2*sine*generators[2]
    assert sp.cancel(holonomy.det()) == 1
    plaquette = [("U", 0, 1, 3, 1), ("U", 1, 2, 0, 1),
                 ("U", 2, 3, 3, -1), ("U", 3, 0, 0, -1)]
    for spin, row, chirality in ((0, 3, 1), (2, 1, -1)):
        xi = basis[:, spin]
        assert chir*xi == chirality*xi and chir*basis[:, row] == -chirality*basis[:, row]
        v = [(basis[:, row].T * charge * g * xi)[0] for g in gamma]
        assert v == [0, 0, -sp.I, -chirality]
        for g in gamma:
            dual = charge*g*xi
            assert chir.T * dual == -chirality * dual
            # Contract the same-chirality undivided contact in L_mu^2.
            assert (dual.T * charge.inv() * dual)[0] == 0
            for i, j in combinations(range(4), 2):
                assert ((gamma[i]*gamma[j]*xi).T * dual)[0] == 0
        for path in (plaquette, reverse_path(plaquette)):
            result = coefficient_matrices(vary(vary([(1, path)])), v, generators, holonomy)
            assert all(block == sp.zeros(2) for block in result[:3])
            assert sp.cancel(sp.trace(result[3]) - sine) == 0
        forward = plaquette[:1]
        for path, expected in ((forward, -generators[2]*holonomy),
                               (reverse_path(forward), holonomy.inv()*generators[2])):
            result = coefficient_matrices(vary(vary([(1, path)])), v, generators, holonomy)
            assert (result[3] - expected).applyfunc(sp.cancel) == sp.zeros(2)
        backtrack = [(1, forward + reverse_path(forward))]
        for expanded in (vary(backtrack), vary(vary(backtrack))):
            assert coefficient_matrices(expanded, v, generators, holonomy) == [sp.zeros(2)]*4
    return check_eom(gamma, chir, charge)


if __name__ == "__main__":
    readings = check()
    print("Both Weyl ghosts give +(g/2)^2 sin(t/2) theta1 theta2 for both plaquette orientations.")
    print("Verified QL=0, graded Leibniz signs, inverse links, backtracking, and the zero integrated contact.")
    print(f"Verified {readings} ordered four-row EOM contacts at kernel ranks zero and four.")
