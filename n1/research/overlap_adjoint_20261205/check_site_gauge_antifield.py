"""Original-order Berezin and Haar-orbit tests for a mixed site-gauge antifield."""

from math import prod

from sympy import Matrix, QQ, eye
from sympy.polys.rings import ring


poly, *axes = ring("x,y,z,u,v,w", QQ)
n, m = axes[:3], axes[3:]
zero, one, half = poly.zero, poly.one, QQ(1, 2)
generators = [((0, 0, 0), (0, 0, -1), (0, 1, 0)),
              ((0, 0, 1), (0, 0, 0), (-1, 0, 0)),
              ((0, -1, 0), (1, 0, 0), (0, 0, 0))]


def linear(terms):
    result = {}
    for scalar, form in terms:
        for mask, coefficient in form.items():
            result[mask] = result.get(mask, zero) + scalar*coefficient
    return {m: c for m, c in result.items() if c}


def sign(a, b):
    return (-1)**sum((b & ((1 << j) - 1)).bit_count() for j in range(8) if a & (1 << j))


def wedge(a, b):
    return linear((sign(i, j)*x*y, {i | j: one}) for i, x in a.items()
                  for j, y in b.items() if not i & j)


def partial(form, j):
    bit = 1 << j
    return {m ^ bit: (-1)**(m & (bit - 1)).bit_count()*v for m, v in form.items() if m & bit}


def rotate_fermions(form, t):
    # Each spin block has three root-colour entries and a remote slot.
    return linear((t[a][b], wedge({1 << (s+b): one}, partial(form, s+a)))
                  for s in (0, 4) for a in range(3) for b in range(3) if t[a][b])


def rotate_links(value, t):
    return sum((t[a][b]*axis[b]*value.diff(axis[a]) for axis in (n, m) for a in range(3)
                for b in range(3) if t[a][b]), zero)


def top(form, mask):
    comp = 255 ^ mask
    return sign(comp, mask)*form.get(comp, zero)


def sphere_mean(value):
    # Two independent axes from Haar adjoint transports. Each marginal is uniform on S^2.
    result = QQ.zero
    for powers, coefficient in value.items():
        if all(p % 2 == 0 for p in powers):
            numerator = prod(prod(range(1, p, 2)) for p in powers)
            denominator = prod(prod(range(1, sum(block) + 2, 2))
                               for block in (powers[:3], powers[3:]))
            result += coefficient*QQ(numerator, denominator)
    return result


def fixture(singular):
    # D=diag(B,B^T), C has upper-right identity and lower-left minus identity.
    # In the plane spanned by n and the remote slot, 2B-1 is a quarter turn.
    # On the orthogonal root-colour plane use a quarter turn or minus identity.
    cross = [[sum((n[i]*generators[i][a][b] for i in range(3)), zero)
              for b in range(3)] for a in range(3)]
    bmat = [[zero]*4 for _ in range(4)]
    for a in range(3):
        for b in range(3):
            bmat[a][b] = half*(n[a]*n[b] if singular else int(a == b) + cross[a][b])
        bmat[a][3], bmat[3][a] = half*n[a], -half*n[a]
    bmat[3][3] = half*one
    sample = [(q, v) for q, v in zip(axes, (QQ(3, 5), QQ(4, 5), 0, 0, 0, 1))]
    numeric = Matrix([[QQ.to_sympy(cell.evaluate(sample)) for cell in row] for row in bmat])
    polar = 2*numeric - eye(4)
    assert polar.T*polar == eye(4) and numeric.rank() == (2 if singular else 4)
    d_left = [linear((v, {1 << j: one}) for j, v in enumerate(row)) for row in bmat]
    d_right = [linear((bmat[j][i], {1 << (4+j): one}) for j in range(4)) for i in range(4)]
    quadratic = linear((one, wedge({1 << i: one}, row)) for i, row in enumerate(d_right))
    rho = term = {0: one}
    for k in range(1, 5):
        term = linear([(QQ(1, k), wedge(term, quadratic))])
        rho = linear([(one, rho), (one, term)])
    assert bool(sphere_mean(top(rho, 0))) != singular
    if singular:
        assert any(sphere_mean(top(rho, mask)**2) for mask in range(256) if mask.bit_count() == 4)
    # F=A D lambda. Clearing A_yy removes the first summand.
    offsite = [linear([(m[a], d_right[3])]) for a in range(3)]
    full = [linear([(one, offsite[a])] + [(int(a == b) + cross[a][b], d_left[b])
                                          for b in range(3)]) for a in range(3)]
    return rho, full, offsite


def check(rho, f, offsite):
    weighted = [wedge(rho, row) for row in f]
    h = one + n[0] + n[1]**2 + n[0]*n[2] + m[0] + n[1]*m[2]
    kernels, link_rows = [], []
    for t in generators:
        k = [linear((t[a][b], weighted[b]) for b in range(3)) for a in range(3)]
        kernels.append(k)
        link_rows.append(linear((half, partial(k[a], a)) for a in range(3)))
    first = []
    for a in range(3):
        lhs = linear((half, {m: rotate_links(c, t) for m, c in k[a].items()})
                     for t, k in zip(generators, kernels))
        rhs = linear([(-one, weighted[a])] + [(-half, rotate_fermions(k[a], t))
                                               for k, t in zip(kernels, generators)])
        assert lhs == rhs
        first.append(lhs)

    extra_hits, linear_hits, companion_hits = 0, 0, 0
    for mask in range(256):
        word = {mask: one}
        rotated = [rotate_fermions(word, t) for t in generators]
        for a in range(3):
            extra = sum((half*v*top(k[a], m) for k, w in zip(kernels, rotated)
                         for m, v in w.items()), zero)
            assert top(first[a], mask) == -top(weighted[a], mask) + extra
            if extra and sphere_mean(extra**2):
                extra_hits += 1
                linear_hits += int(mask.bit_count() == 1)
        fermion_integral = zero
        for a in range(3):
            fermion_integral += sum((h*v*top(first[a], m)
                                     for m, v in partial(word, a).items()), zero)
        gauge_integral = sum((rotate_links(h, t)*top(link_rows[i], mask)
                              for i, t in enumerate(generators)), zero)
        first_mean, gauge_mean = sphere_mean(fermion_integral), sphere_mean(gauge_integral)
        assert first_mean + gauge_mean == 0
        companion_hits += int(bool(first_mean))
    if offsite:
        assert linear_hits == 0
        # All six possible root slots, before choosing any link-dependent smearing.
        assert all(top(row, 1 << slot) == zero for row in weighted for slot in (0, 1, 2, 4, 5, 6))
    return extra_hits, linear_hits, companion_hits


if __name__ == "__main__":
    t1, t2, t3 = map(Matrix, generators)
    assert t1*t2 - t2*t1 == t3
    for a in range(3):
        for b in range(3):
            assert sum(t[a][j]*t[j][b] for t in generators for j in range(3)) == -2*int(a == b)
    for singular in (False, True):
        rho, full, offsite = fixture(singular)
        full_hits = check(rho, full, False)
        offsite_hits = check(rho, offsite, True)
        assert full_hits[0] and offsite_hits[0] and full_hits[2] and offsite_hits[2]
        if not singular:
            assert full_hits[1]
        print(f"Nullity {4 if singular else 0}: all 256 words passed for each row choice. "
              f"Nonzero companion cancellations {full_hits[2]} and {offsite_hits[2]}.")
