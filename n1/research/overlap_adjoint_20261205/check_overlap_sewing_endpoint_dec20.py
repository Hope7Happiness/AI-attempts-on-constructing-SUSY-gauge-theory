"""Issue #305. Rank and common exceptional tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

hits = Counter()


def test(name, value):
    if not value:
        raise AssertionError(name)
    hits[name] += 1


def ranks():
    # Rational squared singular values. Fourth powers of the Majorana weights.
    for n in range(1, 11):
        base = [Q(i*i, n*n) for i in range(n)]*4
        base.sort()
        for m, level in product((0, Q(1, 32), Q(1, 3), 1), (Q(1, 81), Q(1, 3))):
            slots = [m*m+(1-m*m)*x for x in base]
            high = [max(m, level)**2+(1-max(m, level)**2)*x for x in base]
            for r in range(len(slots)+1):
                lifted = [1]*r+slots[r:]
                z = prod(slots[r:])
                test('delete and lift', z == prod(lifted) and prod(slots) <= z)
                test('zero residue', (z == 0) == (m == 0 and r < 4))
                test('common mass', z*level**(2*r) <= prod(high))
                test('floor before lift',
                     prod(max(s, level**2) for s in lifted)*level**(2*r) <= prod(high))
                if r:
                    test('monotone rank', prod(slots[r-1:]) <= z)


def layers():
    for n in range(1, 35):
        slots = [((i*n+3)**2 % 73) for i in range(1, 25)]
        def level(s):
            return sum(max(0, x-s) for x in slots)
        last = 1 << (n-1).bit_length()
        test('last dyadic', n <= last < 2*n and max(slots) <= last+level(last))
        for s in range(1, 85):
            d = min(last, 1 << (s.bit_length()-1))
            test('dyadic', level(s) <= level(d) and (s >= last or s < 2*d))
            count = sum(x > s for x in slots)
            test('count', count*s <= 2*level(Q(s, 2)))
            # Exact Stieltjes tail on heights x^3 with a nonconstant multiplier.
            def phi(i):
                return Q(i**4*(1+i.bit_length()), 1+i.bit_length().bit_length())
            total = count*phi(s)+sum((phi(j+1)-phi(j))*sum(x > j for x in slots)
                                     for j in range(s, max(slots)))
            test('layers', total == sum(phi(x) for x in slots if x > s))


def exponents():
    for j in range(1, 101):
        for q, p in ((Q(j, j+1), 0), (1, Q(7, 3)+Q(1, j)), (0, 0)):
            l = -Q(3, 4)*q
            ll = Q(3, 4)*p
            test('exception exponent', Q(4, 3)*l+q == 0 and Q(4, 3)*ll-p == 0)
            test('vanishing cost', -Q(3, 4)-l < 0 or
                 (-Q(3, 4)-l == 0 and Q(7, 4)-ll < 0))
            test('endpoint exponents', -1+q == Q(4, 3)*(-Q(3, 4)-l)
                 and Q(7, 3)-p == Q(4, 3)*(Q(7, 4)-ll))
        test('open endpoint', Q(4, 3)*Q(7, 4)-Q(7, 3) == 0)
        delta = Q(1, 2*j+1)
        test('moving physical rank', 4*(1-Q(1, 2)-delta)+1-3 == -4*delta)
        n = 32*3**j
        for b in (3, 3**((j+1)//2), 3**j):
            r = 12*(n//b)**4
            a = Q(2, b-1)
            test('width and column', b**4*r == 12*n**4 and 0 < a <= 1)
            test('top damping', Q(b-1, b+1) <= 1 and Q(b+1, 2*b) >= Q(1, 2))


def interpolation():
    # Use integer powers of the exponential weights. Include p'=0 atoms.
    for n in range(3, 31):
        mu = [Q(2+i, 3*n) for i in range(n)]
        p = [Q(i % 5, i+1) for i in range(n)]
        event = [i % 4 == 0 for i in range(n)]
        cut = [Q(1+i, 2) for i in range(n)]
        for l in range(1, 6):
            for h in range(l+1, 8):
                w = [a*b for a, b in zip(mu, p)]
                v = sum(a*x**l*t for a, x, t in zip(w, cut, event))
                u = sum(a*x**h for a, x in zip(w, cut))
                e = sum(a*t for a, t in zip(w, event))
                test('interpolated moment', v**h <= u**l*e**(h-l))
                test('strict coefficient', (1-Q(l, h)) > 0)


ranks()
layers()
exponents()
interpolation()
print(dict(hits))
print('PASS', sum(hits.values()))
