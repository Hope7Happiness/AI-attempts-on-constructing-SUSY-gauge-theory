"""Exact finite diagnostics for the joint Wilson Ward clock window."""
from fractions import Fraction as Q
from itertools import product
import sympy as s

count = 0


def check(ok):
    global count
    assert ok
    count += 1


# The coherent Gram matrix after moving the spectral projection past
# both half powers. L and R are exp(E_f), exp(-E_f).
x, y, z, b, sf, A, sg = s.symbols("x y z b sf A sg", real=True)
one, zero = s.eye(2), s.zeros(2)
eps = s.Matrix([[0, 1], [-1, 0]])
pauli = (s.Matrix([[0, 1], [1, 0]]), -s.I*eps, s.diag(1, -1))


def sigma(v):
    return sum((j*k for j, k in zip(v, pauli)), zero)


def blocks(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


p = s.Matrix([x, y, z])
X = sigma(p)
ch = (b*b+1+p.dot(p))/(2*b)
L, R = ch+sf, ch-sf
S = blocks((b+p.dot(p)/b)*one, (eps*X).H/b, eps*X/b, one/b)
check((S*S-2*ch*S+s.eye(4)).applyfunc(s.cancel) == s.zeros(4))
check((X*X-p.dot(p)*one).expand() == zero)
check(eps*eps == -one)
# In the diagonal products use L R = 1.
gram = blocks((L-b)*one, eps*(eps*X), (eps*X).H*eps.H,
              ((b*b+p.dot(p))*R-b*(2*ch*R-1))*one)
check((gram-blocks((sf-b+ch)*one, -X, -X, (sf+b-ch)*one)
       ).applyfunc(s.cancel) == s.zeros(4))
check(s.cancel(ch**2-1-(b-ch)**2-p.dot(p)) == 0)

v = s.Matrix(s.symbols("v1:4", real=True))
w = p.cross(v)
E = s.I*sg*blocks(zero, sigma(v), sigma(v), zero)
B = -s.diag(sigma(w), sigma(w))
K = blocks((sf-A)*one, -X, -X, (sf+A)*one)
C = blocks(zero, eps, eps, zero)
g0 = s.diag(1, 1, -1, -1)
adj = -C*g0
check(adj.H*adj == s.eye(4))
check(adj.H*g0*adj == -g0)
for left, right, plus, minus in (
    (E, E, sg**2*v.dot(v)*(sf+A), sg**2*v.dot(v)*(sf-A)),
    (B, B, w.dot(w)*(sf-A), w.dot(w)*(sf+A)),
    (E, B, sg*w.dot(w), sg*w.dot(w)),
    (B, E, sg*w.dot(w), sg*w.dot(w))):
    M = left*K*right.H
    check(s.expand(s.trace(M[:2, :2])-2*plus) == 0)
    check(s.expand(s.trace(M[2:, 2:])-2*minus) == 0)
    check(s.expand(s.trace(g0*adj*M*adj.H)-2*(minus-plus)) == 0)
    check(s.expand(s.trace(adj*M*adj.H)-2*(minus+plus)) == 0)

# Half-angle data. Use all three projected coordinate vectors.
params = [Q(-1), Q(-1, 3), Q(0), Q(1, 5), Q(1, 2), Q(3, 4)]
for a in product(params, repeat=3):
    h = [4*t/(1+t*t) for t in a]
    r = [(1-t*t)/(1+t*t) for t in a]
    H = sum(t*t for t in h)
    if not H:
        continue
    p = [i*j for i, j in zip(h, r)]
    S2 = sum(t*t for t in p)
    sg2 = H*(1+H/4)
    el = (1+H/4)*sum(i*i*(H-j*j) for i, j in zip(r, h))
    mag = sum(r[i]**2*r[j]**2*(h[i]**2+h[j]**2)
              for i, j in ((0, 1), (0, 2), (1, 2)))
    normel = normmag = 0
    for j in range(3):
        u = [int(i == j)-h[i]*h[j]/H for i in range(3)]
        check(sum(i*k for i, k in zip(h, u)) == 0)
        v = [i*k for i, k in zip(r, u)]
        normel += sg2*sum(i*i for i in v)
        for i, k in ((0, 1), (0, 2), (1, 2)):
            cross = p[i]*v[k]-p[k]*v[i]
            check(cross == r[i]*r[k]*(h[i]*u[k]-h[k]*u[i]))
            normmag += cross**2
    check(normel == el)
    check(normmag == mag)
    w = [i*i/2 for i in h]
    for m in (Q(-1, 2592), Q(-1, 2**18), Q(0), Q(1, 11**6), Q(1, 2592)):
        d = 1+m
        b = d+H/2
        ch = (b*b+1+S2)/(2*b)
        c0 = (d+1/d)/2
        A = b-ch
        check(2*b*(ch-c0) == (d+2-1/d)*H/2+
              2*(w[0]*w[1]+w[0]*w[2]+w[1]*w[2]))
        check(A == m+(H**2/4+sum(t*t for t in w)-m*m)/(2*b))
        check(ch*ch-1-A*A == S2)
        check(ch > c0)
        check(0 <= mag <= el)
        check(A-(d-1/d)/2 ==
              (H**2/4+sum(t*t for t in w))/(2*b)+m*m*H/(4*b*d))

# Total variations and a discrete integration by parts at all clocks
# on these periods, using both signs of energy and the atom at zero.
ratios = sorted({Q(i, j) for i in range(1, 10) for j in range(1, 10)})
weights = [Q((j*17) % 13-6, 93) for j in range(len(ratios))]
cdf = []
for w in weights:
    cdf.append((cdf[-1] if cdf else 0)+w)
for N in range(9, 56):
    for t in range(4, N//2+1):
        def kernel(r, clock):
            return r**clock/(1+r**N)
        f = [kernel(r, t) for r in ratios]
        g = [t*(1/r-r)*v/2 for r, v in zip(ratios, f)]
        for r, val in zip(ratios, g):
            check(val == t*(kernel(r, t-1)-kernel(r, t+1))/2)
        for vals in (f, g):
            extended = [0]+vals+[0]
            tv = sum(abs(i-j) for i, j in zip(extended, extended[1:]))
            check(tv <= 4)
            read = sum(i*j for i, j in zip(weights, vals))
            check(read == sum(a*(i-j) for a, i, j in zip(cdf, vals, vals[1:]+[0])))
            check(abs(read) <= tv*max(map(abs, cdf)))

# Chain from the original two spin rows to both independent products.
for c1, c2, u1, u2, v1, v2 in product(range(-2, 3), repeat=6):
    tau1, tau2 = -v2, -v1
    s1, s2 = -u2-2*tau1, -u1-2*tau2
    check(s2*tau1-s1*tau2 == u1*v2-u2*v1)
    check(c1*tau2-c2*tau1 == c2*v2-c1*v1)
print("Wilson signed clock exact checks passed:", count)
