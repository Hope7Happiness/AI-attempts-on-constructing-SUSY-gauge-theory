"""Exact checks for the hierarchy, cell law and physical row scaling."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb, prod
from random import Random
from sympy import Matrix, eye, diag, Rational as R, I

passed = 0
rng = Random(159743)


def check(condition):
    global passed
    assert condition
    passed += 1


# Orthogonal increments and a repeated-factor moment from 81^2 sites.
values = [F(rng.randrange(-100, 101), 100) for _ in range(81**2)]
parents = [sum(values[i:i+81])/81 for i in range(0, 81**2, 81)]
mean = sum(parents)/81
check(mean == sum(values)/len(values))
check(sum((x-parents[i//81])*(parents[i//81]-mean)
          for i, x in enumerate(values)) == 0)
check(sum(x*x for x in values)/81**2 == mean**2
      + sum((p-mean)**2 for p in parents)/81
      + sum((x-parents[i//81])**2 for i, x in enumerate(values))/81**2)

for i, row in enumerate(parents):
    child = values[81*i:81*i+81]
    # Distinct ordered choices via elementary symmetric polynomials.
    distinct = [F(1)]+[F(0)]*8
    for x in child:
        for q in range(8, 0, -1):
            distinct[q] += q*x*distinct[q-1]
    for q in range(1, 9):
        repeated = 1-F(prod(81-s for s in range(q)), 81**q)
        check(abs(row**q-distinct[q]/81**q) <= repeated <= F(comb(q, 2), 81))
    mixed = mean*row-sum(x*x for x in child)/81**3
    check(abs(mixed-mean*row) <= F(1, 81**2))

# Disjoint and nested ancestors, with a known intersection at fine resolution.
for i, j, k in combinations_with_replacement(range(10), 3):
    large, small = 81**(k-i), 81**(k-j)
    for overlap in (0, small):
        check(F(overlap, large*small) <= F(1, small))


# In the literal spin conventions recover every entry from local pairs.
J = Matrix([[0, 1], [-1, 0]])
spinJ, chir = diag(J, J), diag(1, 1, -1, -1)
C = -spinJ*chir
U = Matrix([[1+I, 2-I], [-2-I, 1-I]])/40
H = Matrix.vstack(Matrix.hstack(eye(2)/2, U), Matrix.hstack(-U.H, eye(2)/4))
check(spinJ.inv()*H*spinJ == H.conjugate())
for i, mu in product(range(9), (R(1, 7), R(1), R(17, 5))):
    n = 32*3**i
    K = -(eye(4)/2+n*H/mu)*C.inv()
    check(K.T == -K)
    check(-mu*(K*C+eye(4)/2)/n == H)
    # Constant spin test in physical counting units.
    check(K*n**4/n**5 == -(eye(4)/(2*n)+H/mu)*C.inv())
    child = [H*(1+R(j-40, 100)) for j in range(81)]
    K_up = -C.inv()/3-sum(((eye(4)/2+3*n*h/mu)*C.inv()
                            for h in child), 0*eye(4))/(3*81)
    check(K_up == K)

# Translate an antiperiodic spin coordinate. Endpoint signs in one block
# agree after a shift by complete blocks. Diagonal spin readings are unchanged.
for n, ell in product((2, 4, 32), (1, 3, 9)):
    N = n*ell
    for i, shift in product(range(n), range(-n, n+1)):
        root_sign = (-1 if ((i+shift)//n) % 2 else 1)
        for j in range(ell):
            sign = (-1 if ((i*ell+j+shift*ell)//N) % 2 else 1)
            check(sign*root_sign == 1)
            check(((i+shift)*ell+j) % N == ((i+shift) % n)*ell+j)

# Check all powers of the varying-grid error before taking limits.
for i, j, h in product(range(7), range(7), range(0, 23, 2)):
    n, k = 32*3**i, 3**j
    star = n*k
    check(n**(3*h//2)*n**(h//2)*n**4 == n**(2*h+4))
    check(F(n**(2*h+4), k*k) == F(n**(2*h+6), star**2))
    check(n**(2*h+4)*k**(2*h+4) == star**(2*h+4))
    ell = 3**(20+i)
    N = ell*star
    check((ell//3)**3*ell*27*star**4 == N**4)
print(f"{passed} finite assertions passed")
