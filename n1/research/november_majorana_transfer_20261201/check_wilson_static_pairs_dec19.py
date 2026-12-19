"""One-bond spin and moment checks, Li Botao / OpenAI Codex GPT-6.
All checks are finite rational identities or inequalities. No Haar quadrature.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def spin_product(l, s):
    return [(j-l, Q(j+1, (l+1)*(s+1))) for j in range(abs(l-s), l+s+1, 2)]


def weights():
    for l, s in product(range(130), range(33)):
        n = l+1
        law = spin_product(l, s)
        one = sum(w for k, w in law)
        first = sum(k*w for k, w in law)
        second = sum(k*k*w for k, w in law)
        check("dimension", one == 1)
        check("spin", 2*n*first+second == s*(s+2))
        check("sign", first >= 0)
        check("Jensen exponent", 2*n*first+second+
              sum(max(k, 0)*w for k, w in law) <= s*(s+3))
        check("quadratic absorption", l*(l+2) <= 2*l*(l-1)+4)


def bessel():
    for beta in (4, 5, 11, 32, 79, 128):
        h = Q(1, beta)
        lower, upper = Q(0), Q(1)
        ratios = {}
        for n in reversed(range(400)):
            lower, upper = 1/(2*(n+1)*h+upper), 1/(2*(n+1)*h+lower)
            ratios[n] = lower, upper
        for l in range(140):
            n = l+1
            a = ratios[n][0]
            # Use a common rational completion at the far end. Propagate
            # back to n-2 and forward to n+2 by the Bessel recurrence.
            b = {0: Q(1), 1: a, -1: a+2*n*h}
            b[2] = b[0]-2*(n+1)*h*b[1]
            b[-2] = b[0]+2*(n-1)*h*b[-1]
            val = sum(w*b[k] for k, w in spin_product(l, 2))
            check("zero and first input", val ==
                  ((n+2)*b[2]+n+(n-2)*b[-2])/(3*n))
            check("averaged adjoint", val == 1+Q(4, 3)*(n*n+2)*h*h-4*h*(a+n*h))
            check("electric estimate", h*h*l*(l+2)/4 <= h*h+Q(3, 8)*(val-1+4*h))
            check("fundamental", sum(w*b[k] for k, w in spin_product(l, 1)) ==
                  a+(n-1)*h)
            for s in (1, 2, 3, 5, 8):
                # enclose the spin average from below and exp(-cost) from above
                val = Q(0)
                for k, w in spin_product(l, s):
                    for j in range(n, n+k):
                        w *= ratios[j][0]
                    for j in range(n+k, n):
                        w /= ratios[j][1]
                    val += w
                cost = Q(s*(s+3), 2*beta)
                exp_lower = sum(cost**t/factorial(t) for t in range(14))
                check("exponential cost", val*exp_lower >= 1)


def thermal_moments():
    # Rectangular isometry from two to three eigenstates with a proper image.
    squares = [[Q(1, 9), Q(4, 9)], [Q(4, 9), Q(1, 9)], [Q(4, 9), Q(4, 9)]]
    for m, j in product(range(3, 14), range(1, 10)):
        x, y = [j, j+2], [j+3, 2*j, 1]
        z, out = sum(t**m for t in x), sum(t**m for t in y)

        def moment(d):
            return sum(row[k]*u**d*v**(m-d)
                       for row, u in zip(squares, y) for k, v in enumerate(x))/z

        check("coincident", moment(0) == 1)
        check("proper compression", moment(m) < Q(out, z))
        for d in range(m+1):
            check("power lower", moment(d) >= moment(1)**d)
            check("power upper", moment(d)**m <= Q(out, z)**d)


if __name__ == "__main__":
    weights()
    bessel()
    thermal_moments()
    for k, v in sorted(hits.items()):
        print(k, v)
    print("Static pairs:", sum(hits.values()), "exact assertions")
