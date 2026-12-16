"""Band identities, ranks and positive dyadic comparisons at exact arguments."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

import sympy as s

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1

def phi(x):
    # The telescoping identity uses only the plateau and support.
    return max(0, min(1, 2-abs(x)))


def bands():
    for i, l in product(range(2, 12), range(-96, 97)):
        d = F(1, 2**i)
        a = F(l, 96)
        for gamma in (1, -1):
            K = gamma/a-1 if a else F(0)
            total = 0
            for q in range(i):
                t = d*2**q
                v = phi(a/(2*t))-phi(a/t)
                g = v*t/a if a else 0
                total += gamma*g/t-v
            test("band telescoping", total == (1-phi(a/d))*K)


def commutators():
    for d in range(1, 5):
        U = s.diag(*(s.I**i for i in range(8)))
        R = s.Matrix(8, d, lambda i, j: (i+1)**j)
        B = R*R.T
        C = B
        test("initial rank", B.rank() == d)
        for j in range(1, 4):
            C = (U*C-C*U).expand()
            test("entry identity", C == s.Matrix(8, 8, lambda i, l:
                 (U[i, i]-U[l, l])**j*B[i, l]).expand())
            test("rank", C.rank() <= (j+1)*d)
        test("four terms", C == (U**3*B-3*U**2*B*U+3*U*B*U**2-B*U**3).expand())


def levels():
    for a, c in product((0, 1, 4, 10), (0, 3, 10, 17, 30)):
        def L(j):
            return 1+min(j, a+abs(j-c))
        seq = [L(j) for j in range(81)]
        for n in range(80):
            test("Lipschitz", abs(seq[n]-seq[n+1]) <= 1)
            test("increasing weight", seq[n+1]**2 <= 16*seq[n]**2)
        for T in range(40):
            tail = sum(F(1, m*m) for m in seq[T:])
            test("inverse test", tail <= F(2, 1+T)+F(4, 1+a))
        for n in range(41):
            total = sum(L(j)**2*F(1, 2**(4*j))*min(1, F(2**j, 2**n)**6)
                        for j in range(81))
            test("summed frequency", total <= 5*F(L(n)**2, 2**(4*n)))
            for power in (1, 3):
                cost = sum(F(L(n+j), 2**(power*j)) for j in range(41))
                test("rank envelope", cost <= 4*L(n))


if __name__ == "__main__":
    bands()
    commutators()
    levels()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
