"""Issue #305. Exact end-response tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q

from sympy import Matrix, Rational as R, I, cancel, diag, eye, zeros

hits = Counter()


def test(name, condition):
    if not condition:
        raise AssertionError(name)
    hits[name] += 1


def same(a, b):
    return (a-b).applyfunc(cancel) == zeros(*a.shape)


def norm2(a):
    return cancel((a.H*a).trace())


def verify_resolvents():
    for j in range(1, 9):
        t = R(1, j+2)
        p, q = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        f = Matrix([[p, 0, q, 0], [0, q, 0, p]])
        h = Matrix([[q, 0, -p, 0], [0, p, 0, -q]])
        test('identities', f*f.H == eye(2) and h*h.H == eye(2))
        b = Matrix([[0, 1+I*t], [1-I*t, 0]])
        base = Matrix([[0, -I+t], [I+t, 0]])
        bf = diag(base, base)
        w = Matrix([[1, t], [0, 1]])/(1+t)
        wf = diag(eye(2)*t, eye(2)*t)
        residual = b*f-f*bf
        result = zeros(2)
        for sign in (-1, 1):
            z = sign*I*t
            r, rf = (b-z*eye(2)).inv(), (bf-z*eye(4)).inv()
            test('rectangular inverse', same(r*f-f*rf, -r*residual*rf))
            for k in (1, 2):
                lhs = w.H*(r**k)*w*h
                lhs -= h*wf.H*(rf**k)*wf
                rhs = (w.H*(r**k)*(w*h-f*wf)
                       + (w.H*f-h*wf.H)*(rf**k)*wf)
                for a in range(1, k+1):
                    rhs -= w.H*(r**a)*residual*(rf**(k+1-a))*wf
                test('both rows and every position', same(lhs, rhs))
                result += (R(1, 2) if k == 1 else sign*t/(4*I))*rhs*h.H

        def filt(x):
            y = (x*x+t*t*eye(x.rows)).inv()
            return x*y+t*t*x*y*y

        test('full filter', same(result,
             w.H*filt(b)*w-h*wf.H*filt(bf)*wf*h.H))
        for n in (1, 2, 4, 9):
            one = Matrix([[1, j], [2, 1]])/(j+1)
            copies = diag(*([one]*n))
            row = Matrix(2, 2*n, lambda x, y: R((x+1)*(y-1), n))
            test('row bound independent of copy count',
                 norm2(row*copies) <= norm2(row)*norm2(one))
            test('direct sum check', norm2(copies) == n*norm2(one))


def rot(x):
    return Matrix([[1-x*x, 2*x, 0], [-2*x, 1-x*x, 0],
                   [0, 0, 1+x*x]])/(1+x*x)


def transport():
    n = 8
    fs, gs, u, v = [], [], [], []
    for j in range(n):
        x = R(j, n)
        p, q = (1-x*x)/(1+x*x), 2*x/(1+x*x)
        fs.append((p*eye(3)).row_join(q*rot(x)))
        gs.append(rot(-x).row_join(zeros(3, 3)).row_join(zeros(3, 3)))
        u.append(rot(x))
        v.append(Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])*rot(x))
        test('unrelated copies', fs[-1]*fs[-1].T == gs[-1]*gs[-1].T == eye(3))
    cost = 0
    for j in range(n):
        l = (j+1) % n
        cost += norm2(fs[j]-u[j]*fs[l])+norm2(gs[j]-v[j]*gs[l])+norm2(u[j]-v[j])
    for d in range(n//2+1):
        total = 0
        for j in range(n):
            l = (j+d) % n
            total += norm2(fs[j]*fs[l].T-gs[j]*gs[l].T)
        test('all translates of a fixed path', total <= 3*d*d*cost)


def fourier():
    for j in range(1, 11):
        kernels = [Matrix([[R(k, j), I*k], [1, (-1)**k*j]]) for k in range(4)]
        symbol = [sum((I**(-k*p)*kernels[k] for k in range(4)), zeros(2))
                  for p in range(4)]
        for k in range(4):
            test('inverse transform', same(sum(
                (I**(k*p)*symbol[p] for p in range(4)), zeros(2))/4, kernels[k]))
        lhs = sum(norm2(4*(symbol[(p+1) % 4]-symbol[p])) for p in range(4))/4
        rhs = sum(norm2(4*(I**(-k)-1)*kernels[k]) for k in range(4))
        test('finite step Parseval', lhs == rhs)
        test('chord lower', rhs >= 16*sum(
            min(k, 4-k)**2*norm2(kernels[k]) for k in range(4)))
    for j in range(1, 42):
        tau = Q(1, 2**j)
        for k in (1, 2):
            for a in range(1, k+1):
                h = k+1-a
                test('two inverse powers',
                     tau**(1-2*a)*tau**(-2*(h-1)) == tau**(1-2*k))
                test('filter coefficient', tau**(2*k-2)*tau**(1-2*k) == 1/tau)
        test('shell cost', (1+j)*tau**4 <= tau**3)


verify_resolvents()
transport()
fourier()
print(dict(hits))
print('PASS', sum(hits.values()))
