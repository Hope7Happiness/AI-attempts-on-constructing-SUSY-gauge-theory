"""Exact rational transport and sharp high comparisons.

Noncommuting adjoint rotations on a common AP torus. Integers keep
one common denominator for an entire partially restricted vector.
No random samples, eigensolver, or floating-point tolerances.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb

M = 1024
DEN = M*M + 1
COS = M*M - 1
SIN = 2*M
SIZE = 6
AXES = range(4)
SITES = tuple(product(range(SIZE), repeat=4))
checks = 0


def require(ok, context):
    global checks
    if not ok:
        raise ValueError(context)
    checks += 1


def rotation(v, j, sign):
    u, w = (j+1) % 3, (j+2) % 3
    out = [x*DEN for x in v]
    out[u] = COS*v[u] - sign*SIN*v[w]
    out[w] = COS*v[w] + sign*SIN*v[u]
    return tuple(out)


def bond(x, i):
    j = (i + sum((k+1)*t for k, t in enumerate(x))) % 3
    sign = (-1)**(x[i]+x[(i+1) % 4])
    return j, sign


def step(v, x, i, delta):
    k = x[i]+delta
    y = x[:i] + (k % SIZE,) + x[i+1:]
    j, sign = bond(x if delta > 0 else y, i)
    value = rotation(v[y], j, sign*delta)
    return value if 0 <= k < SIZE else tuple(-a for a in value)


def box(v, i):
    out = {}
    for x, z in v.items():
        p, m = step(v, x, i, 1), step(v, x, i, -1)
        out[x] = tuple(a*DEN + b + c for a, b, c in zip(z, p, m))
    return out


def squared(v):
    return sum(a*a for z in v.values() for a in z)


def difference(v, w):
    return sum((a-b)**2 for x, z in v.items() for a, b in zip(z, w[x]))


def inputs(k):
    return {x: tuple(((11*i+sum((2+j+i)*(t+1)**2 for j, t in enumerate(x))
                       +k*(1+x[i])) % 19) - 9 for i in range(3)) for x in SITES}


def row_test(v):
    base = 3*DEN
    total = squared(v)
    stages = {(): (v, F(total), F(0))}
    values = []
    costs = []
    for order in permutations(AXES):
        for j, i in enumerate(order):
            prefix = order[:j]
            key = order[:j+1]
            if key in stages:
                continue
            w, u, cost = stages[prefix]
            t = w
            for _ in range(3):
                t = box(t, i)
            s = F(3**j, base**(8*j))
            g = u - s*F(squared(t), base**6)
            r = {x: y for x, y in box(t, i).items() if x[i] % 3 == 0}
            y = s*F(3*squared(r), base**8)
            require(0 <= g <= u-y and 3*(u-y) <= 4*g, (key, "alias bounds"))
            require(len(r)*3**(j+1) == SIZE**4, ("partial shape", key))
            stages[key] = r, y, cost + g
        values.append(stages[order][0])
        costs.append(stages[order][2])
    m = len(values)
    denominator = F(3**4, base**32)
    z = {x: tuple(sum(w[x][i] for w in values) for i in range(3)) for x in values[0]}
    norm = denominator*F(squared(z), m*m)
    variance = denominator*F(sum(difference(v1, v2) for v1 in values for v2 in values),
                              2*m*m)
    require(variance > 0, "the noncommuting orders must disagree")
    mean_squared = denominator * F(sum(map(squared, values)), m)
    require(variance == mean_squared - norm, "pairwise variance")
    f = sum(costs)/m
    require(f + variance <= total - norm <= 4*f/3 + variance <= F(4*total, 3),
            "averaged loss")
    lap = F(0)
    for i in AXES:
        d = sum((a*DEN-b)**2 for x, z0 in v.items()
                for a, b in zip(z0, step(v, x, i, 1)))
        lap += F(d, 2*DEN**2)
    require(lap/12 <= total - norm, "kinetic")


def alias():
    # Unitary holonomy is arbitrary in the proof. Exercise endpoints
    # and the sharp limit using rational normalized Fourier rows.
    for i in range(-50, 51):
        r = F(i, 50)
        a, b = (1-r*r)/(1+r*r), 2*r/(1+r*r)
        row = [a, a*b, b*b]
        require(sum(x*x for x in row) == 1, row)
        for v in product(range(-2, 3), repeat=3):
            n = sum(y*y for y in v)
            g = n - sum(x**6*y*y for x, y in zip(row, v))
            observed = sum(x**4*y for x, y in zip(row, v))**2
            require(3*g <= 3*(n-observed) <= 4*g, (row, v))
    for k in range(1, 31):
        x = 1-F(1, 2**k)
        ratio = (1-x**4)/(1-x**3)
        require(0 < F(4, 3)-ratio <= 2*(1-x), ("sharp", x))
    # The central four-box value in the right inverse bound.
    for b in range(3, 104, 2):
        m = (b-1)//2
        count = sum((-1)**j * comb(4, j)*comb(4*m-j*b+3, 3)
                    for j in range(2))
        require(3*count == b*(2*b*b+1), b)


def penalty():
    # Attaining 2-by-2 blocks with both a hard and a soft restriction.
    for i, a, c in product(range(16), range(1, 6), range(1, 5)):
        r = F(i, 15)
        p, t = (1-r*r)/(1+r*r), 2*r/(1+r*r)
        require(p*p+t*t == 1, "coisometry")
        require(a*p*p == a*(1-t*t), "hard")
        mat = ((c*p*p, c*p*t), (c*p*t, a+c*t*t))
        require(mat[0][0]+mat[1][1] == a+c, "trace")
        require(mat[0][0]*mat[1][1]-mat[0][1]**2 == a*c*p*p, "determinant")
        for q in (F(1, 7), F(a), F(3, 2)):
            w = -c*t*p/(q+c*t*t)
            value = q*w*w + c*(p+t*w)**2
            require(value == q*c*p*p/(q+c-c*p*p), "matrix short")
            for u in (w+1, w-3, F(0)):
                require(q*u*u+c*(p+t*u)**2-value == (q+c*t*t)*(u-w)**2,
                        "completion of squares")


def frame():
    # The two corner constants in joint.md. The exact angle
    # estimates follow on squaring the positive expressions.
    require(F(2) < (2-4*F(3, 8)**2)**2, "cos(3*pi/8) > 3/8")
    require((1+F(48, 2187))**4-1 < F(1, 10), "relative spline error")
    require(F(3, 4)*F(3, 8)-F(2, 10) > F(1, 16), "determinant")
    require(F(2187, 4096) < F(5, 8), "all offsets beyond the initial spoke")
    require(F(2, 2187) < F(1, 3)-F(1, 4096), "offsets before pulses")
    for B in (4, 8, 16, 32, 64, 128):
        d = F(1, 100*B)
        require((1+24*d/1000)**4-1 < d/4, "neutral and B")
        require(16*d < 1, "small phases")
    for b in (3, 5, 7, 9, 27, 81, 243, 729):
        def law(t):
            j = t + 2*(b-1)
            return sum((-1)**k * comb(4, k) * comb(j-k*b+3, 3)
                       for k in range(5) if j >= k*b)

        for t in range(b):
            diff = sum(abs(law(t+b*k)-law(t+1+b*k)) for k in range(-2, 2))
            require(diff <= 8*b*b, ("spline step", b, t))


def main():
    require(COS*COS+SIN*SIN == DEN*DEN, "unitarity")
    # A fundamental step has angle arctan(1/M).
    require(4*120 < M, "strict plaquette collar")
    row_test(inputs(0))
    row_test(inputs(7))
    alias()
    penalty()
    frame()
    print(f"PASS {checks} exact checks on the AP torus, alias bounds and high penalty")


if __name__ == "__main__":
    main()
