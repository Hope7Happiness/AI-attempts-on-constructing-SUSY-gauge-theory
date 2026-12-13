"""Exact finite tests of the susceptibility and mixed covariance estimates."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def fixed_counts():
    # One paired spectral factor at each site. Average the translated mask.
    rng = Random(7531)
    for n in range(3, 10):
        for _ in range(4):
            weights = [rng.randint(0, 5) for j in range(n)]
            by_degree = {}
            for selected in product((0, 1), repeat=n):
                p = 1
                for w, a in zip(weights, selected):
                    p *= (5-w) if a else w
                if p:
                    by_degree.setdefault(sum(selected), []).append((selected, p))
            for j, rows in by_degree.items():
                mass = sum(p for _, p in rows)
                singles = [sum(v[i]*p for v, p in rows) for i in range(n)]
                check(sum(singles) == j*mass)
                for cut in range(1, n+1):
                    total = 0
                    for shift in range(n):
                        labels = [(shift+i) % n for i in range(cut)]
                        a = sum(p*sum(2*v[i] for i in labels) for v, p in rows)
                        check(a == 2*sum(singles[i] for i in labels))
                        total += a
                    check(total == 2*j*cut*mass)
                    check(F(total, n*mass) <= min(2*cut, F(2*j*cut, n)))


def variables(weights, y, t):
    h = [(a, b, w*y**a*t**(a+b)) for (a, b), w in weights.items()]
    z = sum(x for a, b, x in h)

    def moment(i, j):
        return F(sum(a**i*b**j*x for a, b, x in h), z)

    a, b = moment(1, 0), moment(0, 1)
    va = moment(2, 0)-a*a
    vb = moment(0, 2)-b*b
    cov = moment(1, 1)-a*b
    return z, a, b, va, vb, cov


def rays():
    rng = Random(595)
    for rank in (2, 4, 6):
        for _ in range(16):
            copies = [{(a, b): rng.randint(0, 9)+1
                       for a in range(rank+1) for b in range(9) if not (a+b) % 2}
                      for i in range(3)]
            h = {k: sum(c[k] for c in copies) for k in copies[0]}
            for y, v in product((F(1), F(3, 2), F(4)), range(1, 6)):
                t = F(v, 5)/y
                z, a, b, va, vb, cov = variables(h, y, t)
                z0, a0, *_ = variables(h, F(1), t)
                check(z0 <= z <= z0*y**rank)
                check(a <= y**rank*a0)
                check(a0 <= a)
                check(va <= rank*a)
                vs = va+vb+2*cov
                check((va+cov)**2 <= va*vs)
                primed = [(i, j, w*y**i*t**(i+j)*(i+j)) for (i, j), w in h.items()]
                dz = sum(x for i, j, x in primed)
                check(dz/z == a+b)
                check(sum((i+j)*x for i, j, x in primed)/z-(dz/z)**2 == vs)
                check(sum(i*x for i, j, x in primed)/z-a*dz/z == va+cov)
                dz2 = sum(w*y**i*t**(i+j)*j for (i, j), w in h.items())
                check(sum(w*y**i*t**(i+j)*i*j for (i, j), w in h.items())/z
                      - a*dz2/z == cov)
                rows = [variables(c, y, t) for c in copies]
                gva = sum(p*(x-a)**2 for p, x, *_ in rows)/z
                gvs = sum(p*(x+f-a-b)**2 for p, x, f, *_ in rows)/z
                gc = sum(p*(x-a)*(f-b) for p, x, f, *_ in rows)/z
                check(0 <= gva <= va)
                check(0 <= gvs <= vs)
                check((gc+gva)**2 <= va*vs)
                check(cov == gc+sum(p*w for p, x, f, u, v0, w in rows)/z)
                check(variables(h, y, t*2)[0] <= variables(h, F(1), F(2))[0])
                for d in (rank, rank//2):
                    # Logarithmic derivative of the primitive at y.
                    primitive = (y**d-1)/d
                    check(d*primitive+1 == y**d)
                    check(d*y**(d-1)*y/d == y**d)


if __name__ == "__main__":
    fixed_counts()
    rays()
    print("Overlap susceptibility gain:", count, "exact assertions")
