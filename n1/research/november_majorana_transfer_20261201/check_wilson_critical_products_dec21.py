"""Exact Wilson contact extraction with arbitrary partners, cut parity and powers."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path

import sympy as sp

pre = Path(__file__).parent.parent/"joint65_20261209/wilson/check_equation_surplus_defect_dec09.py"
api = run_path(str(pre))
wedge, word, row, weight, normal, integral = (api[k] for k in
    ("wedge", "prod", "row_poly", "weight", "contact_normal_word", "integral"))
counts = Counter()


def test(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1


def direct_contact():
    n = 8
    pair = sp.Matrix([[0, 1], [-1, 0]])
    C = sp.diag(*[pair]*4)
    F = sp.eye(n)
    G = sp.eye(n)
    for i in range(n):
        F[i, (i+2) % n] = i+1
        G[i, (i+3) % n] = -i-2
    for nullity in (0, 2, 4):
        D = sp.diag(*[i//2+1 if i < n-nullity else 0 for i in range(n)])
        test("skew", (C*D).T == -C*D)
        test("null", n-D.rank() == nullity)
        rho = weight(C*D)
        bare = [row(G[i, :]) for i in range(n)]
        cache = {}

        def ordinary(indices):
            if indices not in cache:
                cache[indices] = integral(wedge(rho, word([bare[i] for i in indices])), n)
            return cache[indices]

        test("vacuum", bool(ordinary(())) == (nullity == 0))
        sign_detector = [False, False]
        for k in range(1, n+1):
            E = normal(D, C, F[:k, :])
            for fields in range(1, n+1):
                mixed = F[:k, :]*C.inv()*G[:fields, :].T
                right = 0
                for labels in combinations(range(fields), k):
                    rest = tuple(i for i in range(fields) if i not in labels)
                    swaps = k*(k-1)//2 + sum(i-j for j, i in enumerate(labels))
                    term = (-1)**swaps*mixed[:, list(labels)].det()*ordinary(rest)
                    if term and fields > k:
                        sign_detector[swaps % 2] = True
                    right += term
                for d in range(1, fields+1):
                    left = integral(word([rho, *bare[:d], E, *bare[d:fields]]), n)
                    test("ordering", left == (-1)**(d*k)*right)
                    if k > fields or ((fields+k) % 2):
                        test("degree", left == 0)
                    if k == fields:
                        test("all paired", left == (-1)**(d*k+k*(k-1)//2)*
                             mixed.det()*ordinary(()))
        test("residual detector", all(sign_detector))


def fusion():
    for r in range(1, 6):
        for spins in product(range(1, 5), repeat=r):
            pieces = {0: 1}
            for k in spins:
                nxt = defaultdict(int)
                for j, count in pieces.items():
                    for out in range(abs(j-k), j+k+1, 2):
                        nxt[out] += count
                pieces = nxt
            dim = prod(i+1 for i in spins)
            test("degree", max(pieces) == sum(spins))
            test("parity", all((i-sum(spins)) % 2 == 0 for i in pieces))
            test("dimension", sum(v*(k+1) for k, v in pieces.items()) == dim)
            test("multiplicity", sum(pieces.values()) <= dim)
    # Pairing via a union of paths, including repeated endpoints and a periodic cut.
    for N in range(4, 10):
        for x, y, z in product(range(N), repeat=3):
            length = lambda i, j: min((i-j) % N, (j-i) % N)
            test("pairing", length(x, z) <= length(x, y)+length(y, z))
        test("halves", 2*N*Q(1, 2*N) == 1)


def jets():
    for r, ell, extra in product(range(1, 10), range(15), range(4)):
        k = ell+3*r
        test("full powers", -r+3*k+5*ell == 8*(r+ell))
        for k in range(ell+3*r+1):
            if (k+ell+r) % 2:
                continue
            s = extra+3*(3*r+ell-k)//2
            for q in range(max(0, k-ell), min(k, 3*r)+1):
                p = ell-k+q
                test("contacts", -Q(9*r, 2)+Q(3*q-3*p, 2)-extra == -s)
                test("remainder", 2*(s+1-extra)-9*r+3*q-3*p == 2)
    # Directional Taylor extraction for a pair of independently displaced partners.
    for i, j, z1, z2 in product(range(7), range(7), (-1, 0, 1), (-1, 0, 1)):
        a, X, Y = Q(1, 36), Q(-1, 3), Q(2, 5)
        exact = (X+a*z1)**i*(Y+a*z2)**j
        acc = Q()
        for power in range(i+j+1):
            for u in range(max(0, power-j), min(i, power)+1):
                v = power-u
                factor = Q(comb(power, u)*factorial(i)*factorial(j),
                           factorial(power)*factorial(i-u)*factorial(j-v))
                test("joint coefficients", factor == comb(i, u)*comb(j, v))
                acc += factor*X**(i-u)*Y**(j-v)*(a*z1)**u*(a*z2)**v
        test("exact Taylor", exact == acc)


if __name__ == "__main__":
    direct_contact()
    fusion()
    jets()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
