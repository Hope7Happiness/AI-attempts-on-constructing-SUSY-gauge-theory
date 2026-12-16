"""Exact bounded checks for dual.md. Run with python3 -I -B."""
from collections import Counter
from fractions import Fraction
from itertools import product

counts = Counter()


def check(test, key):
    if not test:
        raise AssertionError(key)
    counts[key] += 1


def geometry():
    for side in (2, 3, 4):
        sites = list(product(range(side), repeat=4))
        load = Counter()
        for root in sites:
            for end in sites:
                for i in range(4):
                    for r in range(min(root[i], end[i]), max(root[i], end[i])):
                        link = (end[:i]+(r,)+root[i+1:], i)
                        load[link] += 1
        check(len(load) == 4*(side-1)*side**3, "all internal edges")
        # The exact number crossing level k is 2(k+1)(L-k-1)L^3.
        for (site, i), times in load.items():
            k = site[i]
            check(times == 2*(k+1)*(side-k-1)*side**3, "path load")
            check(times <= side*len(sites), "root average")
        # Test arrays vanish on fourth-axis links and one horizontal plane.
        # Relaxing the other linear constraints also tests their restrictions.
        for r in range(side):
            y = {(s, i): (s[3]-r)*((j*j+i*17+3) % 47-23)
                 for j, s in enumerate(sites) for i in range(3)
                 if s[i]+1 < side}
            squares = curl_squares = 0
            for (s, i), value in y.items():
                line = [y[s[:3]+(k,), i] for k in range(side)]
                curl = [b-a for a, b in zip(line, line[1:])]
                check(value == sum(curl[:s[3]])-sum(curl[:r]), "curl recovery")
                check(value**2 <= side*sum(t*t for t in curl), "row bound")
                squares += value**2
                if s[3] == r:
                    curl_squares += sum(t*t for t in curl)
            check(squares <= side**2*curl_squares, "inclusion")


def pairing():
    # One complex row represented by two real coordinates.
    for inputs in product(range(-2, 3), repeat=6):
        a, b = inputs[:2]
        c, d = inputs[2:4]
        e, f = inputs[4:]
        output = (a+c+e)**2+(b+d+f)**2
        dual = 2*(a*(a+c+e)+b*(b+d+f))-a*a-b*b
        base = (a+c)**2+(b+d)**2-c*c-d*d
        check(dual == base+2*(a*e+b*f), "dual identity")
        check(output-dual == (c+e)**2+(d+f)**2, "dual inequality")
        check(output >= base-2*max(abs(a), abs(b))*(abs(e)+abs(f)),
              "pairing error")
    for side in range(2, 500):
        shells = [1 << i for i in range(side.bit_length()) if 2 << i <= side]
        check(sum(j*j for j in shells) <= side*side, "variance sum")
        check(sum(j for j in shells) <= side, "discarded trace")
    for half_sines in product((Fraction(0), Fraction(1, 13), Fraction(2, 5),
                               Fraction(1)), repeat=4):
        w = 2*sum(half_sines)
        if not w:
            continue
        f = w*w + 4*sum(t*(1-t) for t in half_sines)
        for rho in (1, 2, 31, 16384):
            residual = 1-rho*f/(w+rho*f)
            check(0 <= rho*residual <= Fraction(1, 2), "weighted Dirac")


def scales():
    # Powers of inverse epsilon. Box prefactors are chosen separately.
    half = Fraction(1, 2)
    g, delta, box = -17*half, -3*half, 8
    check(1+half+delta == 0, "Hessian")
    check(g + 3*half + 6 == -1, "Taylor")
    check(g + 3 + 3 + 2 == -half, "log weight")
    check(max(4+delta, g+6)+half == 3, "dual loss")
    check(2*(box+g) == -1, "omitted mass")
    check(-5+2*delta-2*g == -box-2*g == 9, "boundary")
    check(2+4*g-(2*g-1) == -14, "inverse")
    check(2*g+2 == -15 < -5, "determinant")
    check(-5+4*box == 27 > -2*g, "covering")


if __name__ == "__main__":
    geometry()
    pairing()
    scales()
    print(dict(sorted(counts.items())))
    print(f"PASS {sum(counts.values())} finite checks")
