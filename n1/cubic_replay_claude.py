"""Independent replay of the three-gluino Ward coefficient of n1/cubic_obstruction.md (Claude).

Shares no code with n1/ward_vertices.py.
1. Clifford data: Dirac basis conjugated by an exact rational Cayley unitary; C, u, v solved
   from their defining relations.
2. Link vertex: spectral derivative of sign(H), H = gamma5 (D_W - 1), D = 1 + gamma5 sign(H),
   P_s(k) = (1 + s H(k)/omega(k))/2, with D_W read from its hopping terms.
3. Direct numerical differentiation of D[U] on a periodic 4^4 lattice (U(1) plane-wave link).
4. Explicit Grassmann algebra on theta_1, theta_2, theta_3, eta and su(2) structure constants.
5. Exact arithmetic in Q(i, sqrt 6) at cos t = 1/5; 40-digit arithmetic on a family of t.
"""

from itertools import permutations, product
import random

import mpmath
import numpy as np
from sympy import I, QQ, Matrix, Rational, eye, linsolve, simplify, sqrt, symbols, sympify, zeros


# ---------------------------------------------------------------- Clifford data (exact, SymPy)

def block(a, b, c, d):
    return Matrix.vstack(Matrix.hstack(a, b), Matrix.hstack(c, d))


def clifford_data():
    sigma = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix([[1, 0], [0, -1]]))
    dirac = [block(zeros(2), -I * sigma[j], I * sigma[j], zeros(2)) for j in range(3)]
    dirac.append(block(eye(2), zeros(2), zeros(2), -eye(2)))
    seed = Matrix([[1, 2 + I, -1, I], [0, -1, 1 - I, 2], [I, 1, 0, -2 + I], [1, -I, 2, 1]])
    kappa = (seed - seed.H) / 3
    rot = ((eye(4) - kappa) * (eye(4) + kappa).inv()).applyfunc(simplify)
    assert (rot * rot.H).applyfunc(simplify) == eye(4)
    gamma = [(rot * g * rot.H).applyfunc(simplify) for g in dirac]
    for m, n in product(range(4), repeat=2):
        assert (gamma[m] * gamma[n] + gamma[n] * gamma[m]).applyfunc(simplify) == 2 * int(m == n) * eye(4)
        assert gamma[m].H == gamma[m]
    g5 = (gamma[0] * gamma[1] * gamma[2] * gamma[3]).applyfunc(simplify)
    x = Matrix(4, 4, symbols("x0:16"))
    equations = [e for g in gamma for e in (x * g + g.T * x)] + list(x + x.T)
    (solution,) = linsolve(equations, list(x))
    free = sorted(set().union(*[e.free_symbols for e in solution]), key=str)
    assert len(free) == 1
    charge = Matrix(4, 4, [e.subs(free[0], 1) for e in solution]).applyfunc(simplify)
    gram = (charge.H * charge).applyfunc(simplify)
    assert gram == gram[0, 0] * eye(4) and gram[0, 0] != 0
    null = gamma[0] + I * gamma[3]
    (u,) = Matrix.vstack(null, g5 - eye(4)).nullspace()
    (v,) = Matrix.vstack(null, g5 + eye(4)).nullspace()
    vector = Matrix([(u.T * charge * g * v)[0] for g in gamma]).applyfunc(simplify)
    assert vector[1] == vector[2] == 0 and simplify(vector[3] - I * vector[0]) == 0
    u = (u * 2 * I / vector[0]).applyfunc(simplify)
    assert Matrix([(u.T * charge * g * v)[0] for g in gamma]).applyfunc(simplify) == Matrix([2 * I, 0, 0, -2])
    return gamma, g5, charge, u, v


# ---------------------------------------------------------------- generic small matrices

class Field:
    def __init__(self, kind):
        self.kind = kind
        if kind == "exact":
            self.domain = QQ.algebraic_field(I, sqrt(6))
            self.conv = lambda x: self.domain.from_sympy(sympify(x))
            self.zero_test = lambda x: x == self.domain.zero
        elif kind == "mp":
            def conv(x):
                if isinstance(x, (mpmath.mpc, mpmath.mpf)):
                    return mpmath.mpc(x)
                z = sympify(x).evalf(60)
                return mpmath.mpc(mpmath.mpf(str(z.as_real_imag()[0])), mpmath.mpf(str(z.as_real_imag()[1])))
            self.conv = conv
            self.zero_test = lambda x: abs(x) < mpmath.mpf(10) ** (-30)
        else:
            self.conv = lambda x: complex(sympify(x).evalf(30)) if not isinstance(x, (int, float, complex)) else complex(x)
            self.zero_test = lambda x: abs(x) < 1e-9
        self.zero, self.one, self.i = self.conv(0), self.conv(1), self.conv(I)
        self.half = self.conv(Rational(1, 2))


class Mat:
    def __init__(self, field, rows):
        self.f, self.rows = field, [list(r) for r in rows]

    @classmethod
    def of(cls, field, sym):
        return cls(field, [[field.conv(sym[i, j]) for j in range(sym.shape[1])] for i in range(sym.shape[0])])

    @classmethod
    def identity(cls, field, n=4):
        return cls(field, [[field.one if i == j else field.zero for j in range(n)] for i in range(n)])

    def __add__(self, other):
        return Mat(self.f, [[a + b for a, b in zip(r, s)] for r, s in zip(self.rows, other.rows)])

    def __sub__(self, other):
        return Mat(self.f, [[a - b for a, b in zip(r, s)] for r, s in zip(self.rows, other.rows)])

    def __mul__(self, other):
        if isinstance(other, Mat):
            cols = list(zip(*other.rows))
            out = []
            for r in self.rows:
                row = []
                for col in cols:
                    acc = self.f.zero
                    for a, b in zip(r, col):
                        acc = acc + a * b
                    row.append(acc)
                out.append(row)
            return Mat(self.f, out)
        return Mat(self.f, [[a * other for a in r] for r in self.rows])

    __rmul__ = __mul__

    def T(self):
        return Mat(self.f, [list(c) for c in zip(*self.rows)])

    def scalar(self):
        assert len(self.rows) == len(self.rows[0]) == 1
        return self.rows[0][0]

    def is_zero(self):
        return all(self.f.zero_test(a) for r in self.rows for a in r)


# ---------------------------------------------------------------- overlap kernel and vertex

class Theory:
    def __init__(self, field, sym):
        gamma, g5, charge, u, v = sym
        self.f = field
        self.gamma = [Mat.of(field, g) for g in gamma]
        self.g5 = Mat.of(field, g5)
        self.c = Mat.of(field, charge)
        self.u, self.v = Mat.of(field, u), Mat.of(field, v)
        self.one = Mat.identity(field)

    def slash(self, vector):
        out = Mat.identity(self.f) * self.f.zero
        for g, x in zip(self.gamma, vector):
            out = out + g * x
        return out


class Momentum:
    """Forward phases z = e^{ik}, inverse phases zi = e^{-ik}, continued omega."""

    def __init__(self, th, z, zi, omega):
        f = th.f
        self.th, self.z, self.zi, self.omega = th, z, zi, omega
        for a, b in zip(z, zi):
            assert f.zero_test(a * b - f.one)
        two_i = f.conv(2 * I)
        self.sin = [(a - b) / two_i for a, b in zip(z, zi)]
        self.d = [f.one - (a + b) * f.half for a, b in zip(z, zi)]
        self.mass = sum(self.d[1:], self.d[0]) - f.one
        norm = omega * omega - self.mass * self.mass
        for x in self.sin:
            norm = norm - x * x
        assert f.zero_test(norm)
        self.x = th.one * self.mass + th.slash([f.i * x for x in self.sin])
        self.dirac = th.one + self.x * (f.one / omega)
        h = th.g5 * self.x * (f.one / omega)
        self.proj = {1: (th.one + h) * f.half, -1: (th.one - h) * f.half}

    def opposite(self):
        return Momentum(self.th, self.zi, self.z, self.omega)


def wilson_link_derivative(th, out, inc, mu):
    """Hops -1/2(1-g_mu) U_mu(x) psi(x+mu), -1/2(1+g_mu) U_mu(x-mu)^{-1} psi(x-mu); U = e^A."""
    f = th.f
    forward = (th.one - th.gamma[mu]) * (-f.half * inc.z[mu])
    backward = (th.one + th.gamma[mu]) * (f.half * out.zi[mu])
    return forward + backward


def overlap_link_derivative(th, out, inc, mu):
    """Spectral first derivative of D = 1 + gamma5 sign(H) from momentum inc to momentum out."""
    dh = th.g5 * wilson_link_derivative(th, out, inc, mu)
    core = out.proj[1] * dh * inc.proj[-1] + out.proj[-1] * dh * inc.proj[1]
    return th.g5 * core * (th.f.conv(2) / (out.omega + inc.omega))


def free_charge_row(th, k, mu):
    """B_mu(k) of n1/ward_vertices.md section 2."""
    f = th.f
    fmu = (f.one + (k.mass + f.one - k.d[mu]) / (k.omega + f.one)) / k.omega
    return th.one * ((k.zi[mu] - f.one) * f.half) + th.gamma[mu] * ((f.one + k.zi[mu]) / (f.conv(2) * k.omega * fmu))


# ---------------------------------------------------------------- Grassmann algebra

def grassmann_product(x, y):
    out = {}
    for a, p in x.items():
        for b, q in y.items():
            if set(a) & set(b):
                continue
            word = a + b
            inversions = sum(word[i] > word[j] for i in range(len(word)) for j in range(i + 1, len(word)))
            key = tuple(sorted(word))
            term = p * q if inversions % 2 == 0 else -(p * q)
            out[key] = out[key] + term if key in out else term
    return out


def levi_civita(a, b, c):
    return {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}.get((a, b, c), 0)


def ward_coefficient(th, legs, spinors, variation, only=None):
    """Coefficient of theta_1 theta_2 theta_3 eta in delta_0 S_3, S_3 = 1/2 chi^T C dD[A] chi.

    Leg n: Grassmann theta_n, momentum legs[n], adjoint colour T_n, spinor spinors[n].
    delta_0 A^c_mu at the momentum of leg n equals -theta_n eta variation(n, mu), c = n.
    (ad T_c)_{ab} = epsilon_{cba}; (T_1, [T_2, T_3]) = 1.
    """
    f = th.f
    total = {}
    for j, k, n in permutations(range(3)):
        if only is not None and n != only:
            continue
        out = legs[j].opposite()
        for a, b, c in zip(out.z, legs[k].z, legs[n].z):
            assert f.zero_test(a - b * c)
        spin = f.zero
        for mu in range(4):
            bilinear = (spinors[j].T() * th.c * overlap_link_derivative(th, out, legs[k], mu) * spinors[k]).scalar()
            spin = spin + bilinear * (-variation(n, mu))
        coefficient = f.half * f.conv(levi_civita(n, k, j)) * spin
        term = grassmann_product(grassmann_product({(j,): f.one}, {(k,): f.one}), {(n, 3): coefficient})
        for key, value in term.items():
            total[key] = total[key] + value if key in total else value
    return total.get((0, 1, 2, 3), f.zero)


def on_shell_legs(th, c, s, ch):
    f = th.f
    p = Momentum(th, [c + f.i * s, f.one, f.one, ch - s], [c - f.i * s, f.one, f.one, ch + s], c + ch - f.one)
    zero = Momentum(th, [f.one] * 4, [f.one] * 4, f.one)
    return [p, p.opposite(), zero]


def vertex_identities(th, legs):
    p, mp_, zero = legs
    for out, inc in ((p, zero), (zero, mp_), (mp_, mp_), (p, p), (p, mp_)):
        longitudinal = Mat.identity(th.f) * th.f.zero
        for mu in range(4):
            longitudinal = longitudinal + overlap_link_derivative(th, out, inc, mu) * (out.z[mu] * inc.zi[mu] - th.f.one)
        assert (longitudinal - out.dirac + inc.dirac).is_zero()
        for mu in range(4):
            dd = overlap_link_derivative(th, out, inc, mu)
            assert (th.g5 * dd + dd * th.g5 - dd * th.g5 * inc.dirac - out.dirac * th.g5 * dd).is_zero()
    for leg, w in ((p, th.u), (mp_, th.v), (zero, th.u), (zero, th.v)):
        assert (leg.dirac * w).is_zero()


def signed_combination(th, legs, hard):
    """[u,v,u] + [v,u,u] - [u,u,v]; hard[(n, tag)][mu] are the variations at momenta +-p."""
    total = th.f.zero
    for tags, sign in ((("u", "v", "u"), 1), (("v", "u", "u"), 1), (("u", "u", "v"), -1)):
        spinors = [th.u if t == "u" else th.v for t in tags]

        def variation(n, mu, spinors=spinors, tags=tags):
            if n == 2:
                return (spinors[2].T() * th.c * th.gamma[mu] * th.v).scalar()
            return hard[n, tags[n]][mu]

        value = ward_coefficient(th, legs, spinors, variation)
        total = total + value if sign == 1 else total - value
    return total


# ---------------------------------------------------------------- direct lattice differentiation

def lattice_difference_check(sym, size=4, step=1e-5, seed=7):
    gamma = [np.array(g.evalf(), dtype=complex) for g in sym[0]]
    g5 = np.array(sym[1].evalf(), dtype=complex)
    sites = list(product(range(size), repeat=4))
    index = {x: i for i, x in enumerate(sites)}
    dim = 4 * len(sites)
    rng = np.random.default_rng(seed)
    k = 2 * np.pi * rng.integers(0, size, 4) / size
    h = 2 * np.pi * np.array([1, 0, 1, 0]) / size
    mu0 = 2

    def overlap(eps):
        dw = 4 * np.eye(dim, dtype=complex)
        for x in sites:
            for mu in range(4):
                fwd = list(x); fwd[mu] = (fwd[mu] + 1) % size
                bwd = list(x); bwd[mu] = (bwd[mu] - 1) % size
                link = np.exp(1j * eps * np.cos(h @ np.array(x))) if mu == mu0 else 1.0
                back = np.exp(-1j * eps * np.cos(h @ np.array(bwd))) if mu == mu0 else 1.0
                i, fi, bi = index[x], index[tuple(fwd)], index[tuple(bwd)]
                dw[4 * i:4 * i + 4, 4 * fi:4 * fi + 4] += -0.5 * (np.eye(4) - gamma[mu]) * link
                dw[4 * i:4 * i + 4, 4 * bi:4 * bi + 4] += -0.5 * (np.eye(4) + gamma[mu]) * back
        x = (dw - np.eye(dim)).reshape(len(sites), 4, dim)
        hw = np.einsum("ab,sbj->saj", g5, x).reshape(dim, dim)
        assert np.allclose(hw, hw.conj().T, atol=1e-12)
        lam, vec = np.linalg.eigh(hw)
        sign = (vec * np.sign(lam)) @ vec.conj().T
        return np.eye(dim) + np.einsum("ab,sbj->saj", g5, sign.reshape(len(sites), 4, dim)).reshape(dim, dim)

    with np.errstate(all="ignore"):
        derivative = (overlap(step) - overlap(-step)) / (2 * step)
    assert np.all(np.isfinite(derivative))
    pin = np.array([np.exp(1j * k @ np.array(x)) for x in sites])
    pout = np.array([np.exp(1j * (k + h) @ np.array(x)) for x in sites])
    blocks = derivative.reshape(len(sites), 4, len(sites), 4)
    numerical = (2 / 1j) * np.einsum("i,iajb,j->ab", pout.conj(), blocks, pin) / len(sites)

    th = Theory(Field("float"), sym)

    def mom(vector):
        z = [complex(np.exp(1j * t)) for t in vector]
        omega = complex(np.sqrt((np.sum(1 - np.cos(vector)) - 1) ** 2 + np.sum(np.sin(vector) ** 2)))
        return Momentum(th, z, [1 / a for a in z], omega)

    analytic = np.array(overlap_link_derivative(th, mom(k + h), mom(k), mu0).rows, dtype=complex)
    return float(np.max(np.abs(numerical - analytic))), k, h


# ---------------------------------------------------------------- main

if __name__ == "__main__":
    sym = clifford_data()
    print("Rotated Dirac basis: C, u, v solved from their relations; (u^T C gamma_mu v) = (2i, 0, 0, -2).", flush=True)

    error, k, h = lattice_difference_check(sym)
    assert error < 1e-7
    print(f"4^4 lattice: central difference of 1 + gamma5 sign(H[U]) vs spectral vertex, max error {error:.1e}", flush=True)

    th = Theory(Field("exact"), sym)
    f = th.f
    legs = on_shell_legs(th, f.conv(Rational(1, 5)), f.conv(2 * sqrt(6) / 5), f.conv(Rational(7, 5)))
    assert legs[0].omega == f.conv(Rational(3, 5))
    vertex_identities(th, legs)

    spinors = [th.u, th.v, th.u]

    def charge_variation(n, mu):
        return (spinors[n].T() * th.c * free_charge_row(th, legs[n].opposite(), mu) * th.v).scalar()

    by_leg = [f.domain.to_sympy(ward_coefficient(th, legs, spinors, charge_variation, only=n)) for n in range(3)]
    print(f"Free charge, (u,v,u), cos t = 1/5: contributions by varied leg {by_leg}", flush=True)
    assert by_leg == [0, 0, 8]

    keys = [(n, tag) for n in (0, 1) for tag in "uv"]
    nothing = {key: [f.zero] * 4 for key in keys}
    base = signed_combination(th, legs, nothing)
    assert f.domain.to_sympy(base) == 16
    for key, mu in product(keys, range(4)):
        hard = {kk: [f.one if (kk == key and m == mu) else f.zero for m in range(4)] for kk in keys}
        assert signed_combination(th, legs, hard) - base == f.zero
    print("[u,v,u] + [v,u,u] - [u,u,v] = 16; each of the 16 hard-leg variation coefficients is 0.", flush=True)

    mpmath.mp.dps = 40
    th = Theory(Field("mp"), sym)
    f = th.f
    rng = random.Random(11)
    worst = mpmath.mpf(0)
    for t in [mpmath.mpf(x) / 100 for x in (1, 3, 10, 25, 50, 80, 110, 140)]:
        c, s = mpmath.cos(t), mpmath.sin(t)
        ch = mpmath.sqrt(1 + s * s)
        legs = on_shell_legs(th, mpmath.mpc(c), mpmath.mpc(s), mpmath.mpc(ch))
        vertex_identities(th, legs)
        hard = {key: [mpmath.mpc(rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(4)] for key in keys}
        value = signed_combination(th, legs, hard)
        target = 8 * (ch - c) / (c + ch - 1)
        worst = max(worst, abs(value - target))
    assert worst < mpmath.mpf(10) ** (-30)
    print(f"t in (0.01, 1.4), random hard-leg variations: |combination - 8(cosh E - cos t)/(cos t + cosh E - 1)| < {mpmath.nstr(worst, 3)}")
