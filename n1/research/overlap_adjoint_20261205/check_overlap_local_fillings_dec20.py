"""Issue #305. Local action comparison. Li Botao, OpenAI Codex GPT-6 /root.

Exact tests of the finite inequalities. No statistical model or fitted exponent.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

checks = Counter()


def check(key, pred):
    if not pred:
        raise AssertionError(key)
    checks[key] += 1


def pf(a, ind):
    if not ind:
        return 1
    i = ind[0]
    return sum((-1)**(p+1)*a[i][ind[p]]*pf(a, ind[1:p]+ind[p+1:])
               for p in range(1, len(ind)) if a[i][ind[p]])


def skew(pairs):
    return [[pairs.get((i, j), 0)-pairs.get((j, i), 0)
             for j in range(8)] for i in range(8)]


def exterior():
    # Each four-slot skew block has entries (x,y) and square -(x^2+y^2)I.
    # x=m+(1-m)u^2, y=(1-m)u sqrt(1-u^2).
    for m, floor, abc in product((Q(0), Q(1, 25), Q(1, 2), Q(1)),
                                 (Q(1, 4), Q(1, 9), Q(1, 81)),
                                 ((0, 1, 1), (3, 4, 5), (8, 15, 17))):
        v = max(m, floor)
        orig, comp, pairs = [], [], {}
        for i, (a, b, c) in enumerate(((0, 1, 1), abc)):
            u, w = Q(a, c), Q(b, c)
            x, y = m+(1-m)*u**2, (1-m)*u*w
            check("circle", x*x+y*y == m*m+(1-m*m)*u**2)
            orig.extend([x*x+y*y]*4)
            comp.extend([v*v+(1-v*v)*u**2]*4)
            j = i*4
            pairs.update({(j, j+1): x, (j+2, j+3): x,
                          (j, j+2): y, (j+1, j+3): -y})
        base = skew(pairs)
        testslots = list(range(8))
        check("undeleted", pf(base, testslots)**4 == prod(orig))
        for r in range(9):
            check("floor deletion", prod(orig[r:])*v**(2*r) <= prod(comp))
        if not m and abc[0]:
            check("saturation", pf(base, testslots) == 0
                  and pf(base, testslots[4:])**4 == prod(orig[4:]) > 0)
        # An off-block rank-four skew perturbation with known singular slots.
        perturb = skew({(0, 6): Q(1, 8), (2, 5): Q(1, 128)})
        for z in (Q(-3, 2), Q(-1, 8), Q(0), Q(2, 3), Q(3, 2)):
            pert = [[x+z*y for x, y in zip(row, dy)]
                    for row, dy in zip(base, perturb)]
            slots = [Q(1, 8)]*2+[Q(1, 128)]*2+[0]*4
            for r in range(0, 9, 2):
                bound4 = prod(comp)*prod((1+abs(z)*s/v)**2
                                          for s in slots[:8-r])/v**(2*r)
                for sub in combinations(testslots, 8-r):
                    check("minor", pf(pert, sub)**4 <= bound4)


def volume():
    # exp(i theta) with tan(theta/2)=1/h. Work at exact rational multiples.
    for h in (1500, 2001, 10238):
        c, s = Q(h*h-1, h*h+1), Q(2*h, h*h+1)
        x, y, sin = Q(1), Q(0), [0]
        for j in range(1, 14):
            x, y = c*x-s*y, s*x+c*y
            sin.append(y)
            check("chart", 2*j*55 < h and y > 0 and x*x+y*y == 1)
            for i in range(1, j+1):
                u = Q(i, j)
                check("radial Haar", u*(sin[i]/sin[j])**2 >= u**3)
    for d, b in product((Q(1, 2), Q(1, 500), Q(1, 10**9)),
                        (0, 1, 3000, 10**10)):
        a = d*d/(1024*(1+b))
        check("endpoint", 8*a <= d/2 and a+Q(1, 58) <= Q(1, 55)
              and a*(b+d**-2) <= 1)


def exponents():
    # Entries are exponents on V,k,T in the uncapped first choice of t.
    for power in (0, 1):
        t = (Q(1, 3), Q(-1, 3), 1-Q(power, 3))
        reciprocal = tuple(x-y for x, y in zip((1, 0, 3), t))
        direct = tuple(x+2*y for x, y in zip((0, 1, power), t))
        check("balance", direct == reciprocal == (Q(2, 3), Q(1, 3),
                                                    2+Q(power, 3)))
    for D, n, h in product((1, 2, 9, 14, 2000), (1, 2, 5, 12), (1, 3, 42)):
        V, k = D**3*n, n
        T = h**6
        for power, r in product((0, 1), (0, 1, n, V, 12*V)):
            # Mixed term solved without a floating square root. Use
            # rational squares for t^2 and compare the squares of the prices.
            a = D*T**(1-power)
            if power:
                a = D*h**4
            t2 = min(Q(a*a), Q(V*T**3, r)) if r else Q(a*a)
            p1 = Q(V, D)*T**2*(h**2 if power else 1)
            p2sq = V*r*T**3
            check("reciprocal", (V*T**3)**2/t2 == max(p1*p1, p2sq))
            check("direct", k*t2*T**power <= p1)
            check("rank", r*r*t2 <= p2sq)
    for n in range(1, 18):
        N = 32*3**n
        V = N**4
        for k in (1, N, N*N, N**3, V, 4*V):
            check("volume comparison", V**2*k <= 4*V**3)
            check("surface crossing", (N**9 >= V**2*k) == (k <= N))


if __name__ == "__main__":
    exterior()
    volume()
    exponents()
    print("PASS local comparison", sum(checks.values()), dict(checks))
