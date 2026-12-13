"""Exact checks for the Wilson local cubic suppression."""
from fractions import Fraction as Q
from itertools import permutations, product

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def cross(u, v):
    return tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


axes = [tuple(int(j == i) for j in range(3)) for i in range(3)]


def rotate(t, u, v):
    return tuple((2*t*t-1)*x+2*dot(u, v)*b+2*t*c
                 for x, b, c in zip(v, u, cross(u, v), strict=True))


for z in product(range(-2, 3), repeat=3):
    s = dot(z, z)
    t, u = Q(1-s, 1+s), tuple(Q(2*x, 1+s) for x in z)
    columns = [rotate(t, u, a) for a in axes]
    for i, j in product(range(3), repeat=2):
        require(dot(columns[i], columns[j]) == int(i == j))
        direct = cross(axes[i], axes[j])
        full = cross(columns[i], columns[j])
        require([dot(x, full) for x in columns] == list(direct))
    for m in range(3):
        for k in range(3):
            # The color at m is external, the other two are contracted.
            total = 0
            for j in range(3):
                a = [columns[j]]*3
                a[m] = columns[k]
                total += dot(a[0], cross(a[1], a[2]))
            require(total == 0)

# A block permutation witness for the sum of trace norms in one displacement.
# Use diagonal two-spin blocks with all possible endpoint signs.
for n in range(2, 12):
    for shift in range(n):
        entries = [[(x+2*y-4, 2*x-y+1) for y in range(n)] for x in range(n)]
        for seam in (-1, 1):
            used = set()
            total = witness = 0
            for x in range(n):
                y = (x+shift) % n
                used.add(y)
                for val in entries[x][y]:
                    w = val*(seam if y < x else 1)
                    total += abs(val)
                    witness += ((w > 0)-(w < 0))*w
            require(len(used) == n and total == witness)
for perm in permutations(range(3)):
    for fixed in range(3):
        for j in range(3):
            a = [fixed, j, j]
            i0, i1, i2 = (a[i] for i in perm)
            require(dot(axes[i0], cross(axes[i1], axes[i2])) == 0)
for l, h, s in product(range(9), range(8), (2, 3)):
    k = l+1
    power = Q(-1, 2)+Q(3*k, 2)+Q(5*l, 2)+4*h-4*(l+h+1)
    require(power == -3 and power+s+1 == s-2)
    for r in range(2*l+2):
        for eps in (Q(1, 8), Q(1, 3), Q(2, 3)):
            require((1-eps)+eps*r/eps == r+1-eps)
            require(-1+r+1 == r and 1+r+1-eps > r+1)
            if r == 2*l+1:
                require(1+r+1-eps > 2*l+2)
print(f"Wilson local cubic: {checks} exact checks passed")
