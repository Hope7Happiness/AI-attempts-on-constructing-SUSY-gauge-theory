"""Finite tests for the ordered estimates in time_products.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations

counts = Counter()


def test(label, result):
    if not result:
        raise AssertionError(label)
    counts[label] += 1


# Real matrix-unit paths, grading even,odd,odd,even. None denotes zero.
parity = (0, 1, 1, 0)
units = tuple(product(range(4), repeat=2))
odd = tuple(x for x in units if parity[x[0]] != parity[x[1]])
identity = Counter({(j, j): 1 for j in range(4)})


def mul(a, b):
    out = Counter()
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if j == k and x*y:
                out[i, l] += x*y
    return out


def plus(a, b, sign=1):
    result = a.copy()
    for ij, x in b.items():
        result[ij] += sign*x
    return result


def variation(q, a):
    # Linear extension, with graded sign for each matrix unit individually.
    reflected = Counter({(i, j): (-1)**(parity[i]+parity[j])*x
                         for (i, j), x in a.items()})
    return plus(mul(q, a), mul(reflected, q), -1)


for a, b in product(units, repeat=2):
    x, y = Counter({a: 1}), Counter({b: 1})
    for q in odd:
        h = Counter({q: 1})
        sign = (-1)**(parity[a[0]]+parity[a[1]])
        parts = plus(mul(variation(h, x), y), mul(x, variation(h, y)), sign)
        test("product rule", parts == variation(h, mul(x, y)))
        test("move right", mul(h, x) == plus(variation(h, x), mul(x, h), sign))
        for r in odd:
            k = Counter({r: 1})
            both = plus(variation(k, variation(h, x)), variation(h, variation(k, x)))
            mixed = plus(mul(h, k), mul(k, h))
            test("two orders", both == plus(mul(mixed, x), mul(x, mixed), -1))

# Exact product telescoping with noncommuting inhomogeneous errors.
def word(factors, order):
    out = identity
    for j in order:
        out = mul(out, factors[j])
    return out


for d in range(1, 7):
    limit = [Counter({q: 1+((i+j) % 3) for i, q in enumerate(odd)})
             for j in range(d)]
    cut = [plus(limit[j], Counter({odd[j]: F(1, 2**(j+1))})) for j in range(d)]
    for order in permutations(range(d)):
        current = cut.copy()
        total = Counter()
        for j in reversed(range(d)):
            error = current.copy()
            error[j] = plus(cut[j], limit[j], -1)
            total = plus(total, word(error, order))
            current[j] = limit[j]
            test("descending", all(current[k] == limit[k] for k in range(j, d)))
            test("graph factors", sorted(i for i in order if i < j) == list(range(j)))
        test("telescope", total == plus(word(cut, order), word(limit, order), -1))

for j in range(2, 53):
    # Extremal case of growth by factors of at least two.
    ratio = sum(F(1, 2**i) for i in range(j-1))
    test("log absorption", 6*ratio - F(3, 2)*12 <= -6)
    for c in range(71):
        b = 2*c+1
        test("support", 4*b*8**(j-2)+c < b*8**(j-1))
        test("vacuum square", F(b**6, (b**3)**3) == F(1, b**3))

# On the finite-support core of ell^2, A_n=n|0><n| and
# B_n=|n><0|/n both vanish in the limit on each fixed vector.
# Their simultaneous product in one order does not.
for n in range(1, 101):
    a = Counter({(0, n): n})
    b = Counter({(n, 0): F(1, n)})
    vacuum = Counter({(0, 0): 1})
    test("forward fails", mul(mul(a, b), vacuum) == vacuum)
    test("reverse", not mul(mul(b, a), vacuum))
    for m in range(n):
        test("finite core", not mul(a, Counter({(m, m): 1})))

print(dict(counts))
print("PASS", sum(counts.values()))
