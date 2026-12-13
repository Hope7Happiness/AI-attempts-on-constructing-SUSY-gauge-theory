"""Integer Gaussian arithmetic for the undivided Wilson block determinant."""
from itertools import combinations
from random import Random

checks = 0
zero, one = (0, 0), (1, 0)


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def total(terms):
    x = y = 0
    for a, b in terms:
        x += a
        y += b
    return x, y


def prod(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def scale(t, a):
    return t*a[0], t*a[1]


def matrix(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def trans(a):
    return list(zip(*a))


def adj(a):
    return [[(x, -y) for x, y in r] for r in trans(a)]


def mul(a, b):
    rows = trans(b)
    return [[total(prod(x, y) for x, y in zip(row, col, strict=True))
             for col in rows] for row in a]


def add(a, b, t=1):
    return [[total([x, scale(t, y)]) for x, y in zip(r, s, strict=True)]
            for r, s in zip(a, b, strict=True)]


def pf(a, inds):
    if not inds:
        return one
    return total(scale((-1)**(j+1),
                       prod(a[inds[0]][inds[j]], pf(a, inds[1:j]+inds[j+1:])))
                 for j in range(1, len(inds)))


def det(a):
    # Expand successive rows by their exterior coefficients.
    coeff = {(): one}
    for r in a:
        nxt = {}
        for inds, val in coeff.items():
            for j, x in enumerate(r):
                if j not in inds and x != zero:
                    loc = tuple(sorted(inds+(j,)))
                    term = scale((-1)**sum(i > j for i in inds), prod(x, val))
                    nxt[loc] = total((nxt.get(loc, zero), term))
        coeff = nxt
    return coeff.get(tuple(range(len(a))), zero)


def sign(i, j):
    return (-1)**sum(x > y for x in i for y in j)


rng = Random(19013)
singular = regular = saturated = 0
for n in (4, 6):
    inds = tuple(range(n))
    eye = matrix(n, lambda i, j: one if i == j else zero)
    symp = matrix(n, lambda i, j: ((-1)**i, 0) if j == i ^ 1 else zero)
    subsets = [s for k in range(0, n+1, 2) for s in combinations(inds, k)]
    for m in (2, 4):
        c = [r[:m] for r in symp[:m]]
        for _ in range(16):
            low = matrix(n, lambda i, j: (rng.randint(-1, 1), rng.randint(-1, 1))
                         if j < i else zero)
            # Unit triangular congruence, determinant one.
            a = add(eye, low)
            inv = eye
            for _ in range(n-1):
                inv = add(eye, mul(low, inv), -1)
            require(mul(a, inv) == eye)
            g = mul(mul(a, symp), trans(a))
            neg_inverse = mul(mul(trans(inv), symp), inv)
            require(add(eye, mul(g, neg_inverse)) == [[zero]*n for _ in inds])
            require(pf(neg_inverse, inds) == one)
            left = mul([r[:m] for r in g], c)
            right = g[:m]
            xx = mul(adj(left), left)
            yy = mul(right, adj(right))
            for h in (0, 1, 2):
                # C restricted is -J. The full negative kernel subtracts h J.
                minus = add(neg_inverse, matrix(n, lambda i, j: symp[i][j]
                                               if i < m and j < m else zero), -h)
                block = add([r[:m] for r in eye[:m]], left[:m], h)
                weights = {}
                for s in subsets:
                    remaining = tuple(i for i in inds if i not in s)
                    weights[s] = scale((-1)**(len(s)//2)*sign(s, remaining),
                                       pf(minus, remaining))
                require(prod(weights[()], weights[()]) == det(block))
                # Multiply the original source by exp(+eta^T G eta / 2).
                remainder = {}
                for s in subsets:
                    terms = []
                    for p in subsets:
                        if set(p).issubset(s):
                            rest = tuple(i for i in s if i not in p)
                            terms.append(scale(sign(p, rest), prod(weights[p], pf(g, rest))))
                    remainder[s] = total(terms)
                if weights[()] == zero:
                    singular += 1
                    saturated += int(any(v != zero for v in remainder.values()))
                else:
                    regular += 1
                if not h:
                    require(all(v == (one if not s else zero) for s, v in remainder.items()))
                for t in (0, 1, 2, 5):
                    top = [list(r)+[scale(-h*t, x) for x in s]
                           for r, s in zip(block, yy, strict=True)]
                    bottom = [[scale(h*t, x) for x in r]+list(s)
                              for r, s in zip(xx, adj(block), strict=True)]
                    lhs = sum(t**len(s)*(x*x+y*y) for s, (x, y) in remainder.items())
                    require(det(top+bottom) == (lhs**2, 0))
require(regular > 0 and singular == saturated > 0)
print(f"Wilson exterior remainder: {checks} exact checks passed, "
      f"{regular} regular and {singular} saturated cases")
