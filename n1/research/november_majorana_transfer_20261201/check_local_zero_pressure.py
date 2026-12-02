"""Exact rational checks for the local-zero-exclusion pressure statement."""
from fractions import Fraction as Q

R, delta = Q(3, 2), Q(1, 4)
b = R * delta / (R**2 + delta**2/4)
assert b == Q(24, 145)
assert b > Q(3, 4)**7
assert b < Q(3, 4)**6
assert (R**2-1+delta)/(R*delta) == 4
assert (R+1)/(R-1) == 5 and Q(4,3)**5 > 4
assert R**2/4 / R**2 == Q(1,4)
x = Q(3, 4)
# f(z)=(z+1)^2/9, its double root is inside the global core.
assert ((Q(2)+1)**2)/9 == 1
assert abs(Q(-1)) < R and abs(x-Q(-1)) >= delta
assert (x+1)**2/9 == Q(49, 144) > Q(1, 9)**10
print("Local-zero pressure constants and non-zero-free example verified.")
