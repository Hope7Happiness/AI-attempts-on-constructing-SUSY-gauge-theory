"""Issue #305. First spatial measurements and Haar costs. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import I, Matrix, Rational, diag, eye, zeros, expand

hits = Counter()


def tick(key, x):
    if not x:
        raise AssertionError(key)
    hits[key] += 1


def hs(x):
    return sum(expand(z*z.conjugate()) for z in x)


# Each D_i Z D_i^* contains one rotated copy of every forward block.
for n in range(5, 27):
    t = zeros(n)
    z = zeros(n)
    for j in range(n):
        t[j, (j+1) % n] = [I, -1, 1, -I][j % 4]
        z[j, (j+1) % n] = (j-2)*I+1
    z += z.H
    diff = eye(n)-t
    b = diff.H*diff/2
    h = diff*z*diff.H
    for j in range(n):
        tick('measured entry', h[(j-1) % n, (j+1) % n] == -t[(j-1) % n, j]*z[j, (j+1) % n])
    tick('energy identity', hs(h) == 4*expand((b*z.H*b*z).trace()))
    tick('lower bound', hs(h)*2 >= hs(z))

# Explicit time stencils in the temporal spin basis with the seam after M.
def doubled(n, ys, bs):
    h = zeros(2*n)
    for j in range(n):
        t = min(j, n-j)
        h[2*j, 2*j], h[2*j+1, 2*j+1] = -ys[t], ys[t]
        h[2*j, 2*j+1] = h[2*j+1, 2*j] = bs[t]
        k = (j+1) % n
        h[2*j, 2*k+1] = h[2*k+1, 2*j] = 1 if j == n//2 else -1
    return h


for n in (8, 10, 12, 16, 18):
    for v, w in product(range(-2, 3), repeat=2):
        m = n//2
        left = [2, v]+list(range(2, m))+[3]
        right = [2, w]+list(range(m, 2, -1))+[3]
        x = doubled(n, left, [3]+list(range(1, m))+[2])
        y = doubled(n, right, [3]+list(reversed(range(1, m)))+[2])
        tick('equal low moments', all((x**j)[0, 0] == (y**j)[0, 0] for j in range(3)))
        tick('third moment', (x**3-y**3)[0, 0] == v-w)
        tick('thermal sign', x[2*m, 2*m+3] == 1 and x[-2, 1] == -1)

for h in range(1, 100):
    c = Rational(h*h-1, h*h+1)
    s = Rational(2*h, h*h+1)
    pulse = Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    tick('pulse', hs(pulse-pulse.T) == 8*s*s)
    tick('both lifts', hs(pulse*pulse-eye(3)) == 8*s*s)

for n in range(5, 81):
    a = n**3
    reduced = a+2*a+3*a+2*(a-n*n)+a
    tick('Haar powers', reduced == 3*3*a-2*n*n)
    for v in range(1, 51):
        rho = Q(1, n)
        f1 = a*rho**2
        f = a*(1+v)
        tick('small ball power', f1**11/f**9 == (a*rho**11)**2/(1+v)**9)
        tick('weighted energy', (1+v)**9 <= 2**(10*v))
        tick('frequency power', Q(1, n**9)-Q(1, (2*n)**9) == Q(511, 512*n**9))
        tick('uniform cut union', n <= a*(1+v))
for c2 in [1, 11, 333, 10**6]:
    for log_ratio in range(122):
        u = Q(log_ratio, 2)
        v = u/(11*c2+5)
        tick('tail parameter', (11*c2+Q(9, 2))*v <= u)
        tick('excess power', log_ratio-(11*c2+Q(9, 2))*v >= u)
        tick('exception', 1+v >= (1+u)/(11*c2+5))

print(dict(hits))
print('PASS', sum(hits.values()))
