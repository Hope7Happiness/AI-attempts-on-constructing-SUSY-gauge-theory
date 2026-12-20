"""Thermal parity tables with general exterior odd sites and spectator charges."""
from collections import Counter
from itertools import product, combinations
from math import prod
from fractions import Fraction as Q
from sympy import Matrix, eye, I, kronecker_product as kron, zeros

counts = Counter()


def check(tag, ok):
    if not ok:
        raise AssertionError(tag)
    counts[tag] += 1


def parities(labels):
    return tuple(i for i,x in enumerate(labels) if x%2)


def tables():
    for n in (2,4,6):
        odd = (1,)*n+(0,0,0)
        for j in range(n//2+1):
            rep = (0,)*n+(2,)*j+(0,)*(3-j)
            for first,last in ((rep,odd),(odd,rep)):
                seen = set()
                for out in product(range(6),repeat=4):
                    if sum(out)%2:
                        continue
                    x = first+out
                    y = last+out
                    check("exterior", parities(x[len(first):]) == parities(y[len(last):]))
                    check("parity change", set(parities(x))^set(parities(y))==set(range(n)))
                    check("dimension", prod(k+1 for k in x)*prod(k+1 for k in last)
                          == prod(k+1 for k in y)*prod(k+1 for k in first))
                    check("preimage", y not in seen)
                    seen.add(y)
        for x in range(n+3):
            for z in range(n,n+3):
                l = tuple(2*int(i==x) for i in range(n+3))
                r = tuple(2*int(i==z)+int(i<n) for i in range(n+3))
                check("move adjoint", not parities(l) and parities(r)==tuple(range(n)))


def singlet():
    # Keep the complete two-spin singlet and a spin-one spectator.
    sigma = [Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),Matrix.diag(1,-1)]
    s = Matrix([0,1,-1,0])
    triplet = Matrix([[1,0,0],[0,1,0],[0,1,0],[0,0,1]])
    iso = kron(s,triplet)
    casimir = zeros(16)
    couple = [zeros(16), zeros(16)]
    for a in sigma:
        j = [kron(*(a/2 if k==x else eye(2) for k in range(4))) for x in range(4)]
        ext = j[2]+j[3]
        casimir += (j[0]+j[1]+ext)**2
        for i in range(2):
            couple[i] += j[i]*ext
            check("zero cross mean", iso.H*j[i]*ext*iso==zeros(3))
    check("spin one", casimir*iso==2*iso)
    check("unequal links leave trial", (couple[0]+2*couple[1])*iso!=zeros(16,3))
    check("variational",iso.H*(couple[0]+2*couple[1])*iso==zeros(3))


def geometry():
    for s in range(1,25):
        d=s+3
        for n in range(2*d,10*d):
            positions = range(0,(n//d)*d,d)
            for a,b in combinations(positions,2):
                check("wrap", min(b-a,n-b+a)-2>s)
    for t in range(2,9):
        u = Q(1,t)
        for m in range(1,12):
            a = {0:Q(1)}
            for i in range(1,1<<m):
                a[i] = a[i&(i-1)]*u*Q(t+i.bit_count()%t,2*t)
            check("all orders", all(a[x]<=a[x^(1<<j)]*u
                 for x in a for j in range(m) if (x>>j)&1))
            # The factor changes with cardinality, so no product law is assumed.
            check("summed",sum(a.values())<=(1+u)**m)
            check("trace distance", 2*(1-1/sum(a.values()))<=2*((1+u)**m-1))


if __name__ == "__main__":
    tables()
    singlet()
    geometry()
    print(dict(counts))
    print("PASS",sum(counts.values()))
