"""Finite exact diagnostics for static transports and lattice unit flows."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, Rational, I, eye, zeros, expand, binomial

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def clean(m):
    return m.applyfunc(expand)


def paths():
    spins = [Matrix([[0, 1], [1, 0]])/2, Matrix([[0, -I], [I, 0]])/2,
             Matrix([[1, 0], [0, -1]])/2]
    frames = [eye(2)]
    for n in range(5):
        u = clean((3*eye(2) - 8*I*spins[n % 3])*frames[-1]/5)
        check("unitary frame", clean(u.H*u) == eye(2) and expand(u.det()) == 1)
        frames.append(u)
    edges = [(0, 1), (1, 2), (2, 3), (0, 3), (2, 4), (5, 4), (0, 5)]
    links = [clean(frames[v]*frames[w].H) for v, w in edges]
    # Ordered edges with 1-based indices. Two paths have repeated edges.
    walks = [(1, 2, 3), (4,), (7, 6, -5, 3), (4, -3, -2, -1, 4),
             (1, 2, 5, -6, -7, 1, 2, 3), (1, 2, -2, -1, 4)]
    entries = []
    for walk in walks:
        vertex = 0
        base = eye(2)
        grad = [zeros(2) for _ in range(3*len(edges))]
        for step in walk:
            index = abs(step)-1
            u = links[index]
            src, dst = edges[index][::1 if step > 0 else -1]
            check("continuous walk", vertex == src)
            factor = u.H if step > 0 else u
            grad = [clean(factor*g) for g in grad]
            for i, s in enumerate(spins):
                d = I*u.H*s if step > 0 else -I*s*u
                grad[index*3+i] = clean(grad[index*3+i] + d*base)
            vertex = dst
            base = clean(factor*base)
        check("destination", vertex == 3 and base == frames[3])
        entries.append((walk, base, grad))
    for n in range(-4, 5):
        weights = [Rational(n+i, 7) for i in range(5)]
        weights.append(1-sum(weights))
        grad2 = zeros(2)
        energy = 0
        for index, (v, _) in enumerate(edges):
            a = sum(c*(walk.count(index+1)-walk.count(-index-1))
                    for c, (walk, _, _) in zip(weights, entries))
            energy += a*a
            for i, s in enumerate(spins):
                d = clean(sum((c*g[3*index+i] for c, (_, _, g)
                               in zip(weights, entries)), zeros(2)))
                grad2 += clean(d.H*d)
                val = clean((frames[3].H*d-d.H*frames[3])/(2*I))
                check("oriented pure-gauge derivative", val == clean(a*frames[v].H*s*frames[v]))
        check("moving Casimir", clean(grad2) == Rational(3, 4)*energy*eye(2))


def spin():
    for p in (1, 2):
        for k in range(p, 41):
            for m in range(k+1):
                # Unnormalized symmetric states with m down spins.
                a = [binomial(p, j)*binomial(k-p, m-j) for j in range(p+1)]
                check("symmetric inclusion", sum(a) == binomial(k, m))
                check("generator compression", k*sum((p-2*j)*v for j, v in enumerate(a))
                      == p*(k-2*m)*binomial(k, m))
                check("raising compression", k*sum(j*v for j, v in enumerate(a))
                      == p*m*binomial(k, m))
            cp, ck = F(p*(p+2), 4), F(k*(k+2), 4)
            check("six directions", 6*2*cp/3-4*F(p, k)*ck == p*(p-k))


def fourier():
    phases = [1, -1, I, -I, (3+4*I)/5, (-5-12*I)/13]
    def real(z):
        return expand(z).as_real_imag()[0]
    for point in product(phases, repeat=3):
        t = sum(2-2*real(a) for a in point)
        check("positive spectrum", 0 <= t <= 12)
        for phase in (1, *point, expand(point[0]*point[1]*point[2])):
            delta = sum(2*real(phase)-real(phase*a)-real(phase*a.conjugate()) for a in point)
            check("six neighbors in Fourier space", 2*delta == 2*t*real(phase))
        if t:
            check("rotation sum", sum((2-2*real(a))/t for a in point) == 1)


def shift(v, j, direction):
    return tuple(x+(direction if i == j else 0) for i, x in enumerate(v))


def divergence(a):
    b = Counter()
    for (v, i), q in a.items():
        b[v] += q
        b[shift(v, i, 1)] -= q
    return {k: q for k, q in b.items() if q}


def hessian(a):
    # a_i(v)+a_j(v+i)-a_i(v+j)-a_j(v) on each oriented plaquette.
    curl = Counter()
    for (v, i), q in a.items():
        for j in range(3):
            if i == j:
                continue
            axes = min(i, j), max(i, j)
            x = q if i < j else -q
            curl[v, axes] += x
            curl[shift(v, j, -1), axes] -= x
    out = Counter()
    for (v, (i, j)), q in curl.items():
        out[v, i] += q
        out[shift(v, i, 1), j] += q
        out[shift(v, j, 1), i] -= q
        out[v, j] -= q
    return out, sum(x*x for x in curl.values())


def finite():
    for path in ((1,), (1, 2, -1), (-1, 2, 3, 3), (1, 2, -1, -2)):
        v = origin = (0, 0, 0)
        a = Counter()
        for step in path:
            i = abs(step)-1
            w = shift(v, i, 1 if step > 0 else -1)
            a[min(v, w), i] += F(1 if step > 0 else -1)
            v = w
        div = {} if v == origin else {origin: 1, v: -1}
        for n in range(9):
            b, norm = hessian(a)
            check("divergence", divergence(a) == div and not divergence(b))
            check("adjoint", sum(a[k]*x for k, x in b.items()) == norm)
            check("spectral bound", sum(q*q for q in b.values()) <= 12*norm)
            cost = sum(q*q for q in a.values())
            for k, q in b.items():
                if q:
                    a[k] -= q/12
            check("descent", sum(q*q for q in a.values()) <= cost-norm/12)
            if path == (1,):
                check("resistance", cost >= F(1, 3))


if __name__ == "__main__":
    paths()
    spin()
    fourier()
    finite()
    print(dict(counts))
    print("PASS", sum(counts.values()))
