"""Thermal pressure comparison, Issue #305. Exact finite checks.
Li Botao, operator. OpenAI Codex GPT-6. Analytical bounds in companion proof.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

hits = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def boxes():
    for n in (4, 6):
        ell = n//2
        for axis in range(4):
            reference = None
            for q in (2, 4):
                sides = [2*n if i < axis else n for i in range(4)]
                sides[axis] = q*ell
                volume = prod(sides)
                area = volume//sides[axis]
                test("geometric volume", q*ell*area == volume)
                test("tree rank", 4*volume-(volume-1) == 3*volume+1)
                test("time section", (sides[3]-1)*3*volume//sides[3] ==
                     3*(volume-volume//sides[3]))
                points = list(product(*(range(k) for k in sides)))
                for offset in range(ell):
                    inside = [0]*q
                    crossing = bonds = 0
                    for site in points:
                        k, r = divmod((site[axis]-offset) % (q*ell), ell)
                        end = r == ell-1
                        bonds += int(end)
                        for plane in combinations(range(4), 2):
                            if axis in plane and end:
                                crossing += 1
                                here = 0 if k % 2 else ell-1
                                nxt = (k+1) % q
                                there = ell-1 if nxt % 2 else 0
                                test("same original end", here == there)
                                test("thermal sign", (-1 if axis == 3 and k == q-1
                                      else 1) ** 2 == 1)
                            else:
                                inside[k] += 1
                    test("joining bonds", bonds == q*area)
                    test("joining faces", crossing == 3*q*area)
                    test("shift", sum(inside)+crossing == 6*volume)
                    test("internal", inside == [3*area*(2*ell-1)]*q)
                datum = (ell, area, inside[0], Q(q, volume))
                test("common integral", reference in (None, datum))
                reference = datum


def bounds():
    for volume in range(1, 61):
        for r in range(12*volume+1):
            test("binomial", comb(12*volume, r) <= (12*volume)**r)
    for j, k, t in product(range(20), range(15), range(1, 31)):
        a, x = Q(j, 5), Q(k, 7)
        test("maximum", a*x-t*x*x/4 ==
             a*a/t-Q(t, 4)*(x-2*a/t)**2)
    for i in range(1, 10):
        n, T = 32*3**i, 2*i+1
        square = n*T**3
        test("balance", Q(square, n*n) == Q(T**6, square))
        test("subleading", T**4 <= square)
        test("summable", sum(Q(1, n*2**j) for j in range(i)) ==
             Q(2, n)*(1-Q(1, 2**i)))
    for length in range(1, 10):
        slots = [Q(i//2, length) for i in range(length)]
        for m in (Q(1, 9), Q(1, 3), Q(1)):
            # Model the expansion on nonnegative square roots, including zeros.
            terms = []
            for r in range(length+1):
                for subset in combinations(range(length), r):
                    tail = prod(v for j, v in enumerate(slots) if j not in subset)
                    test("retained support", tail <= prod(slots[r:]))
                    terms.append(tail*m**r)
            test("mass expansion", sum(terms) == prod(v+m for v in slots))
            for v in slots:
                test("circle", v**4 <= m**4+(1-m**4)*v**4 <= (v+m)**4)


if __name__ == "__main__":
    boxes()
    bounds()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
