"""Gaussian rational tests for the charge projection and low-rank disk."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


class Z:
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    def __neg__(self):
        return Z(-self.a, -self.b)

    def __add__(self, z):
        if not isinstance(z, Z):
            z = Z(z)
        return Z(self.a+z.a, self.b+z.b)

    __radd__ = __add__

    def __sub__(self, z):
        return self + (-z)

    def __rsub__(self, z):
        return -self + z

    def __mul__(self, z):
        if not isinstance(z, Z):
            z = Z(z)
        return Z(self.a*z.a-self.b*z.b, self.a*z.b+self.b*z.a)

    __rmul__ = __mul__

    def conj(self):
        return Z(self.a, -self.b)

    def norm(self):
        return self.a*self.a+self.b*self.b

    def __truediv__(self, z):
        return self*z.conj()*(1/z.norm())

    def __eq__(self, z):
        return (self-z).norm() == 0


I = Z(0, 1)
phases = [Z(1), I, Z(-1), -I]


def charge(a):
    return [(-1)**(i+1)*a[i ^ 1].conj() for i in range(len(a))]


def wedge(a, b, i, j):
    return a[i]*b[j]-a[j]*b[i]


def polarization():
    rows = [[Z(int(i == j)) for i in range(4)] for j in range(4)]
    rows += [[v*F(1, 2) for v in phases], [Z(F(3, 5)), Z(0, F(4, 5)), Z(), Z()]]
    for a, b in product(rows, repeat=2):
        check(charge(charge(a)) == [-v for v in a])
        lifted = [[v+w*y for v, y in zip(a, charge(b))] for w in phases]
        check(sum(v.norm() for u in lifted for v in u) == 8)
        for i, j in combinations(range(4), 2):
            val = sum(-w*wedge(u, charge(u), i, j) for w, u in zip(phases, lifted))
            check(val == 4*wedge(a, b, i, j))


def adj(A):
    return [[v.conj() for v in col] for col in zip(*A)]


def mul(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def sub(A, B):
    return [[x-y for x, y in zip(u, v)] for u, v in zip(A, B)]


def reduce_matrix(A):
    # Eliminate a square matrix, optionally augmented by extra columns.
    n = len(A)
    M = [row[:] for row in A]
    k, det = 0, Z(1)
    for j in range(n):
        i = next((i for i in range(k, n) if M[i][j] != 0), None)
        if i is None:
            det = Z()
            continue
        if i != k:
            M[i], M[k] = M[k], M[i]
            det = -det
        p = M[k][j]
        det = det*p
        M[k] = [v/p for v in M[k]]
        for l in range(n):
            if l != k:
                M[l] = [a-M[l][j]*b for a, b in zip(M[l], M[k])]
        k += 1
    return k, det, [row[n:] for row in M]


def positive(A):
    check(A == adj(A))
    while A:
        p = A[0][0]
        check(p.b == 0 and p.a >= 0)
        if p == 0:
            check(all(v == 0 for v in A[0]))
            A = [row[1:] for row in A[1:]]
        else:
            A = [[a-b*A[0][j]/p for j, a in enumerate(row[1:], 1)]
                 for row in A[1:] for b in [row[0]]]


def spectral():
    # Use a skew charge pair by duplicating the scalar calculation with
    # v and conjugate v, giving a charge-invariant two-dimensional plane.
    # D_j=i*t_j/(1+i*t_j). Clear 1+i*t_j from each row of A_m,A_z.
    zero = full_rank = 0
    for v in ([w*F(1, 2) for w in phases],
              [Z(F(3, 5)), Z(), Z(0, F(4, 5)), Z()]):
        for x in (F(1), F(1, 5)):
            # sqrt(Y_m/m) = 1+P by this choice of the real mass.
            m = x/(3+x)
            for u in (F(), m, F(3, 7)):
                ts = [u, -u, F(2), F(-2)]
                for z in (Z(m), Z(-m), I*m, -I*m, Z(m/2, m/2), Z()):
                    both = F(1)
                    for row in (v, [val.conj() for val in v]):
                        P = [[p*q.conj() for q in row] for p in row]
                        check(mul(P, P) == P)

                        def Y(w):
                            return [[w*int(i == j)+(1-w)*x*P[i][j]
                                     for j in range(4)] for i in range(4)]

                        def A(w):
                            return [[a+I*ts[i]*int(i == j) for j, a in enumerate(line)]
                                    for i, line in enumerate(Y(w))]

                        H = Y(Z(m))
                        am, az = A(Z(m)), A(z)
                        rank, den, T = reduce_matrix([r+s for r, s in zip(am, az)])
                        check(rank == 4 and den != 0 and mul(am, T) == az)
                        vals = [(z+I*t)/(m+I*t) for t in ts]
                        T0 = [[vals[i]*int(i == j) for j in range(4)] for i in range(4)]
                        check(reduce_matrix(sub(T, T0))[0] <= 1)
                        def change(c):
                            return [[int(i == j)+c*P[i][j] for j in range(4)] for i in range(4)]
                        root = change(1)
                        check(mul(root, root) == [[a/Z(m) for a in line] for line in H])
                        scaled = mul(mul(root, T), change(F(-1, 2)))
                        delta = reduce_matrix(sub(scaled, T0))[0]
                        check(delta <= 2)
                        full_rank += int(delta == 2)
                        positive(sub([[2*a for a in r] for r in H], mul(adj(T), mul(H, T))))
                        num = reduce_matrix(az)[1]
                        check(reduce_matrix(T)[1] == num/den)
                        both *= (num/den).norm()
                        for i in (0, 2):
                            check(vals[i].norm()*vals[i+1].norm() <= 1)
                        slots = [a.norm() for a in vals]
                        zero += int(0 in slots)
                        for k in range(5):
                            check(prod(sorted(slots, reverse=True)[:4-k]) <= 2**k)
                    check(both <= 2**8)
    check(zero > 0 and full_rank > 0)


def budgets():
    for t in (F(1, 3), F(1, 2), F(7, 8)):
        for r in range(1, 27):
            for i in range(10):
                a = t*F(i, 10)
                check(1-t**(2*r) >= 1-t*t > 0)
                check(sum((a/t)**l for l in range(1, r+1)) <= a/(t-a))


if __name__ == "__main__":
    polarization()
    spectral()
    budgets()
    print("Overlap same-degree disk:", count, "exact assertions")
