"""Terminal rows, the full spin representation and covariant hopping weights."""
from itertools import product, combinations
from fractions import Fraction as F
from math import prod
from sympy import Matrix, I, eye, zeros, diag, kronecker_product as kron

passed = 0


def check(ok):
    global passed
    assert ok
    passed += 1


I2, O = eye(2), zeros(2)
eps = Matrix([[0, 1], [-1, 0]])
sigma = [Matrix([[0, 1], [1, 0]]), -I*eps, diag(1, -1)]
g = [diag(I2, -I2)]+[Matrix([[O, I*s], [-I*s, O]]) for s in sigma]
C = Matrix([[O, eps], [eps, O]])
rot = [eye(3), Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]]),
       Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])]
for N in [3, 4, 5]:
    charge = kron(C, eye(3*N))
    for sign in (-1, 1):
        total = zeros(12*N)
        for axis in range(4):
            shift = zeros(3*N)
            for i in range(N):
                j = (i+1) % N
                U = rot[(i+axis) % 3]*(1 if j else sign)
                shift[3*i:3*i+3, 3*j:3*j+3] = U
            a, b = (eye(4)-g[axis])/2, (eye(4)+g[axis])/2
            check(a*a == a and b*b == b and a*b == zeros(4))
            A = kron(a, shift)+kron(b, shift.T)
            check(A.H*A == eye(12*N))
            check(A.T*charge == charge*A)
            total += A
        P = eye(12*N)
        for j in range(1+N//2):
            check(P.T*charge == charge*P)
            for i, k in product(range(12*N), repeat=2):
                if min((i//3-k//3) % N, (k//3-i//3) % N) > j:
                    check(P[i, k] == 0)
            P = (P*total).expand()

for m in [F(1), F(3, 2), F(13), F(2**1000)]:
    for z in [F(0), F(1), F(9, 8)]:
        x = 4*z/(4+m)
        check(x < 1 and 1/(4+m)/(1-x) <= 2)
        for j in range(16):
            check((1-x)*sum(x**k for k in range(j+1)) == 1-x**(j+1))

for beta, C0, T in product((2, 10, 41, 8192), (1, 3, 6), (1, 4)):
    # Distinct paired slots at the same site. Expand (8) by subsets.
    for n in range(7):
        weighted = sum((2*T*C0*C0*beta)**j
                       for j in range(n+1) for _ in combinations(range(n), j))
        price = (F(2**8*T, beta**2))**n*weighted
        check(price == (F(256*T, beta**2)*(1+2*T*C0*C0*beta))**n)
        check(price <= (F(256*T*(1+2*T*C0*C0), beta))**n)
        check(n*8 <= 48)

# An exact positive row series. Weights multiply before summing paths.
for N in range(3, 18):
    def d(i, j):
        return min((i-j) % N, (j-i) % N)

    for base in (F(7, 6), F(11, 8)):
        weights = [[base**d(i, j) for j in range(N)] for i in range(N)]
        for i, j, k in product(range(N), repeat=3):
            check(weights[i][j] <= weights[i][k]*weights[k][j])
        paths = [F(1)]+[F(0)]*(N-1)
        for j in range(1, 6):
            paths = [sum(paths[i]/(N*weights[i][k]) for i in range(N))
                     for k in range(N)]
            check(sum(p*weights[0][k] for k, p in enumerate(paths)) <= 1)
for deg in range(1, 13):
    q = F(1, 7)
    exact = sum(prod(q**k for k in path) for path in product(range(2), repeat=deg))
    check(exact == (1+q)**deg <= 2**deg)
print(f"{passed} finite assertions passed")
