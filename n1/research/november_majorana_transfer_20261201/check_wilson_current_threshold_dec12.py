"""Exact checks of both polarizations and the original two-history signs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as sp

checks = Counter()
rng = Random(270539)


def ck(key, cond):
    if not cond:
        raise AssertionError(key)
    checks[key] += 1


E, O = sp.eye(2), sp.zeros(2)
eps = sp.Matrix([[0, 1], [-1, 0]])
sigma = [sp.Matrix([[0, 1], [1, 0]]), sp.I*eps.T, sp.diag(1, -1)]
g = [sp.diag(E, -E)]+[sp.Matrix([[O, sp.I*s], [-sp.I*s, O]]) for s in sigma]
C = sp.Matrix([[O, eps], [eps, O]])
J = C*g[0]*g[1]*g[2]*g[3]
K = C*g[0]
ck('adjoint map', K.T == K and K*K == sp.eye(4))
ck('real map', J == J.conjugate() and J.T*J == sp.eye(4) and J.det() == 1)
ck('charge', J*C == C*J and J*g[0] == g[0]*J)
for i in range(4):
    ck('real action', g[i].conjugate()*J == J*g[i])
    for j in range(i):
        M = g[j]*g[i]
        ck('adjoint planes', M.conjugate()*K == (-1 if j == 0 else 1)*K*M)

u, s, h = sp.symbols('u s h', nonzero=True)
spin = sp.Matrix.vstack(-u*sigma[2], E)
el = g[0]*g[1]*spin/sp.I
mag = 2*s/h*g[3]*g[1]*spin
ck('electric row', el == sp.Matrix.vstack(sigma[0], -u*sigma[0]*sigma[2]))
ck('magnetic row', mag == sp.Matrix.vstack(2*s*u/h*sigma[0], -2*s/h*sigma[0]*sigma[2]))
for col in (el, mag):
    ck('two directions', col.subs({s: -s, u: -u}) == g[0]*col)
H, r = sp.symbols('H r', positive=True)
ck('pole product', sp.expand((H*r-1)*(1-H/r)-(H*(r+1/r)-H**2-1)) == 0)
ck('massless endpoint', sp.simplify(2*(3-sp.Rational(1, 3))/sp.sqrt(32)-2*sp.sqrt(2)/3) == 0)
for x, y in product(range(2, 9), range(1, 8)):
    # e^E = x. H and sin q chosen on the exact pole equation.
    t = sp.Rational(y, 8)
    L = (x+t*t/x)/(1+t*t)
    v = t*(L-sp.Rational(1, x))
    Pair = eps*sigma[2]*v
    S = sp.Matrix([[(L+v*v/L)*E, Pair.T/L], [Pair/L, E/L]])
    P = sp.Matrix.vstack(E, Pair/(L*x-1))
    ck('pole', L*(x+sp.Rational(1, x)) == L*L+1+v*v)
    ck('annihilation', S*P == x*P)
    ck('coherent', eps*P[2:, :]*x == -x*v/(L*x-1)*sigma[2])
    ck('independent', P.rank() == 2)

# The order of the two Berezin fields supplies a minus sign. Use
# distinct full and electric transfer entries with the adjoint involution.
for _ in range(150):
    a, b = [sp.Matrix(4, 1, lambda i, j: rng.randrange(-4, 5)+sp.I*rng.randrange(-4, 5))
            for _ in range(2)]
    alt = -K*a.conjugate()
    for sink in (a, b):
        raw = -sink*alt.T
        ck('full probe', (K*raw).trace().expand() == (a.H*sink)[0].expand())
        ck('spin projection', (C*raw).trace().expand() == (a.H*g[0]*sink)[0].expand())

for _ in range(600):
    fp, fm, rp, rm, wp, wm = [F(rng.randrange(-40, 41), 13) for _ in range(6)]
    c1, c2 = fp-fm, fp+fm
    tau1, tau2 = -wp-wm, -wp+wm
    s1, s2 = -rp-rm-2*tau1, -rp+rm-2*tau2
    ck('signed products', s2*tau1-s1*tau2 == 2*(rp*wm-rm*wp))
    ck('mixing', c1*tau2-c2*tau1 == 2*(fp*wm+fm*wp))

for N in range(12, 120):
    t = N//3
    step = N//10
    for r in (F(2, 3), F(5, 7), F(1), F(7, 5), F(3, 2)):
        a = F(13, 11)
        b = a*r
        ck('thermal weights', (a**N+b**N)*r**t/(1+r**N) == a**(N-t)*b**t)
        if r < 1:
            ck('odd bound', a**N+b**N <= (1+r**(-N))*min(a**N, b**N))
        for shift in (-step, step):
            ck('tilt', r**(t+shift)/r**t == r**shift)
        for degree in range(1, 6):
            val = sum((-1)**j*sp.binomial(degree, j)*r**(t+degree-2*j) for j in range(degree+1))
            ck('central difference', val == (r-1/r)**degree*r**t)
print(dict(checks))
print('Total', sum(checks.values()))
