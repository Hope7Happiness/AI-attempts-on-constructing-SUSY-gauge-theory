"""Finite checks for overlap_coinciding_ward_dec25.md.

The local terms allowed by power counting (Table 1), the tensors allowed by the
double cover, the rule for two supercurrents and the rule for a supercurrent
with the stress tensor, both by algebra and in tree diagrams of the free theory,
and the exponents of the estimates.
No estimate of the packets, no limit and no interacting integral is tested.
"""
import importlib.util
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_supercharge_action_dec25.py')
_spec = importlib.util.spec_from_file_location('action', _file)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
AXES, GAMMA, EYE = base.AXES, base.GAMMA, base.EYE
BACK, PLUS, MINUS = base.BACK, base.PLUS, base.MINUS
VEC = np.array([(g @ BACK)[np.ix_(PLUS, MINUS)] for g in GAMMA])        # t^mu
EPS = {0: BACK[np.ix_(PLUS, PLUS)], 1: BACK[np.ix_(MINUS, MINUS)]}      # plus, minus
SPIN = np.array([[(a @ b - b @ a) / 4 for b in GAMMA] for a in GAMMA])  # S_{mu nu}
SPLUS = SPIN[np.ix_(AXES, AXES, PLUS, PLUS)]
EPS4 = np.zeros((4,) * 4)
for _p in permutations(AXES):
    EPS4[_p] = np.linalg.det(EYE[list(_p)])


def mix(*parts):
    return np.einsum(*parts, optimize=True)


# V_{b bd} = t^mu_{b bd} V_mu; BASE inverts this, RAISE lowers both indices
BASE = np.linalg.inv(VEC.reshape(4, 4).T).reshape(4, 2, 2)
UP = {side: np.linalg.inv(EPS[side]) for side in EPS}


def dot(v, w):
    """The product v_mu w_mu of two vectors in spinor form, up to one common factor."""
    return mix('ab,cd,ac,bd->', v, w, UP[0], UP[1])


SCALE = dot(VEC[0], VEC[0])
assert np.allclose([[dot(a, b) for b in VEC] for a in VEC], SCALE * EYE)


def contract(v, tensor):
    """v_mu T_mu for a tensor whose first two indices are one vector in spinor form."""
    return np.tensordot(mix('ab,ac,bd->cd', pair(v), UP[0], UP[1]), tensor, 2) / SCALE


def pair(v):
    return mix('m,mab->ab', v, VEC)


# ---- power counting -------------------------------------------------------------------

# (dimension, charge modulo four, sign under inversion). A vector index and a plus spinor
# index have the sign minus. A current stands for the index of its flux.
THREE, SEVEN, FOUR = Q(3), Q(7, 2), Q(4)
CURRENTS = {'J': (SEVEN, 3, -1), 'Jbar': (SEVEN, 1, 1), 'Theta': (FOUR, 0, -1)}
LABELS = {'low': [(THREE, 2, 1), (THREE, 0, -1)], 'current': [(SEVEN, 3, 1), (SEVEN, 1, -1)],
          'four': [(FOUR, 0, 1)]}
LOCAL = [(THREE, 2, 1), (THREE, 0, -1), (SEVEN, 3, 1), (SEVEN, 1, -1), (FOUR, 0, 1), (FOUR, 2, -1)]
NUMBER = (Q(0), 0, 1)


def terms(current, kinds, fields=LOCAL):
    """The bound (10) and the pairs (w', k) that it, charge and inversion allow."""
    found = set()
    for labels in product(*[LABELS[kind] for kind in kinds]):
        points = [CURRENTS[current], *labels]
        bound = 5 - sum(4 - w for w, _, _ in points)
        charge = sum(c for _, c, _ in points) % 4
        sign = np.prod([e for _, _, e in points])
        for w, c, e in fields:
            found |= {(w, k) for k in range(6) if w + k <= bound and c == charge and e == sign * (-1)**k}
    return bound, found


def check_table():
    rows = [(['low'], SEVEN, {(SEVEN, 0)}), (['current'], FOUR, {(FOUR, 0), (THREE, 1)}),
            (['four'], Q(9, 2), {(SEVEN, 1)}), (['current'] * 2, SEVEN, {(SEVEN, 0)}),
            (['low', 'current'], THREE, {(THREE, 0)}), (['current'] * 3, THREE, {(THREE, 0)}),
            (['low'] * 2, Q(5, 2), set()), (['current'] * 4, Q(5, 2), set()),
            (['low', 'current', 'current'], Q(5, 2), set())]
    for kinds, bound, found in rows:
        assert terms('J', kinds) == terms('Jbar', kinds) == (bound, found)
    assert terms('Theta', ['low']) == (FOUR, {(FOUR, 0), (THREE, 1)})
    assert terms('Theta', ['current']) == (Q(9, 2), {(SEVEN, 1)})
    # the term without a derivative is the flux, a derivative of the label, so it is not new
    assert terms('Theta', ['four']) == (Q(5), {(FOUR, 1), (THREE, 0), (THREE, 2)})
    for kinds in combinations_with_replacement(['low', 'current'], 3):
        assert bool(terms('J', kinds)[1]) == (kinds == ('current',) * 3)
    for n in range(4, 7):                                       # nothing for more labels
        for kinds in combinations_with_replacement(['low', 'current'], n):
            assert not terms('J', kinds)[1]
    # numbers for two currents: none, two or four derivatives; none for two equal ones
    pair_terms = {(Q(0), 0), (Q(0), 2), (Q(0), 4)}
    assert terms('J', ['current'], [NUMBER])[1] == terms('Jbar', ['current'], [NUMBER])[1] == pair_terms
    assert (CURRENTS['J'][1] + LABELS['current'][0][1]) % 4 == 2 == (CURRENTS['Jbar'][1] + 1) % 4


def check_exponents():
    kappa = Q(1, 1000)
    sigmas = [Q(i, 2) for i in range(9)]
    for sigma in sigmas:                                        # Lemma 1 (b), the remainder
        assert 4 - Q(9, 10) * (Q(9, 2) - sigma) - sigma + kappa <= -Q(1, 25)
    for sigma, w in product(sigmas, (THREE, SEVEN, FOUR)):      # Lemma 1 (a), two directions
        kept = w <= 4 - sigma
        assert (4 - w >= sigma) if kept else (4 - w - sigma <= -Q(1, 2))
    decay = Q(29, 10)                                           # Lemma 2
    assert 4 - 2 * decay == -Q(9, 5)
    weight, single = Q(1, 4), (Q(1, 4) + 4) / 2
    assert weight < Q(1, 3) and single < decay and 2 * single - 4 == weight
    assert Q(1, 10) + 3 * kappa < Q(1, 9) < Q(1, 8) and Q(1, 9) - weight < -Q(1, 20)
    assert -4 + 2 * Q(14, 5) - Q(1, 9) > 1                      # the error of the scalars at each x
    # sets without a label in V_4: the factor per step against sigma, for two currents,
    # a bilinear with a current, and three currents
    for factor, sigma in ((4 - 3 - Q(9, 10), 1), (4 - Q(7, 2), Q(3, 2)), (4 - 3, Q(3, 2))):
        assert factor + kappa < sigma
    assert 4 - 3 - Q(9, 10) == Q(1, 10)                         # a derivative of a bilinear
    loss = Q(1, 8) + Q(1, 10) + 3 * kappa                       # Theorem 1, one vector, Theorem 4
    assert loss < Q(1, 4) < Q(1, 2)
    for sigma in (Q(1, 2), Q(1), Q(3, 2)):                      # sigma_j + sigma_I is at least 1/2
        assert sigma + 3 - 1 > 1                                # orders above two drop out
    for sigma in sigmas[:3]:                                    # numbers below q
        for k in range(5):
            assert (4 - k >= sigma) == (k <= 4 - sigma)
    # Theorem 1: the sizes e_k, with the flux as the only exception
    for current, kinds in product(('J', 'Jbar', 'Theta'), (['low'], ['current'], ['four'],
                                  ['current'] * 2, ['low', 'current'], ['four', 'low'], ['four', 'current'])):
        if current == 'Theta' and 'four' in kinds and len(kinds) > 1:
            continue
        size = 5 - terms(current, kinds)[0] - 1                 # e_0
        assert size >= 0 or len(kinds) == 1 and size + 1 >= 0
        assert size + 1 == 5 - terms(current, kinds)[0]


def check_scalars():
    """The scalar of a pair above the blocks of side B, for a Gaussian field on a ring.

    It depends on the position in the block. The deviation from the mean falls like 1/B, the
    power of the covariance that is left at the scale B."""
    n = 729
    line = np.arange(n)
    far = np.minimum(line, n - line)
    full = (1 / (1 + far**2.0))[(line[:, None] - line) % n]
    left, spread = [], []
    for block in (9, 27, 81):
        coarse = full.reshape(-1, block, n).mean(axis=1)        # covariance of averages with sites
        weights = np.linalg.solve(coarse.reshape(len(coarse), -1, block).mean(axis=2), coarse)
        rest = np.array([np.sum(coarse[:, x] * weights[:, x + 1]) for x in range(block + 1)])
        value = full[0, 1] - rest
        assert np.isclose(value[block], value[0])               # covariant under the blocks
        left.append(block * np.max(np.abs(rest)))
        spread.append(block * np.max(np.abs(value[:block] - value[:block].mean())))
    assert np.ptp(left) < 0.1 * min(left)
    assert 1 < min(spread) and max(spread) < 2


# ---- tensors --------------------------------------------------------------------------

GROUP = np.array(base.base.double_cover())
TURN = np.array([base.base.vector(u) for u in GROUP]).real


def count(*characters):
    value = np.mean(np.prod(characters, axis=0))
    assert np.isclose(value, round(value.real))
    return int(round(value.real))


def check_tensors():
    vec = np.trace(TURN, axis1=1, axis2=2)
    square = np.trace(TURN @ TURN, axis1=1, axis2=2)
    form, sym = (vec**2 - square) / 2, (vec**2 + square) / 2
    plus = GROUP[:, PLUS][:, :, PLUS]
    spinor = np.trace(plus, axis1=1, axis2=2)
    assert len(GROUP) == 384
    assert count(form, vec, vec) == 2                           # antisymmetric e in (15a)
    assert count(form, spinor, spinor) == 1                     # S_{mu nu} for two equal currents
    assert count(form, sym) == 0 and count(form, vec) == 0      # no numbers in the rotations
    assert count(vec, vec) == 1                                 # the number m
    assert count(vec, vec, vec) == 0 and count(*[vec] * 5) == 0  # no odd number of derivatives
    central = [u for u in GROUP if np.allclose(u[np.ix_(PLUS, PLUS)], -np.eye(2))
               and np.allclose(u[np.ix_(MINUS, MINUS)], np.eye(2))]
    assert len(central) == 1 and np.allclose(base.base.vector(central[0]), -EYE)   # inversion
    # the two antisymmetric tensors are those of the text
    one = mix('mr,nl->mnrl', EYE, EYE) - mix('nr,ml->mnrl', EYE, EYE)
    for tensor in (one, EPS4):
        moved = mix('gma,gnb,grc,gld,abcd->gmnrl', *[TURN[::16]] * 4, tensor)
        assert np.allclose(moved, tensor)


def momentum(rng):
    return rng.normal(size=4) + 1j * rng.normal(size=4)


def free_rank(rng):
    """(15a) without covariance: antisymmetric e with k_nu R_l e_{mu nu l} = 0 is zero, k.R = 0."""
    pairs = [(m, n) for m in AXES for n in AXES if m < n]
    rows = []
    for _ in range(30):
        k, r = momentum(rng), momentum(rng)
        r = r - k * (k @ r) / (k @ k)
        for m in AXES:
            row = np.zeros((6, 4), complex)
            for i, (a, b) in enumerate(pairs):
                row[i] += ((a == m) * k[b] - (b == m) * k[a]) * r
            rows.append(row.ravel())
    return np.linalg.matrix_rank(np.array(rows), tol=1e-8)


# ---- the rules by algebra -------------------------------------------------------------

def check_algebra(rng):
    """Functions exp(p.x + k.y): derivatives on x give p, on y give k, on the diagonal p + k."""
    p, k, r = momentum(rng), momentum(rng), momentum(rng)
    top = p + k
    curl = -(np.multiply.outer(r, top) - EYE * (r @ top))       # C^1_{mu rho} on the function
    right = mix('mr,m->r', curl, p)
    rule = mix('mr,n->mnr', EYE, r) - mix('nr,m->mnr', EYE, r)  # t^mu R_nu - t^nu R_mu
    assert np.allclose(mix('mnr,m,n->r', rule, p, k), right)
    assert np.linalg.norm(right) > .1
    # (16): the improvement and the symmetric local term add up to a derivative on y
    half = mix('mnr,m->nr', rule, p) / 2 + curl / 2
    assert np.allclose(half, -(np.multiply.outer(r, k) - EYE * (r @ k)) / 2)
    assert np.allclose(mix('mnr,n->mr', rule, k) / 2 - curl / 2,
                       (np.multiply.outer(r, p) - EYE * (r @ p)) / 2)
    # (18): J is conserved on the diagonal, otherwise arbitrary
    j = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
    j = j - np.multiply.outer(top, top @ j) / (top @ top)
    assert np.allclose(top @ j, 0)
    left = mix('mrsa,m,r->sa', second_rule(j), p, k)
    want = -mix('s,m,ma->sa', top, p, j) + mix('rsa,r->sa', flux_theta(j, top), p)
    assert np.allclose(left, want) and np.linalg.norm(want) > .1
    skew = second_rule(j) - second_rule(j).swapaxes(1, 2)
    turn = mix('rsab,mb->mrsa', SPLUS, j) + mix('rm,sa->mrsa', EYE, j) - mix('sm,ra->mrsa', EYE, j)
    assert np.allclose(skew, -turn)
    # antisymmetric in the first pair and symmetric in the last pair: zero
    index = np.arange(64).reshape(4, 4, 4)
    unit = np.eye(64)
    rows = np.vstack([unit[index.ravel()] + unit[index.swapaxes(0, 1).ravel()],
                      unit[index.ravel()] - unit[index.swapaxes(1, 2).ravel()]])
    assert np.linalg.matrix_rank(rows) == 64


def second_rule(j):
    """The right side of (18), indices mu rho sigma alpha."""
    return (mix('ms,ra->mrsa', EYE, j) - mix('rs,ma->mrsa', EYE, j)
            + mix('mrab,sb->mrsa', SPLUS, j) / 2 + mix('srab,mb->mrsa', SPLUS, j) / 2
            - mix('smab,rb->mrsa', SPLUS, j) / 2)


def flux_theta(j, top):
    """q Theta_{rho sigma} by (33) of the algebra note, on a function with momentum top."""
    half = mix('rlab,l,sb->rsa', SPLUS, top, j) / 2
    return half + half.swapaxes(0, 1)


# ---- tree diagrams of the free theory -------------------------------------------------

def spinors(rng):
    return rng.normal(size=2) + 1j * rng.normal(size=2)


def affine(function, rng):
    """Value at zero and slope of an affine function of a vector; the affinity is tested."""
    start = momentum(rng)                                       # generic, away from the poles
    slope = np.array([function(start + e) - function(start) for e in EYE])
    zero = function(start) - np.tensordot(start, slope, 1)
    for _ in range(3):
        v = momentum(rng)
        assert np.allclose(function(v), zero + np.tensordot(v, slope, 1), atol=1e-8)
    return zero, slope


def components(tensor, axis):
    """Replace the spinor pair at axis, axis + 1 by a vector index."""
    return np.moveaxis(np.tensordot(BASE, tensor, axes=([1, 2], [axis, axis + 1])), 0, axis)


def check_two_currents(rng):
    """(14), (16) and the separated flux in T(Jbar J), with one field-strength line.

    The letters are a plus and a minus gluino. R is normalized by the contraction."""
    s, d, s2, d2 = (spinors(rng) for _ in range(4))
    first, second = np.outer(s, d), np.outer(s2, d2)
    shift, other = mix('mab,ab->m', BASE, first), mix('mab,ab->m', BASE, second)
    top = shift + other

    def tree(k):
        r = pair(k - shift)
        line = (mix('gb,ad->bdga', r, r) + mix('gd,ab->bdga', r, r)) / dot(r, r)
        return mix('b,h,cdga->bcghad', s, d2, line)             # Jbar_{b c}, J_{g h}; a, ad

    at_x = affine(lambda k: contract(k, tree(k)), rng)
    at_y = affine(lambda p: contract(p, np.moveaxis(tree(top - p), (2, 3), (0, 1))), rng)
    flux, back = (components(components(v[0], 0), 1) for v in (at_x, at_y))
    c = components(components(at_x[1], 1), 2)                   # mu, nu and rho of t^rho
    cbar = -components(components(at_y[1], 1), 2).swapaxes(0, 1)
    r = -mix('mab,ab->m', BASE, np.outer(s, d2)) / 2
    rule = mix('mr,n->mnr', EYE, r) - mix('nr,m->mnr', EYE, r)
    assert np.allclose(c + cbar, rule) and np.abs(rule).max() > .05
    assert not np.allclose(c - cbar, 0)                         # this scheme is not c = c'
    curl = -(np.multiply.outer(r, top) - EYE * (r @ top))
    dual = -mix('mnrs,r,s->mn', EPS4, top, r)
    found = [sign for sign in (1, -1)
             if np.allclose(flux - curl / 2 - sign * dual / 4, (flux - curl / 2 - sign * dual / 4).T)]
    assert len(found) == 1
    theta = flux - curl / 2 - found[0] * dual / 4               # nu, rho
    assert np.allclose(theta, -back + curl / 2 - found[0] * dual / 4)
    assert np.allclose(top @ theta, 0) and np.isclose(np.trace(theta), 0)
    assert np.abs(theta).max() > .05
    # (16) in the scheme c = c', for general momenta k at x and p at y
    p = momentum(rng)
    k = top - p
    want = theta + found[0] * dual / 4 - (np.multiply.outer(r, p) - EYE * (r @ p)) / 2
    assert np.allclose(flux + mix('mnr,m->nr', rule, k) / 2, want)
    want = -theta - found[0] * dual / 4 - (np.multiply.outer(r, k) - EYE * (r @ k)) / 2
    assert np.allclose(back - mix('mnr,n->mr', rule, p) / 2, want)


def check_current_tensor(rng):
    """(17) and (18) in T(J Theta): one gluino line and one field-strength line.

    J_{b c a} = F_{ab} l_c with a plus letter of F and a minus gluino outside. The two
    coefficients are fixed by the flux of Theta on J."""
    s, d, s2, d2 = (spinors(rng) for _ in range(4))
    first, second = np.outer(s, d), np.outer(s2, d2)
    one, two = mix('mab,ab->m', BASE, first), mix('mab,ab->m', BASE, second)
    top = one + two

    def symmetric(t):                                           # Theta_{g x h y}, plus g h
        t = t + t.swapaxes(-4, -2)
        return (t + t.swapaxes(-3, -1)) / 4

    def trees(k):
        r = pair(k - one)
        gluino = mix('a,b,gc,x,hy->bcagxhy', s, s, r, d2, r + second) / dot(r, r)
        r = pair(k - two)
        line = mix('ax,by->abxy', r, r)
        line = (line + line.swapaxes(0, 1)) / dot(r, r)
        field = mix('c,abxy,g,h->bcagxhy', d2, line, s, s)
        return symmetric(gluino), symmetric(field)

    j = components(mix('b,c,a->bca', s, d2, s), 0)              # mu, a

    def both(which):
        at_x = affine(lambda k: contract(k, trees(k)[which]), rng)
        at_y = affine(lambda p: contract(p, np.moveaxis(trees(top - p)[which], (3, 4), (0, 1))), rng)
        flux, c = (components(components(v, n), n + 1) for v, n in ((at_x[0], 1), (at_x[1], 2)))
        orbit, spin = (components(components(v, n), n + 2) for v, n in ((at_y[0], 0), (at_y[1], 1)))
        # flux a r s;  c m a r s;  orbit m a s;  spin r m a s
        return (mix('ars->rsa', flux), mix('mars->mrsa', c), mix('mas->msa', orbit),
                mix('rmas->mrsa', spin))

    parts = [both(which) for which in (0, 1)]
    table = np.array([part[2].ravel() for part in parts]).T
    orbit = -mix('s,ma->msa', top, j)                           # (d_s J_mu) on the function
    weight = np.linalg.lstsq(table, orbit.ravel(), rcond=None)[0]
    assert np.linalg.matrix_rank(table) == 2 and np.allclose(table @ weight, orbit.ravel())
    flux, c, _, spin = (sum(w * part[i] for w, part in zip(weight, parts)) for i in range(4))
    assert np.allclose(flux, flux_theta(j, top))                # (33) of the algebra note
    assert np.allclose(c, c.swapaxes(1, 2))
    turn = mix('rsab,mb->mrsa', SPLUS, j) + mix('rm,sa->mrsa', EYE, j) - mix('sm,ra->mrsa', EYE, j)
    assert np.allclose(spin - spin.swapaxes(1, 2), turn)        # (17)
    assert np.allclose(c - spin, second_rule(j)) and np.abs(turn).max() > .05   # (18)
    assert not np.allclose(c, 0) and not np.allclose(spin, turn / 2)


def main():
    rng = np.random.default_rng(20261225)
    check_table()
    check_exponents()
    check_scalars()
    check_tensors()
    assert free_rank(rng) == 24
    check_algebra(rng)
    print('local terms, tensors, exponents and the two rules by algebra: fine')
    check_two_currents(rng)
    print('free T(Jbar J): the rule (14), the flux and the contact (16) hold')
    check_current_tensor(rng)
    print('free T(J Theta): the rotation (17) and the rule (18) hold')
    print('PASS')


if __name__ == '__main__':
    main()
