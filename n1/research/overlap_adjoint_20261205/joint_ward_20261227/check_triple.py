"""Exact checks of the short identities in TripleConstruction.md, with no rank computation.

Integer identity checks and rational polynomial lifting. No dependencies.
Run with python3 -I -B -W error check_triple.py.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def sign(perm):
    return (-1) ** sum(a > b for i, a in enumerate(perm) for b in perm[i+1:])


def collect(terms):
    out = {}
    for m, c in terms:
        out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c}


def add(*terms):
    return collect(item for p in terms for item in p.items())


def scale(k, a):
    return {m: k*c for m, c in a.items() if k*c}


def mul(*terms):
    out = {(): 1}
    for a in terms:
        out = collect((tuple(sorted(m+n)), c*d)
                      for m, c in out.items() for n, d in a.items())
    return out


def det(*cols):
    return add(*(scale(sign(s), mul(*(col[j] for col, j in zip(cols, s))))
                 for s in permutations(range(len(cols)))))


def var(letter, d):
    return tuple({((letter, i),): 1} for i in range(d))


def opposite(a, b):
    return tuple(scale(-1, add(x, y)) for x, y in zip(a, b))


def derivative(f, token):
    return collect((m[:i]+m[i+1:], c) for m, c in f.items()
                   for i, x in enumerate(m) if x == token)


def directional(f, letter, vector):
    return add(*(mul(q, derivative(f, (letter, i))) for i, q in enumerate(vector)))


def degrees(f, letters):
    return {tuple(sum(a == b for a, _ in m) for b in letters) for m in f}


def witness(d, momenta, aux):
    t, y, z = momenta
    u, v, w = aux
    if d == 4:
        common = mul(det(t, u), det(y, v), det(z, w))
    else:
        assert d == 5
        common = det(y, z, u, v, w)
    F = tuple(mul(det(y, z, a, b), common) for a, b in ((v, w), (w, u), (u, v)))
    K = scale(2, mul(det(y, u, v, w), common))
    return F, K


def rigid(f, d):
    # t is p1, y is fixed, z was replaced by -t-y before calling.
    T = {m: c for m, c in f.items() if all(a != 't' for a, _ in m)}

    def linear(a, b):
        g = derivative(derivative(f, ('t', a)), ('u', b))
        return {m: c for m, c in g.items() if all(x != 't' for x, _ in m)}

    R = [add(linear(a, b), scale(-1, linear(b, a))) for a, b in combinations(range(d), 2)]
    return T, R


def check_witness(d):
    n = 9-d
    t, y, z, u, v, w = (var(letter, d) for letter in 'tyzuvw')
    p, x = (opposite(y, z), y, z), (u, v, w)
    F, K = witness(d, p, x)
    for i, f in enumerate(F):
        assert f and degrees(f, 'uvw') == {tuple(2-int(i == j) for j in range(3))}
        assert all(sum(a in 'yz' for a, _ in m) == n for m in f)
        for j in range(3):
            if j != i:
                assert not directional(f, 'uvw'[j], p[j])
    for perm in permutations(range(3)):
        G, _ = witness(d, tuple(p[i] for i in perm), tuple(x[i] for i in perm))
        assert G == tuple(F[i] for i in perm)
    G, _ = witness(d, (t, y, opposite(t, y)), x)
    T, R = rigid(G[0], d)
    assert not T and not any(R)
    assert min(h[0] for h in degrees(G[0], 't')) == 2
    # Auxiliary-variable contraction d_i is half of the directional derivative.
    actual = tuple(directional(K, a, q) for a, q in zip('uvw', p))
    assert actual == (scale(-2, F[0]), {}, scale(2, F[2]))
    assert actual != (scale(2, F[0]), {}, scale(2, F[2]))  # wrong sign
    if d == 4:
        Y = {m: c for m, c in F[0].items() if sum(a == 'y' for a, _ in m) == 3}
        Z = add(F[0], scale(-1, Y))
        assert degrees(Y, 'yz') == {(3, 2)} and degrees(Z, 'yz') == {(2, 3)}
        defect = add(directional(Y, 'u', z), scale(-1, directional(Z, 'u', y)))
        expected = scale(-2, mul(det(y, z), det(y, z, v, w), det(y, v), det(z, w)))
        assert defect == expected and defect
        print('d4 n5 nonzero mixed-contraction defect, terms =', len(defect))
    else:
        assert degrees(F[0], 'yz') == {(2, 2)}
    print('d', d, 'n', n, 'F1 terms', len(F[0]), 'C,T,R, all 6 relabelings, signed primitive PASS')


def signed_invariants():
    # A proper signed permutation fixing a monomial with a minus sign forces
    # its coefficient to vanish. No matrix and no linear system is used.
    axes = range(4)
    edges = tuple(combinations(axes, 2))
    mon = list(combinations_with_replacement(edges, 3))
    assert len(mon) == comb(8, 3)
    counts = Counter()
    for m in mon:
        parity = tuple(sum(i in e for e in m) % 2 for i in axes)
        if len(set(parity)) > 1:
            label = 'mixed'
        else:
            label = 'star' if parity[0] else 'triangle'
        counts[label] += 1
        for perm in permutations(axes):
            ordered = tuple((perm[i], perm[j]) for i, j in m)
            target = tuple(sorted(tuple(sorted(e)) for e in ordered))
            if target != m:
                continue
            for signs in product((-1, 1), repeat=4):
                if sign(perm)*signs[0]*signs[1]*signs[2]*signs[3] != 1:
                    continue
                c = 1
                for (i, j), (a, b) in zip(m, ordered):
                    c *= signs[i]*signs[j]*(1 if a < b else -1)
                if c < 0:
                    break
            else:
                continue
            break
        else:
            raise AssertionError(m)
    assert counts == {'mixed': 48, 'star': 4, 'triangle': 4}
    print('d4 proper signed stabilizers', dict(counts), 'PASS')


def controls():
    d = 4
    t, y, z, u, v, w = (var(letter, d) for letter in 'tyzuvw')
    p = (opposite(y, z), y, z)
    # C and T without R. The antisymmetric matrix is a fixed two-form.
    def bad(a, b, c, x, h, k):
        return mul(det(a, x), det(b, h), det(b, h), det(c, k), det(c, k))
    g = bad(*p, u, v, w)
    assert g and g == bad(p[0], z, y, u, w, v)
    assert not directional(g, 'v', y) and not directional(g, 'w', z)
    T, R = rigid(bad(t, y, opposite(t, y), u, v, w), d)
    assert not T and R[0] and not any(R[1:])
    # Nonzero equal mixed derivatives detect a changed compatibility sign.
    K = mul(u[0], u[0], v[0], v[0], w[0], w[0])
    left = directional(directional(K, 'u', p[0]), 'v', p[1])
    right = directional(directional(K, 'v', p[1]), 'u', p[0])
    assert left == right and left and left != scale(-1, right)
    print('controls: C,T with nonzero R and changed sign in C detected PASS')

    # H_12 at y=e4, v=e1, w=e1+e2 by the polarized Ricci formula.
    def ricci(p, x):
        xx = sum(a*a for a in x)
        pp = sum(a*a for a in p)
        px = sum(a*b for a, b in zip(p, x))
        return [[2*(p[i]*p[j]*xx - px*(p[i]*x[j]+p[j]*x[i]) + pp*x[i]*x[j])
                 for j in range(4)] for i in range(4)]
    Y = ricci((0, 0, 0, 1), (1, 0, 0, 0))
    Z = ricci((0, 0, 0, -1), (1, 1, 0, 0))
    H = (Y[0][0]-Y[1][1])*Z[0][1] + Y[0][1]*(Z[0][0]-Z[1][1])
    assert H == 4
    print('signed C,T control skew derivative =', 2*H, 'PASS')


def six_dimensional():
    """Check the explicit exception in TripleAxes.md under generators of B6+."""
    d = 6
    y, z, u, v, w = (var(letter, d) for letter in 'yzuvw')
    t = opposite(y, z)
    axes = tuple(range(d))
    F, defect = {}, {}
    for pair in combinations(axes, 2):
        rest = tuple(i for i in axes if i not in pair)
        def minor(indices, *vectors):
            return det(*(tuple(a[i] for i in indices) for a in vectors))
        G = scale(sign(pair+rest), mul(minor(rest, y, z, v, w),
                                      minor(pair, y, v), minor(pair, z, w)))
        F = add(F, mul(G, minor(pair, t, u)))
        defect = add(defect, mul(G, minor(pair, y, z)))
    assert F and not directional(F, 'v', y) and not directional(F, 'w', z)
    assert not any((a == 't') for m in F for a, _ in m)
    converted = substitute(F, 'z', [('y', -1), ('t', -1)])
    assert min(h[0] for h in degrees(converted, 't')) == 2
    Y = {m: c for m, c in F.items() if sum(a == 'y' for a, _ in m) == 3}
    Z = add(F, scale(-1, Y))
    actual = add(directional(Y, 'u', z), scale(-1, directional(Z, 'u', y)))
    assert actual == scale(-2, defect)
    support = {'y': (0, 2), 'z': (1, 3), 'v': (1, 4), 'w': (0, 5)}
    assert sum(c for m, c in defect.items() if all(i in support[a] for a, i in m)) == -1
    for j in range(d-1):
        # Right-angle rotation of the j,j+1 coordinate plane.
        perm = list(axes)
        perm[j], perm[j+1] = perm[j+1], perm[j]
        rotated = collect((tuple(sorted((a, perm[i]) for a, i in m)),
                           c*(-1)**sum(i == j+1 for _, i in m)) for m, c in F.items())
        assert rotated == F
    generator = add(*(add(mul(derivative(F, (a, 1)), var(a, d)[2]),
                          scale(-1, mul(derivative(F, (a, 2)), var(a, d)[1])))
                      for a in 'yzuvw'))
    assert generator
    print('d6 n5 signed generators and defect PASS, infinitesimal rotation nonzero')


# Matrix-free constructive check of section 4. We keep the last residual at
# leg 1 (t,u). Slots 2 and 3 of the example play the roles of 1 and 2 there.
# 'e' tokens are ordered exterior generators, all other tokens commute.


def substitute(f, letter, choices):
    """Replace each letter_i by sum(coef * target_i) in a commuting monomial."""
    def terms():
        for m, c in f.items():
            fixed = tuple(x for x in m if x[0] != letter)
            axes = [i for a, i in m if a == letter]
            for selected in product(choices, repeat=len(axes)):
                b = c
                for _, k in selected:
                    b *= k
                new = tuple((a, i) for (a, _), i in zip(selected, axes))
                yield tuple(sorted(fixed + new)), b
    return collect(terms())


AUX = dict(zip('tyz', 'uvw'))


def project(f, q):
    """V -> D lifted back to V by the antisymmetric linear section."""
    x = AUX[q]
    def terms():
        for m, c in f.items():
            axes = [j for a, j in m if a == q]
            if not axes:
                yield m, c
            elif len(axes) == 1:
                i, = axes
                j, = (b for a, b in m if a == x)
                if i != j:
                    rest = tuple(t for t in m if t[0] not in (q, x))
                    yield m, c*Q(1, 2)
                    yield tuple(sorted(rest+((q, j), (x, i)))), -c*Q(1, 2)
    return collect(terms())


def quotient(f, Ds):
    for q in Ds:
        f = project(f, q)
    return f


def div(f, q, d):
    return scale(Q(1, 2), directional(f, AUX[q], var(q, d)))


def section(f, q, d):
    """Right inverse of div on L. The other variables are passive."""
    assert not project(f, q)
    x, result = AUX[q], {}
    for h, in degrees(f, q):
        g = {m: c for m, c in f.items() if sum(a == q for a, _ in m) == h}
        if h == 1:
            part = substitute(g, q, [(x, 1)])
        else:
            assert h > 1
            def delta(a):
                return directional(a, q, var(x, d))
            part = add(scale(Q(2, h-1), delta(g)),
                       scale(Q(-1, h*(h-1)), delta(delta(substitute(g, x, [(q, 1)])))))
        result = add(result, part)
    assert div(result, q, d) == f
    return result


def boundary(f, Ds):
    def terms():
        for m, c in f.items():
            pos = 0
            for i, (letter, a) in enumerate(m):
                if letter == 'e':
                    for q in 'tyz':
                        yield tuple(sorted(m[:i]+m[i+1:]+((q, a),))), (-1)**pos*c
                    pos += 1
    return quotient(collect(terms()), Ds)


def free_fill(f, q, Ds):
    """Koszul homotopy in s followed by the inverse shear."""
    def shear(g, k):
        return quotient(substitute(g, q, [(a, 1 if a == q else k) for a in 'tyz']), Ds)

    def terms():
        for m, c in shear(f, -1).items():
            ext = tuple(i for a, i in m if a == 'e')
            deg = len(ext) + sum(a == q for a, _ in m)
            assert deg
            for i, (letter, axis) in enumerate(m):
                if letter == q and axis not in ext:
                    parity = sum(j < axis for j in ext)
                    new = tuple(sorted(m[:i]+m[i+1:]+(('e', axis),)))
                    yield new, c*Q((-1)**parity, deg)
    a = shear(collect(terms()), 1)
    assert boundary(a, Ds) == f
    return a


def four_steps(G, d):
    """Return the top cycle and, if it is zero, a primitive of (G,0,0)."""
    assert not div(G, 'y', d) and not div(G, 'z', d)
    assert all(a != 't' for m in G for a, _ in m)
    c = project(G, 't')
    stack = []
    sizes = [len(c)]
    for q, Ds, pair in [('z', 't', True), ('z', 't', False),
                        ('y', 'tz', True), ('y', 'tz', False)]:
        assert not boundary(c, Ds)
        a = free_fill(c, q, Ds)
        stack.append((a, c, q, Ds, pair))
        c = div(a, q, d) if pair else project(a, q)
        sizes.append(len(c))
    assert not boundary(c, 'tyz')
    print('Koszul c0 through c4 term counts', sizes)
    if c:
        # In d=4 any nonzero top cycle represents a nonzero class.
        return c, None
    b = {}
    for a, incoming, q, Ds, pair in reversed(stack):
        lift = section(b, q, d) if pair else b
        b = add(a, scale(-1, boundary(lift, Ds)))
        assert not (div(b, q, d) if pair else project(b, q))
        assert boundary(b, Ds) == incoming
    corrected = add(G, scale(-1, boundary(b, '')))
    assert not div(corrected, 'y', d) and not div(corrected, 'z', d)
    K = substitute(section(corrected, 't', d), 't', [('y', -1), ('z', -1)])
    residual = substitute(div(K, 't', d), 't', [('y', -1), ('z', -1)])
    assert G == residual and not div(K, 'y', d) and not div(K, 'z', d)
    return {}, K


def relabel(f, perm):
    mapping = {s[i]: s[perm[i]] for s in ('tyz', 'uvw') for i in range(3)}
    g = collect((tuple(sorted((mapping[a], i) for a, i in m)), c) for m, c in f.items())
    return substitute(g, 't', [('y', -1), ('z', -1)])


def construction():
    d = 4
    y, z, u, v, w = (var(letter, d) for letter in 'yzuvw')
    t = opposite(y, z)
    # G = (t.u) sum_{i<j} J_ij(y,v)^2 J_ij(z,w)^2 .
    # The nonzero orbit gives fully exchange-symmetric signed-covariant data.
    g = {}
    for i, j in combinations(range(d), 2):
        a = det((y[i], y[j]), (v[i], v[j]))
        b = det((z[i], z[j]), (w[i], w[j]))
        g = add(g, mul(a, a, b, b))
    G = mul(g, add(*(mul(t[i], u[i]) for i in range(d))))
    top, K = four_steps(G, d)
    assert G and not top and K
    full = scale(Q(1, 2), add(*(relabel(K, p) for p in permutations(range(3)))))
    assert all(relabel(full, p) == full for p in permutations(range(3)))
    for i, q in enumerate('tyz'):
        perm = tuple((i+j) % 3 for j in range(3))
        target = relabel(G, perm)
        assert target and substitute(div(full, q, d), 't', [('y', -1), ('z', -1)]) == target
    print('signed d4 n5 primitive recovered, all three legs and S3 PASS, terms', len(full))
    F, _ = witness(d, (t, y, z), (u, v, w))
    top, K = four_steps(F[0], d)
    assert top and K is None
    omega = {tuple(('e', i) for i in range(d)): 1}
    cube = mul(omega, det(var('t', d), u), det(y, v), det(z, w))
    m = next(iter(cube))
    coefficient = Q(top[m], cube[m])
    assert top == scale(coefficient, cube)
    print('counterexample top cycle =', coefficient, '* omega J12^3 PASS')


if __name__ == '__main__':
    assert __debug__
    signed_invariants()
    controls()
    for dimension in (4, 5):
        check_witness(dimension)
    construction()
    six_dimensional()
    print('ALL PASS (polynomial checks only, no rank or exactness inference)')
