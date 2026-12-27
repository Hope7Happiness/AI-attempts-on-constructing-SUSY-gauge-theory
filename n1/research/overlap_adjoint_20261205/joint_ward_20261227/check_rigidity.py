"""Finite controls for Rigidity.md. Python standard library, exact integers."""
from itertools import combinations, permutations, product
from math import prod


def det(cols):
    n = len(cols)
    return sum((-1)**sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
               * prod(cols[i][perm[i]] for i in range(n))
               for perm in permutations(range(n)))


def dot(x, y):
    return sum(a*b for a,b in zip(x, y))


def add(x, y, t=1):
    return tuple(a+t*b for a,b in zip(x, y))


def critical():
    for r in (2, 3, 4):
        n = 2*r-1
        links = {(i, j) for i in range(r-1) for j in (i+r-1, n-1)}
        arrows = links | {(j,i) for i,j in links}
        for _ in range(n):
            arrows |= {(i,l) for i,j in arrows for k,l in arrows if j == k and i != l}
        assert len(arrows) == n*(n-1)
        small = [tuple(int(i == j) for j in range(n)) for i in range(n)]
        assert det(small)**2 == 1
        # Each stress-vector slot is sheared by its incident momentum.
        ps = small[:r-1]
        ps.append(tuple(-sum(col[j] for col in ps) for j in range(n)))
        for i,p in enumerate(ps):
            sheared = small.copy()
            k = r-1+i
            sheared[k] = add(sheared[k], p, -7)
            assert det(sheared)**2 == 1
        # The square is independent of the choice of omitted momentum.
        for i in range(r):
            assert det(ps[:i]+ps[i+1:]+small[r-1:])**2 == 1
        small[-1] = small[0]
        assert det(small) == 0
        # Disconnect the last stress. In n-1 dimensions the other conditions
        # have a nonzero witness given by a smaller minor and a linear form.
        e = [x[:-1] for x in small[:-1]]
        v = e[-1]
        def witness(w):
            return det(e)**2 * sum(w)**2
        assert witness(v) == 1 and witness(add(v, e[0])) == 4
        print('critical', r, 'directed shears', len(arrows), 'boundary and dropped-leg control PASS')


def pairs():
    # Basis for the degree-2j pair contraction. The five tests are all
    # pair-symmetric. The last term is used only for j >= 2.
    for j in range(3):
        rows = set()
        for p in ((1,0,0,0), (1,2,-1,2), (1,1,0,0)):
            s = dot(p,p)
            for a,b,c,d in product(range(4), repeat=4):
                I = lambda i,k: int(i == k)
                B = [s**j * I(a,b)*I(c,d), s**j*(I(a,c)*I(b,d)+I(a,d)*I(b,c))]
                if j:
                    B += [s**(j-1)*(I(a,b)*p[c]*p[d]+I(c,d)*p[a]*p[b]),
                          s**(j-1)*(I(a,c)*p[b]*p[d]+I(a,d)*p[b]*p[c]
                                   +I(b,c)*p[a]*p[d]+I(b,d)*p[a]*p[c])]
                if j == 2:
                    B.append(p[a]*p[b]*p[c]*p[d])
                rows.add(tuple(B))
            for b,c,d in product(range(4), repeat=3):
                pb = p[b]*I(c,d)
                q = p[c]*I(b,d)+p[d]*I(b,c)
                abc = p[b]*p[c]*p[d]
                if j:
                    lhs = sum(p[a]*(I(a,b)*p[c]*p[d]+I(c,d)*p[a]*p[b]
                                     -s*I(a,b)*I(c,d)) for a in range(4))
                    assert lhs == abc
                    lhs4 = sum(p[a]*(I(a,c)*p[b]*p[d]+I(a,d)*p[b]*p[c]
                                     +I(b,c)*p[a]*p[d]+I(b,d)*p[a]*p[c]) for a in range(4))
                    assert lhs4 == 2*abc+s*q
                lhs0 = sum(p[a]*I(a,b)*I(c,d) for a in range(4))
                lhs1 = sum(p[a]*(I(a,c)*I(b,d)+I(a,d)*I(b,c)) for a in range(4))
                assert (lhs0,lhs1) == (pb,q)
        # Produce a nonzero determinant on a set of short integer rows.
        chosen = []
        for row in sorted(rows):
            if any(det([tuple(r[q] for q in cols) for r in chosen+[row]])
                   for cols in combinations(range(len(row)),len(chosen)+1)):
                chosen.append(row)
            if len(chosen) == len(row):
                break
        assert len(chosen) == (2,4,5)[j] and det(chosen)
        print('pair degree',2*j,'independent rows',len(chosen),'minor',det(chosen))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with checks enabled')
    critical()
    pairs()
