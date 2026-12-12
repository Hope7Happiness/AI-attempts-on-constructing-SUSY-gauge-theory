from fractions import Fraction as F
from itertools import combinations

# Exact inverse of the positive screened cyclic scalar tridiagonal; no roots.
count = 0
for ratio in [F(1,2), F(2,3), F(3,5), F(4,5), F(8,9)]:
    s = ratio + 1/ratio - 2
    for n in range(4,35):
        denom = (1/ratio-ratio)*(1-ratio**n)
        green = [(ratio**p+ratio**(n-p))/denom for p in range(n)]
        for p in range(n):
            assert (2+s)*green[p]-green[p-1]-green[(p+1)%n] == (p==0)
            assert green[p]>0
            count += 1

# Exact Cauchy-Schwarz/log-convexity and equality pairing on a finite transfer.
lam = [F(1,3),F(2,3),F(3,4)]
marked = [[F(5),F(-2),F(1)],[F(-2),F(0),F(3)],[F(1),F(3),F(-1)]]
transfer_count = 0
for n in range(12,45):
    M=n-4
    z=sum(x**n for x in lam)
    def c(t):
        return sum(marked[i][j]**2*lam[i]**t*lam[j]**(M-t)/z
                   for i in range(3) for j in range(3))
    for t in range(1,M):
        grouped=sum(marked[i][i]**2*lam[i]**M/z for i in range(3))
        for i,j in combinations(range(3),2):
            ratio=lam[i]/lam[j]
            grouped += marked[i][j]**2*lam[j]**M/z*(ratio**t+ratio**(M-t))
        assert grouped==c(t)
        assert c(t)**2 <= c(t-1)*c(t+1)
        transfer_count += 1

assert F(8,1000)<F(1,96)
assert F(9,1000)<F(1,48)
assert 21*F(1,48)-F(1,2) == -F(1,16)
assert 12*F(1,48)-F(1,2) == -F(1,4)
assert F(1,5)>F(1,48)
print(f"{count} exact cyclic Green identities, {transfer_count} exact transfer identities and log-convexities, 5 exponent comparisons passed")
