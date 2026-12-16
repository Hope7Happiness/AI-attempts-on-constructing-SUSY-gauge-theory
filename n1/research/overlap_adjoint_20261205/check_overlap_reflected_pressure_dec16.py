"""Exact finite checks for #305, overlap_reflected_{pressure,transfer}_dec16.

Li Botao (operator), OpenAI Codex GPT-6 /root/gauge, 16 December 2026.
The shifted mass and simultaneous mass checks concern refinements by
OpenAI Codex GPT-6 /root/pressure_review. Standard library only.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


ONE = (1, 0, 0, 0)


def mul(x, y):
    a, b, c, d = x
    w, i, j, k = y
    return (a*w-b*i-c*j-d*k, b*w+a*i+c*k-d*j,
            c*w+a*j+d*i-b*k, d*w+a*k+b*j-c*i)


def inv(x):
    a, b, c, d = x
    return a, -b, -c, -d


def quat(seed):
    # Rational stereographic coordinates on the unit quaternion sphere.
    p = (seed % 5 - 2, (seed + 1) % 7 - 3, seed % 3 - 1)
    t = sum(x*x for x in p)
    q = (F(1-t, 1+t),) + tuple(F(2*x, 1+t) for x in p)
    assert mul(q, inv(q)) == ONE
    return q


def shifted(x, i, period):
    return x[:i] + ((x[i]+1) % period,) + x[i+1:]


def face(link, x, i, j, period):
    return mul(mul(link[x, i], link[shifted(x, i, period), j]),
               inv(mul(link[x, j], link[shifted(x, j, period), i])))


def folds():
    counts = 0
    for dim, h in ((4, 2), (3, 3), (2, 4)):
        axes = range(dim)
        sites = list(product(range(h), repeat=dim))
        links = {(x, i): quat(7*l+i+5)
                 for l, x in enumerate(sites) for i in axes if x[i] < h-1}
        rotations = {x: quat(l+13) for l, x in enumerate(sites)}
        rotated = {(x, i): mul(mul(rotations[x], u),
                               inv(rotations[shifted(x, i, h)]))
                   for (x, i), u in links.items()}

        def fold(x):
            return tuple(min(v, 2*h-1-v) for v in x)

        def extend(arr, x, i):
            a, b = fold(x), fold(shifted(x, i, 2*h))
            if a == b:
                return ONE
            return arr[a, i] if a[i] < b[i] else inv(arr[b, i])

        energy = sum(1-face(links, x, i, j, h)[0] for x in sites
                     for i, j in combinations(axes, 2)
                     if x[i] < h-1 and x[j] < h-1)
        assert energy > 0
        ext = {}
        torus = list(product(range(2*h), repeat=dim))
        for x in torus:
            for i in axes:
                v = ext[x, i] = extend(links, x, i)
                a, b = fold(x), fold(shifted(x, i, 2*h))
                assert extend(rotated, x, i) == mul(
                    mul(rotations[a], v), inv(rotations[b]))
        total = 0
        for x in torus:
            for i, j in combinations(axes, 2):
                f = face(ext, x, i, j, 2*h)
                if x[i] % h == h-1 or x[j] % h == h-1:
                    assert f == ONE
                total += 1-f[0]
                counts += 1
        assert total == 2**dim * energy
    return counts


def times_linear(coeff, a, b):
    result = [F(0)]*(len(coeff)+1)
    for i, c in enumerate(coeff):
        result[i] += a*c
        result[i+1] += b*c
    return result


def interpolants():
    grid = [F(i, 10) for i in range(-10, 11)]
    basis = []
    for x in grid:
        row = [F(1)]
        for y in grid:
            if y != x:
                row = times_linear(row, -y/(x-y), 1/(x-y))
        basis.append(row)
    for k in range(21):
        for j in range(21):
            assert sum(x**k*r[j] for x, r in zip(grid, basis)) == (j == k)
    return 21**2


def shifted_masses():
    cases = 0
    for v, w, m, t in product([F(i, 7) for i in range(8)],
                               [F(i, 4) for i in range(5)],
                               [F(i, 10) for i in range(10)],
                               [F(1, i) for i in (4, 8, 20)]):
        lam = (2-m*m)/2
        a2 = m*m/(2-m*m)
        z2 = (m*m+2*t*t)/(2-m*m)
        assert 0 <= a2 <= 1 and t*t <= z2 <= 1 and m*m <= 2*z2

        def square(x, r):
            return x+(1-x)*r

        def den(x):
            d = square(x, m*m)+t*t
            assert d == lam*(square(x, a2)+z2)
            return d

        derivative = m/2*((1-v)/den(v)-(1-w)/den(w))
        shift = 1/(square(v, a2)+z2)-1/(square(w, a2)+z2)
        assert derivative == m*(1+t*t)/(2*(1-m*m)*lam)*shift
        cases += 1
    return cases


def mass_laws():
    # Three gauge samples include saturation of one or two quartets.
    spectra = [(F(1, 2), F(1, 5), F(3, 4), 1),
               (0, F(1, 2), F(2, 3), F(3, 4)),
               (0, 0, F(1, 3), F(2, 5))]
    weights = [F(1, 4), F(1, 3), F(5, 12)]
    coeff = []
    for row in spectra:
        c = [F(1)]
        for v in row:
            c = times_linear(c, v, 1-v)
        coeff.append(c)
    P = [sum(w*c[j] for w, c in zip(weights, coeff)) for j in range(5)]
    assert P[0] > 0 and P[2] > weights[0]*coeff[0][2]
    u = F(1, 3)
    previous = 0
    for i in range(21):
        m = F(i, 20)
        Z = sum(m**(2*j)*pj for j, pj in enumerate(P))
        assert Z >= previous
        previous = Z
        for row, c in zip(spectra, coeff):
            factors = [v+m*m*(1-v) for v in row]
            p = prod(factors)
            assert p == sum(m**(2*j)*cj for j, cj in enumerate(c))
            if p:
                marks = [m*m*(1-v)/f for v, f in zip(row, factors)]
                law = [F(1)]
                for z in marks:
                    law = times_linear(law, 1-z, z)
                assert [a*p for a in law] == [m**(2*j)*cj
                                               for j, cj in enumerate(c)]
            clipped = prod(max(f, u*u) for f in factors)
            right = F(min(i+1, 20), 20)
            b = prod(max(v+right*right*(1-v), u*u) for v in row)
            assert p <= clipped <= b
            right_Z = sum(right**(2*j)*pj for j, pj in enumerate(P))
            assert clipped/Z <= (right_Z/Z)*(b/right_Z)
            delta = F(1, 5)
            rank = 4*sum(f <= delta*delta for f in factors)
            assert p*(u/delta)**(rank//2) <= clipped
    return 21*len(spectra)


def cyclic_factors():
    # Use q=exp(arsinh(y/k)) rational. Then sinh and coth are rational.
    cases = 0
    for k, q, a in product(range(2, 13), [F(i, 10) for i in range(11, 31)],
                            [F(1, i) for i in (1, 2, 16)]):
        y = k*(q-1/q)/2
        v = a*a*y*y/(1+a*a*y*y)
        coth = (q**k+q**(-k))/(q**k-q**(-k))
        r = v*coth*coth
        assert max(v, a*a*(1-v)) <= r <= v+a*a*(1-v)
        response = 8*k*(q-1/q)/(q+1/q)/(q**(2*k)-q**(-2*k))
        assert 0 < response <= 2
        cases += 1
    return cases


def powers():
    H, t, eta = F(1, 8), F(1, 16), F(3, 50)
    s = 1+eta
    assert 7*H < 1 and 11*H-1 <= 3*H and 10*H-1 <= 2*H
    assert 11*H < 21*(3*H-t) and 7*H < 21*(H-t)
    assert t+eta < H and t+eta < 2*t
    assert 1+t > s and F(4, 3)-t > 1 and F(4, 3) > s
    L, d, r = F(133, 125), F(1, 5), F(133, 500)
    tilt, threshold = F(67, 1000), F(133, 2000)
    assert L+2*tilt-F(6, 5) == -F(1, 500)
    assert tilt-threshold == threshold-(r-d) == F(1, 2000)
    assert tilt < F(2, 25) and L-3 < -threshold
    assert r+(d-1)/2 < 0 and 3*r < 1 and L+d-6 < -4
    assert L == 4*r > s and 2-r > s
    assert 2-4*eta == F(44, 25) > s
    assert (1+s)/2 == 1+3*F(1, 100) == 3*F(103, 300)
    return s, eta


if __name__ == "__main__":
    print("Folded faces, interpolation entries, shifted mass pairs, "
          "mass laws, cyclic factors:", folds(), interpolants(),
          shifted_masses(), mass_laws(), cyclic_factors())
    print("Pressure and translated trace powers:", *powers())
