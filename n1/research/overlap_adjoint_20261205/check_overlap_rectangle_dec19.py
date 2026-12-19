"""Exact finite identities in overlap_rectangle_dec19.md, with SymPy."""
from itertools import permutations, product
from random import Random
import sympy as sp


rng = Random(305664)
count = 0


def equal(left, right):
    global count
    if left != right:
        assert (left - right).expand().is_zero_matrix
    count += left.rows * left.cols if isinstance(left, sp.MatrixBase) else 1


def tensor(left, right):
    return sp.kronecker_product(left, right)


def signed_rotation():
    while True:
        p = rng.sample(range(3), 3)
        a = sp.Matrix(3, 3, lambda i, j: rng.choice((-1, 1)) * int(p[i] == j))
        if a.det() == 1:
            return a


def stencils():
    sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
           sp.diag(1, -1)]
    gamma = [tensor(sig[1], m) for m in sig] + [tensor(sig[0], sp.eye(2))]
    chir = tensor(sig[2], sp.eye(2))
    for i, j in product(range(4), repeat=2):
        equal(gamma[i] * gamma[j] + gamma[j] * gamma[i],
              2 * int(i == j) * sp.eye(4))
        equal(gamma[i].H, gamma[i])
        equal(chir * gamma[i] * chir, -gamma[i])
    for _ in range(12):
        shift = [signed_rotation() for _ in range(4)]
        lap = [sp.eye(3) - (t + t.H) / 2 for t in shift]
        diff = [(t - t.H) / 2 for t in shift]
        inc = [tensor(sp.eye(4), x) + tensor(g, y)
               for x, g, y in zip(lap, gamma, diff)]
        a = sum(inc, -sp.eye(12))
        equal(tensor(chir, sp.eye(3)) * a * tensor(chir, sp.eye(3)), a.H)
        total = sp.eye(12)
        def comm(x, y):
            return x * y - y * x
        for i, j in permutations(range(4), 2):
            t = sp.eye(3) - shift[i]
            term = t.H * comm(t, lap[j]) / 2
            err = (tensor(sp.eye(4), term + term.H)
                   + tensor(gamma[j], comm(lap[i], diff[j]))
                   + tensor(gamma[i], comm(lap[j], diff[i]))
                   - tensor(gamma[i] * gamma[j], comm(diff[i], diff[j])))
            pair = tensor(sp.eye(4), t.H * lap[j] * t) + err
            equal(pair, inc[i].H * inc[j] + inc[j].H * inc[i])
            if i < j:
                total += pair
            # Extract the bivector in (6) with independent matrix blocks.
            x = [signed_rotation() for _ in range(4)]
            mix = (tensor(sp.eye(4), signed_rotation())
                   - sum((tensor(g, z) for g, z in zip(gamma, x)), sp.zeros(12)))
            mix = mix * (a + sp.eye(12)) + tensor(
                sp.eye(4), signed_rotation()) * (a.H + sp.eye(12))
            lhs = tensor((gamma[i] * gamma[j]).H, sp.eye(3)) * mix
            equal(sum((lhs[3*n:3*n+3, 3*n:3*n+3] for n in range(4)),
                      sp.zeros(3)) / 4, x[j] * diff[i] - x[i] * diff[j])
        equal(total, a.H * a)


def polar():
    for _ in range(64):
        u = signed_rotation()
        s = sp.diag(*[sp.Rational(rng.randrange(3, 29), 4) for j in range(3)])
        x, a, d = u * s * u.H, u * s, (sp.eye(3) + u) / 2
        equal(4 * d * s * d.H, s + x + a + a.H)
        equal(u.H * (a + sp.eye(3)), -a.H - sp.eye(3) + 2*a.H*d + 2*d.H)
        equal(2*(sp.eye(3)-s), (s-sp.eye(3))**2 - s**2 + sp.eye(3))
    equal(sp.Rational(5, 4) * sp.Rational(7, 8)**2, sp.Rational(245, 256))


def rectangles():
    one = sp.eye(3)
    for _ in range(512):
        # Edges along the positive coordinate axes before orienting the loop.
        b, c, d, e, f, g, h, k = [signed_rotation() for j in range(8)]
        # bottom, right, top, left. 4 times the centered curl at the center.
        curl = e - d.H - k + h.H - g + f.H + c - b.H
        steps = (b, c, d, e, g.H, f.H, k.H, h.H)
        exact_sum = sum((u - one for u in steps), sp.zeros(3))
        equal(curl - exact_sum, sum(((one - u.H)*(one - u)
                                      for u in (d, k, g, b)), sp.zeros(3)))
        prefix, remainder = one, sp.zeros(3)
        for u in steps:
            remainder += (prefix - one)*(u - one)
            prefix = prefix*u
        equal(prefix - one, exact_sum + remainder)
        frames = [signed_rotation() for j in steps]
        moved = one
        for j, u in enumerate(steps):
            moved *= frames[j] * u * frames[(j+1) % 8].H
        equal(moved, frames[0] * prefix * frames[0].H)


if __name__ == "__main__":
    stencils()
    polar()
    rectangles()
    print(f"Wilson polar and rectangle identities: {count} exact entries passed.")
