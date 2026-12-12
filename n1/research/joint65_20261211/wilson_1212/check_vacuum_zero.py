"""Exact controls for (13)-(21), with no stochastic input."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from sympy import Matrix, Rational as Q, eye, diag, zeros

counts = Counter()


def verify(name, ok):
    if not ok:
        raise AssertionError((name, counts[name]))
    counts[name] += 1


# Rectangular thermal seams. Every edge is internal to exactly eight
# translated side-two cubes. Intersection counts use periodic distance.
periods = (8, 9, 10, 11)
offsets = list(product(range(2), repeat=4))


def point(x, r):
    return tuple((a+b) % n for a, b, n in zip(x, r, periods))


edge_count = Counter()
for x in product(*(range(n) for n in periods)):
    for r in offsets:
        y = point(x, r)
        seam_y = -1 if x[0] + r[0] >= periods[0] else 1
        for mu in range(4):
            if r[mu]:
                continue
            edge_count[(y, mu)] += 1
            spin = -1 if mu == 0 and y[0] == periods[0]-1 else 1
            seam_next = -1 if x[0]+r[0]+(mu == 0) >= periods[0] else 1
            verify("thermal signs", seam_y*spin*seam_next == 1)
verify("rectangular volume", len(edge_count) == 4*8*9*10*11)
for value in edge_count.values():
    verify("cube multiplicity", value == 8)
for x in product(*[(0, n-1) for n in periods]):
    neighbors = {point(point(x, i), tuple(-u for u in j))
                 for i, j in product(offsets, repeat=2)}
    verify("packing", len(neighbors) == 81)

for L in range(2, 42):
    for d in range(16*L, 16*L+210):
        side = L*(d//(2*L))
        q = d//32
        verify("separation", 8*((side-1)//2) >= d > 8*(2*q-1))
        verify("exponent", q*64 >= d and 81*64 == 5184)
for mass in [F(1), F(7), F(173, 5)]:
    t = F(1, 2**142)/mass**2
    verify("probability", mass**32*(2**19*t)**16 == F(1, 2**1968))
verify("path union", 1968 >= 6*324 and 8*2*F(1, 2**6) == F(1, 4))
verify("path series", 2/(1-F(1, 4)) == F(8, 3))
for n in range(1, 14):
    for mask in range(1 << (n+1)):
        if mask.bit_count()*4 >= n:
            continue
        good = sum(((mask >> i) & 3) == 0 for i in range(n))
        verify("path geometry", 2*good >= n)

# Matrix controls use nonnormal, nearest-neighbor, strictly accretive
# charge pairs. This finite chain tests the identities, not a gauge law.
n = 12
D = diag(*(2+int(i % 3 == 0) for i in range(n)))
for j in range(n-1):
    D[j, j+1] = Q(j+1, n)
    D[j+1, j] = -D[j, j+1]
verify("nonnormal", D*D.T != D.T*D)
full = D.inv()
local = D[0:8, 0:8]
green = local.inv()
for q in range(1, 5):
    step = eye(8)-local.T*local/81
    finite = sum((step**j*local.T/81 for j in range(q)), zeros(8))
    verify("resolvent", finite + step**q * green == green)
    for i, j in combinations(range(8), 2):
        if j-i > 2*q-1:
            verify("range", finite[i, j] == 0)
for i in range(8):
    for j in range(8, n):
        verify("boundary", full[i, j] == -green[i, 7]*D[7, 8]*full[8, j])

# Full skew charge and oriented complementary Pfaffian of two rows.
# For [0 D^T; -D 0], Pfaffian = (-1)^(n(n-1)/2) det D.
charge = zeros(2*n)
charge[:n, n:] = eye(n)
charge[n:, :n] = -eye(n)
kernel = charge * diag(D, D.T)
verify("charge", kernel.T == -kernel)
cov = diag(full, full.T)*charge.inv()
verify("charge", kernel * cov == eye(2*n))
pf = (-1)**(n*(n-1)//2)*D.det()
for i, j in product(range(n), repeat=2):
    minor = D.T.minor_submatrix(i, j).det()
    pf_minor = (-1)**((n-1)*(n-2)//2)*minor
    verify("cofactor", cov[i, n+j]*pf == (-1)**(i+n+j)*pf_minor)

# Conjugation by positive rational weights obeying the edge increment
# bounds, with small variable endpoints. Test the full inverse identity.
v = [F(1, 20+i) for i in range(n)]
weights = [F(1)]
for i in range(1, n):
    weights.append(weights[-1]*(1+min(v[i-1], v[i])/32))
for i in range(n-1):
    for j, k in [(i, i+1), (i+1, i)]:
        verify("edge", (weights[j]/weights[k]-1)**2 <= v[j]*v[k]/256)
W = diag(*[Q(f.numerator, f.denominator) for f in weights])
verify("conjugation", (W*D*W.inv()).inv() == W*full*W.inv())
print(dict(counts))
print(sum(counts.values()), "exact assertions")

