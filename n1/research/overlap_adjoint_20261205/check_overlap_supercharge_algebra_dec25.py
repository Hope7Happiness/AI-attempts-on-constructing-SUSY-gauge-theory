"""Finite checks for overlap_supercharge_algebra_dec25.md.

The channels of the double cover, the rank of the null relations at the full
scale, the quadratic fields of the free theory with their conserved currents
and fluxes, the free table, the free rotation and dilatation of a letter, the
closure of the exact table at a generic momentum with its invariant pairings,
the rotation of the charges, and the exponents of the estimates.
No estimate of the packets, no limit and no interacting integral is tested.
"""
import importlib.util
from itertools import permutations, product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_supercharge_action_dec25.py')
_spec = importlib.util.spec_from_file_location('action', _file)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
AXES, GAMMA, CHIR, EYE = base.AXES, base.GAMMA, base.CHIR, base.EYE
CHARGE, BACK, PLUS, MINUS = base.CHARGE, base.BACK, base.PLUS, base.MINUS
VEC = np.array([(g @ BACK)[np.ix_(PLUS, MINUS)] for g in GAMMA])        # t^mu
EPS = {0: BACK[np.ix_(PLUS, PLUS)], 1: BACK[np.ix_(MINUS, MINUS)]}      # plus, minus
SPIN = np.array([[(a @ b - b @ a) / 4 for b in GAMMA] for a in GAMMA])  # S_{mu nu}
EPS4 = np.zeros((4,) * 4)
for _p in permutations(AXES):
    EPS4[_p] = np.linalg.det(EYE[list(_p)])


def mix(*parts):
    return np.einsum(*parts, optimize=True)


def null(rows, tol=1e-9):
    """Columns that span the kernel."""
    _, s, vh = np.linalg.svd(rows)
    return vh[int((s > tol * s[0]).sum()):].conj().T


# ---- channels -----------------------------------------------------------------------

GROUP = np.array(base.base.double_cover())
SIDE = {0: GROUP[:, PLUS][:, :, PLUS], 1: GROUP[:, MINUS][:, :, MINUS]}


def spin(two, side):
    """Character of the spin two/2."""
    t = np.trace(SIDE[side], axis1=1, axis2=2).real
    chi = [np.ones_like(t), t]
    while len(chi) <= two:
        chi.append(t * chi[-1] - chi[-2])
    return chi[two]


def count(*characters):
    value = np.mean(np.prod(characters, axis=0))
    assert np.isclose(value, round(value))
    return int(round(value))


def check_channels():
    """Irreducible parts are written (2j, 2j')."""
    def ch(a, b):
        return spin(a, 0) * spin(b, 1)
    assert len(GROUP) == 384
    vec, plus, minus = ch(1, 1), ch(1, 0), ch(0, 1)
    assert np.allclose(vec, [np.trace(base.base.vector(u)) for u in GROUP])
    one = {-1: [(2, 1), (0, 3), (0, 1)], 1: [(1, 2), (3, 0), (1, 0)]}    # V_{7/2} by charge
    for parts in one.values():
        for a, b in product(parts, repeat=2):
            assert count(ch(*a), ch(*b)) == (a == b)
    assert count(minus, *[sum(ch(*p) for p in one[-1])]) == 1            # Qbar on U
    assert count(plus * vec, sum(ch(*p) for p in one[-1])) == 2          # Q on R, and J
    zero = 2 * ch(0, 0) + ch(4, 0) + ch(0, 4) + 3 * ch(2, 2) + ch(2, 0) + ch(0, 2)
    two = 2 * vec + ch(3, 1) + ch(1, 3)
    assert (round(zero[0]), round(two[0])) == (45, 24)                   # the identity is first
    assert np.allclose(GROUP[0], EYE)
    assert count(ch(3, 1), ch(1, 3)) == 1 and count(vec, ch(3, 1)) == 0
    assert count(vec * vec, zero) == 10 and count(ch(0, 0), zero) == 2
    assert count(vec * plus * plus, two) == 6 and count(vec, two) == 2
    form = ch(2, 0) + ch(0, 2)                                           # two-forms
    assert count(form * vec, vec) == 2 and count(form, ch(0, 0)) == 0
    assert count(form, ch(2, 2) + ch(4, 0) + ch(0, 4)) == 0
    turn = [i for i, u in enumerate(GROUP) if np.allclose(u, CHIR)]      # x -> -x
    assert len(turn) == 1 and np.allclose(base.base.vector(CHIR), -EYE)
    i = turn[0]
    assert np.allclose([vec[i], zero[i], two[i]], [-4, 45, -24])
    return 69 - 45, 40 - 24


def check_readings():
    """Rank of the relations: K_{ab mu} and the derivative of a bilinear."""
    e, ranks = 1e-4, []
    slope = [(base.base.overlap(e * EYE[m]) - base.base.overlap(-e * EYE[m])) / (2 * e) for m in AXES]

    def leibniz(a, b, m):
        k, w = np.zeros((2, 4, 4, 4), complex)
        k[a, b, m], k[b, a, m], w[a, b, m], w[b, a, m] = 1, -1, 1, -1
        return np.concatenate([k.ravel(), w.ravel()])

    def motion(a, row, others):                            # X_a . (P D P X)_row
        k = np.zeros((4, 4, 4), complex)
        for b, m in product(others, AXES):
            k[a, b, m] = slope[m][row, b]
        return np.concatenate([k.ravel(), np.zeros(64)])
    zero = [leibniz(a, b, m) for a, b, m in product(PLUS, MINUS, AXES)]
    two = [leibniz(*s, m) for s in (PLUS, MINUS) for m in AXES]
    for own, other in ((PLUS, MINUS), (MINUS, PLUS)):
        zero += [motion(a, b, other) for a, b in product(own, own)]
        two += [motion(a, b, own) for a, b in product(own, other)]
    for rows in (np.array(zero), np.array(two)):
        ranks.append((np.linalg.matrix_rank(rows, tol=1e-3),
                      np.linalg.matrix_rank(rows[:, :64], tol=1e-3)))
    assert ranks == [(24, 23), (16, 16)], ranks             # one relation is lost without w
    return ranks, np.array(zero + two)


# ---- quadratic fields of the free theory --------------------------------------------

KINDS = {'F+': ('a', 0), 'X+': ('b', 1), 'X-': ('c', 1), 'F-': ('d', 0)}  # particle, parity
PAIRS = [(a, b) for i, a in enumerate('abcd') for b in 'abcd'[i:]]


def wave(letter, kind, own, dot):
    if KINDS[letter][0] != kind:
        return np.zeros((2,) * (1 + (letter[0] == 'F')), complex)
    s = own if letter[1] == '+' else dot
    return np.outer(s, s) if letter[0] == 'F' else s


def quadratic(first, second, points, slopes=(0, 0)):
    """Two-particle amplitudes of (d^i A)(d^j B), all pairs of particles."""
    out = []
    for one, two in PAIRS:
        for legs in points:
            def side(letter, n, kind, leg):
                w = wave(letter, kind, *leg)
                return np.multiply.outer(np.outer(*leg), w) if n else w

            def order(k, p):
                return np.multiply.outer(side(first, slopes[0], k[0], p[0]),
                                         side(second, slopes[1], k[1], p[1]))
            sign = -1 if KINDS[first][1] and KINDS[second][1] else 1
            out.append(order((one, two), legs) + sign * order((two, one), legs[::-1]))
    return np.stack(out, axis=-1)


def check_relations(rows, rng, n=6):
    """The relations vanish on the two-particle amplitudes; a profile d_mu g gives -d_mu."""
    points = [tuple((rng.normal(size=2) + 1j * rng.normal(size=2),
                     rng.normal(size=2) + 1j * rng.normal(size=2)) for _ in range(2)) for _ in range(n)]
    back = np.linalg.inv(VEC.reshape(4, 4).T).reshape(4, 2, 2)
    k, w = np.zeros((2, 4, 4, 4, n * len(PAIRS)), complex)
    for one, two in product(('X+', 'X-'), repeat=2):
        block = np.ix_(*(PLUS if x == 'X+' else MINUS for x in (one, two)))
        k[block] = mix('mbc,abcez->aemz', back, quadratic(one, two, points, (0, 1)))
        w[block] = k[block] + mix('mbc,bcaez->aemz', back, quadratic(one, two, points, (1, 0)))
    fields = np.concatenate([k.reshape(64, -1), -w.reshape(64, -1) / 2])
    assert np.abs(rows @ fields).max() < 1e-6 * np.abs(fields).max()


def rank(rows):
    return np.linalg.matrix_rank(rows, tol=1e-8 * np.linalg.norm(rows, 2))


def kron(types):
    out = np.ones((len(GROUP), 1, 1), complex)
    for t in types:
        out = mix('gij,gkl->gikjl', out, SIDE[t]).reshape(len(GROUP), 2 * out.shape[1], -1)
    return out


def couplings(index, fields, rng, generic):
    """A basis of the covariant fields with the given spinor indices."""
    left, rows = kron(index), []
    for types, field in fields:
        right, size = kron(types), 2**len(types)
        for _ in range(12):
            m = rng.normal(size=(2**len(index), size))
            m = mix('gij,jk,glk->il', left, m, right.conj()) / len(GROUP)
            rows.append(m @ field.reshape(size, -1))
    rows = np.array(rows)
    u, s, _ = np.linalg.svd(rows[..., generic].reshape(len(rows), -1), full_matrices=False)
    keep = s > 1e-8 * s[0]
    return mix('ik,ijs->kjs', u[:, keep].conj(), rows).reshape((-1,) + (2,) * len(index) + rows.shape[-1:])


def check_free_fields(rng, n=30):
    def spinor():
        return rng.normal(size=2) + 1j * rng.normal(size=2)
    points = [((spinor(), spinor()), (spinor(), spinor())) for _ in range(n)]
    for _ in range(4):                                     # total momentum zero: the flux
        s, d = spinor(), spinor()
        points.append(((s, d), (s, -d)))
    m = len(points)
    generic = np.array([i % m < n for i in range(m * len(PAIRS))])
    total = np.stack([sum(np.outer(*leg) for leg in legs) for _ in PAIRS for legs in points], axis=-1)
    zero = [((0, 0, 0, 0), quadratic('F+', 'F+', points)), ((0, 0, 1, 1), quadratic('F+', 'F-', points)),
            ((1, 1, 1, 1), quadratic('F-', 'F-', points)),
            ((0, 1, 0, 1), quadratic('X+', 'X-', points, (1, 0))),
            ((0, 0, 1, 1), quadratic('X+', 'X-', points, (0, 1)))]
    two = [[((0, 1, 0, 0), quadratic('X+', 'X+', points, (1, 0)))],
           [((0, 1, 1, 1), quadratic('X-', 'X-', points, (1, 0)))]]

    def flat(fields):
        return np.vstack([f.reshape(-1, f.shape[-1])[:, generic] for _, f in fields])
    assert [rank(flat(zero)), rank(flat(zero[:3])), rank(flat(zero[3:]))] == [45, 21, 24]
    assert [rank(flat(f)) for f in two] == [12, 12]

    def divergence(c):                                     # first two indices with the momentum
        return mix('nab...s,cds,ac,bd->n...s', c, total, np.linalg.inv(EPS[0]), np.linalg.inv(EPS[1]))

    def conserved(c, *more):
        rows = np.concatenate([f(c)[..., generic].reshape(len(c), -1) for f in (divergence,) + more], 1)
        if np.linalg.norm(rows) < 1e-8:
            return c
        k = null(rows.T, 1e-7)
        return mix('nk,n...->k...', k, c)

    def fluxes(c):                                         # rank at total momentum zero
        rows = c[..., ~generic].reshape(len(c), -1)
        return np.linalg.matrix_rank(rows, tol=1e-7)

    def swap(c):
        return c - np.moveaxis(c, (1, 2, 3, 4), (3, 4, 1, 2))
    tensor = couplings((0, 1, 0, 1), zero, rng, generic)
    keep, even = conserved(tensor), conserved(tensor, swap)
    assert (len(tensor), len(keep), len(even)) == (10, 4, 2)
    assert (fluxes(keep), fluxes(even)) == (2, 2)          # the other two have no flux
    trace = mix('nabcds,ac,bd->ns', even, np.linalg.inv(EPS[0]), np.linalg.inv(EPS[1]))
    assert np.abs(trace).max() < 1e-8
    # both have flux on one kind of letter only, up to a change of the basis
    legs = np.array([PAIRS[i // m] for i in range(m * len(PAIRS))])
    for pair in (('a', 'd'), ('b', 'c')):
        pick = ~generic & (legs == pair).all(1)
        assert np.linalg.matrix_rank(even[..., pick].reshape(2, -1), tol=1e-7) == 1
    pair = couplings((0, 1, 0, 0), two[0] + two[1], rng, generic)
    flip = np.swapaxes(pair, 3, 4)
    sizes, kept = [], []
    for part in (pair + flip, pair - flip):
        u, s, _ = np.linalg.svd(part[..., generic].reshape(len(part), -1), full_matrices=False)
        part = mix('nk,n...->k...', u[:, s > 1e-8 * s[0]].conj(), part)
        sizes.append(len(part))
        kept.append(conserved(part))
    assert sizes == [4, 2] and [len(k) for k in kept] == [3, 0]
    assert fluxes(kept[0]) == 1                            # flux on letters of minus chirality
    pick = ~generic & (legs == ('b', 'b')).all(1)
    assert np.abs(kept[0][..., pick]).max() > 1e-3
    pick = ~generic & (legs == ('c', 'c')).all(1)
    assert np.abs(kept[0][..., pick]).max() < 1e-8
    return check_free_table(points[:n], total[..., generic])


def check_free_table(points, total):
    """The two iterated fluxes on X_b X_b' in units of c_0."""
    inverse = [np.linalg.inv(EPS[k]) for k in (0, 1)]
    energy = mix('bacds->bcads', quadratic('F+', 'F-', points))
    one = mix('adbcs->bcads', quadratic('X+', 'X-', points, (1, 0)))
    two = mix('badcs->bcads', quadratic('X+', 'X-', points, (0, 1)))
    plain = quadratic('X+', 'X-', points)
    first, second = one + energy, energy - two             # T and T~, indices b b' a a'
    assert np.allclose(first - second, mix('ads,bcs->bcads', total, plain))
    for t in (first, second):
        d = mix('bcads,xys,bx,cy->ads', t, total, *inverse)
        assert np.abs(d).max() < 1e-9 * np.abs(t).max() * np.abs(total).max()
        assert np.abs(mix('bcads,ba,cd->s', t, *inverse)).max() < 1e-9
    # vectors: V_{bb'} = sum t^mu V_mu
    back = np.linalg.inv(VEC.reshape(4, 4).T).reshape(4, 2, 2)
    mean = mix('mbc,nad,bcads->mns', back, back, (first + second) / 2)
    curl = mix('mnrl,rz,lz->mnz', EPS4, mix('rad,adz->rz', back, total), mix('lbc,bcz->lz', back, plain))
    odd = (mean - mean.swapaxes(0, 1)) / 2
    assert np.allclose(odd, curl / 4) and np.abs(odd).max() > 1e-2     # (1/4) C3
    return .25


# ---- one letter ---------------------------------------------------------------------

def check_letter(rng):
    """Rotations and the dilatation by the free tensor around one letter."""
    k = rng.normal(size=3)
    p = np.append(k, 1j * np.linalg.norm(k))
    u = mix('m,mij->ij', p, GAMMA) @ (rng.normal(size=4) + 1j * rng.normal(size=4))
    form = np.array([CHARGE @ g for g in GAMMA])

    def flux(weight, radius):
        out = 0
        for normal, w in base.sphere(radius):
            x = radius * normal
            s, slash = x @ x, mix('m,mij->ij', x, GAMMA) @ BACK
            far = -slash / s**2
            slope = -(np.array([g @ BACK for g in GAMMA]) / s**2 - 4 * np.multiply.outer(x, slash) / s**3)
            field, value = np.exp(1j * p @ x) * u, weight(x)
            for a, b in ((normal, value), (value, normal)):
                m = mix('m,mij->ij', a, form)
                out = out - w / 2 * (mix('a,ab,n,nbe->e', field, m, b, slope)
                                     - 1j * (b @ p) * mix('ae,ab,b->e', far, m, field))
        return out
    unit = np.array([flux(lambda x, m=m: EYE[m], .3) for m in AXES])
    want = 1j * np.outer(p, u)
    norm = np.vdot(want, unit) / np.vdot(want, want)
    assert np.allclose(unit, norm * want, rtol=1e-5) and np.isclose(norm, -4 * np.pi**2)
    for r, s in ((1, 0), (2, 1), (3, 0)):
        got = flux(lambda x, r=r, s=s: x[r] * EYE[s] - x[s] * EYE[r], .3) / norm
        assert np.allclose(got, SPIN[r, s] @ u, atol=1e-5 * np.abs(u).max())
    assert np.allclose(flux(lambda x: x, .3) / norm, 1.5 * u, rtol=1e-5)
    for r, s, m in product(AXES, repeat=3):                # the vector X^T C gamma gamma_5 X
        if r != s:
            a = CHARGE @ GAMMA[m] @ CHIR
            got = SPIN[r, s].T @ a + a @ SPIN[r, s]
            want = CHARGE @ ((r == m) * GAMMA[s] - (s == m) * GAMMA[r]) @ CHIR
            assert np.allclose(got, want)
    return norm.real


# ---- the exact table ----------------------------------------------------------------

class Module:
    """phi, phibar, R, Theta, J, Jbar at one momentum, 12 + 12 coordinates."""

    def __init__(self, momentum, a, tau, taubar, quarter=.25, sign=-1., ratio=4 / 3):
        self.p, self.a, self.d = momentum, a, mix('mab,m->ab', VEC, momentum)
        size, d, (e, f) = 24, self.d, (EPS[0], EPS[1])
        one = np.eye(size, dtype=complex)
        phi, bar, vec = one[0], one[1], one[2:6]
        pairs = [(i, j) for i in AXES for j in AXES if i <= j]
        rows = np.zeros((4, 10), complex)
        for c, (i, j) in enumerate(pairs):
            rows[j, c] += momentum[i]
            if i != j:
                rows[i, c] += momentum[j]
        free = null(rows)
        theta = np.zeros((4, 4, size), complex)
        for c, (i, j) in enumerate(pairs):
            theta[i, j, 6:12] = theta[j, i, 6:12] = free[c]
        free = null(mix('m,ab->amb', momentum, np.eye(2)).reshape(2, 8)).reshape(4, 2, 6)
        cur, mir = np.zeros((2, 4, 2, size), complex)
        cur[..., 12:18], mir[..., 18:] = free, free
        cs, ms, vs = (mix('mbc,m...->bc...', VEC, v) for v in (cur, mir, vec))
        lbar = mix('bcaz,ab->cz', cs, e) / (e * e).sum() / tau
        lam = mix('bcdz,dc->bz', ms, f) / (f * f).sum() / taubar
        assert np.allclose((cs - cs.transpose(2, 1, 0, 3)) / 2, tau * mix('ab,cz->bcaz', e, lbar))
        div, trace = momentum @ vec, mix('mmz->z', theta)
        self.x, self.xbar = trace + 1.5 * div, trace - 1.5 * div
        big, bigbar = -a * self.x / taubar, -a * self.xbar / tau
        one_, dual = mix('n,mz->mnz', momentum, vec) - mix('mn,z->mnz', EYE, div), \
            mix('mnrs,r,sz->mnz', EPS4, momentum, vec)
        low = [mix('mbc,nad,mnz->bcadz', VEC, VEC, a * (theta + s * one_ + quarter * dual))
               for s in (.5, -.5)]
        k, kbar = -ratio * tau, ratio * taubar
        self.fields = dict(phi=phi[None], bar=bar[None], lam=lam, lbar=lbar, big=big[None],
                           bigbar=bigbar[None], vec=vs, cur=cs, mir=ms, theta=theta)

        # d_{ba'} L_a - d_{aa'} L_b = eps_{ba} (dL)_{a'}, and the same with dots exchanged
        y = mix('bd,az->badz', d, lam)
        self.dlam = mix('badz,ba->dz', y - y.swapaxes(0, 1), e) / (e * e).sum()
        y = mix('ac,dz->cdaz', d, lbar)
        self.dlbar = mix('cdaz,cd->az', y - y.swapaxes(0, 1), f) / (f * f).sum()

        def lift(block, field):
            y = mix('mlga,l,naz->gmnz', SPIN[np.ix_(AXES, AXES, block, block)], momentum, field)
            return sign / 2 * (y + y.swapaxes(1, 2))
        zero = np.zeros((2, 1, size))
        self.plus = dict(
            phi=lam[:, None], bar=zero, lam=mix('gb,z->gbz', e, big) / 2,
            lbar=a * mix('gc,z->gcz', d, bar), big=zero, bigbar=2 * a * self.dlbar[:, None],
            vec=mix('bcaz->abcz', cs) + k * mix('ab,cz->abcz', e, lbar),
            cur=-k * a / 2 * (mix('ab,gc,z->gbcaz', e, d, bar) + mix('gb,ac,z->gbcaz', e, d, bar)),
            mir=mix('bcadz->abcdz', low[1]), theta=lift(PLUS, cur))
        self.minus = dict(
            phi=zero, bar=lbar[:, None], lam=a * mix('bd,z->dbz', d, phi),
            lbar=mix('dc,z->dcz', f, bigbar) / 2, big=2 * a * self.dlam[:, None], bigbar=zero,
            vec=-mix('bcdz->dbcz', ms) + kbar * mix('dc,bz->dbcz', f, lam),
            cur=mix('bcadz->dbcaz', low[0]),
            mir=kbar * a / 2 * (mix('dc,be,z->ebcdz', f, d, phi) + mix('ec,bd,z->ebcdz', f, d, phi)),
            theta=lift(MINUS, mir))

    def charges(self):
        """Matrices that act on coordinates from the right, and the largest contradiction."""
        names = ('phi', 'bar', 'vec', 'cur', 'mir', 'theta')
        rows = np.vstack([self.fields[n].reshape(-1, 24) for n in names])
        out, gap = [], 0
        for table in (self.plus, self.minus):
            for g in (0, 1):
                image = np.vstack([table[n][g].reshape(-1, 24) for n in names])
                m = np.linalg.lstsq(rows, image, rcond=None)[0]
                gap = max(gap, np.abs(rows @ m - image).max())
                for n in ('lam', 'lbar', 'big', 'bigbar'):  # the dependent fields
                    gap = max(gap, np.abs(self.fields[n].reshape(-1, 24) @ m - table[n][g].reshape(-1, 24)).max())
                out.append(m)
        assert np.linalg.matrix_rank(rows) == 24
        return out, gap

    def defect(self):
        q, gap = self.charges()
        for i, j in product((0, 1), repeat=2):
            gap = max(gap, np.abs(q[i] @ q[j] + q[j] @ q[i]).max(),
                      np.abs(q[2 + i] @ q[2 + j] + q[2 + j] @ q[2 + i]).max(),
                      np.abs(q[i] @ q[2 + j] + q[2 + j] @ q[i] - self.a * self.d[i, j] * np.eye(24)).max())
        return gap


def check_module(rng):
    p = rng.normal(size=4) + 1j * rng.normal(size=4)
    data = p, 1.7, .6 - .3j, .8 + .5j
    good = Module(*data)
    assert good.defect() < 1e-11
    for wrong in (dict(quarter=-.25), dict(quarter=.5), dict(sign=1.), dict(sign=-.5), dict(ratio=1.)):
        assert Module(*data, **wrong).defect() > .1, wrong
    assert np.allclose(mix('mab,mcd->abcd', VEC, VEC), -2 * mix('ac,bd->abcd', EPS[0], EPS[1]))
    # the divergence of R: qbar X = -2 taubar dLambda, qbar Xbar = 0
    q, _ = good.charges()
    for d in (0, 1):
        assert np.allclose(good.x @ q[2 + d], -2 * data[3] * good.dlam[d])
        assert np.allclose(good.xbar @ q[2 + d], 0) and np.allclose(good.x @ q[d], 0)
    # pairings <A B> with momenta p and -p that all four charges leave invariant
    other = Module(-p, *data[1:])
    r, _ = other.charges()
    parity = np.diag([1.] * 12 + [-1.] * 12)
    rows = [np.kron(m, np.eye(24)) + np.kron(parity, n) for m, n in zip(q, r)]
    pairs = null(np.vstack([np.kron(parity, parity) - np.eye(576)] + rows)).T.reshape(-1, 24, 24)
    assert len(pairs) >= 2
    seen = 0
    for g in pairs:

        def value(a, b):
            return a @ g @ b
        scalar = value(good.fields['phi'][0], other.fields['bar'][0])
        seen = max(seen, abs(scalar))
        big = value(good.fields['big'][0], other.fields['bigbar'][0])
        assert np.isclose(big, 4 * data[1]**2 * (p @ p) * scalar)
        assert np.isclose(value(good.x, other.xbar), 4 * data[2] * data[3] * (p @ p) * scalar)
        for a, b in ((good.x, other.x), (good.xbar, other.xbar)):
            assert abs(value(a, b)) < 1e-9
    assert seen > 1e-3
    return len(pairs)


def check_turn(rng):
    """The commutator of a rotation and a charge, as an identity for each current.

    For J exp(ikx), also without conservation, the flux of x_rho q Theta_{mu sigma} - (rho sigma)
    is -S_{rho sigma} J_mu(d_mu f) plus the pairings of J_mu with d_mu(x_rho d_lambda f)."""
    k = rng.normal(size=4)
    j = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    top, slope = np.exp(-k @ k / 2), -k * np.exp(-k @ k / 2)
    # int exp(ikx) x_r d_m f for the transform exp(-k^2/2) of f
    moment = -(EYE * top + np.outer(slope, k))
    y = mix('mlab,l,nb->mna', SPIN, 1j * k, j)
    got = mix('rm,msa->rsa', moment, -(y + y.swapaxes(0, 1)) / 2)
    rest = mix('slab,b,rl->rsa', SPIN, -1j * (k @ j), moment) / 2
    main = mix('rsab,b->rsa', SPIN, -1j * top * (k @ j))
    assert np.allclose(got - got.swapaxes(0, 1), rest - rest.swapaxes(0, 1) - main)
    assert np.abs(main).max() > 1e-3
    for r, s, m in product(AXES, repeat=3):                # J_mu = gamma(F) gamma_mu X
        if r != s:
            assert np.allclose(GAMMA[m] @ SPIN[r, s] - SPIN[r, s] @ GAMMA[m],
                               (r == m) * GAMMA[s] - (s == m) * GAMMA[r])


def check_vacuum(rng):
    """Kernels G_{mu nu rho}(z) of degree -3, conserved in mu and in nu, have equal fluxes."""
    def kernel(z):
        s = z @ z
        return np.array([mix('mn,r->mnr', EYE, z), mix('m,nr->mnr', z, EYE), mix('n,mr->mnr', z, EYE),
                         mix('m,n,r->mnr', z, z, z) / s, mix('mnrs,s->mnr', EPS4, z)]) / s**2
    rows, h = [], 1e-4
    for z in rng.normal(size=(4, 4)):
        z = z / np.linalg.norm(z)
        slope = np.array([kernel(z + h * v) - kernel(z - h * v) for v in EYE]) / (2 * h)
        rows += [mix('lklnr->knr', slope).reshape(5, -1).T, mix('lkmlr->kmr', slope).reshape(5, -1).T]
    keep = null(np.vstack(rows), 1e-5).T.real
    assert len(keep) == 3
    first = np.array([.25, 1, .25, .25, 0])                # sphere averages of n_mu G and n_nu G
    second = np.array([.25, .25, 1, .25, 0])
    assert np.allclose(keep @ first, keep @ second, atol=1e-6) and np.abs(keep @ first).max() > .1
    assert not np.allclose(first, second)


def check_identities(rng):
    """The spinor identities in the proof of the closure."""
    e, f = EPS[0], EPS[1]
    v = rng.normal(size=2)
    left = mix('ga,b->gab', e, v) - mix('gb,a->gab', e, v)
    assert np.allclose(left, mix('ba,g->gab', e, v))
    # eps^{bg} eps_{ab} is a multiple of the identity, so Z R = 0
    assert np.linalg.matrix_rank(np.linalg.inv(e) @ e.T) == 2
    # eps_ab eps_a'b' E_{cc'} symmetric under (bb') <-> (cc') has the solution zero only
    rows = []
    for a, x, b, y, c, z in product((0, 1), repeat=6):
        row = np.zeros((2, 2), complex)
        row[c, z] += e[a, b] * f[x, y]
        row[b, y] -= e[a, c] * f[x, z]
        rows.append(row.ravel())
    assert np.linalg.matrix_rank(np.array(rows)) == 4
    # A_{ab} eps_{a'b'} = -eps_{ab} B_{a'b'} leaves one number
    rows = []
    for a, x, b, y in product((0, 1), repeat=4):
        row = np.zeros(8, complex)
        row[2 * a + b], row[4 + 2 * x + y] = f[x, y], e[a, b]
        rows.append(row)
    kernel = null(np.array(rows))
    assert kernel.shape[1] == 1
    assert np.allclose(kernel[[0, 3], 0], 0) and np.isclose(kernel[1, 0], -kernel[2, 0])
    # the number of D on R: vacuum numbers m, m~, with r N = -4 m from the scalar part of T
    (tau, bar, m, w), unit = rng.normal(size=4), mix('mab,mcd->abcd', VEC, VEC)
    scalar = mix('ac,bd->abcd', e, f)
    n, nbar = -4 * m / tau, -4 * w / bar
    assert np.allclose(m * unit, tau / 2 * n * scalar) and np.allclose(w * unit, bar / 2 * nbar * scalar)
    total = (m - w) * unit + (4 / 3 * bar * nbar - 4 / 3 * tau * n) / 2 * scalar
    assert np.allclose(total, -(m - w) / 3 * unit)


# ---- the estimates ------------------------------------------------------------------

def check_partition(rng):
    """A smooth even partition that also reproduces linear functions."""
    nodes, weights = np.polynomial.legendre.leggauss(400)
    nodes = nodes / 2
    bump = weights * np.exp(-1 / (1 - 4 * nodes**2))
    bump = bump / bump.sum()
    for y in rng.uniform(-3, 3, size=6):
        k = np.arange(-8, 9)
        eta = (bump * np.maximum(0, 1 - np.abs(y - k[:, None] - nodes))).sum(1)
        assert np.isclose(eta.sum(), 1, atol=1e-6) and np.isclose(eta @ k, y, atol=1e-6)
        skew = (bump * np.maximum(0, 1 - np.abs(y - k[:, None] - nodes - .1))).sum(1)
        assert not np.isclose(skew @ k, y, atol=1e-3)


def check_weights():
    eps = .01
    size = eps - (4 - 3 - eps)                             # the pair of Theta and a bilinear
    assert np.isclose(size, -(1 - 2 * eps)) and size - .25 < -9 / 40
    assert 4 - 2 * 2.9 <= -9 / 5 + 1e-12 and 4 - 24 / 5 < -2 / 5
    assert np.isclose(2.9 - 14 / 5, .1)
    assert np.isclose(-4 + 14 / 5 + 1 + 14 / 5, 13 / 5)    # the mean of Theta in Lemma 3
    for m, n in product(range(1, 5), repeat=2):            # cells of a union of two sets
        for level in range(6):
            big = 14 / 5 * level
            assert max(m, n) * big <= (m + n) * big
    for gain, need in ((5, 4), (1 + 4, 4), (2 + 3, 4)):    # constant, linear and quadratic part
        assert gain - need >= 1
    # the lift of the derivative of a bilinear: neutral at the full scale only
    assert np.isclose(4 - 3 - 1, 0) and np.isclose(4 - 3 - .9, .1)


def check_logarithms():
    """A solution of the exact dilatation equation has no inverse logarithm."""
    n = np.array([[1j, 1], [1, -1j]]) / 2
    assert np.allclose(n @ n, 0)
    m = np.kron(n, np.eye(2)) + np.kron(np.eye(2), n)
    assert np.allclose(m @ m @ m, 0) and np.abs(m @ m).max() > .1
    t = np.array([10., 100., 1000.])
    paths = np.array([np.eye(4) - x * m + x * x * m @ m / 2 for x in t])
    smallest = [np.linalg.svd(np.vstack(paths))[1][-1]]
    assert smallest[0] > .5                                # no vector goes to zero


def main():
    rng = np.random.default_rng(20261225)
    np.seterr(divide='ignore', over='ignore', invalid='ignore')
    zero, two = check_channels()
    ranks, rows = check_readings()
    check_relations(rows, rng)
    assert (zero, two) == (ranks[0][0], ranks[1][0])
    quarter = check_free_fields(rng)
    norm = check_letter(rng)
    pairs = check_module(rng)
    check_turn(rng)
    check_vacuum(rng)
    check_identities(rng)
    check_partition(rng)
    check_weights()
    check_logarithms()
    print(f'null fields: {zero} of 69 and {two} of 40')
    print(f'free tensor: flux {norm / np.pi**2:.6f} pi^2, coefficient of the dual curl {quarter}')
    print(f'exact table closed on 12 + 12 coordinates, {pairs} invariant pairings')
    print('PASS')


if __name__ == '__main__':
    main()
