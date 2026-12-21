"""Physical time-slot contraction, coherent pieces, and weighted cuts."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from sympy import I, Matrix, diag, eye, kronecker_product as kron, Rational as R

counts = Counter()


def check(label, assertion):
    if not assertion:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


def slots():
    # Path 1 goes from t=3 through 0 to 1, path 2 from 0 to 2.
    # Across t=0 to t=1 the temporal slot order is deliberately exchanged.
    one = eye(2)
    sx, sy, sz = Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), diag(1,-1)
    mats = [(3*one+4*I*s)/5 for s in (sx,sy,sz)]
    swap = Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
    for a,b,c in product(mats,repeat=3):
        for i,j in product(range(2),repeat=2):
            v,w = one[:,i],one[:,j]
            direct = ((w.H*c*a*b*a*c*v)[0]*(v.H*b.H*c.H*a.H*b.H*a*w)[0]).expand()
            start = c*v
            t0 = swap*kron(b,b.H*a*w)
            t1 = kron(w.H*c,one)*swap
            finish = v.H*b.H
            # Contraction from the first input column to the last output row.
            actual = (finish*c.H*t1*kron(a.H,a)*t0*a*start)[0].expand()
            check("ordered slots", actual == direct)
            check("partial isometries", (t0.H*t0).expand() == one and
                  (t1*t1.H).expand() == one)
            check("cyclic trace", (start*finish*c.H*t1*kron(a.H,a)*t0*a).trace().expand()
                  == direct)
    for v in [one[:,0],one[:,1]]:
        for s in mats:
            x = (s*v).expand()
            p = x*x.H
            d = s*diag(R(1,2),2)*s.H if v[0] else s*diag(2,R(1,2))*s.H
            for k in range(1,11):
                for length in (1,2,5,13):
                    y = (p*d**length*s).expand()
                    check("coherent weight", (y[0,0]**k -
                          (p*s)[0,0]**k/R(2)**(k*length)).expand() == 0)


def occupied():
    for n in range(2,9):
        for m in range(1<<n):
            for r in range(1<<n):
                q = m.bit_count()
                s = r.bit_count()
                prev = ((r>>1)|((r&1)<<(n-1)))
                count = (m|r).bit_count() + (m|prev).bit_count()
                direct = sum(bool((m>>t)&1 or (r>>u)&1)
                             for t in range(n) for u in (t,(t+1)%n))
                check("cyclic halves", direct == count <= 2*min(n,q+s))
                check("inactive", bool(count) == bool(q+s))


def weights():
    rng = Random(27021)
    c, kappa = Q(1,128), Q(1,4096)
    c1 = min(c/14,kappa/168)
    for _ in range(1800):
        n = rng.randrange(2,32)
        tau, total = [0]*n,0
        directions = [[0,0,0] for _ in range(n)]
        for j in range(rng.randrange(22)):
            length = rng.randrange(1,n)
            piece = rng.randint((length+13)//14,length)
            k = rng.randint(1,80)
            total += k*length
            t,axis = rng.randrange(n),rng.randrange(4)
            if axis == 3:
                for i in range(piece):
                    tau[(i+t)%n] += k
            else:
                directions[t][axis] += k*piece
        time = sum(tau)
        spatial = sum(map(max,directions))
        q = sum(t>0 for t in tau)
        s = sum(max(row)>0 for row in directions)
        check("occupancy", q+s <= total)
        check("long piece", total <= 14*time + 42*spatial)
        for cost in (Q(0),c1/4,c1/2):
            real = cost*q - 4*c*time
            shifted = cost*min(n,q+s) + 2*c*time - kappa*spatial/2
            check("geometric mean", (real+shifted)/2 <= -c1*total/2)
    for dims in product(range(7), repeat=4):
        check("rotation", 4*max(dims) >= sum(dims))


if __name__ == "__main__":
    slots()
    occupied()
    weights()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
