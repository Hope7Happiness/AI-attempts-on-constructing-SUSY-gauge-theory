"""Finite common compression and relative-product checks. Issue #305.
Li Botao, operator. OpenAI Codex GPT-6. No inference about Haar tails.
"""
from collections import Counter
from itertools import product
from sympy import I, Rational as R, Matrix, diag, eye, zeros, cancel

hits = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def eq(label, x, y):
    z = x-y
    for t in list(z) if hasattr(z, 'rows') else [z]:
        test(label, cancel(t) == 0)


def pair_rotation(t, k):
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    u = eye(6)
    for r in (0, 1):
        u[2*k+r, 2*k+r] = u[2*k+2+r, 2*k+2+r] = a
        u[2*k+r, 2*k+2+r] = -b
        u[2*k+2+r, 2*k+r] = b
    return u


def run():
    j = Matrix([[0, -1], [1, 0]])
    q = diag(j, j, j)
    h = diag(1, 1, -1, -1, 1, 1)
    p = diag(1, 1, 1, 1, 0, 0)
    samples = []
    for k in (0, 1, 3, 7, 11, 30):
        s = R(k, 10**6)
        v = pair_rotation(s, 1)
        u = pair_rotation(R(k, 13), 0)
        z = (1+I*s)/(1-I*s)
        phase = (3+4*I)/5
        za = diag(phase, phase, -phase, -phase, z, z)
        z0 = diag(phase, phase, -phase, -phase, 1, 1)
        r = v*u*h*u.H*v.H
        rp = u*h*u.H
        eq('paired involution', q*r.conjugate(), r*q)
        eq('background transformation', q*za.conjugate(), za.H*q)
        eq('projection closed', p*q, q*p)
        eq('common tail', (eye(6)-p)*(rp-z0), zeros(6))
        eq('sign square', rp*rp, eye(6))
        test('small movement', ((r-rp).H*(r-rp)).trace() <= 80*s*s)
        samples.append((za, r, rp, z0))
    for (za, r, rp, z0), (zb, t, tp, _) in product(samples, repeat=2):
        x = (za+zb).inv()*(r+t)
        y = z0.H*(rp+tp)/2
        eq('combined relative product',
           x-eye(6), (za+zb).inv()*(r-za+t-zb))
        eq('finite singular gram', y.H*y, ((rp+tp)/2)**2)
        eq('inactive tail', y[4:, 4:], eye(2))
        eq('padding', diag(y, eye(4)).det(), y[:4, :4].det())
        test('uniform gap', cancel(((x-y).H*(x-y)).trace()) < R(1, 10**6))
    # Every exponent uses the same dimension budget. Here D is N^4(1+log N)
    # with the logarithm bounded above by N and constant rounded up at scale.
    for n in (32, 96, 288, 864, 2592):
        for d in (12*n**4, 100*n**5):
            test('half shift', 4*d**3 <= n**140)
            if n >= 288:
                test('eventual relative error', 3**10*d**3 <= n**20)
            elif d == 100*n**5:
                test('finite prefix exceeds crude estimate', 3**10*d**3 > n**20)
            test('crossings', 6*n**3*(1+n) <= n**10)
            for k in range(1, 20):
                test('deletion with padding', 2*k <= d)


if __name__ == '__main__':
    run()
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')
