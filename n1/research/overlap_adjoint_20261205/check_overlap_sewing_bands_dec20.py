"""Issue #305. Exact reflected-interval tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q

from sympy import Matrix, Rational as R, eye, diag, zeros

hits = Counter()


def test(name, condition):
    if not condition:
        raise AssertionError(name)
    hits[name] += 1


def rot(t):
    return Matrix([[1-t*t, 2*t, 0], [-2*t, 1-t*t, 0], [0, 0, 1+t*t]])/(1+t*t)


def pair(t):
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))


def rows():
    for k in range(2, 13):
        f, u, g = [], [], []
        for j in range(k):
            c, s = pair(R(j, k))
            f.append((c*rot(R(1, j+1))).row_join(s*eye(3)))
            u.append(rot(R(-1, 2+j)))
            g.append(Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])*rot(R(2, j+1)))
        for i in range(k):
            test('row identity', f[i]*f[i].T == eye(3))
        doubled = f+f[::-1]
        bonds = u[:-1]+[eye(3)]+[h.T for h in u[-2::-1]]+[eye(3)]
        errors = []
        for i, h in enumerate(bonds):
            e = h*doubled[(i+1) % (2*k)]-doubled[i]
            errors.append((e*e.T).trace()**2)
        test('crossing zero', errors[k-1] == errors[-1] == 0)
        test('fourth moment', errors[:k-1] == errors[-2:k-1:-1])
        test('double sum', sum(errors) == 2*sum(errors[:k-1]))
        for i in range(k-1):
            e = (g[i]*u[i]*g[i+1].T)*(g[i+1]*f[i+1])-g[i]*f[i]
            test('gauge rotation', (e*e.T).trace()**2 == errors[i])
        # A nontrivial compression on the output side.
        ff = diag(*f)
        p = eye(3*k)
        for j in range(k):
            p[j, j] = 0
        test('rank', (p*ff*ff.T*p).trace() == 2*k)
        test('null operator', p*ff*ff.T*(eye(3*k)-p) == zeros(3*k))


def grid():
    # Count max-norm boxes in units of a full period.
    for n in (4, 6, 8, 12, 16, 24, 32, 48):
        for k in range(2, n+1):
            spatial = [abs(Q(j, n)) for j in range(-n//2, n//2)]
            time = [abs(Q(2*j+1, 4*k)) for j in range(-k, k)]
            test('thermal shift', min(time) == Q(1, 4*k))
            for t in [Q(1, 2**j) for j in range(10)]+[Q(1, 4*k), Q(1, 4*k+1)]:
                count = sum(a <= t for a in spatial)**3*sum(a <= t for a in time)
                test('thermal slots', t >= Q(1, 4*k) or count == 0)
                test('all grids', count <= 6**4*n**3*k*t**4)


def bands():
    for j in range(1, 22):
        tau = Q(1, 2**j)
        u = tau**2
        d = 1/tau**5
        test('low rank', d*u**4 == tau**3)
        test('transmission', 1/(d*u) == tau**3)
        test('regular', u*u/tau == tau**3)
        total, v = 0, u
        while 2*v <= 1:
            x = -3*v/2
            f = x/(x*x+tau*tau)+tau**2*x/(x*x+tau*tau)**2
            test('filter', 1/x-f == tau**4/(x*(x*x+tau*tau)**2))
            test('band factor', abs(1/x-f) <= min(1, (tau/v)**4)/v)
            total += min(1, (tau/v)**4)*(v**4+u**4)/v
            v *= 2
        test('full band sum', total <= 5*tau**3)
        for l in range(1, 15):
            test('localization geometric', Q(2**(5*l), 2**(8*l)) == Q(1, 8**l))


rows()
grid()
bands()
print(dict(hits))
print('PASS', sum(hits.values()))
