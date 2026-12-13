"""Exact trace-block, ordered transport, shell and scale calculations."""
from fractions import Fraction as F
from itertools import product
from math import prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# P=diag(1,0), B=a vv^T, rational unit v. Trace norm squared
# of a real symmetric two-by-two matrix is tr(X²)+2|det X|.
for n in range(1, 21):
    for i, j in product(range(n+1), repeat=2):
        a = F(i, n)
        v = F(n*n-j*j, n*n+j*j)
        w = F(2*n*j, n*n+j*j)
        x, y, z = a*v*v, a*v*w, a*w*w
        check(x+z == a and y*y == x*z)
        det = -(1-x)*z-y*y
        norm2 = (1-x)**2+2*y**2+z*z+2*abs(det)
        check(norm2 == (1-a)**2+4*z)
        check(norm2 <= (1-x+z+2*abs(y))**2)
        check((1-x+z)**2 <= norm2 and (2*y)**2 <= norm2)
        check(1-x == 1-a+z)
# Test Cauchy telescoping along arbitrary signed transports.
for k in range(1, 7):
    for signs in product((-1, 1), repeat=k):
        for start in range(7):
            v = [F((i*i+start) % 7, 7) for i in range(k+1)]
            edges = [v[i+1]-s*v[i] for i, s in enumerate(signs)]
            residual = v[k]-prod(signs)*v[0]
            check(residual == sum(z*prod(signs[i+1:]) for i, z in enumerate(edges)))
            check(residual**2 <= k*sum(x*x for x in edges))

# Powers of two for independent inverse root beta and q.
for n in range(1, 56):
    for j in range(3*n//2+1):
        q_over_t = F(1, 2**(2*j))
        b_over_t = F(1, 2**(3*n))
        delta = max(F(1, 2**j), F(1, 2**n))
        check(b_over_t/delta**2 <= delta)
        check(q_over_t <= delta**2 <= 1)
        check((delta**2/delta)**2 == delta**2)
        check((1+2*j)*delta**2 <= 2*delta)
        check(delta+(q_over_t)**2 <= 2*delta)
        check((1+delta)**4-(1-delta)**4 <= 16*delta)
for n in range(1, 36):
    for j in range(3*n//2+1, 3*n+1):
        # Here b/t must be <= q/t. Use a new exponent for b/t.
        b = F(1, 2**(3*j))
        q = F(1, 2**(2*n))
        delta = max(F(1, 2**j), F(1, 2**n))
        check(b <= q and b <= delta**3 and q <= delta**2)
check(F(2**4, 2*2**4) == F(1, 2))
check(F(12*2**4, 2*2**4) == 6)
check(1-F(1, 2**4) == F(15, 16))
print("Overlap local spectral law:", checks, "exact checks")
