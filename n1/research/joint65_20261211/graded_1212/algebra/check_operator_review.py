"""Reviewer replay of rational boosts and tilted current flux, without gauge fixing."""

from itertools import combinations, product
import sympy as s

sigma = (s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1))
gamma = [s.kronecker_product(sigma[1], x) for x in sigma]
gamma.append(s.kronecker_product(sigma[0], s.eye(2)))
C = s.diag(-s.I * sigma[1], s.I * sigma[1])
reflection = C * gamma[3]
one = s.eye(4)
axes = range(4)
planes = tuple(combinations(axes, 2))
count = 0


def same(x, y):
    global count
    if isinstance(x, s.MatrixBase):
        value = (x-y).applyfunc(s.expand)
        if value != s.zeros(*value.shape):
            raise AssertionError(value)
    elif s.expand(x-y) != 0:
        raise AssertionError(x-y)
    count += 1


def contracted(F):
    return sum((F[i, j] * gamma[i] * gamma[j] for i, j in planes), s.zeros(4))


for j, a in product(range(3), (s.Rational(1, 2), s.Integer(3), s.Rational(7, 5))):
    c, d = (a+1/a)/2, (a-1/a)/2
    U = c * one + s.I * d * gamma[3] * gamma[j]
    V = c * one - s.I * d * gamma[3] * gamma[j]
    L = s.eye(4)
    L[j, j] = L[3, 3] = b = c*c+d*d
    L[3, j] = s.I * 2*c*d
    L[j, 3] = -L[3, j]
    same(U * V, one)
    same(L.T * L, one)
    same(U.T * C * U, C)
    same(reflection * U.conjugate() * reflection, U)
    for i in axes:
        same(U * gamma[i] * V, sum((L[k, i] * gamma[k] for k in axes), s.zeros(4)))
    for i, k in planes:
        f = one[:, i] * one[:, k].T - one[:, k] * one[:, i].T
        old = [contracted(f) * x for x in gamma]
        new = [contracted(L * f * L.T) * x * U for x in gamma]
        for mu in axes:
            same(new[mu], sum((L[mu, t] * U * old[t] for t in axes), s.zeros(4)))
        # x4=-it.  The original t=0 plane becomes t'=-(2cd/b)x'_j
        # and d^3x'=b d^3x.  The normalized graph flux is S4+i grad(f).S.
        same(b * new[3] - 2*s.I*c*d * new[j], U * old[3])
    for q in ([1, 0, 0], [0, 0, -1], [1, 2, 2], [-2, 6, 3]):
        energy = s.sqrt(sum(t*t for t in q))
        k = s.Matrix(list(q) + [-s.I*energy])
        moved = L * k
        next_energy = s.I * moved[3]
        same((moved.T * moved)[0], 0)
        if not min(a**2, a**-2) * energy <= next_energy <= max(a**2, a**-2) * energy:
            raise AssertionError(next_energy)
        count += 1

# t=r/(1+r) converts the exact two radial majorants into polynomials.
t = s.symbols("t")
for k, value in ((2, s.Rational(1, 30)), (3, s.Rational(1, 20))):
    same(s.integrate(t**k * (1-t)**(4-k), (t, 0, 1)), value)

# Derive the photon-creation multiplier directly from the curl of a
# spatial plane wave. Check the conjugate spin projector and its
# sandwich in every tested transverse orientation.
def along(vector):
    return sum((v * g for v, g in zip(vector, gamma)), s.zeros(4))


def unit(vector):
    return s.Matrix(vector) / s.sqrt(sum(z*z for z in vector))


directions = [unit(x) for x in ([1, 0, 0], [-1, 0, 0], [0, 1, 0],
                                 [1, 2, 2], [3, 4, 0], [2, -6, 3])]
for n in directions:
    r = s.Rational(9, 2)
    derivative = s.Matrix(list(-s.I * r * n) + [-r])
    projection = one - s.I * gamma[3] * along(n)
    seed = unit([0, 0, 1])
    e1 = unit(n.cross(seed))
    for e in (e1, n.cross(e1)):
        wave = s.Matrix(list(e) + [0]) / s.sqrt(2*r)
        f = derivative * wave.T - wave * derivative.T
        B = contracted(f) * gamma[3]
        same(B, s.sqrt(r/2) * along(e) * projection)
        for m in directions:
            paired = (C * (one + s.I * gamma[3] * along(m)) * C.H).T
            same(paired, one - s.I * gamma[3] * along(m))
            same(B * paired * B.H, r * (1+n.dot(m)) * projection)
            same(s.trace(B * paired * B.H), 4*r * (1+n.dot(m)))

# Unit sphere average of half the squared perpendicular projection.
z = s.symbols("z")
same(24 * s.integrate((1-z**2)/2, (z, -1, 1)) * 2*s.pi, 32*s.pi)
same(s.integrate(z * (1-z**2), (z, -1, 1)), 0)
print("passed", count)
