"""Rectangular thermal masks. Issue #305, Li Botao, OpenAI Codex GPT-6 /root."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

hits = Counter()


def test(key, ok):
    if not ok:
        raise AssertionError(key)
    hits[key] += 1


def intervals():
    rng = Random(305)
    for q in (6, 18):
        for ell in (2, 3, 4, 9, 16):
            d = q*ell
            for u in range(1, ell+1):
                counts = [0]*ell
                starts = list(range(min(12,d))) + [d-u, d-u+1, d-1]
                starts += [rng.randrange(d) for _ in range(2)]
                for start in starts:
                    nsplit = 0
                    for x in range(ell):
                        sites = [(start+h-x)%d for h in range(u)]
                        cuts = {s//ell for s in sites}
                        test("cuts", len(cuts) <= 2)
                        nsplit += len(cuts)-1
                        counts[x] += len(cuts)-1
                        for j in cuts:
                            z = [s%ell for s in sites if s//ell == j]
                            z = [ell-1-v if j%2 else v for v in z]
                            mirror = [2*ell-1-v for v in z]
                            test("one interval", max(z)-min(z)+1 == len(z) <= u)
                            test("reflected interval", min(mirror) >= ell and
                                 max(mirror)-min(mirror)+1 == len(mirror) <= u)
                            for off in (0, 1):
                                bases = [s%ell for s in sites if s//ell == j
                                         and (s%ell+off) in {p%ell for p in sites
                                                             if p//ell == j}]
                                child = [ell-1-b-off if j%2 else b for b in bases]
                                test("face cover", all(b in z and b+off in z
                                     and 2*ell-1-b-off in mirror
                                     and 2*ell-1-b in mirror for b in child))
                    test("mean splits", nsplit == u-1)
                # X is exactly the split-good set. For every possible
                # maximal trace-bad set the retained indicator sum is >= 1.
                X = {x for x,k in enumerate(counts) if ell*k <= 2*u*len(starts)}
                test("half offsets", 2*len(X) >= ell)
                for bad in combinations(range(ell), ell//4):
                    n = sum(x not in bad for x in X)
                    test("joint selection", n >= 1 and 4*n >= ell)
                for x in X:
                    k = counts[x]
                    test("child charge", 2*(k+len(starts))*ell
                         <= 2*(ell+2*u)*len(starts))


def weights():
    for i in range(1, 30):
        N = 32*3**i
        for factor in (3, 9):
            for a in [1,2,3,16,N//2,N]+[32*3**k for k in range(i)]:
                d, cost, prev, accum, whole = N, Q(1), None, Q(0), False
                while d % (2*factor) == 0:
                    ell = d//(2*factor)
                    test("decrease", prev is None or prev >= 3*ell)
                    if a > ell:
                        whole = True
                        cost *= factor
                    else:
                        test("no reentry", not whole)
                        cost *= 1+Q(2*a, ell)
                        accum += Q(a, ell)
                        test("sum bound", accum <= Q(3,2))
                    prev = ell
                    d //= factor
                    test("product", cost <= 21*18*(1+Q(a,d)))


def stages():
    # Test the expanded sum at all 16 extreme points of the lengths.
    # Use L0^2 = 32N or (32/3)N and integer upper bounds on logs.
    for i in range(2, 21):
        N = 32*3**i
        L0 = 32*3**(i//2)
        for end in range(i//2+1):
            Lmin = 32*3**end
            L = [Lmin*3**j for j in range(i//2-end+1)]
            test("scale", L[-1] == L0)
            t = 1+end
            T = [t+2*j for j in range(len(L))]
            test("terminal", T[0]**2 <= Lmin)
            test("last term", sum(Q(h*h,n) for h,n in zip(T,L)) <= 4)
            for x,y,z,v in product((1,N), repeat=4):
                total = sum(Q((n+v)*(n*n+x)*(n*n+y)*(n*n+z)*h*h,n)
                            for n,h in zip(L,T))
                h = T[-1]
                test("stage budget", total <= 100000*(
                    N**3*h**3+v*N*N*L0*h*h+x*y*z*v))


if __name__ == "__main__":
    intervals()
    weights()
    stages()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
