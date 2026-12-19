"""Exact finite tests for overlap_sharp_projection_dec19.md."""
from itertools import product
from random import Random
import sympy as sp

rng = Random(305665)
count = 0


def equal(x, y):
    global count
    if isinstance(x, sp.MatrixBase):
        assert x.shape == y.shape
        assert (x - y).expand().is_zero_matrix
        count += x.rows * x.cols
    else:
        assert sp.expand(x - y) == 0
        count += 1


def house(n):
    v = sp.Matrix([rng.choice([-2, -1, 1, 2]) for _ in range(n)])
    return sp.eye(n) - 2 * v * v.T / v.dot(v)


def matrices():
    # Two internal coordinates at each of three sites. A column-wise
    # contraction need not act by a unitary or even preserve products.
    n = 6
    one = sp.eye(n)
    for _ in range(12):
        left, right = house(n), house(n)
        a = left * sp.diag(-6, 4, -2, 0, 2, 5) * left.T
        af = right * sp.diag(-5, 2, -1, 1, -3, 4) * right.T
        p = left * sp.diag(0, 0, 1, 1, 1, 0) * left.T
        f = right * sp.diag(0, 1, 1, 1, 0, 0) * right.T
        low = right * sp.diag(0, 0, 1, 1, 0, 0) * right.T
        high = one - f
        gamma = sp.diag(*[(sp.eye(2) + house(2))/2 for i in range(3)])
        blocks = {(i, j): (sp.eye(2) if i == j else
                           (house(2) + house(2))/2)
                  for i, j in product(range(3), repeat=2)}

        def kernel(m):
            out = sp.zeros(n)
            for (i, j), u in blocks.items():
                x, y = slice(2*i, 2*i+2), slice(2*j, 2*j+2)
                out[x, y] = u * m[x, y]
            return out

        def residual(m):
            return a * kernel(m) - kernel(af*m)

        def pair(u, v):
            return (gamma*u.T*v).trace()

        x, y = kernel(f), kernel(high)
        equal(x + y, one)
        equal(p - x, p*y - (one-p)*x)
        equal((gamma*(p-f)).trace(),
              pair(x, x) - pair(f, f) - pair((one-p)*x, (one-p)*x)
              + pair(p*y, p*y) + 2*pair(p*x, p*y))
        equal(pair(p*x, p*y), pair(x, y) - pair((one-p)*x, (one-p)*y))
        for v, w in [(f, f), (f, high), (low, high), (high, high)]:
            defect = 0
            for (i, j), u in blocks.items():
                si, sj = slice(2*i, 2*i+2), slice(2*j, 2*j+2)
                defect += (gamma[sj, sj]*v[si, sj].T *
                           (sp.eye(2)-u.T*u)*w[si, sj]).trace()
            equal(pair(v, w) - pair(kernel(v), kernel(w)), defect)
        inv = left * sp.diag(-sp.Rational(1, 6), sp.Rational(1, 4),
                             0, 0, 0, sp.Rational(1, 5)) * left.T
        equal(inv * a, one - p)
        down, up = sp.zeros(n), sp.zeros(n)
        for k in range(1, 5):
            down += inv**k * residual(af**(k-1)*low)
            up -= a**(k-1) * p * residual(af**(-k)*high)
            equal((one-p)*kernel(low), down + inv**k*kernel(af**k*low))
            equal(p*kernel(high), up + a**k*p*kernel(af**(-k)*high))
        for t in [1, 2]:
            plus, minus = ((af-z*t*one).inv() for z in (sp.I, -sp.I))
            equal(residual(plus) - residual(minus),
                  2*sp.I*t*residual((af**2+t*t*one).inv()))


def translations():
    # The fourth coordinate alone with the antiperiodic character.
    n = 4
    root = (1 + sp.I)/sp.sqrt(2)
    grid = sp.Matrix(n, n, lambda x, j: sp.expand(root**((2*j+1)*x))/2)
    equal(grid.H*grid, sp.eye(n))
    for values in product(range(2), repeat=n):
        f = (grid * sp.diag(*values) * grid.H).expand()
        for k in range(1, n+1):
            shift = sp.diag(*[sp.I**(k*x) for x in range(n)])
            moved = shift*f*shift.H
            new = [values[(j-k) % n] for j in range(n)]
            equal(moved, grid*sp.diag(*new)*grid.H)
            col = (moved-f)[:, 0]
            equal(n*col.dot(col, hermitian=True),
                  sum((v-w)**2 for v, w in zip(values, new)))


def strips():
    # All possible ties at the fixed inner, outer and dyadic endpoints.
    for q in [1, 2, 3, 5]:
        for t in range(q, 66):
            starts = [0, q]
            while 2*starts[-1] <= t:
                starts.append(2*starts[-1])
            inner, outer = [], []
            for a, b in zip(starts, starts[1:]+[t+1]):
                inner.append(set(range(t-b+1, t-a+1)))
                outer.append(set(range(t+max(a, 1), t+b)))
            pairs = []
            for j, (s, r) in enumerate(zip(inner, outer)):
                far_up = set().union(*outer[j:])
                far_down = set().union(*inner[j+1:])
                for group in (s, r, far_up, far_down):
                    if group:
                        equal(len(group), max(group)-min(group)+1)
                pairs.extend(product(s, far_up))
                pairs.extend(product(far_down, r))
            equal(len(set(pairs)), len(pairs))
            equal(len(set(pairs) ^ set(product(range(t+1), range(t+1, 2*t+1)))), 0)
    equal(12 * sp.pi**2 / 2 * 2**4 / (2*sp.pi)**4, 6/sp.pi**2)


if __name__ == "__main__":
    matrices()
    translations()
    strips()
    print(f"Sharp overlap projection, bands and trace: {count} exact entries passed.")
