"""Rational transfer checks with noncommuting adjoint rotations on simple paths."""
from collections import Counter
from itertools import product
from sympy import Matrix, Rational, diag, eye, kronecker_product, trace, zeros

counts = Counter()


def check(key, flag):
    if not flag:
        raise AssertionError(key)
    counts[key] += 1


def tensor(items):
    return items[0] if len(items) == 1 else kronecker_product(*items)


def rotation(axis, a, b, d):
    m = eye(3)
    i, j = (axis+1) % 3, (axis+2) % 3
    m[i, i] = m[j, j] = Rational(a, d)
    m[i, j] = Rational(b, d)
    m[j, i] = -m[i, j]
    return m


def test(length):
    indices = list(product(range(3), repeat=2))
    identity = eye(2**length)
    flip = Matrix([[0, 1], [1, 0]])
    factors = []
    for k in range(length):
        f = tensor([flip if j == k else eye(2) for j in range(length)])
        a = rotation(k, 3, 4, 5)
        b = rotation((k+1) % 3, 5, 12, 13)
        check("adjoint rotations", a.T*a == b.T*b == eye(3) and a*b != b*a)
        factors.append({(i, j): (a[i, j]+b[i, j])*identity/2 +
                        (a[i, j]-b[i, j])*f/2 for i, j in indices})
    ordinary = {(i, j): int(i == j)*identity for i, j in indices}
    for e in factors:
        ordinary = {(i, j): sum((ordinary[i, k]*e[k, j] for k in range(3)), 0*identity)
                    for i, j in indices}
    p = 2**length
    wave = Matrix([(-1)**i*(i+1) for i in range(p)])
    density = wave*wave.T/(wave.T*wave)[0]
    check("off diagonal", density[0, -1] != 0 and trace(density) == 1)
    for z in (1, 4):
        local = [diag(1, Rational(z+k, z+k+1)) for k in range(length)]
        root = tensor(local)
        inv = root.inv()
        w = {key: root*x*inv for key, x in ordinary.items()}
        v = {key: inv*x*root for key, x in ordinary.items()}
        for key in indices:
            check("adjoint", v[key] == w[key].T)
        unit = sum((v[key].T*w[key] for key in indices), zeros(p))
        check("cross identity", unit == 3*identity)
        full = sum((x.T*x for x in [*w.values(), *v.values()]), zeros(p))
        delta = sum(((w[i]-v[i]).T*(w[i]-v[i]) for i in indices), zeros(p))
        check("full cost", full - 6*identity == delta)
        local_w = [{key: root*x*inv for key, x in e.items()} for e in factors]
        # Contract the two color lines after local ordering changes.
        expected = sum((x*x.T for x in w.values()), zeros(p))
        normal = sum((x.T*x for x in w.values()), zeros(p))
        total = zeros(p)
        for flags in product((0, 1), repeat=length):
            acc = {(i, i): identity for i in range(3)}
            for e, comm in zip(local_w, flags):
                new = {key: zeros(p) for key in indices}
                for (i, j), x in acc.items():
                    for a, b in indices:
                        left, right = e[i, a], e[j, b].T
                        term = left*right-right*left if comm else right*left
                        new[a, b] += x*term
                acc = new
            ordered = sum((acc[i, i] for i in range(3)), zeros(p))
            if not any(flags):
                check("reversed lines", ordered == normal)
            total += ordered
        check("all commutator subsets", total == expected)
        for t in range(length+2):
            d = diag(*(int(i.bit_count() <= t) for i in range(p)))
            mixed = sum((v[i].T*d*w[i] for i in indices), zeros(p))
            left = sum((x.T*d*x for x in [*w.values(), *v.values()]), zeros(p))
            square = sum(((w[i]-v[i]).T*d*(w[i]-v[i]) for i in indices), zeros(p))
            check("projected square", left-mixed-mixed.T == square)
            check("thermal Cauchy", trace(density*left) >= 2*trace(density*mixed))


def cuts():
    for length in range(1, 22):
        for beta in (10*length, 32*length, 128*length):
            for a, b, c in product(range(-4, 5), repeat=3):
                src, mid, dst = (beta+length*i for i in (a, b, c))
                if abs(mid-src) > 2*length or abs(dst-mid) > 2*length:
                    continue
                if mid > beta:
                    check("discarded support", min(src, dst) > beta-6*length)
                else:
                    check("kept support", max(src, dst) <= 2*beta)
                if src <= beta-2*length:
                    check("exact interior", mid <= beta)
                if src > beta+2*length:
                    check("exact exterior", mid > beta)


if __name__ == "__main__":
    for length in (1, 2, 3):
        test(length)
    cuts()
    print(dict(counts))
    print("PASS", sum(counts.values()))
