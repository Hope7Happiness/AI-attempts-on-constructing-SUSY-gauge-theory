"""Check open tree swaps, change of variables, and chart powers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def step(x, i):
    return x[:i]+(x[i]+1,)+x[i+1:]


def tree(H, n):
    sites = list(product(range(H), repeat=n))
    edges = [(x, i) for x in sites for i in range(n) if x[i] < H-1]
    faces = [(x, i, j) for x in sites for i, j in combinations(range(n), 2)
             if x[i] < H-1 and x[j] < H-1]
    return sites, edges, faces


def path(root, x):
    p = []
    now = list(root)
    for i in range(len(now)):
        while now[i] != x[i]:
            if now[i] < x[i]:
                p.append(((tuple(now), i), 1))
                now[i] += 1
            else:
                now[i] -= 1
                p.append(((tuple(now), i), -1))
    return p


def filling(root, x, i):
    faces = []
    for j in range(len(x)-1, i, -1):
        a, b = sorted((x[j], root[j]))
        for level in range(a, b):
            y = x[:j]+(level,)+root[j+1:]
            faces.append(((y, i, j), 1 if root[j] > x[j] else -1))
    return faces


def check_roots(H, n):
    sites, edges, faces = tree(H, n)
    count = Counter()
    for root in sites:
        P = {x: path(root, x) for x in sites}
        test('tree', len(set(e for p in P.values() for e, sign in p)) == len(sites)-1)
        for x, i in edges:
            fill = filling(root, x, i)
            test('distinct', len(fill) == len(set(f for f, c in fill)) <= 3*H)
            boundary = Counter()
            for face, c in fill:
                y, u, v = face
                count[face] += 1
                boundary[y, u] += c
                boundary[step(y, u), v] += c
                boundary[step(y, v), u] -= c
                boundary[y, v] -= c
            loop = Counter({(x, i): 1})
            for e, c in P[x]:
                loop[e] += c
            for e, c in P[step(x, i)]:
                loop[e] -= c
            test('boundary', loop == boundary)
    test('coverage', set(count) == set(faces))
    for y, i, j in faces:
        # Exact: x_j and the jth root coordinate are on opposite sides.
        k = y[j]+1
        value = F(count[y, i, j], len(sites))
        test('multiplicity', value == F(2*k*(H-k), H) <= H)


def transition():
    import sympy as sp
    sites, edges, faces = tree(2, 4)
    indices = {e: i for i, e in enumerate(edges)}
    I = sp.eye(len(edges))
    curls = []
    for x, i, j in faces:
        curls.append(I[indices[x, i], :]+I[indices[step(x, i), j], :]
                     -I[indices[step(x, j), i], :]-I[indices[x, j], :])
    B = sp.Matrix.vstack(*curls)
    data = []
    for root in sites:
        paths = sp.zeros(len(sites), len(edges))
        tree_edges = set()
        for row, x in enumerate(sites):
            for e, sign in path(root, x):
                tree_edges.add(e)
                paths[row, indices[e]] = sign
        keep = [indices[e] for e in edges if e not in tree_edges]
        M = I.copy()
        for row, (x, i) in enumerate(edges):
            M[row, :] += paths[sites.index(x), :]-paths[sites.index(step(x, i)), :]
        test('gradient', B*M == B)
        test('vanish', all(M[indices[e], :].is_zero_matrix for e in tree_edges))
        data.append((M, keep))
    old, a = data[0]
    D = (B[:, a].T*B[:, a]).det()
    for new, b in data:
        T, S = new.extract(b, a), old.extract(a, b)
        test('unimodular', abs(T.det()) == 1)
        test('inverse', T*S == sp.eye(len(b)) and S*T == sp.eye(len(a)))
        test('curl', B[:, b]*T == B[:, a])
        test('mass', (B[:, b].T*B[:, b]).det() == D > 0)


def scales():
    for p in range(1, 40):
        H = 2**p
        for beta in (H**9, (2*H)**9-1):
            d2 = F(H**5, beta)
            test('action', d2*H**2 <= F(1, H**2))
            test('compression', H**6*d2 <= H**2)
            test('Gaussian', beta*d2/H == H**4)
            test('Young', (1+H)*d2*H**6 <= 2*H**3)
            test('cost', H**5 < H**6 and beta < (2*H)**9)
    test('side', F(4, 32) > F(1, 9))
    test('walls', 3*F(5, 18) < 1)
    test('form', F(4, 32)-1 < -F(5, 9))


if __name__ == '__main__':
    for H in (2, 3, 4):
        check_roots(H, 4)
    transition()
    scales()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
