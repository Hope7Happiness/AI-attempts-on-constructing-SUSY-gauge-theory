"""Finite combinatorial and determinant checks. No lattice integral is sampled."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from collections import defaultdict, deque

checks = 0


def check(truth):
    global checks
    if not truth:
        raise AssertionError(f"check {checks+1}")
    checks += 1


def shift(x, i, step=1):
    return x[:i]+(x[i]+step,)+x[i+1:]


def grid(side, dim):
    vertices = set(product(range(side), repeat=dim))
    edges = sorted((x, i) for x in vertices for i in range(dim)
                   if x[i] < side-1)
    faces = [[(x, i), (shift(x, i), j), (shift(x, j), i), (x, j)]
             for x in sorted(vertices) for i, j in combinations(range(dim), 2)
             if x[i] < side-1 and x[j] < side-1]
    return vertices, edges, faces


def rank(faces, mask):
    basis = {}
    for face in faces:
        vec = {e: Q(s) for e, s in zip(face, [1, 1, -1, -1]) if e in mask}
        while vec:
            first = min(vec)
            if first not in basis:
                basis[first] = {e: x/vec[first] for e, x in vec.items()}
                break
            factor = vec[first]
            for e, x in basis[first].items():
                vec[e] = vec.get(e, 0) - factor*x
                if not vec[e]:
                    del vec[e]
    return len(basis)


def components(vertices, edges, mask):
    adj = defaultdict(set)
    for x, i in set(edges)-mask:
        y = shift(x, i)
        adj[x].add(y)
        adj[y].add(x)
    unseen = vertices.copy()
    parts = []
    while unseen:
        x = unseen.pop()
        queue, comp = [x], {x}
        while queue:
            x = queue.pop()
            for y in adj[x] & unseen:
                queue.append(y)
                comp.add(y)
                unseen.remove(y)
        parts.append(comp)
    return parts


def verify(side, data, mask):
    vertices, edges, faces = data
    dim = len(next(iter(vertices)))
    parts = components(vertices, edges, mask)
    check(rank(faces, mask) == len(mask)-len(parts)+1)
    boundary = {x for x in vertices if min(x) == 0 or max(x) == side-1}
    holes = [p for p in parts if not p & boundary]
    bcount = sum(x in boundary and shift(x, i) in boundary for x, i in mask)
    check(len(parts)-len(holes) <= 1+bcount)
    labels = {x: j for j, part in enumerate(holes, 1) for x in part}
    graph = defaultdict(set)
    perim = defaultdict(int)
    for x, i in mask:
        y = shift(x, i)
        j, k = labels.get(x, 0), labels.get(y, 0)
        if j != k:
            graph[j].add(k)
            graph[k].add(j)
            perim[j] += 1
            perim[k] += 1
    found, queue = {0}, deque([0])
    while queue:
        for k in graph[queue.popleft()]-found:
            queue.append(k)
            found.add(k)
    check(len(found) == len(holes)+1)
    for j, hole in enumerate(holes, 1):
        check(perim[j]**dim >= (2*dim)**dim * len(hole)**(dim-1))
    check(sum(perim[j] for j in found if j) <= 2*len(mask))
    return holes


cube = grid(2, 3)
for code in range(1 << len(cube[1])):
    mask = {e for j, e in enumerate(cube[1]) if code & (1 << j)}
    verify(2, cube, mask)

# Enclosed fixed components include a square, a nonrectangular tree and
# several disjoint vertices in the same four-dimensional mask.
box = grid(5, 4)
shapes = [
    {(2, 2, 2, 2)},
    set(product((1, 2), (1, 2), (2,), (2,))),
    {(1, 1, 2, 2), (1, 2, 2, 2), (2, 2, 2, 2), (2, 2, 3, 2)},
    {(1, 1, 1, 1), (2, 2, 2, 2), (3, 3, 3, 3)},
    set(product((1, 2, 3), repeat=4)),
]
for shape in shapes:
    mask = {(x, i) for x, i in box[1] if (x in shape) != (shift(x, i) in shape)}
    holes = verify(5, box, mask)
    check(set.union(*holes) == shape)
    inside = {(x, i) for x, i in box[1] if x in shape and shift(x, i) in shape}
    holes = verify(5, box, mask | inside)
    check(len(holes) == len(shape))

# Every run in the periodic sweep starts after a fixed transverse link.
for n in range(2, 12):
    for bits in range(2**n-1):
        unknown = {i for i in range(n) if bits & (1 << i)}
        start = next(i for i in range(n) if i not in unknown)
        known = set(range(n))-unknown
        pivots = set()
        for j in range(1, n):
            i = (start+j) % n
            if i in unknown:
                check((i-1) % n in known)
                check(i not in pivots)
                pivots.add(i)
                known.add(i)
        check(known == set(range(n)) and pivots == unknown)


def mult(x, y):
    w, i, j, k = x
    v, l, m, n = y
    return (w*v-i*l-j*m-k*n, w*l+i*v+j*n-k*m,
            w*m-i*n+j*v+k*l, w*n+i*m-j*l+k*v)


def inv(u):
    return (u[0], -u[1], -u[2], -u[3])


def conj(g, x):
    return mult(mult(g, x), inv(g))


units = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
         (Q(1, 2),)*4, (Q(3, 5), 0, Q(4, 5), 0)]
for g, edge, parent, transport in product(units, repeat=4):
    child = conj(transport, g)
    pivot = mult(mult(parent, edge), inv(child))
    check(conj(inv(transport), mult(inv(pivot), mult(parent, edge))) == g)
    rev = mult(mult(child, edge), inv(parent))
    check(conj(inv(transport), mult(mult(rev, parent), inv(edge))) == g)
    check(mult(mult(child, transport), inv(g)) == transport)
    check(mult(edge, inv(edge)) == (1, 0, 0, 0))


def det(a):
    m = [[Q(x) for x in row] for row in a]
    ans = Q(1)
    for j in range(len(m)):
        pivot = next((k for k in range(j, len(m)) if m[k][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            ans = -ans
            m[pivot], m[j] = m[j], m[pivot]
        ans *= m[j][j]
        for k in range(j+1, len(m)):
            v = m[k][j]/m[j][j]
            for i in range(j, len(m)):
                m[k][i] -= m[j][i]*v
    return ans


for N, t in product((2, 3, 5, 7), range(8)):
    V = N**4
    hard = [2, 3, 5, 7]
    scale = [N**2]*4 + [1]*4
    left = [Q(1)]*4+[Q(1, x) for x in hard]
    A = [[Q(((i+1)*(j+t+3)+i*i+j) % 11-5, scale[i]*scale[j])
          + (1 if i == j and t else 0) for j in range(8)] for i in range(8)]
    B = [[left[i]*A[i][j]*scale[i]*scale[j] for j in range(8)]
         for i in range(8)]
    check(det(B)*prod(hard) == V**4*det(A))

check(4-Q(3)*Q(9, 5) == -Q(7, 5))
check(Q(7, 5)*Q(8, 3) == Q(56, 15))
print("Irregular mask, group and determinant tests:", checks, "exact checks passed")
