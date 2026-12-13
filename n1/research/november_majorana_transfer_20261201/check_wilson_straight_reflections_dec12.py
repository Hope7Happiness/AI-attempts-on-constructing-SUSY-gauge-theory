"""Exact doubled-coordinate cuts and unnormalized color gluing."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, I, eye, diag, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# First cut at the midpoint zero, opposite cut at N on the 2N-circle.
# Site coordinates are odd and link midpoints are even.
def fold(x, N, keep):
    x %= 2*N
    return x if (x <= N) == keep else (-x) % (2*N)


def pieces(N, start, step, b, closed=False):
    path = [start+step*i for i in range(2*b+1)]
    cuts = [i for i, x in enumerate(path) if x % N == 0]
    if closed:
        assert b % N == 0
        cuts = [i for i in cuts if i < 2*b]
        starts, ends = cuts, cuts[1:]+[cuts[0]+2*b]
    else:
        splits = [0]+[i for i in cuts if 0 < i < 2*b]+[2*b]
        starts, ends = splits[:-1], splits[1:]
    endpoints = [0, 0]
    lengths = [0, 0]
    traces = [0, 0]
    for left, right in zip(starts, ends):
        x = start+step*left
        side = int((2*x+step) % (4*N) < 2*N)
        free = (0 if closed else int(left == 0)+int(right == 2*b))
        lengths[side] += right-left
        endpoints[side] += 2*free
        if not free:
            traces[side] += 1
            check(right-left == N)
        if free == 1:
            mirror = path[right] if left == 0 else path[left]
            check(mirror % N == 0 and (right-left) % 2 == 1-mirror % 2)
        if not closed and right < 2*b:
            y = path[right]
            check((-path[right-1]) % (2*N) == path[right+1] % (2*N))
            check(fold(y-step, N, bool(side)) == fold(y+step, N, bool(side)))
    check(sum(lengths) == 2*b)
    check(sum(endpoints) == (0 if closed else 4))
    check(all(N*traces[j] <= lengths[j] for j in (0, 1)))


for N in range(3, 19):
    for start, step in product(range(1, 2*N, 2), (-1, 1)):
        for b in range(1, 3*N+1):
            pieces(N, start, step, b)
            if b % N == 0:
                pieces(N, start, step, b, True)
    for b in range(1, N+1):
        touched = [s for s in range(1, 2*N, 2)
                   if any((s+i) % N == 0 for i in range(2*b+1))]
        check(len(touched) <= 2*(b+1))
        # Surviving bonds in the interior of each half have a single
        # ancestor. A reflected copy cannot meet another occurrence.
        for s in set(range(1, 2*N, 2))-set(touched):
            seg = {(s+2*i+1) % (2*N) for i in range(b)}
            reflected = {(-x) % (2*N) for x in seg}
            side = s < N
            check(not seg & reflected and len(seg | reflected) == 2*b)
            check({x for x in range(0, 2*N, 2) if fold(x, N, side) in seg}
                  == seg | reflected)

# Two coincident half-link occurrences, both orientations, in two unitary
# representation spaces. Test open and traced arcs without dividing by ranks.
J = Matrix([[0, 1], [-1, 0]])
A = (3*eye(2)+4*J)/5
B = (5*eye(2)+12*diag(I, -I))/13
group = [A, B, A*B, B*A, J, (A*B).H]
for g, h in product(group, repeat=2):
    for u, v in ((g, h), (g.H, h.H), (kron(g, g), kron(h, h))):
        d = u.rows
        check((u*u.H).expand() == eye(d) and (v*v.H).expand() == eye(d))
        check(sum(u[i, j]*v[i, j].conjugate() for i, j in product(range(d), repeat=2)).expand()
              == (u*v.H).trace().expand())
        for i, j in product(range(d), repeat=2):
            check(sum(u[i, k]*v[j, k].conjugate() for k in range(d)).expand()
                  == (u*v.H)[i, j].expand())
    check((kron(g, g.H.T)*kron(h, h.H.T).H).expand()
          == kron(g*h.H, (g*h.H).conjugate()).expand())
    check(((g*h.H).H*h).expand() == (h*g.H*h).expand())

for N in range(40, 300):
    L = 40
    for b in (1, 2, N//40, N//2, N-1, N):
        a = N//(L*b)
        if a > 0:
            check(9+F(32*N, a) <= (9+64*L)*b)
        else:
            check(N < L*b)
        check(3*(N//L)*F(2, N)+a*F(2*(b+1), N) <= F(10, L))
        check((1-F(10, L))/4 >= F(1, 8))
print(f"{passed} finite assertions passed")
