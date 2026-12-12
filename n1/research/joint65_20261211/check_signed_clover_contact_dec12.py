"""Exact finite checks for the thermal clover contact. No background sampling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

import sympy as s


counts = Counter()
axes = range(4)
planes = list(combinations(axes, 2))


def check(key, passed):
    if not passed:
        raise AssertionError(key)
    counts[key] += 1


def step(x, i, n, direction=1):
    return tuple((a+direction*int(i == j)) % n for j, a in enumerate(x))


def stencil():
    for n in range(3, 7):
        for x in product(range(n), repeat=4):
            for i in range(1, 4):
                ends = (x, step(x, i, n, -1))
                curl = Counter()
                for y in ends:
                    for j in axes:
                        if j == i:
                            continue
                        p = min(i, j), max(i, j)
                        sign = 1 if i < j else -1
                        curl[y, p] += sign
                        curl[step(y, j, n, -1), p] -= sign
                w = {f: a for f, a in curl.items() if f[1][0]}
                t = {f: a for f, a in curl.items() if not f[1][0]}
                check("spatial", len(w) == 8 and sum(a*a for a in w.values()) == 8)
                check("temporal", len(t) == 4 and all(
                    t[y, (0, i)] == -1 and t[step(y, 0, n, -1), (0, i)] == 1
                    for y in ends))


def fourier():
    # k ranges over the whole 4^4 periodic momentum grid. Products are in Z[i].
    roots = [1, s.I, -1, -s.I]
    accum = Counter()
    for z in product(roots, repeat=4):
        d = [a-1 for a in z]
        B = s.Matrix([[d[i]*int(j == k)-d[j]*int(i == k) for k in axes]
                      for i, j in planes])
        norm = sum(s.expand(a*s.conjugate(a)) for a in d)
        P = (B*B.H/norm).expand() if norm else s.zeros(6)
        check("range", (P*B).expand() == B and P == P.H)
        check("rank", P.trace() == (3 if norm else 0))
        for idx, (i, j) in enumerate(planes):
            leaf = (1+z[i])*(1+z[j])
            sq = s.expand(leaf*s.conjugate(leaf))
            num = sum(s.expand(d[k]*s.conjugate(d[k])) for k in (i, j))
            check("symbol", P[idx, idx] == (num/norm if norm else 0))
            accum[i, j] += sq*P[idx, idx]
            if i:
                continue
            u = s.zeros(4, 1)
            u[j] = 1+z[j]
            h = s.zeros(6, 1)
            h[idx] = u[j]
            hm = z[0]*h
            w = (B*u+h-hm).expand()
            check("temporal_sign", w[:3, :] == s.zeros(3, 1))
            comp = s.eye(6)-P

            def form(a, mat):
                return s.expand((a.H*mat*a)[0])

            check("double_commutator", form(w, comp) == form(h-hm, comp))
            check("kinetic", form(h, comp) == form(hm, comp))
            check("clover", sq-4*form(h, comp)+form(w, comp) == form(h+hm, P))
            accum['norm', j] += sq
            accum['spatial', j] += form(w, s.eye(6))
            accum['kinetic', j] += form(h, comp)
    for j in range(1, 4):
        check("central", accum['norm', j] == 4*4**4)
        check("eight_faces", accum['spatial', j] == 8*4**4)
        check("nonzero", 0 < accum['kinetic', j] < 2*4**4)
    check("symmetry", 0 < accum[0, 1] and len({accum[p] for p in planes}) == 1)
    print("grid kappa on period four", 3*accum[0, 1]/(16*4**4))


pauli = [s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]


def quaternion():
    a, x, y, z = s.symbols('a x y z', real=True)
    q = (x, y, z)
    U = a*s.eye(2)-s.I*sum((t*p for t, p in zip(q, pauli)), s.zeros(2))
    check("antihermitian", (U-U.H-2*(U-a*s.eye(2))).expand() == s.zeros(2))
    cs, sn = s.symbols('cs sn', real=True)
    for j, p in enumerate(pauli):
        T = -s.I*p/2
        for sign in (1, -1):
            for first, second in ((sign*T*U, T*T*U), (sign*U*T, U*T*T)):
                check("first_derivative", s.expand(s.trace(first)/2+sign*q[j]/2) == 0)
                check("second_derivative", s.expand(s.trace(second)/2+a/4) == 0)
        A = cs*s.eye(2)-s.I*sn*p
        check("outgoing_rotation", s.expand(s.trace(U*A.H)/2-cs*a-sn*q[j]) == 0)
        check("incoming_rotation", s.expand(s.trace(A*U)/2-cs*a+sn*q[j]) == 0)


def spin():
    for m, n in product(range(45), repeat=2):
        total = 0
        for r in range(abs(m-n), m+n+1, 2):
            total += r+1
            diag = 2*m*(m+2)+2*n*(n+2)-r*(r+2)
            check("casimir", diag == (m-n)**2+2*(m+n)+(m+n-r)*(m+n+r+2))
            check("deficit", (r+1)**2 <= 4*max(m+1, n+1)**2)
        check("multiplicity", total == (m+1)*(n+1))
    zero, unit = s.zeros(2), s.eye(2)
    gamma = [s.diag(1, 1, -1, -1)]
    for p in pauli:
        gamma.append(s.Matrix.vstack(zero.row_join(s.I*p), (-s.I*p).row_join(zero)))
    for i, j in product(range(3), repeat=2):
        check("spin_trace", s.trace(pauli[i]*pauli[j]) == 2*int(i == j))
    for i, j in planes:
        check("clifford", (gamma[i]*gamma[j])**2 == -s.eye(4))
    # One CAR pair and two noncommuting spin components, both orderings.
    c = s.Matrix([[0, 1], [0, 0]])
    kron = s.kronecker_product
    for x, y in product(pauli, repeat=2):
        lhs = kron(c, x)*kron(c.H, y)+kron(c.H, y)*kron(c, x)
        check("CAR", lhs == kron(unit, x*y)+kron(c.H*c, y*x-x*y))
    for j in range(1, 9):
        b = 3**j
        check("top_schur", (Q(b-1, 2*b)+Q(1, b))*Q(2*b, b+1) == 1)


if __name__ == "__main__":
    stencil()
    quaternion()
    spin()
    fourier()
    print("signed clover contact", dict(counts), "total", sum(counts.values()))
