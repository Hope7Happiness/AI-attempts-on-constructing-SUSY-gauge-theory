"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from sympy import Matrix, Rational as R, diag

hits = Counter()


def tick(name, value):
    if not value:
        raise AssertionError(name)
    hits[name] += 1


def mixture():
    # Two auxiliary fibers, with a common cut weight and mixed vacuum zeros.
    for n in range(2, 10):
        for j in range(1, 10):
            common, joined_m, joined_zero = Q(0), Q(0), Q(0)
            for c in (1, 2):
                mu = [Q(1+i+c, n+2) for i in range(n)]
                transfer = [Q(i+j, i+j+1) for i in range(n)]
                joint = sum(mu)**2
                m = sum(mu[i]*mu[k]*(1+Q((i-k)**2, n*n))
                        for i, k in product(range(n), repeat=2))
                z = sum((mu[i]*transfer[i])**2 for i in range(n))
                tick('diagonal lower', z >= Q(1, 4*n)*joint)
                tick('mass upper', m <= 2*joint)
                common += c*joint
                joined_m += c*m
                joined_zero += c*z
            tick('retained half', 2*joined_m <= 4*common)
            tick('common cancellation', (2*joined_m)/joined_zero <= 16*n)


def ranks():
    for n in range(2, 19):
        d = 4*n
        # Singular values squared. All ranks use complex slots, including intrapair.
        base = sorted([Q(i*i, n*n) for i in range(n)]*4)
        for a in (0, Q(1, 27), Q(1, 2), 1):
            m = Q(1, n)
            y = max(a, m)
            lifted = [a*a+(1-a*a)*s for s in base]
            values = [y*y+(1-y*y)*s for s in base]
            majorana4 = prod(values)
            for r in range(1, d+1):
                tick('slot deletion fourth power', prod(lifted) <= prod(lifted[r:])
                     <= m**(-2*r)*majorana4)
                tick('kernel saturation', (prod(lifted[r:]) != 0) == (a > 0 or r >= 4))
    for b in [3, 9, 27, 81]:
        c, t = R(b-1, 2*b), R(2, b-1)
        charge = diag(*([Matrix([[0, 1], [-1, 0]])]*6))
        base = diag(*([0]*4+[1]*8))
        for r in range(0, 13, 2):
            top = charge*(base+t*diag(*([1]*r+[0]*(12-r))))
            tick('skew contact', top.T == -top)
            tick('top word square', c**r*top.det() ==
                 (R(1, b)**4*R(b+1, 2*b)**(r-4) if r >= 4 else 0))


def endpoints():
    for i in range(1, 41):
        n = 32*3**i
        area, v = n**3, n**4
        j = (n*n-1).bit_length()
        tick('rank scale', (n**2)**8 <= n**21)
        tick('last test', n*n <= 2**j < 2*n*n)
        tick('volume charge', (v*(1+j))**8 <= (16*2**j)**8*n**21)
        tick('moment volume', area**4 == v**3)
        tick('power gain', Q(3, 8)-Q(1, 15) == Q(37, 120))
        for k in range(1, 10):
            q = Q(k, 2*k+1)
            tick('log endpoint', -Q(3, 8)*Q(4, 3)+q < 0)
            tick('exception power', -Q(3, 4)*q*Q(4, 3)+q == 0)
        heights = [1, 2, 3, 4, i, i+1, 2*i, i+5]
        def phi(x):
            return x**4*(1+x.bit_length())
        for u in range(2, i+2):
            above = sum(x > u for x in heights)
            step = sum((phi(y+1)-phi(y))*sum(x > y for x in heights)
                       for y in range(u, max(heights)))
            tick('layer integration', sum(phi(x) for x in heights if x > u)
                 == phi(u)*above+step)
            tick('positive part count', above*u**3 <=
                 sum(max(0, 2*x**3-u**3) for x in heights))


mixture()
ranks()
endpoints()
print(dict(hits))
print("PASS", sum(hits.values()))
