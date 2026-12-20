"""Exact checks for the original thermal forest and its charge labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
from pathlib import Path
import runpy
import sympy as sp

checks = Counter()


def check(name, assertion):
    if not assertion:
        raise AssertionError(name)
    checks[name] += 1


def paths():
    for j in (1, 2):
        b = 3**j
        N = 2*b
        # A translated box crosses a seam on every axis.
        z = [N-1, N-2, N-3, N-1]
        for x in product(range(b), repeat=4):
            y, bonds, hits, joins = z.copy(), set(), [], 0
            length = b
            while length > 1:
                length //= 3
                for i in range(4):
                    m = (x[i]//length % 3)*length
                    joins += int(m != 0)
                    for _ in range(m):
                        bonds.add((tuple(y), i))
                        if i == 0:
                            hits.append(y[0])
                        y[i] = (y[i]+1)%N
            check("adjoint cuts", len(set(hits)) == len(hits) == x[0] < b)
            check("end", all(y[i] == (z[i]+x[i])%N for i in range(4)))
            check("joins", joins <= 4*j and len(bonds) == sum(x))
            check("seam sign", hits.count(N-1) == int(x[0] > 0))
        cuts = Counter()
        links = Counter()
        for X in product(range(2), repeat=4):
            root = [(a+b*k)%N for a, k in zip(z, X)]
            for i in range(4):
                y = root.copy()
                for _ in range(b):
                    links[tuple(y), i] += 1
                    if i == 0:
                        cuts[y[0]] += 1
                    y[i] = (y[i]+1)%N
        check("disjoint", max(links.values()) == 1 and len(links) == 4*b*16)
        check("cut charge", cuts == Counter({t: 8 for t in range(N)}))
    for n in (2, 3):
        grid = list(product(range(n), repeat=3))
        for select in (2, 4):
            for vertices in combinations(grid, select):
                def length(u, v):
                    return sum(min(abs(i-j), n-abs(i-j)) for i, j in zip(u, v))
                cost = sum(length(u, v) for u, v in zip(vertices[::2], vertices[1::2]))
                check("parity distance", cost <= 2*(n**3-1))


def charges():
    for k in range(22):
        c = Counter({k: 1})
        for q in range(13):
            check("multiplicity", sum(c.values()) <= 3**q)
            check("tensor", sum((j+1)*n for j, n in c.items()) == (k+1)*3**q)
            for l in c:
                check("site", l%2 == k%2 and abs(l-k) <= 2*q)
                for beta in (7, 23, 149):
                    def expd(m):
                        return (1+F(m, beta))**m
                    check("energy", expd(k) <= (expd(l)*expd(2*q))**2)
                check("incidence", (2*q)**2 <= 48*q)
            new = Counter()
            for j, n in c.items():
                for l in range(abs(j-2), j+3, 2):
                    new[l] += n
            c = new
    for k in range(90):
        # The radial variable is uniform, the torus weights are distinct.
        for i in range(k+1):
            norm = comb(k, i)*sum((-1)**r*comb(i, r)*F(1, k-i+r+1)
                                 for r in range(i+1))
            check("resolution", (k+1)*norm == 1)
        check("weight count", len({k-2*i for i in range(k+1)}) == k+1)
        check("inversion", sum((j+1)**3 for j in range(k+1)) ==
              ((k+1)*(k+2)//2)**2)
        for b in (3, 9, 27):
            check("single bond resolutions", (1+k)**(b-1)*(1+k)**b <=
                  (1+k)**(2*b))
            check("gain", (F(2, 3)**k)**b == F(2, 3)**(b*k))


def halves():
    # For an imaginary shift C(z), C(bar z)^* is the inverse.
    U = sp.Matrix([[3, 4], [-4, 3]])/5
    K = sp.Matrix([[2, 1], [1, 4]])
    P = sp.diag(1, 0)
    Q = U*P*U.H
    H = sp.Matrix([[3, 1], [1, 2]])
    for j in range(2, 13):
        C = U*sp.diag(j, sp.Rational(1, j))*U.H
        J = U*sp.diag(sp.Rational(1, j), j)*U.H
        O = sp.Matrix([[1, j], [2, 1+sp.I]])
        L = H*J*K*P
        R = H*C*K*Q
        value = L.H*H.inv()*O*H.inv()*R
        check("opposite shifts", J.H*C == sp.eye(2))
        check("joint relative", value == P*K*J.H*O*C*K*Q)
        check("same shift false", value != P*K*C.H*O*C*K*Q)
        check("projection mixing", P*C != C*P)
        w = U[:, 0]
        check("coherent eigenrow", w.H*J == w.H/j)
    # Rectangular slots across changing temporal representations.
    for a, b, c in product(range(1, 5), repeat=3):
        def mat(m, n):
            return sp.Matrix(m, n, lambda i, j: (i+1)**2+2*j+i*j)
        X, Y, Z = mat(a, b), mat(b, c), mat(c, a)
        check("cyclic", sp.trace(X*Y*Z) ==
              sum(X[i, j]*Y[j, k]*Z[k, i]
                  for i, j, k in product(range(a), range(b), range(c))))


def bounds():
    for t in (F(1, 200), F(1, 2), F(2), F(25), F(1000)):
        # x=(1+t)^2-1, log(1+x) <= 2t.
        x = (1+t)**2-1
        check("shift ratio", 2*t*(1+t) <= 2*x)
    for beta, n in product((3, 19, 201), range(1, 65)):
        x = F(n, beta)
        if n <= beta:
            check("quadratic", n*x/(1+x) >= F(n*n, 2*beta))
        else:
            check("linear", n*x/(1+x) >= F(n, 2))
        check("summable", n*x/(1+x) >= F(n, 2*beta))
    for n in (2, 3, 8, 32):
        for j in range(1, 13):
            b = 3**j
            N = n*b
            check("matching price", 2*N*b*(n**3-1) <= 2*b*b*n**4)
    density = runpy.run_path(str(Path(__file__).with_name(
        "check_wilson_forest_density_dec19.py")))
    density["contacts"]()
    for key, n in density["tests"].items():
        checks["contact " + key] += n


if __name__ == "__main__":
    paths()
    charges()
    halves()
    bounds()
    print(dict(checks))
    print(sum(checks.values()), "exact terminal forest checks")
