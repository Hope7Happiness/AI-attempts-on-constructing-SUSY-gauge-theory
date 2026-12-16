"""Exact finite diagnostics of the uncentered complex estimate, standard library only."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod

checks = Counter()


def verify(name, value):
    if not value:
        raise AssertionError(name)
    checks[name] += 1


@lru_cache(None)
def ordered(indices):
    out = []
    for p in permutations(indices):
        parity = sum(k > l for j, k in enumerate(p) for l in p[j + 1:])
        out.append((p, (-1) ** parity))
    return out


def minor_sq(M, I, J):
    # Complex entries stored as a real-imaginary ordered pair.
    a = b = 0
    for perm, sign in ordered(J):
        u, v = sign, 0
        for i, j in zip(I, perm):
            r, s = M[i][j]
            u, v = u*r - v*s, u*s + v*r
        a += u
        b += v
    return a*a + b*b


def gram(M, R):
    # Cauchy-Binet evaluation of det(1+R M^* R M), R real diagonal.
    answer = Q(1)
    for k in range(1, len(R) + 1):
        idx = list(combinations(range(len(R)), k))
        for I, J in product(idx, repeat=2):
            answer += minor_sq(M, I, J) * prod(R[i] for i in I + J)
    return answer


def block_fixture():
    for seed in range(40):
        n = 3 + seed % 2
        r = [Q(1 + (seed+3*i) % 6) for i in range(n)]
        U = [(v-1/v)/2 for v in r]
        R = [2/(v+1/v) for v in r]
        G = prod(1+d*d for d in U)
        verify("polar weights", all((1+d*d)*q*q == 1 for d, q in zip(U, R)))
        base = [[((3*i + 7*j + seed) % 9 - 4, (11*i - j + seed) % 7 - 3)
                 if (i-j) % 2 else (0, 0) for j in range(n)] for i in range(n)]
        for radius in (0, 4, 29):
            left = right = 1
            for sign in (-1, 1):
                # The two imaginary diagonal entries model opposite kernel phases.
                Y = [[(0, sign*radius) if i == j == seed % n else base[i][j]
                      for j in range(n)] for i in range(n)]
                Z = [[(U[i]+Y[i][j][0], Y[i][j][1]) if i == j else Y[i][j]
                      for j in range(n)] for i in range(n)]
                left *= gram(Z, [1]*n)
                right *= G * gram(Y, R)
                if not radius:
                    verify("Fischer single", gram(Z, [1]*n) <= G * gram(Y, R))
            verify("Fischer exchange", left <= right)


def contact():
    # Parameterize the two eigenvalues using a positive s and a rational upper root.
    # The upper bound uses f(lambda_-) <= 1, f(lambda_+) <= 1/lambda_+.
    for b, j, i in product((3, 9, 27, 81), range(1, 18), range(1, 14)):
        x, s = Q(2, 1+b), Q(i, 7)
        hi = s*(1 + Q(j, 4))
        t = hi*(hi-s)/(hi-s+x*s)
        lo = s+t-hi
        verify("roots", 0 <= lo <= min(s, t) and hi >= max(s, t))
        verify("contact determinant", lo*hi == s*t*(1-x))
        low = lo**2*(hi-s)/(s*(hi-lo))
        high = hi**2*(s-lo)/(s*(hi-lo))
        verify("contact sum", low + high == s+x*t)
        verify("projection norm", 0 <= low <= s)
        verify("mass argument", low + high*min(1, 1/hi) <= s+x)
        verify("noise", 0 < x <= Q(1, 2))
    for b, t in product((3, 9, 27, 81), range(80)):
        x = Q(2, 1+b)
        verify("zero fine", (x*t)**2 <= x*x*(1+t*t))


def kernel_and_counts():
    for k in range(1, 50):
        # D on a null vector has value (1-e^(i theta))/2 = 1/(1+i k).
        r, s = Q(1, 1+k*k), Q(-k, 1+k*k)
        verify("circle", r == r*r+s*s)
        verify("inverse", r-k*s == 1 and s+k*r == 0)
        verify("phase", (1-2*r)**2+(2*s)**2 == 1)
        verify("singular quartet", r*(1+k*k) == 1)
    for seed in range(80):
        # Include an arbitrary number of forced marks in the real mass ray.
        forced = seed % 3
        coefficients = [0]*forced + [Q(1)]
        roots = [Q((3*seed+i*i+1) % 9, 1+(seed+i) % 5) for i in range(7)]
        for c in roots:
            a = coefficients + [0]
            coefficients = [r+c*s for r, s in zip(a, [0]+coefficients)]
        val = sum(coefficients)
        mean = sum(i*v for i, v in enumerate(coefficients))/val
        verify("count", mean == forced + sum(c/(1+c) for c in roots))
        second = sum(i*(i-1)*v for i, v in enumerate(coefficients))/val
        verify("log concavity", second - mean**2 == -forced-sum((c/(1+c))**2 for c in roots))
        for n in range(1, 13):
            eps = Q(1, n)
            verify("dilation", sum(v*(1+eps)**i for i, v in enumerate(coefficients)) ==
                   val*(1+eps)**forced*prod(1+eps*c/(1+c) for c in roots))
            for j in range(1, 8):
                verify("Young", (1-j)**2 <= (1+eps)+(1+1/eps)*j*j)
                verify("radius", (1+1/eps)*eps <= 2)
    for i in range(1, 8):
        N = 32 * 3**i
        for j in range(1, i+1):
            b = 3**j
            R, x, s = 6*(N//b)**4, Q(2, b+1), Q(1, N**2)
            d = R*(2*s*x+x*x)/(1-x)**2
            verify("width cost", d*b**6 <= 192*N**4)
            if i == j:
                verify("terminal", d*b*b <= 192*32**4)


if __name__ == "__main__":
    block_fixture()
    contact()
    kernel_and_counts()
    print(dict(checks))
    print("Overlap complex remainder:", sum(checks.values()), "exact checks passed")
