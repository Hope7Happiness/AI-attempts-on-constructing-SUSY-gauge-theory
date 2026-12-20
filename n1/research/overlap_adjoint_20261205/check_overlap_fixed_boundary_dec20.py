"""Issue #305. Exact finite tests of common boundary rows and their prices.
Li Botao, operator. OpenAI Codex GPT-6. No continuum or probability tests.
"""
from collections import Counter
from itertools import product
from sympy import I, Matrix, Rational as R, diag, eye, expand, sqrt, zeros, QQ_I

hits = Counter()


def test(name, truth):
    if not truth:
        raise AssertionError(name)
    hits[name] += 1


def clean(x):
    return x.applyfunc(expand)


def eq(name, x, y):
    for z in x-y:
        test(name, expand(z) == 0)


def det(x):
    return clean(x).to_DM().convert_to(QQ_I).det()


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def fourier():
    for j in range(1, 20):
        s = Matrix([I*(-1)**(k % 2) for k in range(-j, j)])
        # exp(i(k+1/2) pi), then i times evaluation on the first component.
        delta = (I*s.T).H
        eq('evaluation norm', delta.H*delta, Matrix([2*j]))
        for r in (R(-3, 4), R(-1, 9), 0, R(2, 3)):
            for sign in (1, -1):
                coeff = zeros(2*j, 1)
                for k in range(j):
                    coeff[j-k-1 if sign == 1 else j+k, 0] = sign*(1+r)*r**k
                eq('signed evaluation tail', delta.H*coeff, Matrix([1-(-r)**j]))


def make_half(a, g, z, t, f):
    one = eye(2)
    b = g+z
    w = clean(t*b.inv()*t)
    zh = clean(a*z*a.H)
    rh = clean(a*(one-2*I*w)*z*a.H)
    eq('sign', rh*rh, one)
    eq('Hermitian', rh.H, rh)
    l = t*f
    ends = l.row_join(g*l)
    e = a*f
    h = zh.H*e
    v, u = e.row_join(-h), h.row_join(-e)
    d = clean(a*t*b.inv()*ends)
    left = clean(ends.H*b.inv()*t*a.H*zh)
    eq('direct columns both spins', 2*I*d, v-rh*u)
    eq('direct rows both spins', 2*I*left, u.H-v.H*rh)
    return a, z, b, w, rh, zh, d, left, ends, t


def halves():
    unit = eye(2)
    perm = Matrix([[0, I], [I, 0]])
    rot = Matrix([[3, 4], [-4, 3]])/5
    gamma = Matrix([[3, -4], [-4, -3]])/5
    zz = diag((63+16*I)/65, (-60+25*I)/65)
    tt = diag(4, 5)/sqrt(65)
    f = Matrix([1+I, 2-I])/3
    cases = [make_half(u, g, z, t, r) for u, g, z, t, r in
             [(unit, gamma, zz, tt, f), (perm*rot, gamma, zz, tt, rot*f),
              (rot, -gamma, I*unit, unit, perm*f),
              (rot, gamma, I*unit, unit, f)]]
    singular = 0
    for first, second in product(cases, repeat=2):
        a, z, b, w, rh, zh, da, ga, ea, ta = first
        u, y, c, v, sh, yh, db, gb, eb, tb = second
        vp = clean(u.H*a)
        vm = clean(y*vp*z.H)
        cp = clean((vp+vm)/2)
        l1 = unit.col_join(I*vm)
        l2 = clean(cp.inv()*(-I*vp).row_join(unit))
        gauge = clean(z*a.H)
        avg = clean((zh+yh)/2)
        eq('unitary cycling', u*cp*gauge, avg)
        xi = clean(gauge.H*(unit+l2*diag(w, -v)*l1)*gauge)
        eq('relative first block', avg*xi, (rh+sh)/2)
        singular += int(not det(xi))
        t = diag(ta, tb)
        end = diag(ea, eb)
        inv = diag(b.inv(), -c.inv())
        for r in (1, 2, 3, 4):
            f = Matrix(4, r, lambda k, h: ((k+h) % 3-1)+I*(k-h))
            g = Matrix(4, r, lambda k, h: int(k == h)-I*(k+h))
            k = r+1
            y1, y2 = end*f, end*g
            left = clean(gauge.H*l2*t.H*inv*y1/k)
            right = clean(y2.H*inv*t*l1*gauge/k)
            eq('both leg column signs', k*avg*left, (-I*da).row_join(-db)*f)
            eq('both leg row signs', k*right, g.H*ga.col_join(-I*gb))
            corner = clean((eye(r)+y2.H*inv*y1)/(k*k))
            target = block(xi, left, right, corner)
            bare = diag(b, -c)
            # For different T denominators carry sqrt(65) on matching legs.
            cycled = block(unit+l2*diag(w, -v)*l1, clean(l2*t.H*inv*y1),
                           clean(y2.H*inv*t*l1), clean(eye(r)+y2.H*inv*y1))
            test('scaled determinant', det(cycled) == det(target)*k**(2*r))
            eq('unscaled corner', cycled[2:, 2:],
               eye(r)+y2.H*bare.inv()*y1)
    test('zero pair retained', singular >= 1)


def eliminate():
    u = eye(2)
    a = diag(1, -1)
    b = Matrix([[3, 4*I], [-4*I, -3]])/5
    for y, z, x in product((u, b), (a, b), (u, a)):
        for h in (b, -a):
            for eps in (0, R(1, 71)):
                e = eps*Matrix([[I, 2], [-3, 0]])
                first = (a+h)/2+e
                col = x+a*y+h*z
                row = (z+a*x+h*y).H
                big = block(first, col, row, b)
                left = block(u, zeros(2), -2*x.H, u)
                right = block(u, -2*z, zeros(2), u)
                new = left*big*right
                eq('column elimination', new[:2, 2:], x+a*(y-z)-2*e*z)
                eq('row elimination', new[2:, :2].H, z+h*(y-x)-2*e.H*x)
                test('determinant at singular average', det(big) == det(new))
    for n in (32, 96, 288, 864, 2592):
        for d in (1, 2, 12, n, 48*n**3):
            for dim in (n**4, n**7):
                rank = min(dim, 32*d)
                test('trace bound', R(dim, dim)+R(rank, d) <= 33)
                test('source norm price', R(dim*d, dim+d) <= d)
                test('rank perturbation', 9*dim**2 < n**70)


if __name__ == '__main__':
    fourier()
    halves()
    eliminate()
    print(dict(hits))
    print('PASS', sum(hits.values()))
