"""Issue #305. Exact finite cases for translated massive cuts.
Li Botao, operator. OpenAI Codex GPT-6. Analytic estimates are in the note.
"""
from collections import Counter
from fractions import Fraction as Q

from sympy import I, Matrix, Rational, cancel, diag, eye, zeros


hits = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def clean(x):
    return x.applyfunc(cancel)


def compare(label, x, y):
    for entry in x - y:
        test(label, cancel(entry) == 0)


def algebra():
    wrong = empty = singular = 0
    for n in (2, 3, 4):
        gamma = diag(*[(-1)**k for k in range(n)])
        for seed in range(4):
            v = Matrix([k+seed+1+I*(k-seed) for k in range(n)])
            sign = eye(n)-2*v*v.H/(v.H*v)[0]
            compare("involution", sign*sign, eye(n))
            c = Matrix(n, n, lambda j, k: Rational((j+k+seed) % 3-1, 16)
                       + I*Rational(j-k, 16))
            for root in (Rational(0), Rational(1, 2), Rational(4, 5)):
                m = 1-root**2
                full = (1+m)*gamma + (1-m)*sign
                t = root*diag(*[Rational((seed+j) % 3, 4) for j in range(n)])
                f = t*t.H
                singular += int(f.rank() < n)
                empty += int(f.rank() == 0)
                for herm in (c, diag(*c.diagonal())):
                    # Generic complex dissipative block with the actual real update.
                    a = full-t*herm*t.H
                    b, ell = a+I*f, herm-I*eye(n)
                    compare("join", b+t*ell*t.H, full)
                    w = clean(t.H*b.inv()*t)
                    compare("dissipation", w-w.H, -2*I*w.H*w)
                    compare("unitary", clean((eye(n)-2*I*w).H*(eye(n)-2*I*w)),
                            eye(n))
                    rel = eye(n)+w*ell
                    invpart = clean(t.H*full.inv()*t)
                    compare("ordered inverse", rel*(eye(n)-invpart*ell), eye(n))
                    wrong += int(clean(rel*(eye(n)-ell*invpart)) != eye(n))
                    test("determinant", cancel(full.det()-b.det()*rel.det()) == 0)
                    doubled = a.row_join(f).col_join(f.row_join(-a))
                    test("double", cancel(doubled.det()-(-1)**n*b.det()*b.H.det())
                         == 0)
                    d = gamma*full/2
                    test("half factor", cancel(d.det()-gamma.det()*full.det()/2**n)
                         == 0)
                    u = eye(n)[:, ::-1]
                    reverse = clean(u*t.H*(-a+I*f).inv()*t*u.H)
                    compare("reversal", reverse, -u*w.H*u.H)
    test("noncommuting", wrong > 0)
    test("empty", empty > 0)
    test("singular", singular > empty)


def offsets():
    for ell in (40, 45, 54, 60, 81, 120):
        for q in (2, 3, 4):
            n = ell*q
            for d in (1, ell//20):
                counts = [Counter(), Counter()]
                for j in range((ell+2)//3, 2*ell//3+1):
                    for x in range(ell):
                        for y in range(x, n, ell):
                            cells = [(y+d, j-d), (y+j, ell-d-j)]
                            test("trim", sum(k for _, k in cells)+2*d == ell)
                            for side, (p, k) in enumerate(cells):
                                test("length", ell <= 5*k <= 4*ell)
                                center = (p+k//2) % n
                                test("start", (center-k//2-p) % n == 0)
                                counts[side][center, k] += 1
                for stat in counts:
                    test("unique center per length", max(stat.values()) == 1)
                    test("two denominators", 4*len(stat) >= ell*n)
                for shift in range(ell):
                    slots = [(y+k) % n for y in range(shift, n, ell)
                             for k in range(ell)]
                    test("partition", sorted(slots) == list(range(n)))


def integrated_counts():
    for n in range(1, 41):
        for k in range(1, 24):
            singular = [Q((j*j+3*k*j+n) % (k+1), k) for j in range(n)]
            total = sum(Q(sum(s > Q(i, k) for s in singular), k)
                        for i in range(k))
            test("strict layer integral", total == sum(singular))
            test("trace", total <= n)
    for n in range(1, 90):
        test("dyadic first moment", sum(Q(j+1, 2**(j+1)) for j in range(n))
             == 2-Q(n+2, 2**n))


if __name__ == "__main__":
    algebra()
    offsets()
    integrated_counts()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
