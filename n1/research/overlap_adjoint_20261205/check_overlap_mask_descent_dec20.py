"""Normalized thermal tori with unequal masks, issue #305.
Li Botao, operator. OpenAI Codex GPT-6 /root. Finite rational checks.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

hits = Counter()


def test(name, value):
    if not value:
        raise AssertionError(name)
    hits[name] += 1


def descent():
    # Extremal choices for the four inequalities on logarithms in (3).
    for E, J, e, q in product((0,3,17), (-71,-8,0,14), (0,1,3), range(2,19,2)):
        children = [J+(i*i+e*i) % 7 for i in range(q)]
        parent_top = E+sum(children)
        parent_bottom = q*J-E
        child_top = [2*j-E for j in children]
        child_bottom = 2*J+E
        log_ratio = sum(Q(v-child_bottom,2) for v in child_top)
        test("extremal cost", parent_top-parent_bottom-log_ratio == (q+2)*E)
        test("new mass cost once", parent_top-parent_bottom+e
             <= log_ratio+(q+2)*E+e)
        for x in (-E,0,E):
            for y in (-E,0,E):
                test("two volumes", abs(q*J+x-Q(q,2)*(2*J+y))
                     <= (1+Q(q,2))*E)


def cuts():
    # Check every orientation on links of a periodic coordinate.
    for axis, ell, q in product(range(4), (2,3,7,11), (2,4,6,18)):
        d = q*ell
        periods = [8,12,16,24]
        periods[axis] = d
        B = prod(periods)//d
        test("volume", Q(q,2)*2*ell*B == prod(periods))
        signs = (1,1,1,-1)
        for new_count in (q,2):
            spin = [1]*(new_count*ell)
            spin[-1] = signs[axis]
            test("child spin", prod(spin) == (-1 if axis == 3 else 1))
            # Only the self double in the spatial trace has the extra minus.
            test("auxiliary signs", prod(spin)*(-1) == (-1 if axis != 3 else 1))
        for offset in range(ell):
            original = 0
            skipped = 0
            images = [set() for _ in range(q)]
            for plane in combinations(range(4),2):
                transverse = axis in plane
                for t in range(d):
                    if (t**2+5*plane[0]+9*plane[1]+2*axis+offset) % 7 >= 4:
                        continue
                    original += 1
                    j,h = divmod((t-offset) % d,ell)
                    if transverse and h == ell-1:
                        skipped += 1
                        continue
                    k = ell-1-h-transverse if j%2 else h
                    twin = 2*ell-1-k-transverse
                    for u in (k,twin):
                        test("orientation", u // ell == (u+transverse) // ell)
                        test("within child", 0 <= u < 2*ell)
                        images[j].add((plane,u))
                    back = ell-1-k-transverse if j%2 else k
                    test("pullback", (j*ell+back+offset) % d == t)
            out = sum(map(len,images))
            test("mask measure", out == 2*(original-skipped))
            test("empty descendants", original or not out)
            test("active weight", Q(sum(bool(col) for col in images),2)
                 <= min(Q(q,2),original))


def inverse_order():
    # Direct algebra on nonsymmetric choices of W,L. No commutation.
    import sympy as s
    I = s.eye(2)
    for i,j,k in product(range(1,4),range(1,4),range(1,5)):
        T = s.Matrix([[i,1],[0,j]])/6
        R = s.Matrix([[k,1],[1,-2]])+s.I*T*T.T
        L = s.Matrix([[1,j],[j,k]])-s.I*I
        M = R+T*L*T.T
        if not M.det():
            continue
        W = T.T*R.inv()*T
        test("joined inverse", ((I+W*L)*(I-T.T*M.inv()*T*L)-I).applyfunc(
             s.simplify) == s.zeros(2))
        test("normalization", s.simplify(M.det()-R.det()*(I+W*L).det()) == 0)


if __name__ == "__main__":
    descent()
    cuts()
    inverse_order()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
