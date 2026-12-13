"""Two-copy absolute overlap bounds, entirely in rational arithmetic."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def law(weights):
    z = sum(weights.values())
    return {key: val/z for key, val in weights.items()}


def stats(p):
    ea = sum(a*q for (a, b), q in p.items())
    eb = sum(b*q for (a, b), q in p.items())
    va = sum(a*a*q for (a, b), q in p.items())-ea*ea
    vb = sum(b*b*q for (a, b), q in p.items())-eb*eb
    c = sum(a*b*q for (a, b), q in p.items())-ea*eb
    return ea, eb, va, vb, c


def joint():
    for r in (2, 4, 6, 8):
        for a, c, b, d in product(range(r+1), range(r+1), range(11), range(11)):
            if (a+b) % 2 or (c+d) % 2:
                continue
            check(abs((a-c)*(b-d)) <= (r-1)*(b-d)**2)
        for s, t in product((F(1), F(1, 3), F(1, 81)), repeat=2):
            p = law({(a, b): (1+(a+3*b)**2)*s**a*t**b
                     for a in range(r+1) for b in range(7) if not (a+b) % 2})
            ea, eb, va, vb, c = stats(p)
            cross, gap, both = F(0), [F(0)]*7, [F(0)]*7
            for ((a, b), u), ((i, j), v) in product(p.items(), repeat=2):
                pair = u*v*(a-i)*(b-j)/2
                cross += pair
                gap[abs(b-j)] += abs(pair)
                both[max(b, j)] += abs(pair)
            check(cross == c and abs(cross) <= sum(gap) == sum(both))
            check(sum(gap) <= (r-1)*vb)
            check(sum(gap)**2 <= va*vb)
            for k in range(7):
                keep = {(i, j): w for (i, j), w in p.items() if j <= k}
                sub = stats(law(keep))[4]
                tail = sum(b*q for (a, b), q in p.items() if b > k)
                check((k+1)*sum(gap[k+1:]) <= r*vb)
                check(sum(both[k+1:]) <= r*tail)
                check(abs(c-sum(keep.values())**2*sub) <= sum(both[k+1:]))
                check(abs(c-sub) <= 3*r*tail)


def conditional():
    # Conditional laws with positive, negative and zero covariance.
    fields = [law({(0, 0): F(2), (1, 1): F(7)}),
              law({(2, 0): F(1), (0, 2): F(7)}),
              law({(4, 4): F(4), (4, 8): F(2)})]
    for weights in product(range(1, 10), repeat=3):
        mix = [F(n, sum(weights)) for n in weights]
        p = {row: q*w for w, f in zip(mix, fields) for row, q in f.items()}
        a, b, va, vb, cov = stats(p)
        cond = [stats(f) for f in fields]
        term = sum(w*abs(c) for w, (_, _, _, _, c) in zip(mix, cond))
        cg = sum(w*i*j for w, (i, j, _, _, _) in zip(mix, cond))-a*b
        check(cov == cg+sum(w*c for w, (_, _, _, _, c) in zip(mix, cond)))
        check(term <= vb)
        check(term+abs(cg) <= 5*vb)
        check((term+abs(cg))**2 <= va*vb)


def integrate():
    # The derivative of (T+1/j) exp(-jT) is -j T exp(-jT).
    # Use the symbolic derivative of its polynomial factor.
    for j in range(1, 21):
        check((1-j*F(1, j), -j) == (0, -j))
    for t, v in product((F(1), F(1, 2), F(1, 32)), repeat=2):
        if t > v:
            continue
        # t=exp(-T), v=exp(-v_cut)
        for i, j in product(range(7), range(1, 14)):
            for k in range(j):
                check(t**j <= v**(i+j)*v**(-6)*(t/v)**(k+1))
                check(F(1, j) <= F(1, k+1))


def example():
    for n, a, x in product(range(1, 9), (1, 2, 16, 128), (F(1, 2), F(1, 14))):
        # exp(P/2)=a
        h = {}
        from math import comb
        for j in range(n+1):
            for row, w in [((0, 2*j), 1), ((0, 2*j+2), a*a), ((2, 2*j), a)]:
                h[row] = h.get(row, 0)+comb(n, j)*x**(2*j)*w
        for j in range(1, n+2):
            same = law({row: w for row, w in h.items() if sum(row) == 2*j})
            check(stats(same)[0]*(1+a) <= 2*j)
        for s, t in product((F(1), F(1, 19), F(1, 2048)), repeat=2):
            p = law({(i, j): q*s**i*t**j for (i, j), q in h.items()})
            u, v = a*s*s, a*a*t*t
            check(stats(p)[4] == -4*u*v/(1+u+v)**2)
            check(stats(p)[0] == 2*u/(1+u+v))


if __name__ == "__main__":
    joint()
    conditional()
    integrate()
    example()
    print("Overlap absolute triangle:", count, "exact assertions")
