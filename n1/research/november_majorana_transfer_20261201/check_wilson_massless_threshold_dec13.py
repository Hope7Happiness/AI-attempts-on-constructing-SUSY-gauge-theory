"""Exact checks for the fixed-volume Wilson inverse moment threshold."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def mv(a, v):
    return [sum(x*y for x, y in zip(r, v, strict=True)) for r in a]


def dot(v, w):
    return sum(x*y for x, y in zip(v, w, strict=True))


def transpose(a):
    return list(zip(*a, strict=True))


# One spatial quarter turn singles out the unique parallel axis.
# A temporal seam uses the prescribed minus times a half turn.
one = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
pivot = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
seam = [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]
for a, b, c in product(range(-2, 3), repeat=3):
    v = [a, b, c]
    require((v == mv(pivot, v)) == (a == b == 0))
    for rot in (one, pivot, seam):
        w = mv(rot, v)
        require(dot(w, w) == dot(v, v))
        require(dot(v, w) == dot(v, mv(transpose(rot), v)))

for n in (4, 5, 6, 7):
    V = n**4
    count = tree = seam_count = pivots = 0
    for x in product(range(n), repeat=4):
        for mu in range(4):
            y = list(x)
            y[mu] = (y[mu]+1) % n
            wrap = y[mu] == 0
            in_tree = not wrap and not any(y[mu+1:])
            tree += in_tree
            thermal = mu == 0 and wrap
            seam_count += thermal
            special = not in_tree and not wrap and not pivots
            pivots += special
            count += 1
            signed = seam if thermal else pivot if special else one
            require(mv(signed, [0, 0, 1]) == [0, 0, 1])
            require(not (in_tree and thermal))
    require(seam_count == n**3 and tree == V-1)
    require(pivots == 1 and count-tree-1 == 3*V)
    require(Q(3*V, 2*V)*Q(1, 2) == Q(3, 4))
    for h in range(6*V+1):
        require(max(0, 4-2*h) == 2*max(2-h, 0))
    dim = 3*V+2
    for k in (Q(1, 2), 1, dim-1, dim, dim+1, 2*dim):
        require((dim-k-1 == -1) == (k == dim))
        require((dim-k-1 > -1) == (k < dim))

# Real signed shifts on a nonconstant color vector test both directed hops.
for period in (4, 5):
    for i in range(7):
        u = [[Q((i+1)*j+t, j+1) for t in range(3)] for j in range(period)]
        for rot in (pivot, seam):
            fwd = u[1:] + [mv(rot, u[0])]
            bwd = [mv(transpose(rot), u[-1])] + u[:-1]
            require(sum(dot(x, y)-dot(x, z) for x, y, z in
                        zip(u, fwd, bwd, strict=True)) == 0)
            energy = sum(dot(x, x)-dot(x, y)
                         for x, y in zip(u, fwd, strict=True))
            for w in (fwd, bwd):
                require(sum((x-y)**2 for r, s in zip(u, w, strict=True)
                            for x, y in zip(r, s, strict=True)) == 2*energy)


def pf(a):
    if not a:
        return 1
    total = 0
    for j in range(1, len(a)):
        if a[0][j]:
            keep = [i for i in range(1, len(a)) if i != j]
            sub = [[a[i][k] for k in keep] for i in keep]
            total += (-1)**(j+1)*a[0][j]*pf(sub)
    return total


# Two low skew pairs, two regular pairs, and square-root cross entries.
# All principal minors retain one power of the parameter per low coordinate.
for mask in range(256):
    keep = [i for i in range(8) if mask & 1 << i]
    if len(keep) % 2:
        continue
    low = sum(i < 4 for i in keep)
    h = (8-len(keep))//2
    require(low >= 2*max(2-h, 0))

    def minor(t):
        return pf([[(j-i)*(1+i*j+(i+j)**4 + 3*(j == i+1 or i == j+1))
                    * t**(int(i < 4)+int(j < 4)) for j in keep] for i in keep])

    for t in (0, Q(1, 9), Q(2, 5), -2):
        require(minor(t) == t**low*minor(1))
for t in (0, Q(1, 7), Q(1, 2), 1):
    d = [t, t, 3, 5]
    for h in range(5):
        a = [[0]*8 for _ in range(8)]
        for i, val in enumerate(d):
            a[2*i][2*i+1], a[2*i+1][2*i] = val, -val
        require(pf([r[2*h:] for r in a[2*h:]]) ==
                t**max(2-h, 0)*(15 if h <= 2 else 5 if h == 3 else 1))
print(f"Wilson massless threshold: {checks} exact checks passed")
