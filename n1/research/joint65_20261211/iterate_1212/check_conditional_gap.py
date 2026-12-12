"""Exact finite Wilson geometry, arithmetic and Schur checks. No Haar simulation."""
from collections import defaultdict
from itertools import combinations, product
from sympy import Matrix, Rational as R, eye, zeros, diag, kronecker_product

checks = defaultdict(int)


def test(segment, assertion):
    if not assertion:
        raise AssertionError((segment, checks[segment]))
    checks[segment] += 1


def offset(x, mu, k=1, period=6):
    return tuple((s+k*(i == mu)) % period for i, s in enumerate(x))


def forest(x, r, period=6):
    for mu in range(4):
        for _ in range(r[mu]):
            yield (x, mu)
            x = offset(x, mu, period=period)


cells = list(product(range(0, 6, 3), repeat=4))
offsets = list(product(range(3), repeat=4))
affected = defaultdict(list)
tree = set()
hard = set()
for X in cells:
    for mu in range(4):
        hard.update((offset(X, mu, j), mu) for j in range(3))
        for r in offsets:
            start = tuple((i+j) % 6 for i, j in zip(X, r))
            for root in (X, offset(X, mu, 3)):
                tree.update(forest(root, r))
            for j in range(3):
                affected[offset(start, mu, j), mu].append((X, mu, r))
for X in cells:
    union = set()
    for mu in (0, 1):
        selected = [r for r in offsets if r[mu] == 0 and any(r[mu+1:])]
        test("paths", len(selected) == (26, 24)[mu])
        for r in selected:
            x = tuple(i+j for i, j in zip(X, r))
            e = (x, mu)
            test("paths", e not in tree | hard)
            expected = {(X, mu, r)}
            for j in (1, 2):
                expected.add((offset(X, mu, -3), mu, offset(r, mu, j)))
            test("paths", set(affected[e]) == expected and len(affected[e]) == 3)
            test("paths", not (union & expected))
            union.update(expected)
    test("paths", len({(Y, nu) for Y, nu, r in union}) == 4)
for L in (3, 9):
    edges = set()
    for x in product(range(L), repeat=4):
        X = tuple(i-i % 3 for i in x)
        path = list(forest((0,)*4, X, L))+list(forest(X, tuple(i % 3 for i in x), L))
        edges.update(path)
        test("tree", len(path) <= 4*(L-1))
        for y, mu in path:
            test("tree", y[mu] < L-1)
            test("tree", y[mu] % 3 != 0 or all(j % 3 == 0 for j in y[mu+1:]))
    test("tree", len(edges) == L**4-1)

for a, b, c in product(range(-2, 3), repeat=3):
    z = Matrix([a, b, c])
    norm = z.dot(z)
    t, u = (1-norm)/(1+norm), 2*z/(1+norm)
    test("quaternion", t*t+u.dot(u) == 1)
    w = Matrix([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    rot = eye(3)+2*t*w+2*w*w
    test("quaternion", rot.T*rot == eye(3))
    for v in (Matrix([1, 0, 0]), Matrix([2, -1, 3])):
        d = rot*v-v
        test("quaternion", d.dot(d) == 4*u.cross(v).dot(u.cross(v)))

test("constants", 49-16 >= 32 and 49*48 == 2352)
test("constants", 294*144 <= 2**17)
test("constants", 243 < 2**28 and 2**16+480 < 2**28)
test("constants", 13**196*9*(14*2353**2*8*2**14)**32 <= 2**(96*32))
for n in range(1, 150):
    test("constants", 50*n <= 4**(32*n))
    test("constants", 16*n > 12)
    g2 = R(1, n)
    a = (64*2**100*3**3)**2
    M = R(16, 15)*a*(1+(96+4*7)/g2)
    test("constants", 1/(24*(R(1, 3)+M/3)) == g2/(8*g2+8*R(16, 15)*a*(g2+96+4*7)))

# A nonnormal four-site test, both charge halves and six charge pairs.
h = Matrix([[3, 2, -1, 0], [-2, 5, 0, 1], [1, 0, 2, 3], [0, -1, -3, 6]])
D = diag(h, h.T)
Q = diag(*[Matrix([[R(3, 5), R(4, 5), 0, 0], [0, 0, R(5, 13), R(12, 13)]])]*2)


def charge(n):
    return Matrix.vstack(Matrix.hstack(zeros(n), eye(n)), Matrix.hstack(-eye(n), zeros(n)))


Cf, Cc = charge(4), charge(2)
test("Schur", Q*Q.T == eye(4) and Q*Cf == Cc*Q)
test("Schur", (Cf*D).T == -Cf*D and D.T*D != D*D.T)
test("Schur", kronecker_product(eye(6), Q*Cf*Q.T) == kronecker_product(eye(6), Cc))
F = Matrix([[1, 0, 1, 0, 0, 1, 2, 0], [0, 1, 0, 0, -1, 0, 0, 2]])
for b in (3, 9, 27, 81):
    cb = R(b-1, 2*b)
    L = D+Q.T*Q/(b*cb)
    retained = eye(4)/cb-Q*L.inv()*Q.T/(b*cb**2)
    test("Schur", retained.inv() == cb*eye(4)+Q*D.inv()*Q.T/b)
    test("Schur", (Cc*retained).T == -Cc*retained)
    test("Schur", D.det()/L.det() == (cb**4)*retained.det())
    test("Schur", D.det()/L.det() == 1/(eye(4)+Q*D.inv()*Q.T/(b*cb)).det())
    test("Schur", 0 < D.det()/L.det() <= 1)
    rows = Matrix.vstack(Cc*Q/cb, F)
    J = rows*L.inv()*Cf.inv()*rows.T
    test("Schur", J.T == -J)
    test("Schur", Cc/cb+J[:4, :4]/b == Cc*retained)
    test("Schur", J[4:, :4] == -F*L.inv()*Q.T/cb)
    test("Schur", J[4:, 4:] == F*L.inv()*Cf.inv()*F.T)
    for v in [eye(4)[:, i] for i in range(4)] + [Matrix([2, -3, 1, 1])]:
        f = L.inv()*Q.T*v/cb
        r = v-Q*f/b
        test("Schur", v.dot(retained*v) == f.dot(D*f)/b+r.dot(r)/cb)

for k in (2, 4):
    E = Q[:k, :].T
    weights = [R(1+i*i, i+1) for i in range(8)]
    lhs = (E.T*diag(*weights)*E).det()
    rhs = 0
    total = 0
    for subset in combinations(range(8), k):
        coeff = E[list(subset), :].det()**2
        total += coeff
        for i in subset:
            coeff *= weights[i]
        rhs += coeff
    test("exterior", lhs == rhs and total == 1)

print(dict(checks))
print(sum(checks.values()), "exact assertions")
