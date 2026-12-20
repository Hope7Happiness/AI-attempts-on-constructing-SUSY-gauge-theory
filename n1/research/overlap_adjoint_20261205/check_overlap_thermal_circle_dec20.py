"""Issue #305. Signed cycles and independent massive determinant identities.
Li Botao, operator. OpenAI Codex GPT-6. Exact algebra only.
"""
from collections import Counter
from itertools import product
from sympy import I, Matrix, Rational as R, QQ_I, diag, eye, expand, zeros

hits = Counter()


def test(label, truth):
    if not truth:
        raise AssertionError(label)
    hits[label] += 1


def clean(v):
    return v.applyfunc(expand)


def eq(label, a, b):
    for z in a-b:
        test(label, not expand(z))


def det(x):
    return QQ_I.to_sympy(clean(x).to_DM().convert_to(QQ_I).det())


def cycle(s, antiperiodic=True):
    a = zeros(2*s)
    for i in range(s):
        a[2*i, (2*i+2) % (2*s)] = -1 if antiperiodic and i == s-1 else 1
        a[2*i+1, 2*i+1] = -1
    return a


def signs():
    u = Matrix([[3, 4*I], [4*I, 3]])/5
    v = Matrix([[0, 1], [1, 0]])
    for s in range(1, 10):
        p, r = cycle(s), cycle(s, False)
        t = p[::2, ::2]
        eq('closing sign', t**s, -eye(s))
        eq('right signs', p[1::2, 1::2], -eye(s))
        test('odd angular roots', t.charpoly().all_coeffs() ==
             [1]+[0]*(s-1)+[1])
        eq('cycle ratio', (eye(s)-t).inv(),
           sum((t**k for k in range(s)), zeros(s))/2)
        for a in (u, v, diag(1, I), u*v):
            b = diag(*([a]*s))
            mixed = (b+p.H*b*p)/2
            eq('diagonal order', p*mixed*b.H, (p+b*p*b.H)/2)
            test('all thermal modes', det(mixed) != 0)
        b = diag(*([v]*s))
        test('periodic zero survives', det(b+r.H*b*r) == 0)
        test('sharp swap determinant',
             det((b+p.H*b*p)/2) == (-1)**s*R(4, 4**s))
    for n in range(-5, 6):
        z = expand((1+I*n)/(1-I*n))
        p = diag(z, -1)
        for a in (u, v, u*v):
            b = clean((p+a*p*a.H)/2)
            mid = (z-1)/2
            residual = clean(b.H*b-mid.conjugate()*mid*eye(2))
            test('segment bound', residual[0, 0] >= 0 and residual[1, 1] >= 0 and
                 det(residual) >= 0)


def unitary(g, z, m):
    f = (z-z.H)/(2*I)
    t = f.applyfunc(lambda a: a**R(1, 2))
    b = (1+m)*g+(1-m)*z
    w = clean((1-m)*t*b.inv()*t)
    eq('massive flux', w-w.H, -2*I*w.H*w)
    a = eye(z.rows)-2*I*w
    eq('unitary response', a.H*a, eye(z.rows))
    return a


def ratios():
    unit = eye(2)
    g = Matrix([[3, 4], [4, -3]])/5
    z = diag((63+16*I)/65, (-60+25*I)/65)
    for m in (0, R(1, 7), R(2, 3), 1):
        a = unitary(g, z, m)
        b = unitary(-g, I*unit, m)
        for s in range(1, 5):
            p = cycle(s)
            g1 = diag(*([z]*s))
            g2 = p.H*diag(*([I*unit]*s))*p
            p1 = diag(*([a]*s))
            p2 = p.H*diag(*([b]*s))*p
            vm, vp = g2*g1.H, eye(2*s)
            eq('two frames', vm*g1, g2*vp)
            x = clean((vp+vm).inv()*(vp*p1+p2*vm))
            y = clean((g1+g2).inv()*(p1*g1+p2*g2))
            eq('unitary transport', g1.H*x*g1, y)
            d1, d2 = (p1-eye(2*s))*g1/2, (p2-eye(2*s))*g2/2
            inv = clean(2*(g1+g2).inv())
            eq('relative ratio order', eye(2*s)+inv*(d1+d2), y)
            test('relative cycling', det(eye(2*s)+(d1+d2)*inv) == det(y))
            if m == 1:
                eq('mass one', y, eye(2*s))


def sizes():
    for n, a, q in product((36, 72, 144, 288, 576), (64, 960, 49152), range(2, 19, 2)):
        if n % q:
            continue
        l = n//q
        for count in (2, q):
            v = count*l*a
            test('number of time joins', 6*v-3*count*a == count*(6*l*a-3*a))
            test('same reference integral', R(count, v) == R(1, l*a))
            test('two-copy pole budget', 24*a*l <= 12*a*n)
            test('short period', 9*count*l >= n)
            test('shift', 6*v == 6*count*l*a)
            test('price per site', R(count*a, v) <= R(18, n))


if __name__ == '__main__':
    signs()
    ratios()
    sizes()
    print(dict(hits))
    print('PASS', sum(hits.values()))
