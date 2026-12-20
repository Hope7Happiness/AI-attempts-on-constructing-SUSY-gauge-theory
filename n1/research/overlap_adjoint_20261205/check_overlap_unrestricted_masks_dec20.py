"""Sparse thermal masks on the physical volumes. Issue #305.
Li Botao, operator. OpenAI Codex GPT-6 /root. Exact finite arithmetic.
"""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from random import Random

hits = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError(key)
    hits[key] += 1


def shapes():
    for i in range(25):
        N = 32*3**i
        L0 = 32*3**(i//2)
        V = N**4
        n = N
        test("initial", Q(L0**2,N) in (32,Q(32,3)))
        while n > L0:
            test("thermal step", n%6 == 0 and n//6 >= 2)
            n //= 3
        test("thermal endpoint", n == L0)
        d = N
        while n > 32:
            test("spatial range", n*n <= 32*d <= 3*n*n)
            test("alignment", d*L0**2 == N*n*n)
            sides = [d,d,d,n]
            for k,q in enumerate((18,18,18,6)):
                v = prod(sides)
                test("slab", sides[k]%q == 0 and sides[k]//q >= 2)
                test("volume range", n**7 <= 32**3*9**3*v and v <= n**7)
                if k < 3:
                    test("spatial price", (v//sides[k])*n <= n**6)
                    test("restoration", v//n <= n**6)
                else:
                    test("time price", v//n <= n**6)
                sides[k] = 2*sides[k]//q
                test("volume equality", q*prod(sides) == 2*v)
            n //= 3
            d //= 9
            test("next", sides == [d,d,d,n])
        test("end", d in (32,96) and n == 32)
        for M in [1,2,3,11,3**(i//2),3**i,N*N,V//37,V,6*V]:
            early = sum(min(M,3**j) for j in range(i-i//2))
            test("sum by number", (N**3*early)**7 <= 4**7 * V**6 * M)
            test("sum by volume", (N**3*early)**2*N <= 4*V**2)
            # Omit the monotone logarithms in the low length sum.
            small = sum(M*(32*3**j)**6 for j in range(i//2+1)
                        if M*(32*3**j)**7 <= V)
            test("low lengths", small**7 <= 2**7*V**6*min(M,V))
            big = [32*3**j for j in range(i//2+1) if M*(32*3**j)**7 > V]
            if big:
                test("high lengths", sum(Q(V,l)*(1+j)**2 for j,l in
                     enumerate(big)) <= 5*Q(V,big[0]))


def masks():
    # Track every child multiplicity on a small sparse list. A mark crossing
    # a cut disappears. All child masks are counted with their coefficients.
    rng = Random(305)
    for count in (1,2,5,19,75):
        for trial in range(3):
            N = 32*9
            start = {(tuple(rng.randrange(N) for _ in range(4)),
                      tuple(sorted(rng.sample(range(4),2)))) for _ in range(count)}
            sides = [N]*4
            nodes = [start]
            scale = 1
            for axis,q in [(3,6),(0,18),(1,18),(2,18),(3,6)]:
                d = sides[axis]
                ell = d//q
                kids = []
                for marks in nodes:
                    offset = rng.randrange(ell)
                    buckets = [set() for _ in range(q)]
                    for site,plane in marks:
                        j,h = divmod((site[axis]-offset)%d,ell)
                        use = int(axis in plane)
                        if use and h == ell-1:
                            continue
                        z = ell-1-h-use if j%2 else h
                        for b in (z,2*ell-1-z-use):
                            p = list(site)
                            p[axis] = b
                            test("no child wrap", 0 <= b < b+1+use <= 2*ell)
                            buckets[j].add((tuple(p),plane))
                    test("one parent", sum(map(len,buckets)) <= 2*len(marks))
                    kids.extend(k for k in buckets if k)
                sides[axis] = 2*ell
                nodes = kids
                scale *= 2
                test("face charge", sum(map(len,nodes)) <= scale*len(start))
                test("volume charge", len(nodes)*prod(sides) <= scale*N**4)
                test("both", Q(len(nodes),scale) <= min(count,
                     Q(N**4,prod(sides))))


def exponents():
    for b in range(1,12):
        for v in range(1,35):
            for r in (1,2,5,v,12*v):
                t2 = Q(v*b**3, r)
                test("balance", r*r*t2 == Q(v**2*b**6,t2) == v*r*b**3)


if __name__ == "__main__":
    shapes()
    masks()
    exponents()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
