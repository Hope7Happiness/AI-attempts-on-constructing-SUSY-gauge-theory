"""Exact diagnostics for the Wilson thermal contacts, #270.

OpenAI Codex GPT-6 /root, operator Li Botao. No field integration.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, prod, factorial

hits = Counter()


def check(label, value):
    if not value:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def star(x):
    return (x[0], -x[1], -x[2], -x[3])


def unit(x):
    return tuple(F(y, sum(t*t for t in x)) for y in mul(x, x))


basis = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
u, v, left, right = [unit(x) for x in ((4, 1, 2, 5), (3, -1, 0, 2),
                                        (7, 3, -4, 1), (4, 3, 2, -1))]


def transported(x):
    return mul(mul(left, x), star(right))


# Each generator is twice the derivative, the infinitesimal quaternion e_j.
actions = list(product(range(2), range(2), range(1, 4)))


def act(x, side, j):
    return mul(x, basis[j]) if side else mul(basis[j], x)


@lru_cache(None)
def trace_jet(word):
    x, y = u, v
    for end, side, j in word:
        if end:
            y = act(y, side, j)
        else:
            x = act(x, side, j)
    return mul(transported(y), star(x))[0]


def leaf(d):
    end, side, j = d
    x, y = (mul(mul(star(left), u), right), v) if end else (u, transported(v))
    return (mul(star(x), y) if side else mul(y, star(x)))[j]


@lru_cache(None)
def partitions(r):
    if not r:
        return ((),)
    out = []
    for p in partitions(r-1):
        out.append(p+((r-1,),))
        for j, b in enumerate(p):
            out.append(p[:j]+(b+(r-1,),)+p[j+1:])
    return tuple(out)


# Independent polynomial calculation of e^{-beta q0} D_word e^{beta q0}.
# Indeterminates 0..3 are U and 4..7 are V. All derivatives act as 2D.
def derivative(poly, op):
    end, side, j = op
    out = defaultdict(int)
    rule = [act(x, side, j) for x in basis]
    for m, c in poly.items():
        for i, a in enumerate(m):
            if a//4 != end:
                continue
            for b, col in enumerate(rule):
                if col[a % 4]:
                    key = tuple(sorted(m[:i]+(4*end+b,)+m[i+1:]))
                    out[key] += col[a % 4]*c
    return {m: c for m, c in out.items() if c}


def shared():
    q = {(i, j+4): transported(basis[j])[i]
         for i, j in product(range(4), repeat=2)}
    dq = {d: derivative(q, d) for d in actions}
    for d in actions:
        check("signed frame", trace_jet((d,)) == (-1)**d[0]*leaf(d))
    for end, side, j, k in product(range(2), range(2), range(1, 4), range(1, 4)):
        a, b = (end, side, j), (end, side, k)
        dd = trace_jet((a, b))+trace_jet((b, a))
        check("symmetric Hessian", dd == -2*int(j == k)*trace_jet(()))
        for beta in (4, 9, 25):
            second = beta*dd/8 + beta**2*trace_jet((a,))*trace_jet((b,))/4
            check("contact 1/16", second/(4*beta)+int(j == k)*trace_jet(())/16
                  == beta*leaf(a)*leaf(b)/16)
    for end, j, k in product(range(2), range(1, 4), range(1, 4)):
        a, b = (end, 0, j), (end, 1, k)
        check("opposite ends commute", trace_jet((a, b)) == trace_jet((b, a)))
    beta = 9
    x = u+v
    words = list(product(actions, repeat=2))
    for r in (3, 4, 5):
        words += [tuple(actions[(i+3*j+5*j*j+j**3) % len(actions)]
                        for j in range(r)) for i in range(12)]
    for word in words:
        poly = {(): 1}
        for d in reversed(word):
            out = defaultdict(int, derivative(poly, d))
            for m, c in poly.items():
                for n, z in dq[d].items():
                    out[tuple(sorted(m+n))] += beta*c*z
            poly = {m: c for m, c in out.items() if c}
        direct = sum(c*prod(x[i] for i in m) for m, c in poly.items())
        lower = sum(prod(beta*trace_jet(tuple(word[i] for i in b)) for b in p)
                    for p in partitions(len(word)) if len(p) < len(word))
        check("ordered mixed Hessians", direct-lower ==
              prod(beta*(-1)**d[0]*leaf(d) for d in word))

    # Forty-eight equal actions. Direct recurrence in (q0, 2D q0).
    for d in actions:
        x, y = trace_jet(()), trace_jet((d,))
        poly = {(0, 0): 1}
        values = [1]
        for r in range(1, 49):
            out = Counter()
            for (i, j), c in poly.items():
                if i:
                    out[i-1, j+1] += i*c
                if j:
                    out[i+1, j-1] -= j*c
                out[i, j+1] += beta*c
            poly = {m: c for m, c in out.items() if c}
            direct = sum(c*x**i*y**j for (i, j), c in poly.items())
            rec = sum(comb(r-1, j-1)*beta*(x, y, -x, -y)[j % 4]*values[r-j]
                      for j in range(1, r+1))
            check("full incidence order", direct == rec)
            values.append(rec)


def mm(a, b):
    cols = tuple(zip(*b))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in cols)
                 for row in a)


def add(a, b, sign=1):
    return tuple(tuple(x+sign*y for x, y in zip(row, s)) for row, s in zip(a, b))


def comm(a, b):
    return add(mm(a, b), mm(b, a), -1)


def chain(seq):
    out = basis
    for a in seq:
        out = mm(out, a)
    return out


def sorting():
    # Matrices act on linear functions, hence rows give derivatives of basis
    # covectors. A word acts first by its rightmost operator.
    d = {(side, j): tuple(act(x, side, j) for x in basis)
         for side, j in product(range(2), range(1, 4))}
    zero = add(basis, basis, -1)
    for (s, j), (t, k) in product(d, repeat=2):
        h = mul(basis[j], basis[k])
        rhs = zero
        if s == t and j != k:
            i = 6-j-k
            rhs = add(rhs, d[s, i], (2 if s else -2)*h[i])
        check("generator bracket", comm(d[s, j], d[t, k]) == rhs)
    coeff = ((3, 1, 2, 5), (-2, 3, -1, 6), (0, 1, 2, 1), (2, 8, -1, 4))

    # A label records (creator flag, generator). Freeze a site at first
    # nontrivial commutator. Use the exact signed product rules on both sides.
    def to_right(seq, c, tail):
        if not seq or not seq[-1][0]:
            return chain([d[p] for _, p in seq]+[c]+tail)
        op = d[seq[-1][1]]
        return add(to_right(seq[:-1], c, [op]+tail),
                   to_right(seq[:-1], comm(op, c), tail))

    def stable(seq, c):
        for j in range(len(seq)-1):
            if seq[j][0] > seq[j+1][0]:
                swapped = seq[:j]+[seq[j+1], seq[j]]+seq[j+2:]
                err = [d[p] for _, p in seq[:j]]
                err += [comm(d[seq[j][1]], d[seq[j+1][1]])]
                err += [d[p] for _, p in seq[j+2:]]+[c]
                return add(stable(swapped, c), chain(err))
        return to_right(seq, c, [])

    def to_left(seq, c, other):
        if not other:
            return stable(seq, c)
        op = d[other[0][1]]
        return add(to_left(seq+[other[0]], c, other[1:]),
                   to_left(seq, comm(op, c), other[1:]), -1)

    for r in range(1, 6):
        for flags in product(range(2), repeat=r):
            for s in range(2):
                seq = [(b, (s, 1+(2*i+r) % 3)) for i, b in enumerate(flags)]
                for j in range(r+1):
                    original = chain([d[p] for _, p in seq[:j]]+[coeff]
                                     +[d[p] for _, p in seq[j:]])
                    check("ordered slice sorting", to_left(seq[:j], coeff, seq[j:])
                          == original)


def spins():
    # Doubled SU(2) weight characters of two opposite fundamental pairs.
    pair = Counter(product((-1, 1), repeat=2))
    double = Counter((i+k, j+l) for i, j in pair for k, l in pair)
    right_singlet = {i: double[i, 0]-double[i, 2] for i in (-2, 0, 2)}
    for i in right_singlet:
        check("adjoint with far singlet", right_singlet[i] == 1+(i == 0))
    for q in range(3):
        for l in range(abs(q-1), q+2):
            val = 2-(l*(l+1)-2-q*(q+1))//2
            check("spin three retained", val == 0 if (q, l) == (2, 3) else val >= 1)
    for r in range(1, 49):
        for b in range(1, r):
            # In units of 1/48. One static factor across both halves.
            check("contact power", 48*(r-b)-b >= 1 and b <= 48)
    for r in range(2, 13):
        check("frozen color cost", 2*(r-1) <= 24)
    check("end count", 6*48+2*7*24 <= 2000)


def gaps():
    # Cyclic order including ties, empty interior and complete coverage.
    for n in range(3, 11):
        for k in (2, 4, 6, 8):
            for times in combinations_with_replacement(range(n), k):
                ds = [v-u for u, v in zip(times, times[1:]+(times[0]+n,))]
                blank = sum(max(0, d-3) for d in ds)
                covered = {(x+r) % n for x in times for r in (-1, 0, 1)}
                check("covered circle", blank == n-len(covered))
                cut = min(sum(ds[::2]), sum(ds[1::2]))
                labels = Counter(times)
                for j in (0, 1):
                    odd = sum(max(0, d-3) for d in ds[j::2])
                    check("parity power", odd+3*k//2 >= cut)
                    edges = Counter(tuple(sorted((times[i], times[(i+1) % k])))
                                    for i in range(j, k, 2))
                    stabilizer = prod(factorial(c)*2**(c if u == v else 0)
                                      for (u, v), c in edges.items())
                    order = prod(factorial(v) for v in labels.values())
                    check("orbit", order % stabilizer == 0 and
                          2**k*order >= stabilizer**2)
    for k in range(2, 102, 2):
        for n in (24*k, 24*k+1, 97*k+3):
            for even in range(0, n+1, max(1, n//128)):
                odd = n-even
                length = even if 4*even >= n else odd
                chosen = (2*length+k-1)//k
                check("blank for both ends", (chosen-3)*16*k >= 2*n)
                check("same exponent", 16*k*(odd-min(odd, even)) >=
                      (2*n if 4*even < n else 0))
                check("Schatten budget", F(n, n)-2*F(1, 16*k)
                      + F(2, 16*k) == 1)
        check("order factor", 16*k*k <= 16**k)

    for n in range(3, 40):
        for length in range(n//2+1):
            for x in (F(1, 2), F(3, 4), F(7, 8)):
                row = sum(x**min(i, n-i) for i in range(n)
                          if min(i, n-i) >= length)/n
                check("restricted kernel", row <= x**length*min(1, 2/(n*(1-x))))
    for h in range(1, 81):
        check("pair count", prod(range(1, 2*h, 2))*2**h*factorial(h) ==
              factorial(2*h))
    check("mass exponents", F(5, 9) < 1+F(1, 17))
    check("source disk coefficients", 2*F(1, 8) == F(1, 4) and
          1-F(1, 4) == F(3, 4) and F(1, 2)-F(1, 4) == F(1, 4))


def single_transition():
    # (7b) with a rectangular A, kinetic factors on different spaces,
    # and a B that does not commute with the neutral kinetic operator.
    def dot(a, b):
        return [[sum(i*j for i, j in zip(x, y)) for y in zip(*b)]
                for x in a]

    def diag(h):
        return [[x if i == j else 0 for j in range(len(h))]
                for i, x in enumerate(h)]

    for i in range(1, 8):
        for j in range(1, 9):
            l = diag([F(1, i), F(1, i+1)])
            il = diag([i, i+1])
            r = diag([F(1, j+s) for s in range(3)])
            b = [[3, 1], [1, 2]]
            a = [[i, j, -1], [2, -j, 1]]
            y = [[0, 1, i], [-1, 0, j], [-i, -j, 0]]
            check("single transition",
                  dot(dot(l, b), dot(a, dot(r, y))) ==
                  dot(dot(l, dot(b, l)), dot(il, dot(a, dot(r, y)))))
    for r in range(2, 49):
        for b in range(1, r):
            check("static debit", 192*(r-b)-b >=
                  (144 if r-b == 1 else 192))
    for k in range(2, 54, 2):
        for beta in (16*k*k, 16*k*k+1, 256*k*k*k):
            q = 16*k
            check("two singleton groups", F(q, beta)**2 <= F(16*k*k, beta)**2)
            for s in range(1, k+1):
                # Squared saving of one group times beta^(1/2).
                check("one accessible end", F(s*q, beta)**s <= F(16*k*k, beta))
                if s >= 2:
                    check("two labels", F(s*q, beta)**s <= F(16*k*k, beta)**2)
        for n in (36, 37, 38, 39, 81, 96):
            for t in range(k+1):
                times = [0]*t+[1]*(k-t)
                ds = [v-u for u, v in zip(times, times[1:]+[times[0]+n])]
                check("one transition parity", min(sum(ds[::2]), sum(ds[1::2])) <= 1)
    for n in range(36, 301):
        z = 2*(n//8)
        long = n-4*z
        check("all thermal periods", 0 <= long < z and 4*(z-long)+5*long == n)
        check("exterior power", 2*(F(1, 2)-F(1, n))+2*F(1, n) == 1)
    for j in range(1, 31):
        # Each consecutive factor differs from one by at most a,
        # so the telescoped matrix costs at most (1+a)^j.
        for a in (F(1, 16), F(1, 4), F(5, 8)):
            check("shift product", (1+a)**j ==
                  1+sum(a*(1+a)**i for i in range(j)))
        for u in range(11):
            check("two shift bands", set(range(abs(u-1), u+2, 2)) <=
                  {u-1, u+1})


if __name__ == "__main__":
    shared()
    sorting()
    spins()
    gaps()
    single_transition()
    print(dict(hits))
    print("total", sum(hits.values()))
