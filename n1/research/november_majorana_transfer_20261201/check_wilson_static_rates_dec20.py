"""Exact finite parity bookkeeping and the spin cost of splitting an impurity."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

count = Counter()


def check(tag, ok):
    if not ok:
        raise AssertionError(tag)
    count[tag] += 1


def casimir(k):
    return Q(k*(k+2),4)


def mult(s):
    return prod(v+1 for v in s)


def energy(s):
    # A positive test trace, with some events absent.
    return sum((1+i)*(x+1)**2 for i,x in enumerate(s)) % 47


def relabels():
    ext = list(product(range(0,8,2), repeat=3))
    for n in range(2,11,2):
        odd = (1,)*n+(0,)
        for k in range(0,n+1,2):
            coal = (0,)*n+(k,)
            split = (2,)*(k//2)+(0,)*(n+1-k//2)
            for x,y in ((coal,odd),(odd,coal),(coal,split)):
                images = set()
                for v in ext:
                    src,dst = x+v, y+v
                    check("preserve outside", src[n+1:] == dst[n+1:])
                    check("fixed parity change", all((a+b)%2 == 0
                            for a,b in zip(src[n+1:],dst[n+1:])))
                    check("two weights", mult(dst)*mult(x) == mult(src)*mult(y))
                    images.add(dst)
                check("one preimage", len(images)==len(ext))
                for a in (lambda s:1,mult):
                    z = sum(a(x+v)*energy(x+v) for v in ext)
                    h = sum(a(y+v)*energy(y+v) for v in ext)
                    c = Q(a(x),a(y))
                    mean = sum(Q(a(x+v)*energy(x+v),z)*Q(energy(y+v),energy(x+v))
                               for v in ext if energy(x+v))
                    check("conditional ratio", mean <= c*Q(h,z))
                    for t in (1,2,4,8,16):
                        mass = sum(a(x+v)*energy(x+v) for v in ext
                                   if energy(y+v)*z>t*c*h*energy(x+v))
                        check("selection", Q(mass,z)<=Q(1,t))


def spin():
    for j in range(1,21):
        k = 2*j
        check("maximal spin", casimir(k) == 2*j+2*(j*(j-1)//2))
        check("linear bound", 4*j == 2*k)
        for a in range(1,21):
            g = Q(a,37)
            for b in range(a+1):
                off = Q(b,37)
                full = 2*g*casimir(k)
                out = 4*g*j+4*off*(j*(j-1)//2)
                check("split cost", full-out == 2*j*(j-1)*(g-off))
                check("limit at zero", off or out == 2*k*g)
    for r in range(1,11):
        for a in range(1,r+1):
            g,off = Q(r,47),Q(a,47)
            R = 2*(g-off)
            singlet = 4*g*casimir(1)+2*off*(casimir(0)-2*casimir(1))
            triplet = 4*g*casimir(1)+2*off*(casimir(2)-2*casimir(1))
            for j in range(24):
                w = -Q(j,23)
                rate = max(-singlet,w+4*g-triplet)
                check("two-site rate", rate == max(-3*R/2,w+R/2))
                check("strict gap", R/2-rate == min(2*R,-w))


if __name__ == "__main__":
    relabels()
    spin()
    print(dict(count))
    print("PASS", sum(count.values()))
