"""Exact tests for the physical hopping contour and column comparison."""
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as sp

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def contour():
    alpha = F(9, 8)
    linear = 1+(1-alpha)/4
    check(linear == F(31, 32))
    ck, mass = -alpha, linear
    for k in range(2, 801):
        ck *= (k-1-alpha)/k
        check(ck > 0)
        mass += ck/4
        check(mass < 1 and 2*linear-mass >= F(15, 16))
        check((1-mass)*4 == (k-alpha)*ck/alpha)
    for j in range(1, 41):
        # w=1-v^8 gives the exact principal power v^9 at real arguments.
        v = F(1, 3*j)
        s = 4*v**8
        z = 1-F(5, 4)*v**8+v**9/4
        check(F(15, 16)*(1-s/4) <= z <= 1-s/4)
        check(1 < (4/z-4)/s < F(4, 3))
        for k in range(1, 34):
            t = F(1, k)
            d = s+t**9
            check((t**8/d)**36*s**4 <= 1)
            check((t**8/d)**4*t**4 <= 1)
    for v in range(2, 81):
        beta = v**5
        for scale in range(1, v):
            s = F(scale, v)
            check(1/(beta*s) <= s**4)
            check(beta*s**5 >= 1)


def algebra():
    I = sp.I
    P = sp.diag(1, 0)
    shift = sp.Matrix([[0, -1, 0], [0, 0, 1], [1, 0, 0]])
    pair = (sp.kronecker_product(P, shift)
            +sp.kronecker_product(sp.eye(2)-P, shift.H))
    check(pair.H*pair == sp.eye(6))
    H = sp.Matrix([[0, 1, I, 0], [0, 0, -1, 1], [1, 0, 0, I], [-I, 1, 0, 0]])
    check(H*H.H != H.H*H)
    x = sp.Symbol("x")
    det = (sp.eye(4)-x*H/4).det()
    for a, b in product(range(-2, 3), repeat=2):
        z = (a+b*I)/7
        if not z:
            continue
        A = sp.eye(4)-z*H/4
        G = A.inv()
        K = sp.eye(4)+z*H/4
        T = sp.eye(4)+sp.conjugate(z)*H.H/4+sp.diag(0, 0, 1, 0)/9
        L, U = A*K-sp.eye(4), A.H*T-sp.eye(4)
        check((G-K+T.H*L-U.H*G*L).applyfunc(sp.cancel) == sp.zeros(4))
        check(sp.cancel(det.diff(x).subs(x, z)/det.subs(x, z)
                        +sp.trace(G-sp.eye(4))/z) == 0)


# A signed permutation lists the three image columns of an adjoint rotation.
identity = (1, 2, 3)
rotations = (identity, (1, 3, -2), (3, 2, -1), (-2, 1, 3), (2, 3, 1))


def compose(a, b):
    return tuple(a[x-1] if x > 0 else -a[-x-1] for x in b)


def inverse(a):
    t = [0]*3
    for j, x in enumerate(a):
        t[abs(x)-1] = j+1 if x > 0 else -j-1
    return tuple(t)


def hs2(a):
    return sum(((int(abs(x) == k+1)*(1 if x > 0 else -1))-int(j == k))**2
               for j, x in enumerate(a) for k in range(3))


def words():
    rng = Random(876)
    for n in (7, 8):
        links = {}

        def walk(x, path):
            x = list(x)
            t, seam = identity, 1
            for step in path:
                i = abs(step)-1
                out = x[i]+(1 if step > 0 else -1)
                if i == 3 and not 0 <= out < n:
                    seam *= -1
                if step < 0:
                    x[i] = out % n
                key = (tuple(x), i)
                if key not in links:
                    links[key] = rng.choice(rotations)
                a = links[key]
                t = compose(t, a if step > 0 else inverse(a))
                x[i] = out % n
            return t, tuple(x), seam

        for _ in range(390):
            x = tuple(rng.randrange(n) for _ in range(4))
            d = [rng.randrange(-1, 2) for _ in range(4)]
            for axis in range(1, 5):
                for sign in (1, -1):
                    step = axis*sign
                    path = [k for j, a in enumerate(d) for k in [(j+1)*a] if a]
                    left = path+[step]
                    t, y, seam = walk(x, left)
                    k, cost = len(path), 0
                    while k and abs(left[k-1]) > axis:
                        start = walk(x, left[:k-1])[1]
                        u = walk(start, left[k-1:k+1])[0]
                        left[k-1], left[k] = left[k], left[k-1]
                        v = walk(start, left[k-1:k+1])[0]
                        cost += hs2(compose(inverse(u), v))
                        k -= 1
                    swaps = len(path)-k
                    out = d[:]
                    out[axis-1] += sign
                    q = [(j+1)*(1 if a > 0 else -1)
                         for j, a in enumerate(out) for _ in range(abs(a))]
                    u, yy, other = walk(x, q)
                    check(y == yy and seam == other)
                    check(walk(x, left) == (u, yy, other))
                    r = compose(t, inverse(u))
                    tr = sum((1 if a > 0 else -1) for i, a in enumerate(r)
                             if abs(a) == i+1)
                    check(2*(tr-3) == -hs2(r))
                    check(hs2(r) <= cost*swaps)
                    check(swaps <= sum(map(abs, d)))


if __name__ == "__main__":
    contour()
    algebra()
    words()
    print("Wilson hopping arc:", count, "exact assertions passed")
