"""Finite exact diagnostics of Wilson parity and all-order pairing, #270.

OpenAI Codex GPT-6 /root under Li Botao.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod

counts = Counter()


def check(s, ok):
    if not ok:
        raise AssertionError(s)
    counts[s] += 1


def matchings(labels):
    if not labels:
        yield ()
        return
    for j in range(1,len(labels)):
        for tail in matchings(labels[1:j]+labels[j+1:]):
            yield ((labels[0],labels[j]),)+tail


def edges(t, pairs):
    return tuple(sorted(tuple(sorted((t[i],t[j]))) for i,j in pairs))


def orbits():
    for h in range(1,5):
        k = 2*h
        configurations = list(matchings(tuple(range(k))))
        check("pair count", len(configurations)*2**h*factorial(h)==factorial(k))
        for n in range(2,9 if k<8 else 6):
            for t in combinations_with_replacement(range(n),k):
                occurs = Counter(edges(t,M) for M in configurations)
                num = prod(factorial(d) for d in Counter(t).values())
                for sign in (0,1):
                    pattern = edges(t, [(i,(i+1)%k) for i in range(sign,k,2)])
                    c = Counter(pattern)
                    check("external", all(v <= 2 for (i,j),v in c.items() if i!=j))
                    den = prod(factorial(x)*(2**x if i==j else 1)
                               for (i,j),x in c.items())
                    check("orbit", occurs[pattern]*den == num)
                    check("labels", (occurs[pattern]*2**h)**2 >= num)


def blanks():
    for n,k in [(5,6),(9,6),(10,4),(13,4),(27,2),(31,2)]:
        for t in combinations_with_replacement(range(n),k):
            gaps = [u-v for v,u in zip(t,t[1:]+(t[0]+n,))]
            lengths = [max(0,d-3) for d in gaps]
            marked = {(u+j)%n for u in t for j in (-1,0,1)}
            check("union", sum(lengths) == n-len(marked))
            for sign in (0,1):
                paid = sum(lengths[sign::2])
                distance = sum(min(d,n-d) for d in gaps[sign::2])
                check("shift", paid+3*(k//2) >= distance)
                # Direct motion across odd rows, sign set before the first row.
                parity = sign
                total = 0
                for u in range(n):
                    parity ^= t.count(u) % 2
                    if u not in marked:
                        total += parity
                check("runs", parity == sign and total == paid)


def traces():
    for n in range(4,21):
        # Diagonal positive even transfer, one even and two odd vectors.
        for top in (4,7,11):
            z = top**n+2**n+1
            p = F(2**n+1,z)
            for l in range(1,n+1):
                check("parity", p**l <= F(3,top)**(l*n))
                if n%l==0:
                    # Direct integer Schatten powers of odd block T^l.
                    singular = (1, 2**l, 0)
                    check("Schatten", F(sum(x**(n//l) for x in singular), z)**l == p**l)
                # Direct trace with two odd swaps interchanging 0 with i.
                for i in (1,2):
                    trace = F(top**l*i**(n-l)+top**(n-l)*i**l,z)
                    check("odd swaps", trace <= F(3,top)**l+F(3,top)**(n-l))
    for n in range(2,24):
        for b in (F(1,2),F(3,4),F(8,9),F(1)):
            q = min(F(1),F(2,n)/(1-b)) if b<1 else F(1)
            for L in range(n//2+2):
                row = [b**min(u,n-u) if min(u,n-u)>=L else F(0) for u in range(n)]
                check("row", sum(row) <= n*q*b**L)
                f = [1+(i*i+L)%5 for i in range(n)]
                g = [2+((i+L)*7)%9 for i in range(n)]
                cost = sum(f[i]*g[j]*row[(i-j)%n] for i,j in product(range(n),repeat=2))
                check("pairing", cost**2 <= (n*q*b**L)**2*sum(x*x for x in f)*sum(x*x for x in g))


if __name__ == "__main__":
    orbits()
    blanks()
    traces()
    print(dict(counts))
    print("total", sum(counts.values()))
