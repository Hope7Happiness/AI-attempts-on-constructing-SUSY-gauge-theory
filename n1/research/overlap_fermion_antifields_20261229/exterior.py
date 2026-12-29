"""Exact ordered exterior coefficients over the Gaussian rationals."""
from itertools import combinations

from sympy.polys.domains import QQ_I as K
from sympy.polys.matrices import DomainMatrix as DM


def eye(n):
    return DM.eye(n, K)


def zero(n):
    return DM.zeros((n, n), K)


def sparse(data, m, n):
    return DM.from_dok({ij: K.convert(x) for ij, x in data.items() if x}, (m, n), K)


def mat(rows):
    rows = list(rows)
    return sparse({(i, j): x for i, row in enumerate(rows) for j, x in enumerate(row)},
                  len(rows), len(rows[0]))


def adj(a):
    return a.transpose().applyfunc(lambda x: K(x.x, -x.y), K)


def product(values, unit):
    for value in values:
        unit = unit * value
    return unit


def combine(row, operators):
    return sum((z * op for z, op in zip(row, operators, strict=True) if z),
               zero(operators[0].shape[0]))


def mix(matrix, operators):
    return [combine(row, operators) for row in matrix.to_list()]


def masks(mask):
    """Ordered list of the slots of an increasing monomial."""
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def sign(left, right):
    if left & right:
        return 0
    swaps = sum((right & ((1 << j) - 1)).bit_count() for j in masks(left))
    return -1 if swaps % 2 else 1


def wedge(f, g):
    out = {}
    for i, a in f.items():
        for j, b in g.items():
            s = sign(i, j)
            if s:
                out[i | j] = out.get(i | j, K.zero) + s * a * b
    return {i: a for i, a in out.items() if a}


def exponential(b):
    n = b.shape[0]
    ans = {0: K.one}
    for i, j in combinations(range(n), 2):
        t = b[i, j].element
        if t:
            ans = wedge(ans, {0: K.one, (1 << i) | (1 << j): t})
    return ans


def multiply(f, n):
    size = 1 << n
    return sparse({(i | j, j): sign(i, j) * z for i, z in f.items() for j in range(size)
                   if not i & j}, size, size)


def basis(n):
    e = [multiply({1 << i: K.one}, n) for i in range(n)]
    return e, [adj(x) for x in e]


def integrate_noise(c):
    """Explicit chi expansion in the order lambda, chi and oriented top extraction."""
    n = c.shape[0]
    size, top = 1 << n, (1 << n) - 1
    weight = exponential(-c)
    density = {i << n: a / weight[top] for i, a in weight.items()}
    table = {}
    for j in range(size):
        word = density
        for i in masks(j):
            word = wedge(word, {1 << i: K.one, 1 << (i + n): K.one})
        for index, value in word.items():
            if index >> n == top:
                table[index & top, j] = value
    return sparse(table, size, size)


def quadratic(matrix, letters):
    return sum((z * letters[i] * letters[j]
                for (i, j), z in matrix.to_dok().items() if i < j),
               zero(letters[0].shape[0]))


def test_models():
    """Two chiral pairs, real and complex mixing, and singular endpoint strata."""
    c = mat([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
    gam = mat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
    one = eye(4)
    plus = (one + gam) / 2
    for name, d in (("zero", zero(4)), ("identity", one),
                    ("plus", plus), ("minus", one - plus)):
        yield name, c, d, zero(4), zero(4)
    for name, w in (("real", K.one), ("phase", K(0, 1)), ("tilted", K(3, 4) / 5)):
        v = K(w.x, -w.y)
        # Quaternionic paired frame and its angular derivative.
        q = mat([[3, 0], [0, 3], [4 * w, 0], [0, 4 * v]]) / 5
        y = mat([[-4, 0], [0, -4], [3 * w, 0], [0, 3 * v]]) / 5
        proj = q * adj(q)
        d = (one + gam * (K(2) * proj - one)) / 2
        dot = gam * (y * adj(q) + q * adj(y))
        ddot = K(2) * gam * (y * adj(y) - proj)
        yield name, c, d, dot, ddot


class Check:
    def __init__(self):
        self.count = 0

    def __call__(self, ok, label):
        if not ok:
            raise AssertionError(label)
        self.count += 1

    def eq(self, x, y, label):
        if isinstance(x, DM):
            x, y = x.to_sparse(), y.to_sparse()
        self(x == y, label)


class Model:
    """Four-slot exterior, the actual fold, and both readings of each mark."""
    def __init__(self, c, d):
        self.n = c.shape[0]
        self.size = 1 << self.n
        self.I, self.O = eye(self.size), zero(self.size)
        self.C, self.D = c, d
        self.K = (eye(self.n) - d) * c.inv()
        self.e, self.a = basis(self.n)
        self.T = integrate_noise(c)
        self.W = multiply(exponential(c * d), self.n)
        self.G = self.W * self.T
        self.value = self.G[self.size - 1:self.size, :]
        self.bare = [x - y for x, y in zip(self.e, mix(c.inv(), self.a), strict=True)]
        self.B = mix(-c, self.bare)
        self.L = [x + y for x, y in zip(mix(d, self.e), mix(self.K, self.a), strict=True)]
        self.star = list(map(adj, self.L))

    def words(self, ops):
        return [product((ops[i] for i in masks(j)), self.I) for j in range(self.size)]

    def readings(self, ops):
        return DM.vstack(*(self.value * op for op in self.words(ops)))

    def mark(self, delta):
        return quadratic(self.C * delta, self.bare)
