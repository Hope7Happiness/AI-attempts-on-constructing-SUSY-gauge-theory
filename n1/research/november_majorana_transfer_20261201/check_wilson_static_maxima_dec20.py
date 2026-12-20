"""Finite thermal column tests for the Wilson local maximum estimate."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import Matrix, Rational, Symbol, diag, diff, exp, eye, simplify

counts = Counter()


def check(key, yes):
    if not yes:
        raise AssertionError(key)
    counts[key] += 1


def spin_and_tail():
    for s in range(2, 100, 2):
        for n in range(2*s, 7*s, 3):
            outputs = list(range(abs(n-1-s), n+s, 2))
            kept = [n-b-1 for b in range(0, s+1, 2) if 2*b >= s]
            check("spin dimension", sum(i+1 for i in outputs) == (s+1)*n)
            check("lower channels", len(kept)*4 >= s and set(kept).issubset(outputs))
            check("weights", all(2*(i+1) >= n for i in kept))
            for k in (0, 1, 3, 7):
                check("fixed fusion cap", len(range(abs(s-k), s+k+1, 2)) <= k+1)
    for n in range(6, 50):
        for k in range(1, 7):
            t = F(100+k, 100)
            for j in range(k+1, 8):
                r = F(100+j, 100)
                for d in (0, 1, 2, 4):
                    check("tail reversal", r**d < t**(d-n)*r**n)


def expansion():
    z = Symbol("z", real=True)
    h = Symbol("h", positive=True)
    gaussian = exp(-z*z/2)
    check("Gaussian fourth derivative", simplify(diff(gaussian, z, 4)
           - (z**4-6*z*z+3)*gaussian) == 0)
    for d in range(-4, 5):
        g = z**4 - 6*z*z + 3
        check("correction cancels", (g.subs(z, z+d*h)-g).expand().subs(h, 0) == 0)
    a = Matrix([[1, 2, 4], [0, 5, -2], [3, 2, 1]])
    for n, k in product(range(1, 8), range(1, 5)):
        labels = [n, n+k, n+2*k]
        vals = [Rational(i*i-1, 4) for i in labels]
        c = diag(*vals)
        comm = c*a-a*c
        comm2 = c*comm-comm*c
        check("noncommuting", comm != Matrix.zeros(3))
        for sign in (-1, 1):
            first = sign*comm
            second = comm2/2
            for i, j in product(range(3), repeat=2):
                t = sign*Rational(labels[i]**2-labels[j]**2, 4)
                check("first power", first[i, j] == t*a[i, j])
                check("second power", second[i, j] == t*t*a[i, j]/2)
            # Conjugate by two truncated diagonal exponentials.
            b = eye(3)+sign*h*c+h*h*c*c/2
            u = eye(3)-sign*h*c+h*h*c*c/2
            out = b*a*u - (a+h*first+h*h*second)
            check("matrix order", all(x.expand().coeff(h, m) == 0
                                      for x in out for m in range(3)))


if __name__ == "__main__":
    spin_and_tail()
    expansion()
    print(dict(counts))
    print("PASS", sum(counts.values()))
