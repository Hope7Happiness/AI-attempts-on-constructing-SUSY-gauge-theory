"""Exact comparisons and finite thermal diagnostics for the flat cyclic response."""
from fractions import Fraction as F
from math import factorial
import numpy as np
import sympy as sp


def exact_algebra():
    x, z, w, s, h, t = sp.symbols('x z w s h t')
    g = 2/((1+x/9)*(1+4*x/27)*(1+4*x/9))
    masses = [(18, sp.Integer(9)), (9, sp.Rational(9, 4)),
              (-27, sp.Rational(27, 4))]
    assert sp.cancel(g - sum(c/(x+m) for c, m in masses)) == 0
    assert sum(c for c, m in masses) == sum(c*m for c, m in masses) == 0
    radial = sum(c*m*sp.log(m) for c, m in masses)
    assert sp.expand_log(radial-sp.Rational(81, 4)*sp.log(sp.Rational(4**8, 3**9)),
                         force=True) == 0
    assert sp.expand((w-1+z)**2+s+2*z-z*z-((1-w)**2+s+2*w*z)) == 0
    root = h**2*t**2 + 2*(h**2*(1-w)+w)*t - s - (1-h**2)*(1-w)**2
    assert sp.expand(h**2*(1-w+t)**2-((1-w)**2+s-2*w*t)-root) == 0
    # Verify (9) on exact grids, including repeated roots.
    for n in (2, 3, 4, 6, 8):
        for d in (0, sp.Rational(1, 2), sp.Rational(1, 4)):
            factors = [x-sp.cos(2*sp.pi*(l+d)/n) for l in range(n)]
            target = (sp.chebyshevt(n, x)-sp.cos(2*sp.pi*d))/2**(n-1)
            assert sp.simplify(sp.expand(sp.prod(factors)-target)) == 0


def constants():
    # Machin's formula with a lower bound on arctan(1/5) and an upper
    # bound on arctan(1/239), from alternating series.
    def arctan_partial(n, k):
        return sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(k))
    pi = F(314159, 100000)
    assert 16*arctan_partial(5, 6)-4*arctan_partial(239, 3) > pi
    two, three = F(141421, 100000), F(173205, 100000)
    assert two**2 < 2 and three**2 < 3
    shell = 6 + 12/(4*two) + 8/(9*three) + 24*F(1, 4) + 2*F(3, 64)
    assert shell < 15
    temporal = 6-3*three + 6561*15/(4096*pi**5)
    assert temporal < F(883, 1000)
    log_upper = F(1204, 1000)
    assert sum(log_upper**n/factorial(n) for n in range(12)) > F(4**8, 3**9)
    four = 81*log_upper/(64*pi**2)
    assert four < F(31, 200)
    assert F(1, 5)+2*temporal < F(1966, 1000)
    assert F(1, 5)+2*four < F(51, 100)
    print("Certified rational comparisons passed")


def finite_temporal(n):
    # Spatial shifts zero. Use permutation and reflection to group the
    # complete n^3 spatial grid, retaining all spatial momentum-orbit
    # multiplicities.
    j = np.arange(n//2+1)
    u = 1-np.cos(2*np.pi*j/n)
    triples, mult = np.unique(
        np.sort(np.array(np.meshgrid(j, j, j)).reshape(3, -1), axis=0),
        axis=1, return_counts=True)
    mult *= 2**np.sum((triples > 0) & (triples < n//2), axis=0)
    assert mult.sum() == n**3
    w = u[triples].sum(axis=0)
    spatial_sine = ((2-u)*u)[triples].sum(axis=0)
    a = 1/(2*(n+32))
    delta = np.arange(17)/32
    log_weights, single = [], []
    for shift in delta:
        z = (1-np.cos(2*np.pi*(np.arange(n)+shift)/n))[:, None]
        v = (1+(w-1+z)/np.sqrt((1-w)**2 + spatial_sine + 2*w*z))/2
        p = a*a*(1-v)
        log_r = 2*np.log(v+2.25*p)+np.log(v+9*p)-2*np.log(v+6.75*p)
        response = 2*p**3/((p+v/9)*(p+4*v/27)*(p+4*v/9))
        single.append(response.sum(axis=0)@mult)
        log_weights.append(2*(log_r.sum(axis=0)@mult))
    total = 2*np.array(single)+single[-1]
    log_weights = np.array(log_weights)-log_weights[-1]
    assert total[0] >= 4 and np.all(np.diff(total) < 0)
    assert np.all(np.diff(log_weights) > 0)
    weights = np.ones_like(total)
    weights[[0, -1]] *= 0.5
    combined = weights*np.exp(log_weights)
    avg = total@weights/weights.sum()
    cyclic_avg = total@combined/combined.sum()
    assert 0 < cyclic_avg < avg
    print(f"N={n} 32-point temporal means uniform={avg:.9f} cyclic={cyclic_avg:.9f}"
          f" log_weight_ratio_at_resonance={log_weights[0]:.9f}")


def continuum_monotonicity():
    # Termwise product derivative in (10) and convergence of the exact
    # root at fixed shifted labels, across several spatial shifts.
    for shift in (0, 0.125, 0.37, 0.5):
        for labels in ((0, 0, shift), (shift, 1, -1), (2, shift, 1)):
            labels = np.array(labels)
            masses = np.array([1.5, 1.5*np.sqrt(3), 3.0])
            energies = np.sqrt((2*np.pi)**2*(labels@labels)+masses**2)
            cs, cm, cl = np.cosh(energies)
            z = np.linspace(-1, 1, 101)
            assert np.all(-2/(cs-z) + 2/(cm-z) - 1/(cl-z) < 0)
            errors = []
            for n in (96, 288, 864, 2592):
                p = 2*np.pi*labels/n
                w = (1-np.cos(p)).sum()
                sine = np.sum(np.sin(p)**2)
                m = masses/(2*(n+32))
                h = (1-m*m)/(1+m*m)
                linear = h*h*(1-w)+w
                rhs = sine+(1-h*h)*(1-w)**2
                tau = rhs/(linear+np.sqrt(linear**2+h*h*rhs))
                assert np.allclose((1-w)**2+sine-2*w*tau,h*h*(1-w+tau)**2)
                errors.append(np.max(np.abs(n*np.arccosh(1+tau)-energies)))
            assert errors[-1] < errors[0] and errors[-1] < 0.04


if __name__ == '__main__':
    exact_algebra()
    constants()
    continuum_monotonicity()
    for size in (32, 96):
        finite_temporal(size)
