"""Finite regression tests for the hybrid contact calculations, #305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
The tests are exact, including degenerate small Berezin integrals. They
do not establish the analytic hypotheses or the uniform estimates.
"""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from hashlib import sha1
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import re
import runpy


HERE = Path(__file__).resolve().parent
TALLY = Counter()
PINS = {
    "parity": (10, "fb9f36e87050ece33002ee288c0dabad15f5d51a"),
    "response": (10, "8b57df41d9ed14de031c64e4fe8f7bdcdfc5e62b"),
    "paths": (19, "f65cf7258c36c1ef206d1dbb78c54af98e179773"),
    "amplitudes": (17, "78e74ec49f99385db825301a6f38ec4541dc3b61"),
    "even": (19, "41c05932a0cf7503a6a5499716e6e90a68e082d1"),
    "triples": (17, "3a3c9abc70c7fe396764cedc84e07621e01185c5"),
    "axial": (18, "ce73c945174547116eb1356aa1039c8b01e4567d"),
    "mass": (23, "ffedb402005dc50adcc84dae4e2651be13a4ecec"),
    "limit": (15, "a4cebaacb6687b71e8fd285aad995f0b4b28ef44"),
    "insertions": (13, "974301ecf432123d82985cc23e99df681997397c"),
    "bilinear": (16, "9c2a18ae70b7cb9f6d476ba1745c86b9eda1cb95"),
    "residual": (15, "8dabc373c0ec12ac230474b4d7fc3a246ca970dc"),
    "completion": (17, "e9ab810eb418b6dd06383f431cebfd7ea1759894"),
}


def check(name, ok):
    if not ok:
        raise AssertionError((name, TALLY))
    TALLY[name] += 1


def blob(path):
    data = path.read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def source_tests():
    for key, (count, digest) in PINS.items():
        note = HERE / f"overlap_hybrid_{key}_dec28.md"
        check("proof", blob(note) == digest)
        data = note.read_text(encoding="utf-8")
        paths = re.findall(r"\]\(([\w./-]+\.md)\)", data)
        refs = re.findall(r"\]\(([\w./-]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*", data)
        check("coverage", len(paths) == len(refs) == len(set(paths)) == count)
        for path, sha in refs:
            check("dependency", blob(HERE / path) == sha)
    for key, sha in (
        ("local_pairs", "0c2e395cc971142912b9d05364e60e373cb9851d"),
        ("bilinear_measured_contact", "24677c297b586731da133f7ea1e1eef5cac3fdef"),
    ):
        date = 28 if key == "local_pairs" else 27
        file = HERE / f"check_overlap_{key}_dec{date}.py"
        check("helper", blob(file) == sha)
        yield runpy.run_path(str(file))


def coefficients(ext):
    # Even labels on the two physical bilinears are represented by
    # products of adjacent fresh generators, always used together.
    mul, add, scale, exp = (ext[k] for k in ("mul", "add", "scale", "exp_even"))
    unit = {0: 1}
    rng = Random(281234)
    labels = [{1 << i: 1} for i in range(15)]
    odd, xi, eta, z = labels[:2], labels[2:8], labels[8], labels[9:11]
    even = [mul(labels[j], labels[j+1]) for j in (11, 13)]

    def combine(pool):
        return add(*(scale(p, rng.choice((-3, -2, 1, 4))) for p in pool))

    def prod(factors):
        return reduce(mul, factors, unit)

    def restrict(p, mask):
        return {k: v for k, v in p.items() if not k & mask}

    for _ in range(3):
        rows, removals, attaches = [], [], []
        for pos in odd:
            rows.append(mul(pos, add(combine(z + xi + [eta]),
                                     prod(combine(xi + z) for _ in range(3)))))
            removals.append(mul(pos, combine(xi + [eta])))
            # Passive masses use both exterior coordinates and no new shifts.
            attaches.append(mul(pos, mul(combine(xi), prod(z))))
        for pos in even:
            first, second = combine(xi), combine(xi)
            extra = [combine(z + [eta]), combine(z + [eta])]
            rows.append(prod([pos, add(first, extra[0]), add(second, extra[1])]))
            removals.append({})
            attaches.append(prod([pos, first, second]))
        background = exp(add(mul(combine(xi), eta), mul(combine(xi), combine(z))))
        raw = prod([background] + [add(unit, row) for row in rows])
        sub = mul(raw, exp(scale(add(*removals), -1)))
        tilde = [add(unit, row, scale(p, -1), scale(d, -1))
                 for row, p, d in zip(rows, removals, attaches)]

        # Outer choices in Completion, on the full remaining sublist.
        # Reverse the order to exercise the signs.
        total = {}
        for choice in product((0, 1), repeat=4):
            term = prod([background] + [(attaches if choice[k] else tilde)[k]
                                        for k in reversed(range(4))])
            total = add(total, term)
        check("ordered restoration", sub == total)
        check("simultaneous", bool(prod(attaches[1:])))
        check("disallowed reuse", not prod(attaches[:2]))  # same two output slots
        bad = prod([background, exp(add(*attaches[1:])), *tilde])
        check("missing mass detected", bad != sub)
        for i in range(4):
            altered = tilde[:]
            altered[i] = add(tilde[i], scale(attaches[i], 2))
            check("wrong sign detected",
                  mul(prod([background, *altered]), exp(add(*attaches))) != sub)

        # Every physical and equation sublist, including the empty one.
        for subset in range(1 << 10):
            omit = sum(1 << j for j in range(8) if subset >> j & 1)
            omit += sum(3 << j for j in (11, 13) if subset >> ((j+5)//2) & 1)

            def at(p):
                return restrict(p, omit)

            reduced = prod([at(background)] + [add(at(p), at(d))
                                               for p, d in zip(tilde, attaches)])
            check("restriction", at(sub) == reduced)


def calibration(bil):
    mul, inv = bil["mul"], bil["inverse"]
    Y = [[F(3), F(1)], [F(-2), F(1)]]
    G = [[F(3), F(-2)], [F(1), F(4)]]

    def scale(x, m):
        return [[x * w for w in row] for row in m]

    check("Gram positive", G[0][0] > 0 and
          4*G[0][0]*G[1][1] > (G[0][1] + G[1][0])**2)
    check("order matters", mul(Y, G) != mul(G, Y))
    # g^2=4/beta here, with d_N=1/2 after modulus conversion. Construct
    # the measurements in bare units and recover the vector from both.
    for mesh, g, sign in product((3, 5, 9), (F(1, 2), F(1, 8)), (1, -1)):
        a, d = F(1, mesh**2), F(1, 2)
        ht = F(3, 7)
        current = mesh * d * ht / g
        prefactor = current * g**2 / (4*ht*mesh**3)
        check("shift units", prefactor == a*d*g/4)
        Z = scale(g**2/4, Y)
        for i in range(16):
            I = [[sign * F(i-3, 19)], [sign * F(2*i+1, 7)]]
            raw = scale(a*d*g*g, I)
            measure = mul(mul(G, inv(scale(a, Z))), raw)
            recovered = mul(inv(G), measure)
            check("mass projection", recovered == scale(2, mul(inv(Y), I)))
            check("wrong order detected",
                  recovered != mul(inv(scale(a, Z)), mul(G, raw)))
        for im in (F(357016, 10**6), F(363305, 10**6)):
            gamma = [[F(0)], [sign*im/2]]
            check("gamma normalization", scale(4*d, mul(inv(Y), gamma)) ==
                  scale(sign * im, mul(inv(Y), [[F(0)], [F(1)]])))


def convolution(a, b, step=1):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[i + step*j] += x*y
    return out


def box(n, m):
    one = Counter(range(-(n//2), n//2 + 1))
    return reduce(convolution, [one]*m)


def four_boxes():
    for n, m in product((3, 5, 9), repeat=2):
        composite = convolution(box(n, 4), box(m, 4), n)
        check("composed box", composite == box(n*m, 4))
        check("wrong power detected", composite != box(n*m, 5))
        h = n*m
        # Constant residue counts kill the nonprincipal Fourier aliases.
        for j in range(h):
            check("principal", sum(v for k, v in composite.items() if k % h == j) == h**3)
        check("radial integral", (F(1, 2)-F(1, 3))/h**2 == F(1, 6*h**2))


def shifted_integral(bil):
    # Keep the entire source polynomial. Its four auxiliary variables
    # permit a cubic, two bilinears or arbitrary proper sublists.
    keys = ("times plus scaled exponential quadratic combine substitute integrate "
            "mul transpose inverse IDENTITY rank").split()
    times, plus, scaled, exp, q, mv, sub, integrate, mul, tr, inv, eye, rank = (
        bil[k] for k in keys)
    n = 4
    ci = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    f = [[1, -1, 0, 1], [0, 1, 1, 0], [1, 0, 0, 2]]
    v = [[0, 1, 0, -1], [1, 0, 2, 0]]
    generators = [{1 << k: F(1)} for k in range(13)]
    lam, xi, eta, th = (generators[i:j] for i, j in ((0, 4), (4, 7), (7, 9), (9, 13)))
    u, r = mv(tr(f), xi), mv(tr(v), eta)
    th_r = [plus(x, y) for x, y in zip(th, r)]
    kappa = mv(ci, [plus(x, y) for x, y in zip(u, r)])
    half = q(th, ci, th, True)
    cross = plus(q(u, ci, r), q(r, ci, r, True))
    direct = q(th, eye[n], kappa)
    for pairs in range(3):
        s = [[F(int(j == i+1 and i % 2 == 0 and i < 2*pairs)
                - int(i == j+1 and j % 2 == 0 and j < 2*pairs))
              for j in range(n)] for i in range(n)]
        check("saturation rank", rank(s) == 2*pairs)
        d = mul(ci, s)
        check("charge convention", mul(inv(ci), d) == s)
        gaussian = q(lam, s, lam, True)
        actual = plus(gaussian, q(xi, mul(f, d), lam))
        actual = plus(plus(actual, q(th_r, eye[n], lam)), half, -1)
        square = q(mv(tr(mul(f, d)), xi), ci, u, True)
        raw = integrate(exp(actual), n)
        corrected = times(exp(scaled(-1, square)), raw)
        base = integrate(exp(plus(gaussian, q(th, eye[n], lam))), n)
        phi = times(exp(scaled(-1, half)), base)
        phi = sub({m >> 9: x for m, x in phi.items()}, n, th_r)
        shifted = times(exp(plus(cross, direct)), phi)
        check("full shifted source", corrected == shifted)
        check("nonempty", bool(shifted))
        check("zero body", (0 not in shifted) == (pairs < 2))
        check("missing incidence detected", shifted != times(exp(cross), phi))
        if pairs:
            check("uncorrected detected", raw != shifted)
        # At rank zero only eta and th can saturate the four letters.
        # Two eta directions force at least two th. The chosen ordinary
        # directions span the remaining null space at rank two.
        for k in range(5):
            present = any((m >> 9).bit_count() == k for m in shifted)
            check(f"{k} slots", present == (k >= max(0, n-2*pairs-len(eta))))


def reviews():
    groups = {
        "paths": ("197f044935a032625c90707a183294e83d1880b3", "parity response paths"),
        "triples": ("887dfed9bbf91c68852bf320a860c0cfd2820d87", "amplitudes even triples"),
        "mass": ("5b6add727db445cfd82c29798501c7f427899590", "axial mass limit"),
        "bilinear": ("652fd881346993c841ccecf0a4b4fec732d4e4a1", "insertions bilinear"),
        "completion": ("5a2f73a3197c6663da9688644295ba3912b8a3f1", "residual completion"),
        "scope": ("b20be20d23d8414e765f3f06e7788fc08b606b01", " ".join(PINS)),
    }
    covered = Counter()
    for group, (digest, keys) in groups.items():
        path = HERE / f"hybrid_{group}_review_dec28.md"
        text = path.read_text(encoding="utf-8")
        check("review", blob(path) == digest and "ACCEPT" in text)
        for key in keys.split():
            check("reviewed blob", PINS[key][1] in text)
            covered[key] += 1
    check("scope and technique", covered == Counter({i: 2 for i in PINS}))


def exponents():
    # Cut ratio m_s=M^t. Include the terminal t=1 and the earliest t=0.
    for n in range(18):
        for j in range(n+1):
            for step in range(41):
                t = F(step, 40)
                gain = 1 + F(n, 2)
                initial = -1 - F(3*n, 2) - j
                at_cut = initial + (1-t)*gain
                check("component", at_cut == -n - j - t*gain)
                if not n:
                    check("even singleton", at_cut == -t)
                if n > 0 and n % 2 == 0:
                    check("mixed number", at_cut + 4*t <= -j)
                    check("critical", (at_cut + 4*t == -j) == (n == 2 and t == 1))
                for h in range(1, n+1):
                    check("joining", 1 + F(n-h, 2) + F(h, 2) == gain)
    for step in range(41):
        t = F(step, 40)
        for first in range(step+1):
            r = F(first, 40)
            check("summed odd", (-F(9, 10)*5*t + t/2 + 4*r)/6 <= 0)
            check("summed even", -t + 4*r/6 <= 0)
        check("early stop", -1 - t/2 + F(3, 2)*(t-1) <= -F(3, 2))
        for h, cost, extra in ((0, 3, 0), (1, F(7, 2), 2), (2, 3, 3)):
            final = -1 - F(3*h, 2) + (1-t)*(4-cost)
            check("incident group", final == -extra - (t/2 if h == 1 else t))
    for k in range(2, 30):
        loss = 4 + F(k-1, 4)
        direct = F(3, 2)+F(5*(k-1), 2)-loss
        check("bilinear cycle", direct == F(9*k-19, 4) and 1+direct >= F(3, 4))
        check("ordinary cycle", F(5*k, 2)-loss >= F(3, 4))
    # Projection plus leakage from an empty word, on signed test arrays.
    # The carrier price is gained on the first entry into the spin block.
    for g, m in product((F(1, 3), F(1, 7), F(1, 13)), (3, 9, 27)):
        u, s, envelope, paid = F(1), -g, F(1)+g, g
        transfer, reading = F(1), F(0)
        for i in range(13):
            empty = (-1)**i*u - s/2
            spin, z = (s-g*u)/2, (g*u+s)/2
            paid += g*envelope
            envelope *= 1 + g
            transfer /= m
            reading += transfer*z
            check("carrier price", abs(spin)+abs(z) <= paid)
            check("whole array", abs(empty)+abs(spin) <= envelope)
            check("lifted sum", abs(reading) <= paid/(m-1))
            u, s = empty, spin
    check("older tail", 2*(-F(3, 4)+F(1, 4)) == -1)


def rotations():
    def eps(q):
        inv = sum(q[j] > q[k] for j, k in combinations(range(3), 2))
        return (-1)**inv if len(set(q)) == 3 else 0

    # Determinant-one signed permutations give the invariant tensors in
    # degrees one, two and three. Shared and independent readings differ.
    rotations = []
    for p, signs in product(permutations(range(3)), product((-1, 1), repeat=3)):
        if eps(p) * signs[0]*signs[1]*signs[2] == 1:
            rotations.append(tuple(signs[i]*int(p[i] == j)
                                   for i, j in product(range(3), repeat=2)))
    check("proper rotations", len(set(rotations)) == 24)
    for degree in range(1, 4):
        for rows in product(range(3), repeat=degree):
            for cols in product(range(3), repeat=degree):
                positions = [3*i+j for i, j in zip(rows, cols)]
                answer = sum(reduce(lambda x, k: x*r[k], positions, 1)
                             for r in rotations)
                if degree == 1:
                    expected = 0
                elif degree == 2:
                    expected = 8*int(rows[0] == rows[1] and cols[0] == cols[1])
                else:
                    expected = 4*eps(rows)*eps(cols)
                check("projector", answer == expected)
    mean = sum(r[0] for r in rotations)/F(24)
    common = sum(r[0]*r[0] for r in rotations)/F(24)
    check("shared connector", common == F(1, 3) and common != mean**2)


def events():
    # Compare ordered inner/outer differences directly with the mixed
    # divided differences of all pair multipliers. Tests have spin signs.
    n = 9

    def move(x, index, direction):
        y = list(x)
        y[index] += direction
        return tuple(y)

    def profile(x):
        v = sum((i+1)*(a % n+2)**2 for i, a in enumerate(x))
        return (-1)**(sum(a//n for a in x) % 2)*v

    def multiplier(x):
        return int(all((a-b) % n not in (0, 1, n-1) for a, b in combinations(x, 2)))

    def diff(f, i):
        return lambda x: F(f(move(x, i, 1))-f(move(x, i, -1)), 2)

    for k in (1, 2, 3):
        positions = list(product(range(n), repeat=k))
        raw, current = (2, -3, 4), (5, 2, -1)
        ordered = Counter()
        # R, -C applied after multiplication, C applied to input.
        for branch in product((0, 1, 2), repeat=k):
            f, weight = profile, 1
            for i, b in enumerate(branch):
                weight *= (raw[i], -current[i], current[i])[b]
                if b == 2:
                    f = diff(f, i)

            def g(x, f=f):
                return multiplier(x)*f(x)

            for i, b in enumerate(branch):
                if b == 1:
                    g = diff(g, i)
            for x in positions:
                ordered[x] += weight*g(x)

        changed = 0
        for x in positions:
            expected = 0
            for shift in product((-1, 0, 1), repeat=k):
                moved = tuple(a+h for a, h in zip(x, shift))
                factors = F(profile(moved))
                terms = {x: 1}
                for i, h in enumerate(shift):
                    if h == 0:
                        factors *= raw[i]
                    else:
                        factors *= F(h*current[i], 2)
                        terms.update({move(y, i, h): -v for y, v in terms.items()})
                expected += factors*sum(c*multiplier(y) for y, c in terms.items())
            check("difference", expected == ordered[x])
            plain = multiplier(x)*profile(x)*reduce(lambda a, b: a*b, raw[:k], 1)
            if expected != plain:
                changed += 1
                check("incident support", any(min((a-b) % n, (b-a) % n) <= 3
                                              for a, b in combinations(x, 2)))
        check("difference sensitivity", (changed > 0) == (k > 1))


if __name__ == "__main__":
    pairs, bilinear = source_tests()
    reviews()
    exponents()
    rotations()
    events()
    four_boxes()
    calibration(bilinear)
    shifted_integral(bilinear)
    coefficients(pairs)
    for name, count in sorted(TALLY.items()):
        print(f"{name:28} {count:7d}")
    print(f"PASS {sum(TALLY.values())} finite checks. No cutoff or volume limit tested.")
