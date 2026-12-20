"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, I, eye, diag, cancel, zeros, expand, Symbol

hits = Counter()


def tick(name, value):
    if not value:
        raise AssertionError(name)
    hits[name] += 1


def equal(x, y):
    return (x-y).applyfunc(cancel) == zeros(x.rows, x.cols)


def rot(t):
    return Matrix([[1-t*t, 2*t], [-2*t, 1-t*t]])/(1+t*t)


def phases():
    z0 = diag(I, 1)
    r0 = rot(R(1, 4))
    delta0 = (r0-z0)/2
    for j in range(1, 14):
        zx = z0*rot(R(1, j+2))
        zy = rot(-R(1, j+1))*z0
        rx = diag(1, I)*rot(-R(1, j))*r0
        ry = rot(R(2, j+2))*diag(-1, I) if j > 1 else -rx
        z, r, d = (zx+zy)/2, (rx+ry)/2, zx-zy
        dx, dy = (rx-zx)/2, (ry-zy)/2
        tick('unitaries', all(equal(x*x.adjoint(), eye(2)) for x in (rx, ry, zx, zy)))
        e = dx-dy
        gram = r.adjoint()*r-z.adjoint()*z
        tick('Gram cancellation', equal(gram,
             -(d.adjoint()*e+e.adjoint()*d)/2-e.adjoint()*e))
        full = r*z.inv()
        tick('fourth power', equal(full.adjoint()*full-eye(2),
             z.inv().adjoint()*gram*z.inv()))
        u, v = dx-delta0, dy-delta0
        m = (z+2*delta0).inv()
        factor = (eye(2)+(u+v)*m)*(z+2*delta0)*z.inv()
        tick('factor order', equal(full, factor))
        reversed_product = (eye(2)+m*(u+v))*(z+2*delta0)*z.inv()
        tick('opposite order', equal(full, reversed_product) == (j == 1))
        # At j=4, rx = diag(1,i) and ry*rx^* is a reflection.
        if j == 4:
            reflection = ry*rx.adjoint()
            tick('reflection', reflection**2 == eye(2) and reflection.det() == -1)
        tick('zero preserved', (cancel(factor.det()) == 0) == (j in (1, 4)))
        tick('mixed rank', r.rank() == {1: 0, 4: 1}.get(j, 2))
        unit = rx*zx.adjoint()*(r0*z0.adjoint()).adjoint()
        loss = 2*u*r0.adjoint()+2*dx*(zx.adjoint()-z0.adjoint())*(r0*z0.adjoint()).adjoint()
        tick('real trace identity', equal(unit-eye(2), loss))
        tick('real trace sign', expand(loss.trace()).as_real_imag()[0] <= 0)
        b = z-z0
        tick('inverse derivative order', equal(m-z.inv(), -m*2*delta0*z.inv()))
        tick('initial derivative', equal((r0.inv()-z0.inv())*b, 2*delta0.adjoint()*b))
        if j <= 3:
            s = Symbol('s')
            zs = z0+s*b
            det = (zs+2*delta0).det()/zs.det()
            tick('log derivative', cancel((det.diff(s)/det).subs(s, 0)
                 -2*(delta0.adjoint()*b).trace()) == 0)


def powers():
    for k in range(1, 21):
        tau = Q(1, 2**(20*k))
        dims = 1/tau**4
        j = 2**(24*k)
        tick('low trace square', j*tau**3 == Q(1, 2**(36*k)))
        tick('high trace fourth', Q(1, j**3) == Q(1, 2**(72*k)))
        tick('cross shells', tau**4*2**(10*k) <= tau**3)
        tick('tail cutoff', dims**3*tau**12 == 1)
        tick('count fourth', tau**32/(tau**9)**2 == tau**14)
        tick('first order', Q(1, 2**(18*k+45*k)) <= tau**3)
        tick('second order', tau**9 <= tau**6)
        p = 8+8*20*k
        tick('Fourier rank weight', Q(1, 2**p)*dims <= tau**3)
        for h in range(0, 5*k):
            mu = 2*(1+h)
            tick('coordinate rank weight', Q((1+h)**3, mu**p)
                 <= Q(1, 2**p*(1+h)**5))
            tick('cell square', mu**2*(1+h)**12 == 4*(1+h)**14)
        for v in range(1, 15):
            a = diag(R(1, v), R(1, v+1))
            plus = diag(v**2, (v+1)**2)
            tick('weighted trace duality',
                 (a.adjoint()*plus*a).trace() <= (plus*a).trace()/v)


phases()
powers()
print(dict(hits))
print("PASS", sum(hits.values()))
