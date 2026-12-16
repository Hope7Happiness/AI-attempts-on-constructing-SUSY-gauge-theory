"""Exact finite matrix and nonnegative polynomial tests, with spin partners."""
from itertools import combinations, product
from math import factorial, prod
from pathlib import Path
import runpy

import sympy as sp

# Reuse the chiral fixtures of the input commit. Each row has two partners.
fixtures = runpy.run_path(str(Path(__file__).with_name("check_overlap_chiral_depth_dec16.py")))
histories = fixtures["histories"]
step = fixtures["step"]
U, I, J = (fixtures[k] for k in ("U", "I", "J"))
q = sp.Rational


def positive(A):
    assert A == A.T
    for k in range(1, A.rows + 1):
        for rows in combinations(range(A.rows), k):
            assert A.extract(rows, rows).det() >= 0


def loss(B, A):
    X = sp.eye(A.rows) - B*A
    return X*X.T


def average(samples, f):
    mass = sum(w for w, _ in samples)
    return sum((w*f(A) for w, A in samples),
               sp.zeros(samples[0][1].rows))/mass


def fit(samples):
    m = average(samples, lambda A: A)
    r = (m+m.T)/2
    eye = sp.eye(m.rows)
    b = m.T*(r.inv() if r.det() else r.pinv())
    d = eye-b*m
    assert d == average(samples, lambda A: loss(b, A))
    assert sp.trace(r-m.T*m) <= sp.trace(d)
    positive(d)
    positive(eye-d)
    lam = q(1, 7)
    t = m.T*(r+lam*eye).inv()
    test = average(samples, lambda A: loss(t, A))
    assert test == d+(t-b)*r*(t-b).T
    assert test == eye-t*m-lam*t*t.T
    positive(eye-4*lam*t*t.T)
    return b, d


def check_transport():
    cases = list(histories()) + [sp.zeros(4), I]
    matrices = [I, sp.zeros(4), sp.Matrix([
        [2, 3, -4, 1], [0, -1, 3, 0], [1, 2, 1, 1], [5, -1, 0, 2]])]
    one = null = live_kernel = mixtures = 0
    for t in (q(2, 5), q(1, 7), q(1, 1)):
        data = []
        for k, A in enumerate(cases):
            value = step(A, t)
            data.append((k+1, A, value))
            if value is None:
                null += 1
                assert not A.det()
                continue
            _, out, rho, _ = value
            K = (A+t*U.T*U*(I-A)).inv()*U.T
            assert A*K == U.T*out
            positive(J-rho*K.T*K)
            assert abs(A.det()) == rho*abs(out.det())
            live_kernel += int(A.det() == 0)
            for B in matrices:
                b = (1-t)*J+t*U*B*U.T
                assert J-b*out == t*U*(I-B*A)*K
                positive(t*t*U*loss(B,A)*U.T-rho*loss(b,out))
                one += 1
        for sample in [data, data[-1:], [w for w in data if w[1].det() == 0],
                       *(data[j::6] for j in range(6))]:
            fine = [(w, A) for w, A, _ in sample]
            coarse = [(w*val[2], val[1]) for w, _, val in sample if val is not None]
            if not coarse:
                continue
            _, f = fit(fine)
            _, c = fit(coarse)
            positive(t*t*sum(w for w,_ in fine)*U*f*U.T-sum(w for w,_ in coarse)*c)
            mixtures += 1
    assert null and live_kernel and mixtures
    return one, null, live_kernel, mixtures


def check_equality():
    total = 0
    for t, z in product([q(1,7),q(2,5),q(1,3)], [q(j,8) for j in range(1,19)]):
        def wave(z):
            return sp.Matrix([[z*z,z],[-z,z*z]])/(1+z*z)
        a = wave(z)
        b = a*(t*J+(1-t)*a).inv()
        assert b == wave(z/t)
        rho = (z*z+t*t)/(1+z*z)
        assert rho*(J-(b+b.T)/2) == t*t*(J-(a+a.T)/2)
        mean = (a+a.T)/2
        assert mean.T*((mean+mean.T)/2).inv() == J
        total += 1
    return total


def check_product():
    total = 0
    # Four quartets. Use an exact rational upper bound on the exponential
    # in (5) at d equal to the smallest grid square above the residual.
    for L, values in product([q(1), q(3, 2), q(2)],
                             product([q(0), q(2,5), q(2,3), q(4,5), q(1)], repeat=4)):
        h = sum(max(0,1-L*u)**2 for u in values)
        if h > 1:
            continue
        root = next(q(i,30) for i in range(31) if q(i,30)**2 >= h)
        assert prod(u**2 for u in values) >= (1-root)**2/L**8/sum((2*root)**k/factorial(k) for k in range(9))
        total += 1
    assert total
    return total


def check_polynomial():
    count = sharp = 0
    for a, weights in product([q(1),q(2,3),q(1,2),q(1,11)], product([0,1,4,17], repeat=4)):
        terms = [w*a**(2*j) for j,w in enumerate(weights,1)]
        d = sum(j*v for j,v in enumerate(terms,1))/(1+sum(terms))
        if a*a <= q(1,2):
            assert d <= a*a*sum(weights)
        if d < 1:
            bound = d*max(a**(-2)/(1-d), a**(-8)/(4-d))
            assert sum(weights) <= bound
            sharp += int(bound == sum(weights) and bool(d > 0))
            count += 1
    assert sharp
    return count, sharp


if __name__ == "__main__":
    single, null, live, mixture = check_transport()
    polynomial, sharp = check_polynomial()
    print(f"PASS {single} transports, {null} null bodies, {live} retained kernels, "
          f"{mixture} regressions, {check_equality()} equalities, "
          f"{check_product()} product bounds, {polynomial} reduced strengths "
          f"({sharp} nonzero endpoint equalities)")
