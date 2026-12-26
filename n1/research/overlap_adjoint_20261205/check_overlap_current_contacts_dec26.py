"""Finite checks for overlap_current_contacts_dec26.md.

The contact maps of the two supercurrents and of the tensor act on labels whose
coefficients lie in a Grassmann algebra, so all labels are even. The consistency
relation of two divergences is solved for the contacts of two and three labels. The
result is compared with the closed forms, under exchange of labels, along different
routes, in another scheme of the tensor, under rotations, and with tree diagrams of the
free theory, which do not use the relation.
No estimate of the packets, no limit and no interacting integral is tested.
"""
import importlib.util
from itertools import permutations, product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_coinciding_ward_dec25.py')
_spec = importlib.util.spec_from_file_location('ward', _file)
ward = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ward)
VEC, EPS, EPS4, ONE, BASE = ward.VEC, ward.EPS, ward.EPS4, ward.EYE, ward.BASE
AXES = range(4)
SPIN = (ward.SPLUS, ward.SPIN[np.ix_(AXES, AXES, ward.MINUS, ward.MINUS)])
TWO, NIL = np.eye(2), np.zeros(4)
COUNT = [0]


def check(value, text):
    COUNT[0] += 1
    assert value, text


def close(a, b, text, tol=1e-8):
    check(np.allclose(a, b, atol=tol), text)


PLAN = {}


def mix(rule, *parts):
    key = (rule,) + tuple(np.shape(p) for p in parts)
    if key not in PLAN:
        PLAN[key] = np.einsum_path(rule, *parts, optimize=True)[0]
    return np.einsum(rule, *parts, optimize=PLAN[key])


# ---- Grassmann algebra: arrays with a last axis of length 16 --------------------------

SIZE = 16


def _sign(x, y):
    n, x = 0, x >> 1
    while x:
        n, x = n + bin(x & y).count('1'), x >> 1
    return -1 if n % 2 else 1


TABLE = np.zeros((SIZE,) * 3)
for _x, _y in product(range(SIZE), repeat=2):
    if not _x & _y:
        TABLE[_x, _y, _x | _y] = _sign(_x, _y)


def gmix(rule, a, b, *numbers):
    """einsum of two Grassmann arrays, in this order, and of arrays of numbers."""
    left, out = rule.split('->')
    parts = left.split(',')
    rule = ','.join([parts[0] + 'X', parts[1] + 'Y', 'XYZ'] + parts[2:]) + '->' + out + 'Z'
    return mix(rule, a, b, TABLE, *numbers)


def top(*bits):
    return sum(1 << b for b in bits)


def lift(array, bit=None):
    """The array times one odd generator, or times one."""
    unit = np.zeros(SIZE)
    unit[0 if bit is None else 1 << bit] = 1
    return np.multiply.outer(array, unit)


# ---- labels ---------------------------------------------------------------------------

# J, Jbar with their coefficients psi^{mu a}; f and g for rbar phi and r phibar; R; Theta
SHAPE = {'J': (4, 2), 'K': (4, 2), 'f': (), 'g': (), 'R': (4,), 'T': (4, 4)}


class Label:
    def __init__(self, **parts):
        self.part = {n: np.array(parts.get(n, np.zeros(s + (SIZE,))), complex)
                     for n, s in SHAPE.items()}

    def __getitem__(self, name):
        return self.part[name]

    def __add__(self, other):
        return Label(**{n: self[n] + other[n] for n in SHAPE})

    def __sub__(self, other):
        return Label(**{n: self[n] - other[n] for n in SHAPE})

    def only(self, names):
        return Label(**{n: self[n] for n in names})

    def flat(self):
        return np.concatenate([self[n].ravel() for n in SHAPE])

    def names(self):
        return {n for n in SHAPE if np.abs(self[n]).max() > 1e-9}


# ---- the contacts of one label --------------------------------------------------------

A = 1.0                                                         # the coefficient a
ORIENT = 1                                                      # the sign varsigma

LAMBDA, FLUX_R = [], []                     # rbar Lambda, r Lambdabar and the flux on R by (17)
for _side in (0, 1):
    _low, _flux = np.zeros((2, 8), complex), np.zeros((4, 2, 8), complex)
    for _n, _unit in enumerate(np.eye(8).reshape(8, 4, 2)):
        _j = mix('mbc,ma->bca', VEC, _unit)
        if _side == 0:
            _skew = (_j - _j.transpose(2, 1, 0)) / 2            # J_{[b|c|a]} = r eps_{ab} Lbar_c
            _low[:, _n] = _skew[0, :, 1] / EPS[0][1, 0]
            _q = _j - 4 / 3 * mix('ab,c->bca', EPS[0], _low[:, _n])
        else:
            _skew = (_j - _j.transpose(0, 2, 1)) / 2            # Jbar_{b[cd]} = rbar eps_{dc} L_b
            _low[:, _n] = _skew[:, 0, 1] / EPS[1][1, 0]
            _q = -_j + 4 / 3 * mix('dc,b->bcd', EPS[1], _low[:, _n])
        _flux[:, :, _n] = mix('mbc,bca->ma', BASE, _q)
    LAMBDA.append(_low.reshape(2, 4, 2))
    FLUX_R.append(_flux.reshape(4, 2, 4, 2))

# q_g J_{mu a} = [g, mu, a, k] d_k (r phibar), and the mirror image
FLUX_J = [2 / 3 * mix('mbc,gbcak->gmak', BASE, mix('ab,kgc->gbcak', EPS[0], VEC)
                      + mix('gb,kac->gbcak', EPS[0], VEC)),
          2 / 3 * mix('mbc,gbcak->gmak', BASE, mix('ac,kbg->gbcak', EPS[1], VEC)
                      + mix('gc,kba->gbcak', EPS[1], VEC))]
CURL1 = mix('nk,ml->mnkl', ONE, ONE) - mix('mn,kl->mnkl', ONE, ONE)        # d_k R_l in C^1_{mu nu}
CURL3 = EPS4                                                              # the same for C^3
PAIR = (mix('mad,nl->mnadl', VEC, ONE) - mix('nad,ml->mnadl', VEC, ONE)) / 2   # c = c'


def turn_current(spin):
    """s_{rho sigma}(J_{mu a}) = Sigma/2, the coefficient of J_{l b}."""
    return (mix('rsab,ml->rsmalb', spin, ONE) + mix('rm,sl,ab->rsmalb', ONE, ONE, TWO)
            - mix('sm,rl,ab->rsmalb', ONE, ONE, TWO)) / 2


def tensor_contact(spin):
    """c_{mu;rho sigma,a} from (18) of the note on coinciding points, the coefficient of J_{l b}."""
    rule = (mix('ms,rl,ab->mrsalb', ONE, ONE, TWO) - mix('rs,ml,ab->mrsalb', ONE, ONE, TWO)
            + mix('mrab,sl->mrsalb', spin, ONE) / 2 + mix('srab,ml->mrsalb', spin, ONE) / 2
            - mix('smab,rl->mrsalb', spin, ONE) / 2)
    return rule + turn_current(spin).transpose(2, 0, 1, 3, 4, 5)


TURN_J = [turn_current(s) for s in SPIN]
TURN_R = (mix('rm,sl->rsml', ONE, ONE) - mix('sm,rl->rsml', ONE, ONE)) / 2
WITH_T = [tensor_contact(s) for s in SPIN]
FLUX_T = [-(mix('mkab,nl->mnaklb', s, ONE) + mix('nkab,ml->mnaklb', s, ONE)) / 2 for s in SPIN]


def evenly(t):
    t = (t + t.transpose(0, 1, 3, 2, 4, 5)) / 2
    return (t + t.transpose(0, 1, 2, 3, 5, 4)) / 2


TURN_T = [evenly(mix('ra,sc,bd->rsabcd', ONE, ONE, ONE) - mix('sa,rc,bd->rsabcd', ONE, ONE, ONE)),
          evenly(mix('ra,sc,bd->rsabcd', ONE, ONE, ONE) + mix('sa,rc,bd->rsabcd', ONE, ONE, ONE)),
          mix('rs,ac,bd->rsabcd', ONE, ONE, ONE),
          evenly(mix('ab,rc,sd->rsabcd', ONE, ONE, ONE))]
TURN_T[2] = evenly(TURN_T[2])
TURN_T[3] = (TURN_T[3] + TURN_T[3].swapaxes(0, 1)) / 2
TENSOR = [TURN_T[0] + (TURN_T[2] - TURN_T[3]) / 2]              # s_{rho sigma}(Theta_{ab})


def one(side, eps, p, label, l):
    """C_eps(p; label(l)) for J (side 0) and Jbar (side 1). A derivative of a field is -(p + l)."""
    total, out = p + l, Label()
    part, same, other = out.part, 'JK'[side], 'KJ'[side]
    part['gf'[side]] += -A * gmix('g,ma,gmak,k->', eps, label[same], FLUX_J[side], -total)
    t = VEC if side == 0 else VEC.swapaxes(1, 2)                # t[r, own index, other index]
    pair = (PAIR.transpose(1, 0, 2, 3, 4) if side == 0 else PAIR.transpose(0, 1, 3, 2, 4))
    curl = (2 * side - 1) * CURL1 / 2 + ORIENT * CURL3 / 4
    part['T'] += -A * gmix('a,mb,rab->mr', eps, label[other], t)
    part['R'] += -A * gmix('a,mb,rab,mrkl,k->l', eps, label[other], t, curl, -total)
    part['R'] += -A * gmix('a,mb,nmabl,n->l', eps, label[other], pair, p)
    part['T'] = (part['T'] + part['T'].swapaxes(0, 1)) / 2
    part[same] += gmix('a,m,malb->lb', eps, label['R'], FLUX_R[side])
    part[other] += gmix('a,,alb->lb', eps, label['fg'[side]], LAMBDA[1 - side])
    part[same] += gmix('a,mn,mnaklb,k->lb', eps, label['T'], FLUX_T[side], -total)
    part[same] += gmix('a,rs,mrsalb,m->lb', eps, label['T'], WITH_T[side], p)
    return out


def shift(xi, p, label, l, turn=None):
    """C_xi(p; label(l)) for xi^nu Theta_{mu nu}: the translation and p_mu s_{mu nu}."""
    total, out = p + l, Label()
    for name, shape in SHAPE.items():
        if name == 'T' and turn is None:
            assert np.abs(label['T']).max() < 1e-12, 'two tensors at one point'
            continue
        i = 'abcd'[:len(shape)]
        out.part[name] += gmix('n,' + i + ',n->' + i, xi, label[name], -total)
    for side, name in enumerate('JK'):
        out.part[name] += gmix('s,ma,rsmalb,r->lb', xi, label[name], TURN_J[side], p)
    out.part['R'] += gmix('s,m,rsml,r->l', xi, label['R'], TURN_R, p)
    if turn is not None:
        out.part['T'] += gmix('s,ab,rsabcd,r->cd', xi, label['T'], turn, p)
    return out


def current(side, eps, k):
    """eps^a k_mu J_{mu a} as a label."""
    return Label(**{'JK'[side]: mix('aX,m->maX', eps, k)})


def wedge(k, xi):
    t = mix('n,rX->nrX', k, xi)
    return Label(T=(t + t.swapaxes(0, 1)) / 2)


# ---- the relation of two divergences --------------------------------------------------

def vector(s1, e1, s2, e2):
    """xi in C_1(p; k J_2) - C_2(k; p J_1) = xi^r (p + k)_n Theta_{nr}."""
    if s1 == s2:
        return np.zeros((4, SIZE), complex)
    if s1 == 1:
        return -A * gmix('d,a,rad->r', e1, e2, VEC)
    return A * gmix('d,a,rad->r', e2, e1, VEC)


def bracket(s1, e1, p, s2, e2, k, label, l):
    """The left side of the relation for one label, without the contacts of two labels."""
    return (one(s2, e2, k, one(s1, e1, p, label, l), p + l)
            - one(s1, e1, p, one(s2, e2, k, label, l), k + l)
            + shift(vector(s1, e1, s2, e2), p + k, label, l))


def divergence(value, total, text):
    """eta with value = total_mu J_mu(eta); everything else in value has to vanish."""
    out = []
    for name in 'JK':
        eta = mix('m,maX->aX', np.conj(total), value[name]) / np.vdot(total, total)
        close(value[name], mix('m,aX->maX', total, eta), text)
        out.append(eta)
    close(value.only('fgRT').flat(), 0, text)
    return out


PROBE = np.array([.7, -1.3, .4, 1.1])


def remainder(s1, e1, s2, e2, label):
    return divergence(bracket(s1, e1, NIL, s2, e2, NIL, label, PROBE), PROBE, 'remainder')


def second(s1, e1, s2, psi, label):
    """C_1(psi J_2, label) without momentum, from the coefficient of k_nu in the relation."""
    out = Label()
    for nu in AXES:
        if np.abs(psi[nu]).max():
            eta = remainder(s1, e1, s2, psi[nu], label)
            out = out - bracket(s1, e1, NIL, s2, psi[nu], ONE[nu], label, NIL)
            for name, h in zip('JK', eta):
                out.part[name][nu] += h
    return out


# ---- a current, the tensor and a second current ---------------------------------------

def turned(side, eps, xi):
    """eta(p, k) = p_m a_m + k_m b_m with C_eps(p; k Theta_xi) - C_xi(k; p J_eps) = (p+k) J(eta)."""
    a = gmix('m,a->ma', xi, eps)
    b = -gmix('n,b,mnba->ma', xi, eps, SPIN[side]) / 2
    return a, b


def bracket_t(side, eps, p, xi, k, label, l, eta):
    momentum = mix('m,maX->aX', p, eta[0]) + mix('m,maX->aX', k, eta[1])
    return (shift(xi, k, one(side, eps, p, label, l), p + l, TENSOR[0])
            - one(side, eps, p, shift(xi, k, label, l), k + l)
            + one(side, momentum, p + k, label, l) if np.abs(eps).max() else Label())


def with_tensor(side, eps, p, h, k, label, l):
    """C_eps(p; h Theta(k), label(l)) for a current in the label, h symmetric."""
    out = Label()
    if not np.abs(h).max() or not np.abs(label.flat()).max():
        return out

    def value(q, xi, eta, pp=NIL, ll=NIL):
        return bracket_t(side, eps, pp, xi, q, label, ll, eta)
    for n in AXES:
        xi = h[n]
        eta = turned(side, eps, xi)
        at_n = value(ONE[n], xi, eta)
        out = out - at_n.only('JKT')
        cross = value(ONE[n], xi, eta, p, l) - at_n - value(NIL, xi, eta, p, l)
        polar = value(k + ONE[n], xi, eta) - value(k, xi, eta) - at_n
        out = out - cross.only('fgR') - polar.only('fgR')
        for r in range(n, 4):
            xi = mix('r,X->rX', k, h[n, r])
            eta = turned(side, eps, xi)
            if n == r:
                out = out + value(ONE[n], xi, eta).only('fgR')
            else:
                out = out + (value(ONE[n] + ONE[r], xi, eta) - value(ONE[n], xi, eta)
                             - value(ONE[r], xi, eta)).only('fgR')
    return out


# ---- two labels and four currents -----------------------------------------------------

def two(side, eps, p, first, k, other, l):
    """C_eps(p; first(k), other(l)) for currents and bilinears and at most one tensor."""
    out = Label()
    for x, y, half in ((first, other, 'JKfgR'), (other, first, 'fgR')):
        for s, name in enumerate('JK'):
            if np.abs(x[name]).max():
                for names in ('JK', 'fgR'):
                    if names in half:
                        out = out + second(side, eps, s, x[name], y.only(names))
    return (out + with_tensor(side, eps, p, first['T'], k, other.only('JK'), l)
            + with_tensor(side, eps, p, other['T'], l, first.only('JK'), k))


def bracket_two(s1, e1, p, s2, e2, k, u, l, v, m):
    """The relation for two labels u(l), v(m) without the contacts of three labels."""
    def order(sa, ea, pa, sb, eb, pb):
        return (two(sb, eb, pb, one(sa, ea, pa, u, l), pa + l, v, m)
                + two(sb, eb, pb, u, l, one(sa, ea, pa, v, m), pa + m)
                + one(sb, eb, pb, two(sa, ea, pa, u, l, v, m), pa + l + m))
    out = order(s1, e1, p, s2, e2, k) - order(s2, e2, k, s1, e1, p)
    for x, at, y, b in ((u, l, v, m), (v, m, u, l)):
        for side, eta in enumerate(remainder(s1, e1, s2, e2, x)):
            if np.abs(eta).max() > 1e-12:
                out = out + one(side, eta, p + k + at, y, b)
    return out


def third(s1, e1, s2, psi, u, v):
    """C_1(psi J_2, u, v), from the coefficient of k_nu."""
    out = Label()
    for nu in AXES:
        out = out - bracket_two(s1, e1, NIL, s2, psi[nu], ONE[nu], u, NIL, v, NIL)
    return out


# ---- tests ----------------------------------------------------------------------------

def rand(rng, *shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def labels(rng, bit):
    return {'J': Label(J=lift(rand(rng, 4, 2), bit)), 'K': Label(K=lift(rand(rng, 4, 2), bit)),
            'R': Label(R=lift(rand(rng, 4))), 'f': Label(f=lift(rand(rng))),
            'g': Label(g=lift(rand(rng)))}


PAIRS = ((1, 0), (0, 1), (0, 0), (1, 1))


def check_lowest(rng):
    """Relation without a label: the tensor for J, Jbar and nothing for equal currents."""
    for s1, s2 in PAIRS:
        p, k = rand(rng, 4), rand(rng, 4)
        e1, e2 = lift(rand(rng, 2), 0), lift(rand(rng, 2), 1)
        value = one(s1, e1, p, current(s2, e2, k), k) - one(s2, e2, k, current(s1, e1, p), p)
        close(value.flat(), wedge(p + k, vector(s1, e1, s2, e2)).flat(), 'lowest relation')
    for side in (0, 1):
        p, k = rand(rng, 4), rand(rng, 4)
        eps, xi = lift(rand(rng, 2), 0), lift(rand(rng, 4))
        value = one(side, eps, p, wedge(k, xi), k) - shift(xi, k, current(side, eps, p), p)
        a, b = turned(side, eps, xi)
        eta = divergence(value, p + k, 'current and tensor')[side]
        close(eta, mix('m,maX->aX', p, a) + mix('m,maX->aX', k, b), 'field-dependent parameter')


def check_one(rng):
    """The relation for one label at general momenta, and the remainders (R)."""
    for s1, s2 in PAIRS:
        e1, e2 = rand(rng, 2), rand(rng, 2)
        g1, g2 = lift(e1, 0), lift(e2, 1)
        for name, label in labels(rng, 2).items():
            p, k, l = rand(rng, 4), rand(rng, 4), rand(rng, 4)
            value = (bracket(s1, g1, p, s2, g2, k, label, l)
                     + second(s1, g1, s2, mix('m,aX->maX', k, g2), label)
                     - second(s2, g2, s1, mix('m,aX->maX', p, g1), label))
            eta = divergence(value, p + k + l, 'relation for one label')
            want = [np.zeros(2, complex), np.zeros(2, complex)]
            if name in 'JK':
                psi, own = label[name][..., top(2)], 'JK'.index(name)
                if s1 != s2:
                    ebar, eps = (e1, e2) if s1 else (e2, e1)
                    want[own] = mix('d,mad,a,mb->b', ebar, VEC, eps, psi) / 2
                    if own == 0:
                        want[0] = want[0] + mix('d,mad,ma,b->b', ebar, VEC, psi, eps) / 4
                    else:
                        want[1] = want[1] + mix('a,mad,md,b->b', eps, VEC, psi, ebar) / 4
                elif own != s1:
                    t = VEC if s1 == 0 else VEC.swapaxes(1, 2)
                    want[s1] = -(mix('a,mad,md,b->b', e1, t, psi, e2)
                                 + mix('a,mad,md,b->b', e2, t, psi, e1)) / 4
            for side in (0, 1):
                close(eta[side][:, top(0, 1, 2)], A * want[side], 'remainder of ' + name)


def edge(sign, flux):
    """The coefficient of -d_nu in (sign C^1/2 + C^3/4)_{l r}, with R replaced by flux."""
    return (sign * (mix('nr,l...->lrn...', ONE, flux) - mix('lr,n...->lrn...', ONE, flux)) / 2
            + ORIENT * mix('lrns,s...->lrn...', EPS4, flux) / 4)


def closed_equal(side):
    """X of the current with two currents of the other kind, indices d; n b; l a; J_{mB}."""
    t = VEC if side == 1 else VEC.swapaxes(1, 2)                # t[r, index of the pair, index of eps]
    own = 1 - side
    inner = WITH_T[own].transpose(0, 1, 2, 3, 4, 5) + edge(2 * side - 1, FLUX_R[own]).transpose(
        2, 0, 1, 3, 4, 5)                                       # n l r b m B
    return A * (mix('rad,nlrbmB->dnblamB', t, inner) - mix('rbd,nrlamB->dnblamB', t, TURN_J[own]))


def closed_mixed(side):
    """X of the current with (same, other), indices a; n b; l d; J_{mB} of the same kind."""
    t = VEC if side == 0 else VEC.swapaxes(1, 2)
    pair = PAIR if side == 0 else PAIR.transpose(1, 0, 3, 2, 4)
    contact = WITH_T[side].transpose(1, 2, 0, 3, 4, 5)          # l r n b m B
    flux = FLUX_T[side].transpose(0, 1, 3, 2, 4, 5)             # l r n b m B
    half = edge(2 * side - 1, FLUX_R[side])                     # l r n a m B
    if side == 0:
        shifted = mix('lnbds,samB->anbldmB', pair, FLUX_R[0])
    else:
        shifted = mix('nlbds,samB->anbldmB', PAIR.transpose(0, 1, 3, 2, 4), FLUX_R[1])
    return A * (mix('rad,lrnbmB->anbldmB', t, contact - flux)
                - mix('rbd,lrnamB->anbldmB', t, flux + half) + shifted
                + mix('lad,nm,bB->anbldmB', t, ONE, TWO) / 4 + mix('lbd,nm,aB->anbldmB', t, ONE, TWO) / 4)


def check_two(rng):
    """Two labels: closed forms, exchange, and which of the contacts vanish."""
    full = top(0, 1, 2)
    for side in (0, 1):
        e, u, v = rand(rng, 2), rand(rng, 4, 2), rand(rng, 4, 2)
        eps, first, other = lift(e, 0), lift(u, 1), lift(v, 2)
        mine, their = 'JK'[side], 'KJ'[side]
        value = second(side, eps, 1 - side, first, Label(**{their: other}))
        swap = second(side, eps, 1 - side, other, Label(**{their: first}))
        close(value.flat(), swap.flat(), 'exchange of two currents')
        check(value.names() == {their}, 'two currents of the other kind')
        close(value[their][..., full], -mix('d,nb,la,dnblamB->mB', e, u, v, closed_equal(side)),
              'closed form, equal currents')
        value = second(side, eps, side, first, Label(**{their: other}))
        swap = second(side, eps, 1 - side, other, Label(**{mine: first}))
        close(value.flat(), swap.flat(), 'two routes for the mixed contact')
        check(value.names() == {mine}, 'mixed currents')
        close(value[mine][..., full], -mix('a,nb,ld,anbldmB->mB', e, u, v, closed_mixed(side)),
              'closed form, mixed currents')
        value = second(side, eps, side, first, Label(**{mine: other}))
        close(value.flat(), 0, 'two currents of the same kind')
        # bilinears
        pair = top(0, 1)
        r, z = rand(rng, 4), rand(rng)
        field = Label(R=lift(r))
        close(second(side, eps, side, first, field).flat(), 0, 'same current with R')
        value = second(side, eps, 1 - side, first, field)
        t = mix('a,nd,rad->nr', e, u, VEC if side == 0 else VEC.swapaxes(1, 2))
        want = (-mix('ns,n->s', t, r) / 3 + mix('sl,l->s', t, r) / 2 + mix('nn,s->s', t, r) / 3
                - (1 - 2 * side) * ORIENT * mix('nr,l,nlsr->s', t, r, EPS4) / 6)
        close(value['R'][:, pair], -A * want, 'current of the other kind with R')
        check(value.names() == {'R'}, 'the contact with R is R')
        for name in 'fg':
            field = Label(**{name: lift(z)})
            close(second(side, eps, 1 - side, first, field).flat(), 0, 'other current with a scalar')
            value = second(side, eps, side, first, field)
            if name == 'fg'[side]:
                want = (3 / 4 * mix('a,sb,ab->s', e, u, EPS[side])
                        + mix('a,nb,nsac,cb->s', e, u, SPIN[side], EPS[side]) / 2)
                close(value['R'][:, pair], -(1 - 2 * side) * A * z * want, 'current with a scalar')
            else:
                close(value.flat(), 0, 'scalar of the other chirality')


def check_tensor(rng):
    """The contact of the tensor with a current next to it, and the tensor with itself."""
    for side in (0, 1):
        eps, xi = lift(rand(rng, 2), 0), lift(rand(rng, 4))
        eta = turned(side, eps, xi)
        for name, label in labels(rng, 1).items():
            p, k, l = rand(rng, 4), rand(rng, 4), rand(rng, 4)
            value = bracket_t(side, eps, p, xi, k, label, l, eta)
            if name in 'JK':
                value = value + with_tensor(side, eps, p, wedge(k, xi)['T'], k, label, l)
                check(with_tensor(side, eps, p, wedge(k, xi)['T'], k, label, l).names()
                      <= ({'gf'[side]} if name == 'JK'[side] else {'T', 'R'}), 'fields next to Theta')
            close(value.flat(), 0, 'relation for a current, the tensor and ' + name)
    p, k = rand(rng, 4), rand(rng, 4)
    x, z = lift(rand(rng, 4)), lift(rand(rng, 4))
    value = shift(x, p, wedge(k, z), k, TENSOR[0]) - shift(z, k, wedge(p, x), p, TENSOR[0])
    total = p + k
    basis = [mix('r,sX->rsX', total, y) for y in
             (mix('rX,,->rX', x, p @ z[:, 0], 1), mix('rX,,->rX', x, k @ z[:, 0], 1),
              mix('rX,,->rX', z, p @ x[:, 0], 1), mix('rX,,->rX', z, k @ x[:, 0], 1),
              lift(p * (x[:, 0] @ z[:, 0])), lift(k * (x[:, 0] @ z[:, 0])))]
    basis = np.array([((b + b.swapaxes(0, 1)) / 2)[..., 0].ravel() for b in basis]).T
    found = np.linalg.lstsq(basis, value['T'][..., 0].ravel(), rcond=None)[0]
    close(mix('ij,j->i', basis, found), value['T'][..., 0].ravel(), 'two tensors')


def check_three(rng):
    """Three currents: one value along all routes, and independent of the tensor scheme."""
    e, a, b, c = (lift(rand(rng, *shape), i) for i, shape in enumerate(((2,), (4, 2), (4, 2), (4, 2))))
    kept = TENSOR[0]
    for side in (0, 1):
        mine, their = 'JK'[side], 'KJ'[side]
        x, y, z = Label(**{mine: a}), Label(**{their: b}), Label(**{their: c})
        value = third(side, e, side, a, y, z)
        check(value.names() == {'R'} and np.abs(value['R']).max() > 1, 'three currents give R')
        close(value.flat(), third(side, e, 1 - side, b, x, z).flat(), 'second route')
        close(value.flat(), third(side, e, 1 - side, c, y, x).flat(), 'third route')
        TENSOR[0] = kept + .7 * TURN_T[1] + .4 * (TURN_T[2] + TURN_T[3])
        close(value.flat(), third(side, e, side, a, y, z).flat(), 'other tensor scheme')
        TENSOR[0] = kept
        for p, q, r in ((side, side, side), (side, side, 1 - side), (1 - side, 1 - side, 1 - side)):
            names = ['JK'[i] for i in (p, q, r)]
            other = third(side, e, p, a, Label(**{names[1]: b}), Label(**{names[2]: c}))
            close(other.flat(), 0, 'three currents without R')
        globals()['A'] = 1.7
        close(third(side, e, side, a, y, z).flat(), value.flat() * 1.7 ** 2, 'three currents: the square of a')
        globals()['A'] = 1.0
    # the whole relation at general momenta: nothing but the coefficients of p and k
    for (s1, s2), names in product(((0, 0), (1, 0), (1, 1)), ('JJ', 'JK', 'KK')):
        e2 = lift(rand(rng, 2), 1)
        u, v = Label(**{names[0]: b}), Label(**{names[1]: c})
        p, k, l, m = (rand(rng, 4) for _ in range(4))
        value = (bracket_two(s1, e, p, s2, e2, k, u, l, v, m)
                 + third(s1, e, s2, mix('m,aX->maX', k, e2), u, v)
                 - third(s2, e2, s1, mix('m,aX->maX', p, e), u, v))
        close(value.flat(), 0, 'relation for two labels', 1e-7)


def check_rotation(rng):
    """The contacts of three currents are covariant under all complex rotations."""
    for side in (0, 1):
        rotate_three(rng, side)


def rotate_three(rng, side):
    data = [rand(rng, 2), rand(rng, 4, 2), rand(rng, 4, 2), rand(rng, 4, 2)]
    w = rand(rng, 4, 4)
    w = w - w.T
    spin = [mix('rs,rsab->ab', w, s) / 2 for s in SPIN]

    def value(e, a, b, c):
        name = 'KJ'[side]
        out = third(side, lift(e, 0), side, lift(a, 1), Label(**{name: lift(b, 2)}), Label(**{name: lift(c, 3)}))
        return out['R'][:, top(0, 1, 2, 3)]

    def turn(x, kind):                                          # on the coefficients of the labels
        out = -mix('ab,...a->...b', spin[kind], x)
        return out - mix('ls,lb->sb', w, x) if x.ndim == 2 else out
    change = np.zeros(4, complex)
    for i, kind in enumerate((side, side, 1 - side, 1 - side)):
        change = change + value(*[turn(x, kind) if j == i else x for j, x in enumerate(data)])
    close(change, -mix('ls,l->s', w, value(*data)), 'three currents are covariant')
    check(np.abs(change).max() > 1, 'the rotation acts')


def check_scalar_terms(rng):
    """The numbers of two currents: polynomials n, n' with k.n = k.n' are divergences of one u."""
    k = rand(rng, 4)
    for degree in (2, 4):
        c, d = rand(rng, 4, 4), rand(rng, 4, 4)
        c, d = c - c.T, d - d.T
        w, x, base = rand(rng, 4), rand(rng, 4), rand(rng, 4, 4)

        def scale(q):
            return (w @ q) ** (degree - 2)

        def left(q):                                            # n_nu = k_mu (base + ...) scale
            return scale(q) * (q @ base) * (x @ q)

        def right(q):                                           # n'_mu = (...) k_nu plus a transverse one
            return scale(q) * ((base @ q) * (x @ q)) + scale(q) * (c @ q) * (d @ q @ x)
        close(k @ left(k), k @ right(k), 'compatible numbers')

        def grad(f, q, h=1e-3):                                 # central differences, exact to order 4
            rows = [(8 * (f(q + h * e) - f(q - h * e)) - (f(q + 2 * h * e) - f(q - 2 * h * e))) / (12 * h)
                    for e in ONE]
            return np.array(rows)                               # [mu, component]
        first = grad(left, k) / degree

        def rest(q):
            return right(q) - (grad(left, q) / degree) @ q
        g = grad(rest, k)
        u = first + (degree * g.T + g) / (degree ** 2 - 1)
        close(k @ u, left(k), 'first divergence of the numbers', 1e-4)
        close(u @ k, right(k), 'second divergence of the numbers', 1e-4)


def check_two_tensors():
    """Bilinears with two derivatives in the divergence of Theta Theta: all of them are removable."""
    pairs = [(a, b) for a in AXES for b in range(a, 4)]
    place = {}
    for i, (a, b) in enumerate(pairs):
        place[a, b] = place[b, a] = i

    def d(l, m, n, r, s):
        return (place[l, m] * 4 + n) * 10 + place[r, s]

    def g(l, m, n, r, s):
        return 400 + (l * 10 + place[m, n]) * 10 + place[r, s]
    rows, entries = {}, []

    def expand(n, s, ps, ks, total, column, sign):
        for choice in product((0, 1), repeat=len(ks)):          # k = P - p
            p = tuple(sorted(ps + [i for i, c in zip(ks, choice) if c]))
            rest = tuple(sorted(total + [i for i, c in zip(ks, choice) if not c]))
            if len(rest) <= 1:                                  # at most one derivative on the field
                row = rows.setdefault((n, s, p, rest), len(rows))
                entries.append((row, column, sign * (-1) ** sum(choice)))
    for l, m, n, r, s in product(AXES, repeat=5):
        expand(n, s, [m, l], [r], [], d(l, m, n, r, s), 1)
        expand(n, s, [m], [r], [l], g(l, m, n, r, s), 1)
        expand(n, s, [m], [r, l], [], d(l, r, s, m, n), -1)
        expand(n, s, [m], [r], [l], g(l, r, s, m, n), -1)
    system = np.zeros((len(rows), 800))
    for row, column, value in entries:
        system[row, column] += value
    removable = np.zeros((800, 400))
    for l, m, n in product(AXES, repeat=3):
        for r, s in pairs:
            weight = 1 if l == m else .5
            removable[d(l, m, n, r, s), g(l, m, n, r, s) - 400] += weight
            removable[d(l, m, n, r, s), g(l, r, s, m, n) - 400] -= weight
            removable[g(l, m, n, r, s), g(l, r, s, m, n) - 400] = 1
    close(np.einsum('ij,jk->ik', system, removable), 0, 'removable terms solve the relation')
    check(np.linalg.matrix_rank(removable) == 400, 'rank of the removable terms')
    check(800 - np.linalg.matrix_rank(system) == 400, 'no other solution')


def check_counting():
    """Local terms allowed for currents and bilinears: (10) of the note and 4 - sigma."""
    allowed = []
    for currents, bilinears in product(range(9), range(5)):
        if currents + bilinears < 2:
            continue
        sigma = currents / 2 + bilinears
        fields = [w for w in (3, 3.5, 4) if w <= 4 - sigma and (2 * w) % 2 == currents % 2]
        if fields:
            allowed.append((currents, bilinears, fields))
    check(allowed == [(2, 0, [3])], 'only pairs of currents have a counterterm with a field')
    contacts = {}
    for currents, bilinears in product(range(9), range(5)):
        if currents + bilinears >= 2:
            bound = 5 - 1 / 2 - currents / 2 - bilinears
            fields = [w for w in (3, 3.5, 4) if w <= bound and (2 * w) % 2 == (currents + 1) % 2]
            if fields:
                contacts[currents, bilinears] = fields
    check(contacts == {(2, 0): [3.5], (1, 1): [3], (3, 0): [3]}, 'contacts of two and three labels')
    tensor = {}
    for currents, bilinears in product(range(9), range(5)):
        if currents + bilinears >= 2:
            bound = 4 - currents / 2 - bilinears                # one derivative on x is needed
            fields = [w for w in (3, 3.5, 4) if w <= bound and (2 * w) % 2 == currents % 2]
            if fields:
                tensor[currents, bilinears] = fields
    check(tensor == {(2, 0): [3]}, 'tensor with two labels')


def check_freedom():
    """Finite terms for a pair of currents allowed by the proper signed permutations."""
    count_r, count_s, order = 0, 0, 0
    gamma = [np.array(g) for g in ward.GAMMA]
    for perm in permutations(AXES):
        for signs in product((1, -1), repeat=4):
            g = np.zeros((4, 4))
            for i, j in enumerate(perm):
                g[j, i] = signs[i]
            if np.linalg.det(g) < 0:
                continue
            order += 1
            rows = [np.kron(np.eye(4), gamma[m].T) - np.kron(sum(g[n, m] * gamma[n] for n in AXES), np.eye(4))
                    for m in AXES]                              # M gamma_m = g_{nm} gamma_n M
            _, size, basis = np.linalg.svd(np.vstack(rows))
            check(size[-1] < 1e-9 < size[-2], 'one lift')
            lifted = basis[-1].conj().reshape(4, 4)
            plus = lifted[np.ix_(ward.PLUS, ward.PLUS)]
            plus = plus / np.sqrt(np.linalg.det(plus) + 0j)
            count_r += np.trace(g) ** 4
            count_s += ((np.trace(g) * np.trace(plus)) ** 2
                        - np.trace(np.dot(g, g)) * np.trace(np.dot(plus, plus))) / 2
    check(order == 192, 'order of the group')
    close(count_r / order, 5, 'Jbar J: five terms with R')
    close(count_s / order, 2, 'J J: two terms for each charged scalar')


# ---- tree diagrams of the free theory -------------------------------------------------

def check_free(rng):
    """X of Jbar with two J in the connected tree diagrams, in the standard scheme.

    Outside are a gluino of the first J and a field strength of the second one, and the
    exchanged diagram. One number, the propagator of the gluino, is fitted."""
    dot, pair, comp, affine = ward.dot, ward.pair, ward.components, ward.affine
    s, d, s1, x2 = (rand(rng, 2) for _ in range(4))
    q1, q2 = (mix('mab,ab->m', BASE, np.outer(a, b)) for a, b in ((s1, d), (s, x2)))
    total = q1 + q2
    value_j = comp(mix('b,c,a->bca', s, d, s), 0)

    def strength(r):
        r = pair(r)
        return (mix('gc,ad->cdga', r, r) + mix('gd,ac->cdga', r, r)) / dot(r, r)

    def gluino(r):
        r = pair(r)
        return r / dot(r, r)

    def triple(k, l):                                           # Jbar_{mu d} J_{nu a} J_{la e}
        t = mix('cdga,h,m,e,bn->bcdghamne', strength(k - q1), d, s, s, gluino(l - q2))
        return comp(comp(comp(t, 0), 2), 4)

    def with_r(l):                                              # R_sigma J_{la e}
        return comp(comp(-mix('x,m,e,yn->yxmne', d, s, s, gluino(l - q2)), 0), 1) / 2

    def with_theta(l):                                          # J_{la a} Theta_{nu rho}, two lines
        def symmetric(t):
            t = t + t.swapaxes(-4, -2)
            return (t + t.swapaxes(-3, -1)) / 4
        r = pair(l - q2)
        lines = [mix('a,b,gc,x,hy->bcagxhy', s, s, r, d, r + np.outer(s1, d)) / dot(r, r)]
        r = pair(l - q1)
        line = mix('ax,by->abxy', r, r)
        lines.append(mix('c,abxy,g,h->bcagxhy', d, (line + line.swapaxes(0, 1)) / dot(r, r), s, s))
        return [comp(comp(comp(symmetric(t), 0), 2), 3) for t in lines]
    parts = [affine(lambda p, i=i: np.tensordot(p, with_theta(total - p)[i], axes=(0, 2)), rng)
             for i in (0, 1)]
    table = np.array([z.ravel() for z, _ in parts]).T
    flux = -mix('r,ma->mar', total, value_j)                    # the flux of Theta is d_rho
    weight = np.linalg.lstsq(table, flux.ravel(), rcond=None)[0]
    close(mix('ij,j->i', table, weight), flux.ravel(), 'flux of Theta on J')
    found = sum(a * slope for a, (_, slope) in zip(weight, parts))
    to_theta = mix('mrlaqb,qb->mlar', TURN_J[0], value_j) - found
    close(to_theta, to_theta.transpose(3, 1, 2, 0), 'the change of T(Theta J) is symmetric')
    # the change of T(Jbar J) from the diagrams to c = c', as a multiple of R
    left, right = [], []
    for _ in range(6):
        a, b, a2, b2 = (rand(rng, 2) for _ in range(4))
        q = mix('mab,ab->m', BASE, np.outer(a, b))
        both = q + mix('mab,ab->m', BASE, np.outer(a2, b2))

        def tree(k, a=a, b2=b2, q=q):
            return mix('b,h,cdga->bcghad', a, b2, strength(k - q))
        at_x = affine(lambda k: ward.contract(k, tree(k)), rng)
        at_y = affine(lambda p, both=both: ward.contract(p, np.moveaxis(tree(both - p), (2, 3), (0, 1))), rng)
        c, cbar = comp(at_x[1], 1), -comp(at_y[1], 1).swapaxes(0, 1)
        r = -mix('mab,ab->m', BASE, np.outer(a, b2)) / 2
        close(c + cbar, mix('mad,n->mnad', VEC, r) - mix('nad,m->mnad', VEC, r), 'the rule (14)')
        left.append(r)
        right.append(((cbar - c) / 2).ravel())
    change = np.linalg.lstsq(np.array(left), np.array(right), rcond=None)[0].reshape(4, 4, 4, 2, 2)
    e, u, v = rand(rng, 2), rand(rng, 4, 2), rand(rng, 4, 2)

    def half(number, k, l, u, v):
        p = total - k - l
        pair_label = one(1, lift(e, 0), p, Label(J=lift(u, 1)), k)
        r_line = number * mix('sle,le->s', with_r(l), v)
        theta = mix('lens,le->ns', sum(a * t for a, t in zip(weight, with_theta(l))), v)
        theta = theta + mix('mlar,la->mr', to_theta, v)
        out = -number * mix('m,mdnale,d,na,le->', p, triple(k, l), e, u, v)
        out = out - mix('m,d,na,smnad,s->', p, e, u, change, r_line)
        return (out - mix('nr,nr->', pair_label['T'][..., top(0, 1)], theta)
                - mix('s,s->', pair_label['R'][:, top(0, 1)], r_line))
    data = []
    for _ in range(5):
        k, l = rand(rng, 4), rand(rng, 4)
        zero = half(0, k, l, u, v) - half(0, l, k, v, u)
        data.append((half(1, k, l, u, v) - half(1, l, k, v, u) - zero, zero))
    data = np.array(data)
    number = np.linalg.lstsq(data[1:, :1] - data[:1, :1], data[0, 1] - data[1:, 1], rcond=None)[0][0]
    want = -mix('d,nb,la,dnblamB,mB->', e, u, v, closed_equal(1), value_j)
    close(number * data[:, 0] + data[:, 1], want, 'the diagrams give X', 1e-6)
    check(abs(want) > .1 and abs(number) > .1, 'the test is not empty')


def main():
    rng = np.random.default_rng(20261226)
    check_counting()
    check_freedom()
    check_lowest(rng)
    check_one(rng)
    check_two(rng)
    globals()['A'] = 1.7                                            # the closed forms are linear in a
    check_two(rng)
    globals()['A'] = 1.0
    print('one and two labels: the relation, its remainders and the closed forms hold')
    check_tensor(rng)
    check_two_tensors()
    check_three(rng)
    check_rotation(rng)
    print('three labels: one value along all routes, in two schemes of the tensor')
    check_scalar_terms(rng)
    check_free(rng)
    print('free tree diagrams: the contact of three currents agrees')
    print('PASS', COUNT[0])


if __name__ == '__main__':
    main()
