"""Finite coefficientwise and counting tests for the averaged curvature bound."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from hashlib import sha1
import runpy


counts = Counter()


def check(key, passed):
    if not passed:
        raise AssertionError(key)
    counts[key] += 1


# The in-repository free algebra reduces only Clifford words and inverse pairs.
source = Path(__file__).resolve().parents[1]/"overlap_adjoint_20261205/check_low_mode_count.py"
data = source.read_bytes()
check("input", sha1(b"blob %d\0" % len(data)+data).hexdigest()
      == "fd3c6d57597c73afd286a2aa2f587b326e6bbcb1")
alg = runpy.run_path(str(source))
one = alg["IDENTITY"]
add, sub, mul, adj, scale, comm, shift, lap, diff, inc, gamma = [
    alg[key] for key in ("add", "difference", "multiply", "adjoint",
                         "scaled", "commutator", "shift", "lap", "diff",
                         "inc", "gamma")]
axes = range(1, 5)


def algebra():
    pieces = []
    positive = []
    for i, j in combinations(axes, 2):
        sta = sub(one, shift(i))
        pos = mul(mul(adj(sta), lap(j)), sta)
        a = scale(Q(1, 2), mul(adj(sta), comm(sta, lap(j))))
        terms = [a, adj(a), mul(gamma(j), comm(lap(i), diff(j))),
                 mul(gamma(i), comm(lap(j), diff(i))),
                 scale(-1, mul(mul(gamma(i), gamma(j)), comm(diff(i), diff(j))))]
        for item in terms:
            check("radius", max(len(path) for _, path in item) <= 3)
        remainder = add(*terms)
        check("adjoint", remainder == adj(remainder))
        check("pair", add(remainder, pos)
              == add(mul(adj(inc(i)), inc(j)), mul(adj(inc(j)), inc(i))))
        positive.append(pos)
        pieces.append(remainder)
    chi = {(15, ()): Q(1)}
    for m in [Q(-1), Q(-3, 4), Q(-1, 2592), Q(0), Q(1, 2592), Q(1, 2), Q(3)]:
        d = add(scale(m, one), *map(inc, axes))
        target = add(scale(m*m, one), scale(2*(1+m), add(*map(lap, axes))),
                     *pieces, *positive)
        check("wilson", mul(adj(d), d) == target)
        check("chirality", mul(d, adj(d)) == mul(mul(chi, target), chi))


def path(x, steps):
    out = Counter()
    for step in steps:
        y = list(x)
        axis = abs(step)-1
        y[axis] += 1 if step > 0 else -1
        y = tuple(y)
        out[(min(x, y), axis)] += 1 if step > 0 else -1
        x = y
    return out, x


def difference(p, q):
    x = p.copy()
    x.subtract(q)
    return {k: v for k, v in x.items() if v}


def curl():
    # Include unreduced backtracks and any allowed extra step on either side.
    origin = (0,)*4
    for i, j in combinations(axes, 2):
        for si, sj in product((-1, 1), repeat=2):
            for extra in [()] + [(s*k,) for k in axes for s in (-1, 1)]:
                for left in [True, False]:
                    prefix, suffix = (extra, ()) if left else ((), extra)
                    xy = (i*si, j*sj)
                    a, y = path(origin, prefix+xy+suffix)
                    b, z = path(origin, prefix+xy[::-1]+suffix)
                    _, base = path(origin, prefix)
                    corner = list(base)
                    corner[i-1] -= int(si < 0)
                    corner[j-1] -= int(sj < 0)
                    u, _ = path(tuple(corner), (i, j))
                    v, _ = path(tuple(corner), (j, i))
                    ref = {k: si*sj*x for k, x in difference(u, v).items()}
                    check("oriented_curl", difference(a, b) == ref and y == z)
                    check("endpoint", all(sum(abs(k-l) for k, l in zip(t, base)) <= 4
                                          for t in (origin, y)))
                    reverse = lambda w: tuple(-l for l in reversed(w))
                    ar, _ = path(y, reverse(prefix+xy+suffix))
                    br, _ = path(z, reverse(prefix+xy[::-1]+suffix))
                    check("adjoint_curl", difference(br, ar) == ref)


def averaging():
    for n in range(2, 64):
        # Poincare by the double sum over pairs, over rational site data.
        x = [Q((17*j*j+2*j+n) % 31, j+1) for j in range(n)]
        mean = sum(x)/n
        variation = sum((u-mean)**2 for u in x)
        edges = sum((x[j]-x[j+1])**2 for j in range(n-1))
        check("variance", 2*n*variation == sum((u-v)**2 for u in x for v in x))
        check("poincare", variation <= n*n*edges)
    for length in range(3, 26):
        for n in range(2*length, 6*length+1):
            boundaries = list(range(0, n-length+1, length))
            if boundaries[-1]+length > n:
                raise AssertionError("partition")
            for width in [0, 1, 6, 20]:
                near = {(b+s) % n for b in boundaries for s in range(-width-1, width+2)}
                check("strips", len(near)*length <= n*(2*width+3))


def arithmetic():
    for k in range(-500, 501):
        x = Q(k, 1000)
        f = 1+x/2-x*x
        check("sqrt", f > 0 and f*f <= 1+x)
    for ell in range(2, 90):
        for root in [ell**6, ell**6+1, (ell+1)**6-1]:
            beta = root**2
            d2 = Q(ell**5, beta)
            check("quadratic", beta*d2*d2 <= Q(1, ell**2))
            check("absorb", Q(ell**4, root) <= Q(1, ell**2))
            check("gradient", ell**4*d2/root <= Q(ell**4, beta))
            check("cross", ell**2*d2/beta <= Q(ell**4, beta)**2)
            check("count", Q(ell**8, beta**2) <= Q(1, ell*beta))
    for k in range(1, 2001):
        p = Q(k, 127)
        cut = 1/(4*p)
        check("heat", p*cut == Q(1, 4) and 192*p/cut == 768*p*p)
    for x, y in product(range(1, 65), repeat=2):
        a, h = Q(x, 64), Q(y, 64)
        check("stieltjes", h*h/(h+a) <= h and
              1/(h+a) + (1/a-1/(h+a)) == 1/a)
        check("mass", h+a*(1-h) >= (h+a)/2)
    check("new_window", 1-2*(Q(1, 2)+Q(1, 32))+Q(1, 12) == Q(1, 48))


if __name__ == "__main__":
    algebra()
    curl()
    averaging()
    arithmetic()
    print(dict(counts))
    print(sum(counts.values()), "finite identities passed")
