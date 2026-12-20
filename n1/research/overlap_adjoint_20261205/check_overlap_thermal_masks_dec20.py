"""Exact tests of the Wilson signs and thermal masks for #305.
Li Botao, operator. OpenAI Codex GPT-6 /root. Analytic estimates in the note.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

import sympy as s

hits = Counter()


def test(key, condition):
    if not condition:
        raise AssertionError(key)
    hits[key] += 1


def matrices():
    eye = s.eye(2)
    gamma = s.diag(1, -1)
    # Two noncommuting real compressions of Hermitian involutions.
    rot = s.Matrix([[3, -4], [4, 3]]) / 5
    pair = ((rot, (3, -5), (4, 12), (5, 13)),
            (rot.T, (-7, 8), (24, 15), (25, 17)))
    for m in (0, s.Rational(1, 7), s.Rational(1, 2), 1):
        blocks, responses = [], []
        for u, k, f, d in pair:
            K = u*s.diag(*[s.Rational(x,y) for x,y in zip(k,d)])*u.T
            F = u*s.diag(*[s.Rational(x,y) for x,y in zip(f,d)])*u.T
            Z = K+s.I*F
            test("involution", K*K+F*F == eye and K*F == F*K)
            test("phase", (Z.H*Z).expand() == eye)
            a = (1+m)*gamma+(1-m)*K
            row = u*s.diag(*[s.sqrt((1-m)*s.Rational(x,y))
                              for x,y in zip(f,d)])
            sq = row*row.T
            test("two roots", sq == (1-m)*F)
            b = a+s.I*sq
            W = (row.T*b.inv()*row).applyfunc(s.simplify)
            test("response", (W-W.H+2*s.I*W.H*W).applyfunc(s.simplify)
                 == s.zeros(2))
            full = a.row_join(sq).col_join(sq.row_join(-a))
            test("double", s.simplify(full.det()-b.det()*b.H.det()) == 0)
            blocks.append((a,row,b))
            responses.append(W)
        (a,X,b),(c,Y,d) = blocks
        full = a.row_join(X*Y.T).col_join((Y*X.T).row_join(-c))
        ratio = (eye-s.I*(responses[0]+responses[1])).det()
        test("relative sign", s.simplify(full.det()-b.det()*d.det()*ratio) == 0)


def wedges():
    for n in range(1, 9):
        ps = [Q((5*i+1) % (n+1), n) for i in range(n)]
        probs = Counter()
        for flags in product((0,1), repeat=n):
            mass = prod(p if bit else 1-p for bit,p in zip(flags,ps))
            probs[sum(flags)] += mass
        mean = sum(k*p for k,p in probs.items())
        test("mass", sum(probs.values()) == 1)
        test("negative trace", mean == sum(ps))
        test("projection", sum(p for k,p in probs.items() if k <= 2*mean)
             >= Q(1, 2))
    for D in range(2, 26, 2):
        for k in range(D+1):
            for pairs in range(1, 10):
                parity = (pairs-1)*k*k+2*(pairs-1)*k*(D-k)
                parity += pairs*(D-k)+k
                test("thermal trace", parity % 2 == 0)
                test("periodic remnant", (parity-k) % 2 == k % 2)
                test("subset count", comb(D, k) <= D**k)


def faces():
    for q,ell in product(range(2,19,2), range(2,10)):
        n = ell*q
        for offset in range(ell):
            for crossing_axis in (False,True):
                mask = {(7*i*i+5) % n for i in range(n)}
                refs = [set() for _ in range(q)]
                dropped = 0
                for t in mask:
                    j,h = divmod((t-offset) % n, ell)
                    if crossing_axis and h == ell-1:
                        dropped += 1
                        continue
                    k = ell-1-h-int(crossing_axis) if j % 2 else h
                    refs[j].add(k)
                    test("oriented base", 0 <= k < ell-int(crossing_axis))
                test("no doubling at a join", sum(map(len,refs))+dropped
                     == len(mask))
                for ref in refs:
                    twin = ref | {2*ell-1-h-int(crossing_axis) for h in ref}
                    test("two copies", len(twin) == 2*len(ref))
                    test("child interiors", not crossing_axis or
                         not twin.intersection({ell-1,2*ell-1}))


def slots():
    for k in range(1,18):
        slots = [Q(i//2, k) for i in range(k)]
        for a,b in combinations([Q(0),Q(1,8),Q(1,5),Q(1,2),Q(1)], 2):
            x,y = ([m*m+(1-m*m)*v*v for v in slots] for m in (a,b))
            for r in range(k+1):
                test("fourth power", prod(x[r:])*b**(2*r) <= prod(y))
                test("aligned", x == sorted(x) and y == sorted(y))


if __name__ == "__main__":
    matrices()
    wedges()
    faces()
    slots()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
