"""Finite algebra for uniform electric interval approximation and lifted halves."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

checks = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def chebyshev():
    a, b = [1], [0, 1]
    for j in range(41):
        check("coefficient sum", sum(map(abs, a)) <= 3**j)
        check("parity", all(not c or k % 2 == j % 2 for k, c in enumerate(a)))
        for w in (F(1, 3), F(1, 2), F(1), F(-3), F(5, 4)):
            z = (w+1/w)/2
            check("Laurent modes", 2*sum(c*z**k for k, c in enumerate(a)) == w**j+w**-j)
        for x in range(-20, 21):
            z = F(x, 20)
            check("real segment", abs(sum(c*z**k for k, c in enumerate(a))) <= 1)
        nxt = [0]+[2*c for c in b]
        for k, c in enumerate(a):
            nxt[k] -= c
        a, b = b, nxt
    # cos(t+i v)-cosh(v)+i z t with z=sinh(v); t formal.
    for q in range(1, 20):
        for p in range(-q+1, q):
            if not p:
                continue
            ch, z = F(q*q+p*p, q*q-p*p), F(2*p*q, q*q-p*p)
            check("translated center", ch**2 == 1+z*z)
            for t in range(3):
                ct, st = F(1-t*t, 1+t*t), F(2*t, 1+t*t)
                check("shifted phase", (ct*ch-ch, -st*z+z*t) ==
                      (ch*(ct-1), z*(t-st)))
    for d in range(1, 6):
        for r in range(8):
            check("total-order dimension",
                  sum(sum(k) <= r for k in product(range(r+1), repeat=d)) == comb(r+d, d))
        for orders in product(range(5), repeat=d):
            check("weighted omission", sum(orders) <= 3 or 2**sum(orders) >= 2**4)


def shifts():
    for d in range(1, 8):
        for shifts in product((-1, 1), repeat=d):
            seen = set()
            for l in range(36):
                n = l
                path = [n]
                for s in shifts:
                    n += s
                    if n < 0:
                        break
                    path.append(n)
                if n < 0:
                    continue
                check("fixed shifts injective", n not in seen)
                seen.add(n)
                check("reverse shells", max(abs(j-n) for j in path) <= d)
                for x, y in zip(path, path[1:]):
                    cas = F(y*(y+2)-x*(x+2), 4)
                    check("commutator displacement", -2*cas+F(1, 2) == -(y-x)*(x+1))
                # s_l is a formal positive square root of a kinetic eigenvalue.
                sq = [j*j+3*j+5 for j in path]
                val = F(1)
                for left, right in zip(sq, sq[1:]):
                    val *= F(right**2, left**2)
                check("two exterior halves", F(sq[0], sq[-1])*val == F(sq[-1], sq[0]))
    for cap in (4, 8, 21, 43, 100):
        for ext in range(5+2*cap):
            for outer in range(19):
                q = max(ext, 6*outer)  # doubled q at the worst vertex
                H = 2*((q+7)//4)
                check("tile threshold", 2*H >= q+4 and H % 2 == 0)
                check("growing tile cap", H+1 <= 4*cap+6*outer)
                for bits in product((0, 1), repeat=3):
                    arms = [H+b for b in bits]
                    check("tile polygon", 2*max(q, *arms) <= q+sum(arms))
                    check("tile parities", sum(bits) % 2 == sum(arms) % 2)


def mult(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def half_product():
    # K^{1/2} is E, K=E^2. W^t W=B, G=W E, T=E B E.
    W = [[2, 1], [-1, 3], [1, 1]]
    B = mult(list(zip(*W)), W)
    for i, j in product(range(1, 6), repeat=2):
        E, inv = [[i, 0], [0, j]], [[F(1, i), 0], [0, F(1, j)]]
        G, T = mult(W, E), mult(mult(E, B), E)
        for x, y in product(range(-4, 5), repeat=2):
            A, P = [[1, x], [2, -3]], [[y, -2], [3, 1]]
            H = sub(mult(mult(E, A), inv), mult(mult(inv, P), E))
            exact = mult(G, mult(mult(E, A), mult(B, E)))
            ordered = mult(W, mult(P, mult(E, T)))
            check("noncommuting half error", sub(exact, ordered) == mult(mult(G, H), T))
    for n in range(36, 149):
        check("Schatten powers", F(1, 2*n)+F(1, 2*n)+F(1, n) == F(2, n))


if __name__ == "__main__":
    chebyshev()
    shifts()
    half_product()
    for name, count in sorted(checks.items()):
        print(f"{name}: {count}")
    print(f"PASS {sum(checks.values())} exact assertions")
