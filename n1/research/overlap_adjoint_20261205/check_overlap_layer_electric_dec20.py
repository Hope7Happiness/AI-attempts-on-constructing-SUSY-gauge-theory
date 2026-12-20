"""Issue #305. Exact reflection and energy checks. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import I, Matrix, Rational, diag, eye, zeros, expand

hits = Counter()


def tick(key, value):
    if not value:
        raise AssertionError(key)
    hits[key] += 1


def normdet(a):
    d = a.det(method='domain-ge')
    return expand(d*d.conjugate())


# Link coupling, two one-spin endpoints and an unobserved interior slot.
inclusion = eye(3)[:, :2]
p = inclusion*inclusion.H
h = [zeros(3), diag(2, 0, 3), Matrix([[1, I, 2], [-I, 1, -I], [2, I, 3]])]
for a, b, t in product(h, h, [Rational(1, 4), 1, 3, 20]):
    def pair(u, v):
        return u.row_join(p).col_join(p.row_join(-v))-I*t*eye(6)
    def frame(u):
        x = inclusion.H*(u-I*t*eye(3)).inv(method='DM')*inclusion
        f = eye(2).col_join(x)
        z = diag(inclusion, inclusion)
        q = diag(eye(2), zeros(2))+zeros(2).row_join(-eye(2)).col_join(
            eye(2).row_join(zeros(2)))*z.H*pair(u, u).inv(method='DM')*z
        tick('projection', (q-f*(f.H*f).inv(method='DM')*f.H).applyfunc(expand).is_zero_matrix)
        return f
    x, y = frame(a), frame(b)
    overlap = normdet(y.H*x)/expand((x.H*x).det())/expand((y.H*y).det())
    tick('link ratio', normdet(pair(a, b))**2 ==
         expand(normdet(pair(a, a))*normdet(pair(b, b))*overlap**2))
    z = diag(inclusion, inclusion)
    diff = z.H*(pair(a, a)-pair(b, b))*z
    tick('first moment', diff[:2, :2] == inclusion.H*(a-b)*inclusion)

# In the thermal spin frame test both crossing signs, all seam positions.
for n in range(4, 22, 2):
    for j in range(n):
        m = n//2
        u = zeros(2*n)
        hfull = zeros(2*n)
        for k in range(m):
            left, right = (j+1+k) % n, (j-k) % n
            u[2*left:2*left+2, 2*k:2*k+2] = eye(2)
            u[2*right:2*right+2, n+2*k:n+2*k+2] = Matrix([[0, -1], [1, 0]])
        for k in range(n):
            v = k*(k+3) % 11
            hfull[2*k:2*k+2, 2*k:2*k+2] = Matrix([[-v, 2], [2, v]])
            nxt = 2*((k+1) % n)+1
            hfull[2*k, nxt] = hfull[nxt, 2*k] = 1 if k == (j+m) % n else -1
        moved = u.T*hfull*u
        target = zeros(n)
        target[1, 1] = target[n-2, n-2] = 1
        tick('closing spin', moved[:n, n:] == target and moved[n:, :n] == target)
        tick('interior hops', all(moved[2*k, 2*k+3] == -1 and
             moved[n+2*k, n+2*k+3] == 1 for k in range(m-1)))

for n in range(4, 96, 2):
    e = [(i*i+7*i+1) % 23 for i in range(n)]
    arrays = [(11*i+2) % 19 for i in range(n)]
    total = 0
    for j in range(n):
        left = [(j+i+1) % n for i in range(n//2)]
        right = [(j-i) % n for i in range(n//2)]
        a1 = left+left[::-1]
        a2 = right+right[::-1]
        def consumption(w):
            visits = list(zip(w, w[1:]+w[:1]))
            tick('retracing', Counter(visits) == Counter((v, u) for u, v in visits))
            return sum(e[u] for u, v in visits if v == (u+1) % n)*2
        loss = consumption(a1)+consumption(a2)
        tick('two cuts', loss == 2*(sum(e)-e[j]-e[(j+n//2) % n]))
        tick('static average', sum(arrays[i] for i in a1+a2) == 2*sum(arrays))
        total += loss
    tick('mean', total == 2*(n-2)*sum(e))
    q = Q(n-2, n)
    depth = n+5
    tick('geometric', sum(q**i for i in range(depth))/n == (1-q**depth)/2)
    if n <= 20:
        tick('N squared', Q(1, 4) < (1-q**(n*n))/2 < Q(1, 2))

for a, b in product(range(1, 100), range(100)):
    x, y = Q(a, 12), Q(b, 7)
    tick('difference', max(x-y, 0)**2 >= x*x/2-y*y)
    c, s = Q(a*a-b*b, a*a+b*b), Q(2*a*b, a*a+b*b)
    tick('adjoint mismatch', 8*s*s == 8*(1+c)*(1-c))
print(dict(hits))
print('PASS', sum(hits.values()))
