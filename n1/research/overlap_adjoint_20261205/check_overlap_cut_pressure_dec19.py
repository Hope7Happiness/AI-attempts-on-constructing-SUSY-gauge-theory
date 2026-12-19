"""Rational and combinatorial checks at the overlap pressure endpoint.

Issue #305, Li Botao, operator. OpenAI Codex GPT-6 /root.
No quadrature, infinite-volume extrapolation or statistical estimates.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


checks = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError((label, checks))
    checks[label] += 1


def move(x, i, n):
    return x[:i] + ((x[i]+1) % n,) + x[i+1:]


def mirror():
    # A letter is the oriented bond of the reference cell. The two
    # orientations are distinguished even at intersections of seams.
    for side, k in ((4, 2), (5, 2), (4, 4)):
        n = side*k
        ref = [i % side if i//side % 2 == 0 else side-1-i % side
               for i in range(n)]

        def edge(x, i):
            u = tuple(ref[m] for m in x)
            v = tuple(ref[m] for m in move(x, i, n))
            if u == v:
                return None
            return u, v

        crossing = 0
        internal = 0
        for x in product(range(n), repeat=4):
            for i, j in combinations(range(4), 2):
                bottom = edge(x, i)
                left = edge(x, j)
                top = edge(move(x, j, n), i)
                right = edge(move(x, i, n), j)
                if None in (bottom, left):
                    check("mirror crossing", bottom == top and left == right)
                    crossing += 1
                else:
                    internal += 1
        check("internal face count", internal == 6*k**4*side**2*(side-1)**2)
        check("crossing face price", crossing <= 12*k**4*side**3)


def swept():
    # Count uses of each elementary face for every root and link.
    # In a sweep the variable j runs from the root to the target.
    for l in (2, 3, 4):
        cubes = list(product(range(l), repeat=4))
        count = Counter()
        for y in cubes:
            for x in cubes:
                for mu in range(4):
                    if x[mu] == l-1:
                        continue
                    area = 0
                    for j in range(mu+1, 4):
                        for z in range(min(x[j], y[j]), max(x[j], y[j])):
                            f = x[:j]+(z,)+y[j+1:]
                            count[f, mu, j] += 1
                            area += 1
                    check("swept area", area <= 3*(l-1))
        check("swept face coverage", len(count) == 6*l**2*(l-1)**2)
        for (face, mu, j), used in count.items():
            check("root probability", used <= l**5)
            check("root multiplicity",
                  used == 2*l**3*(face[j]+1)*(l-1-face[j]))


def powers():
    # (c,d) denotes c+d*a with a^2=1-a.
    def multiply(x, y):
        c, d = x
        u, v = y
        return c*u+d*v, c*v+d*u-d*v

    a = (0, 1)
    p = (1, -1)
    check("optimal mass power", multiply(a, (2, 1)) == (1, 1))
    check("dyadic mass", multiply(p, (1, 1)) == a)
    check("finite size power", multiply(a, p) == (-1, 2))
    check("rank threshold", multiply((1, 1), p) == (0, 1))
    check("trace coefficient", Q(96, 28**2 * 4 * 4) == Q(3, 392))
    for h in range(31):
        for m in (Q(1), Q(1, 3), Q(1, 10**27)):
            check("contact assignment",
                  sum(comb(2*h, 2*l) * (Q(3, 2)/m)**l * 2**(h-l)
                      for l in range(h+1)) <= (8/m)**h)


def marks():
    v_list = [Q(i, 73) for i in range(74)] + [
        Q(1, 3**i) for i in range(1, 70)]
    for n in [4, 8]+[32*3**i for i in range(8)]:
        z = Q(1, 4*n**2)
        for v in v_list:
            b = v + z*(1-v)
            r = z*(1-v)/b
            j = 1/(1+4*n**2*v)
            r_big = 4*z*(1-v)/(v+4*z*(1-v))
            comp = r-r_big/4
            check("two masses", comp == 3*r*r/(1+3*r))
            check("compensated upper", Q(3, 4)*r*r <= comp <= 3*r*r)
            check("physical resolvent", 0 <= j-r <= z)
            check("differentiated mark", r-z*v*(1-v)/b**2 == r*r)
            ratio = (v+2*z*(1-v))**2/(b*(v+3*z*(1-v)))
            check("three-mass ratio", ratio == 1+r*r/(1+2*r))
            check("log sandwich", r*r/4 <= (ratio-1)/ratio <= ratio-1 <= r*r)
            check("first-mark bulk", r >= z*(1-v))
    for v in combinations_with_replacement((Q(0), Q(1, 10**30), Q(1, 5), Q(1)), 5):
        # Fourth powers avoid all square roots. Slots are increasing.
        for m in [Q(1), Q(1, 5), Q(1, 10**30)]:
            s = [m*m+(1-m*m)*x for x in v]
            for r in range(6):
                check("mass floor domination", prod(v[r:])*m**(2*r) <= prod(s))
                for kept in combinations(v, 5-r):
                    check("maximal complementary product", prod(kept) <= prod(v[r:]))


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def times(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def power(z):
    return z[0]**2+z[1]**2


def skew():
    # Two quartets. The paired charge matrix has charge entry +1.
    # D is the direct sum of scalar d,d,conj(d),conj(d), including
    # a zero quartet. An unrestricted skew perturbation mixes them.
    n = 8
    for seed in (1, 2, 3):
        for m, floor in [(Q(0), Q(1, 13)), (Q(1, 71), Q(1, 13)),
                         (Q(1, 2), Q(1, 2)), (Q(1), Q(1))]:
            mass = (m, 0)
            d = (Q(1, 5)+m*Q(4, 5), Q(2, 5)*(1-m))
            entries = [mass, mass, d, (d[0], -d[1])]
            p = floor**2*(Q(1, 5)+floor**2*Q(4, 5))
            check("oriented vacuum", times(times(mass, mass),
                  times(entries[2], entries[3])) == (m*m*power(d), 0))
            terms = {}
            for i, j in combinations(range(n), 2):
                b = entries[i//2] if i % 2 == 0 and j == i+1 else (0, 0)
                y = (floor*((seed*i+j) % 5-2)/(3*n*n),
                     floor*((seed*j+i) % 5-2)/(3*n*n))
                check("skew perturbation", power(y) <= (floor/n**2)**2)
                terms[i, j] = plus(b, y)

            @lru_cache(None)
            def pf(word):
                if not word:
                    return 1, 0
                result = (0, 0)
                for k in range(1, len(word)):
                    cofactor = pf(word[1:k]+word[k+1:])
                    summand = times(terms[word[0], word[k]], cofactor)
                    result = plus(result, times(((-1)**(k-1), 0), summand))
                return result

            for h in range(n//2+1):
                for remaining in combinations(range(n), n-2*h):
                    check("complex skew minor",
                          power(pf(remaining)) <= p**2*floor**(-2*h)*(1+Q(1, n))**n)


if __name__ == "__main__":
    mirror()
    swept()
    powers()
    marks()
    skew()
    for label, count in sorted(checks.items()):
        print(label, count)
    print(sum(checks.values()), "exact checks passed")
