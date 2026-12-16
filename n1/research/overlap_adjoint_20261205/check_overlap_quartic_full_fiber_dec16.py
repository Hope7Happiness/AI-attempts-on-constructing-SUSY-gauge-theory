"""Integer and rational checks for the unrestricted first-lift weighting."""
from fractions import Fraction as F

cost = (6*312**2)**2 * 192 * 1536
assert 2*6*16 == 192
assert 4*384 == 1536
assert 4**2 < 2*3**2
assert F(16, 2**22)*2 < F(1, 2)
assert F(156*32, 2**22) < F(1, 2)
cases = 0
for m in range(2, 257):
    dist = [min(i, m-i) for i in range(m)]
    for l in range(m//2+1):
        for step in (l, -l):
            gains = [dist[(i+step) % m]-dist[i] for i in range(m)]
            assert 16*sum(2*g >= l for g in gains) >= m
            if step == l:
                end = (m-2*l)//2 if 4*l < m else l//4
                assert 16*(end+1) >= m
                assert 2*min(gains[:end+1]) >= l
            cases += 1
print(f"PASS: {cases} oriented circle offsets, L_* = {cost}, 32 L_* = {32*cost}")
