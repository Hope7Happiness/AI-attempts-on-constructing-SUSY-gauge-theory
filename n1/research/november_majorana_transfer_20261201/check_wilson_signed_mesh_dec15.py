"""Exact finite checks of the signed Wilson inverse mesh."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, prod

counts = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    counts[label] += 1


def probabilities(n, p):
    return [comb(n, j)*p**j*(1-p)**(n-j) for j in range(n+1)]


def tails():
    z = F(1, 3)
    lower, upper = z-z*z/2, z-z*z/2+z**3/3
    test("log_bounds", lower == F(5, 18) and upper == F(5, 18)+F(1, 81))
    test("moment_up", F(11, 60)-3*lower/4 <= -F(1, 100))
    test("moment_down", -F(1, 4)+3*upper/4 <= -F(1, 100))
    for i in range(2, 25):
        partial = sum((-1)**(j-1)*z**j/j for j in range(1, i+1))
        test("series", lower <= partial <= upper)
    # x stands for lambda times ell. Keep fractional thresholds.
    for beta in (F(10), F(111, 10), F(41, 2), F(133, 3), F(70)):
        n = ceil(beta)
        test("ceiling", beta <= n <= F(11, 10)*beta)
        for x in (F(1), F(4, 3), F(11, 3), F(7), beta/2, beta):
            for p in (F(0), x/(2*beta), x/beta, F(1)):
                probs = probabilities(n, p)
                a = ceil(3*x/4)
                up = sum(probs[a:])
                test("probability", 0 <= up <= 1 and sum(probs) == 1)
                test("ordering", up >= sum(probs[ceil(3*x/2):]))
                for r in (F(4, 3), F(3, 4)):
                    mgf = sum(pj*r**j for j, pj in enumerate(probs))
                    test("binomial", mgf == (1+p*(r-1))**n)
                    if r > 1 and 2*p*beta <= x:
                        test("upper", n*p <= 11*x/20 and up*r**a <= mgf)
                    if r < 1 and p*beta >= x:
                        test("lower", n*p >= x and (1-up)*r**(a-1) <= mgf)


def margins():
    for sigma in (F(1, 21), F(1, 32), F(1, 1600), F(1, 10**8)):
        A = max(10**8, ceil(1000/sigma))
        D = 100*(40*A+100)
        test("power", D > 40*A+30 and F(A, 40000)-F(A, 50000) > 4)
        test("truncation", sigma*A > 4 and F(A, 40000) > 2)
        test("boundary", F(32*16*512, 10000)*A > 20*A+4)
        test("dilation", 2*16*A == 32*A and 32*A-F(1, 2) > 30*A)
        test("resolvent", F(9*512, 10000) < F(1, 2))
        for T in (100*(D+1), 200*(D+2)):
            # Choose the square of K, avoiding any floating square root.
            K2 = max(8*240**2*T, 960**2*T/sigma**2)
            test("threshold", F(K2, 2*240**2) >= 4*T)
            test("chord", F(16*T, K2) <= (sigma/240)**2)
        for j in (2592, 3000, 5000, 10**6):
            u = F(1, j)
            for m in (-u, u):
                c = ((1+m)+1/(1+m))/2
                test("tilt", 2*(1+m)*(c-1) == m*m and c-1 <= u*u)
                test("gradient", (1-sigma/2)*u-2*u*u > 0)
                for i in range(21):
                    e = u*sigma*i/4800
                    test("tilted_form", (3*sigma/2-sigma*sigma)*u*u
                         -60*u*e-15*e*u*u >= sigma*u*u/2)
            for v in (F(0), u/512, 3*u/508, u, F(1, 2), F(1)):
                test("singular_upper", (1-u)**2+2*v+4*v+v*v <= 1-u+7*v)
                test("singular_lower", (1-u/4-120*v <= 1-u+7*v)
                     == (3*u/4 <= 127*v))
                test("scaled", v < 3*u/508 or v/2 >= u/512)
    test("coefficients", comb(4, 2)*(2+1+1+1) == 30)
    test("face_classes", F(1, 2)/(6*4**4) == F(1, 12*4**4))


def envelopes():
    for faces in product((F(0), F(1, 256), F(1, 2), F(2, 3), F(1)), repeat=5):
        q = 1-prod(1-v for v in faces)
        test("site", max(faces) <= q <= min(1, sum(faces)))
        for p in (2, 5, 10):
            envelope = prod(1+p**4*v for v in faces)
            test("potential_division", q/F(1, p**3) <= envelope)
            if max(faces) >= F(1, 2):
                test("selected_division", p**2 <= envelope)
            if max(faces) <= F(1, 256):
                test("small", q <= F(5, 256))


if __name__ == "__main__":
    tails()
    margins()
    envelopes()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
