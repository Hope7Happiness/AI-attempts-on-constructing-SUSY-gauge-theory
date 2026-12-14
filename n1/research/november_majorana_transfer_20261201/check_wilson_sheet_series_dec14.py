"""Finite integer and rational checks of the full Wilson sheet series.

OpenAI Codex GPT-6 /root under Li Botao, #270.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import factorial, prod


def check(ok):
    if not ok:
        raise AssertionError
    global count
    count += 1


def masks():
    # Actual random edge and color spaces on periodic cycles.
    for n,r in [(4,1),(4,2),(5,2),(6,3)]:
        coefficients = Counter()
        squared = 0
        weights = [[(-1)**(x+i)*(x+2*i+1) for x in range(n)] for i in range(r)]
        for bits in product(range(2),repeat=n):
            sinks = [x for x in range(n) if bits[x-1] and not bits[x]]
            for colors in product(range(r), repeat=len(sinks)):
                lists = [[x for x,c in zip(sinks,colors) if c==i] for i in range(r)]
                # Colors at nonsinks never enter the profile restrictions.
                times = r**(n-len(sinks))
                for key in product(*lists):
                    coefficients[key] += times
                squared += times*prod(sum(w[x]**2 for x in sites)
                                      for w,sites in zip(weights,lists))
        total = (2*r)**n
        true_square = signed = average = 0
        for key in product(range(n),repeat=r):
            allowed = all((x-y)%n not in (0,1,n-1) for x,y in combinations(key,2))
            check(coefficients[key]*(4*r)**r == total*allowed)
            p = prod(w[x] for w,x in zip(weights,key))
            signed += p*allowed
            average += p*coefficients[key]
            true_square += p*p*allowed
        check(squared*(4*r)**r == true_square*total)
        check(average*(4*r)**r == signed*total)
        check(true_square <= prod(sum(z*z for z in w) for w in weights))


def matching():
    for n in (5,6,7):
        for counts in product(range(3),repeat=n):
            d = [sum(counts[(t+j)%n] for j in range(-2,3)) for t in range(n)]
            check(sum(d)==5*sum(counts))
            check(prod(b**a for a,b in zip(counts,d))
                  <= 5**sum(counts)*prod(a**a for a in counts))
            check(prod(a**a for a in counts)
                  <= 3**sum(counts)*prod(factorial(a) for a in counts))
    # Full labeled graphs and witnesses for the maximal matching count.
    for k in range(2,6):
        pairs = list(combinations(range(k),2))
        for selected in product(range(2),repeat=len(pairs)):
            edges = [pair for pair,flag in zip(pairs,selected) if flag]
            m = []
            used = set()
            for i,j in edges:
                if i not in used and j not in used:
                    m.append((i,j))
                    used.update((i,j))
            check(all(i in used or j in used for i,j in edges))
            for i in range(k):
                if i not in used and any(i in e for e in edges):
                    check(any(i in e and used.intersection(e) for e in edges))
            l,r = [tuple(e[j] for e in m) for j in (0,1)]
            def joins(i,j):
                return tuple(sorted((i,j))) in edges
            ways = sum(all(joins(i,j) for i,j in zip(l,q)) for q in permutations(r))
            check(ways**2 <= prod(sum(joins(i,j) for j in r) for i in l)
                  *prod(sum(joins(i,j) for i in l) for j in r))


def electric():
    for r in range(1,7):
        for b in (4,7):
            for energies in product((0,1,b,3*b,7*b),repeat=r):
                check(prod(b+e for e in energies)*r**r <= (r*b+sum(energies))**r)
            shells = [(j+2)*F(1,2)**(j*b) for j in range(3,11)]
            check(sum(x**r for x in shells) <= sum(shells)**r)
    # Expand the positive scalar majorants on disjoint supports.
    for r in range(1,10):
        radii = [F((i+1)**2,7) for i in range(2*r)]
        sets = [range(2*i,2*i+2) for i in range(r)]
        lhs = prod(sum(radii[e]*(e+1) for e in a) for a in sets)
        rhs = F(0)
        for term in product(*sets):
            check(len(set(term))==len(term))
            rhs += prod(radii[e]*(e+1) for e in term)
        check(lhs==rhs)


def times():
    for n in (2,3,4,5,6):
        for k in range(2,7):
            counts = Counter(tuple(sorted(t)) for t in product(range(n),repeat=k))
            for t,actual in counts.items():
                gaps = [b-a for a,b in zip(t,t[1:])] + [n+t[0]-t[-1]]
                crowded = Counter(x for i,x in enumerate(t)
                                  if min(gaps[i-1],gaps[i])<=2)
                cost = prod(factorial(x) for x in crowded.values())
                check(cost*actual == factorial(k))
                for i,gap in enumerate(gaps):
                    if gap==max(gaps):
                        order = t[i+1:]+t[:i+1]
                        check(len(set(t))==1 or order[0]!=order[-1])
                for m in crowded.values():
                    for c in range(m+1):
                        check(factorial(c)*factorial(m-c)<=factorial(m))


if __name__ == "__main__":
    count = 0
    masks()
    matching()
    electric()
    times()
    print(f"Wilson sheet series: {count:,} exact checks passed")
