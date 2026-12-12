"""Exact tests on two intervals with unequal widths and both parities."""
from collections import Counter
from fractions import Fraction as Q
from math import comb

checks = Counter()


def check(k, test):
    assert test, k
    checks[k] += 1


def run(n, s, t, parity):
    lam = (2, 3, 5, 5)
    pairs = [(i, j) for i in range(4) for j in range(4)]
    z = sum(u**n for u in lam)
    A = {(i, j): Q((3*i-2*j+1)*int((i+j) % 2 == parity)) for i, j in pairs}
    B = {(i, j): Q((3*j-i-2)*int((i+j) % 2 == parity)) for i, j in pairs}

    def mean(M, width):
        return sum(lam[i]**(n-width)*M[i, i] for i in range(4))/z

    a, b = mean(A, s), mean(B, t)
    check("odd mean", parity == 0 or a == b == 0)
    padded = {(i, j): B[i, j]*lam[j]**(s-t) for i, j in pairs}
    check("padded mean", mean(padded, s) == b)
    U = {(i, j): A[i, j]-int(i == j)*a*lam[i]**s for i, j in pairs}
    W = {(i, j): padded[i, j]-int(i == j)*b*lam[i]**s for i, j in pairs}
    check("centered", mean(U, s) == mean(W, s) == 0)
    end = n-2*s
    G, F, H = [], [], []
    for r in range(end+1):
        def avg(func):
            return sum(lam[i]**(end-r)*lam[j]**r*func(i, j) for i, j in pairs)/z
        G.append(avg(lambda i, j: U[i, j]*W[j, i]))
        F.append(avg(lambda i, j: U[i, j]**2))
        H.append(avg(lambda i, j: W[j, i]**2))
        raw = avg(lambda i, j: A[i, j]*B[j, i]*lam[i]**(s-t))
        check("subtraction", G[r] == raw-a*b)
        check("two squares", G[r]**2 <= F[r]*H[r])
    for r in range(1, end):
        for square in F, H:
            check("convex", square[r]**2 <= square[r-1]*square[r+1])
            L = min(r, end-r)//2
            check("endpoint interpolation", square[r] <= max(square[L], square[end-L]))
        h = min(r, end-r)//2
        for j in range(1, min(h//2, 5)+1):
            for sign in (-1, 1):
                # Use rational lower bound e > 19/7.
                c = Q(14*j, 19)**j
                val = h**j*sum((-1)**(j-i)*comb(j, i)*G[r+sign*i]
                               for i in range(j+1))
                # Check (|val|/c)^2 <= (sqrt(x)+sqrt(y))^2 by squaring.
                x, y = F[r+h]*H[r+h], F[r-h]*H[r-h]
                check("shifted bound", max(Q(0), (val/c)**2-x-y)**2 <= 4*x*y)
                for a0, b0 in pairs:
                    u = Q(lam[a0], lam[b0])
                    check("ratio", h**j*abs(u**sign-1)**j <= c*(u**h+u**(-h)))


if __name__ == "__main__":
    for n in (37, 42, 57):
        for s, t in ((2, 1), (3, 3), (5, 2)):
            for parity in (0, 1):
                run(n, s, t, parity)
    print(dict(checks))
    print("Total", sum(checks.values()))
