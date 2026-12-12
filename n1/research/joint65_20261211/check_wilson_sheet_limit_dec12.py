"""Checks for the signed sheet spectral calculation, standard Python 3."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb

checks = Counter()


def check(k, truth):
    assert truth, k
    checks[k] += 1


def energies():
    for r in map(Q, (2, 3, 4, 5, 6)):
        a, h = r+1/r-2, r-1/r
        check("oscillator", h*h == a*(a+4) and 2/(2+a+h) == 1/r)
        check("top vector", a+2*(a+h)/(2+a+h) == h)
        # Vacuum expectation for the ordered pair of A and p=partial/2.
        # Use coefficients on the bra and ket times sqrt(h).
        for i, j in product(range(2), repeat=2):
            gram = ((1/h, Q(-1, 4)), (Q(1, 4), -h/16))
            check("centered derivative", (1, h/4)[i]*(1, -h/4)[j]/h == gram[i][j])
        # Normalized transfer intertwiner on A,p in the centered picture.
        # T^-1 A T = (1+a/2) A - 2p; T^-1 p T =
        # (1+a/2) p - (a+a^2/4) A/2.
        for sign in (-1, 1):
            v, w = Q(1), sign*h/4
            for n in range(9):
                check("bra and ket energy", (v, w) == (r**(-sign*n), sign*h/4*r**(-sign*n)))
                v, w = (1+a/2)*v-2*w, (1+a/2)*w-h*h*v/8
    for r, y in product((Q(2), Q(9, 5), Q(13, 4)), (Q(1, 4), Q(-1, 2), Q(3))):
        H = (r+y*y/r)/(1+y*y)
        P = y*(H-1/r)
        S = ((H+P*P/H, P/H), (P/H, 1/H))
        for j in range(2):
            v = (S[0][j]-int(j == 0)/r, S[1][j]-int(j == 1)/r)
            check("fermion energy", all(sum(a*b for a, b in zip(row, v)) == r*v[i]
                                        for i, row in enumerate(S)))
    # Rational longitudinal regulators. A derivative on the longitudinal
    # oscillator has variance h/16; epsilon*A has variance epsilon^2/h.
    for n in range(2, 21):
        r = 1+Q(1, n)
        u, h = r+1/r-2, r-1/r
        check("longitudinal", h/16 <= Q(1, 8*n) and u*u/h <= Q(1, n**3))


def momentum():
    # Period four. The two spectral orders have independent complex rows.
    # All phases are exact Gaussian integers. Use integer energy ratios,
    # clearing powers before doing this finite DFT.
    phase = (1, 1j, -1, -1j)
    B = {(k, l): (1+k+1j*(l-k), k-l+1j*(1+l)) for k, l in product(range(4), repeat=2)}
    C = {(k, l): (l+2+1j*k, 1j*(k+l)) for k, l in B}

    def square(row):
        return sum(int((v.conjugate()*v).real) for v in row)

    for n in (0, 1, 2):
        # Choose symmetric one-particle factors. Products divide 16 and
        # every partial sum of Gaussian integers below is smaller than 2^53.
        energy = (1, 2, 4, 2)
        a = {(k, l): square(B[k, l])*(16//(energy[k]*energy[l]))**(2*n) for k, l in B}
        b = {(k, l): square(C[k, l])*(16*energy[k]*energy[l])**(2*n) for k, l in C}
        kernel = [sum(a[k, l]*phase[(k+l)*z % 4]+b[k, l]*phase[-(k+l)*z % 4]
                      for k, l in a) for z in range(4)]
        spec = [sum(a[k, (p-k) % 4]+b[k, (-p-k) % 4] for k in range(4))
                for p in range(4)]
        for p in range(4):
            check("opposite momenta", sum(phase[-p*z % 4]*v for z, v in enumerate(kernel))
                  == 4*spec[p])
        for f in product((0, 1, 1j, -1), repeat=4):
            lhs = sum(f[x]*f[y].conjugate()*kernel[(x-y) % 4] for x, y in product(range(4), repeat=2))
            result = sum(spec[p]*square([sum(phase[p*x % 4]*v for x, v in enumerate(f))])
                         for p in range(4))
            check("profile", lhs == result)


def weights():
    for n in (36, 39, 51, 64):
        for x, y in product((Q(1), Q(2), Q(4), Q(7, 2)), repeat=2):
            r = y/x
            z = x**n+y**n
            for t in (3, 9, n//3, n//2, n-3):
                check("weighted step", x**(n-t-1)*y**(t-1)*x*y/z == r**t/(1+r**n))
                for j in range(1, min(t, n-t)-2):
                    if j > 6:
                        break
                    direct = sum((-1)**k*comb(j, k)*r**(t+j-2*k) for k in range(j+1))
                    check("centered shifts", direct == r**t*(r-1/r)**j)
            for k in range(4):
                bra = x**n*(r**k)**2
                ket = y**n*(r**k)**2
                check("anticommutator", (bra+ket)/z == r**(2*k))


if __name__ == "__main__":
    energies()
    momentum()
    weights()
    print(dict(checks))
    print("Total", sum(checks.values()))
