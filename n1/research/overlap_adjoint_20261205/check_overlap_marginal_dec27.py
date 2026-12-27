#!/usr/bin/env python3
"""Exact checks for weight-four hits and the measured gauge equation.

Li Botao, operator. OpenAI Codex GPT-6 /root, issue 305.
These finite identities test the calculations at fixed degree.
They do not establish either of the two limits.
"""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
from random import Random
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parent
PINS = {
    "action": "66598fccb82da60918af05e0fa2f2da9ce6daeb5",
    "action_review": "3bf337e9fbb5363bd47469b9c9dc8c70b782eb88",
    "current": "ded8854379930864d38f6ac3f2b21acf75ce1a54",
    "current_review": "b739dbc19cf5e1638879d2567fd6a8a9e09b1a71",
    "gauge": "ec581b658b70975412b0f395bc928f2358c1d897",
    "gauge_review": "952e63de9bcf6ff0ee83ab39d1df37b6df4788ea",
    "hits": "040b0ea1ceb9c61557941c00b36f3505e49a0d6d",
    "hits_review": "7f3340d4fc6b7c53672ee80be330f038d901dcb3",
}


def blob(name):
    data = (ROOT / name).read_bytes()
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


VAR = "check_overlap_variation_dec27.py"
if blob(VAR) != "4c1ab28043e740598918acf693aff7736696f5c2":
    raise ValueError(VAR)
var = runpy.run_path(str(ROOT / VAR))
array, add, mm, inverse, exterior, entry = (var[k] for k in
    ("matrix", "plus", "mm", "inverse", "exterior", "signed_entry"))


def parts(b):
    a = b
    while True:
        yield a
        if not a:
            return
        a = (a - 1) & b


def combine(mats):
    data = list(mats)
    return array(lambda i, j: sum(a[i][j] for a in data), len(data[0]))


def recover(h):
    def get(i, k):
        rest = [j for j in range(4) if j not in (i, k)]
        j = rest[0]
        if i != k:
            return entry(h, k, j, i, j)
        l = rest[1]
        return (entry(h, i, j, i, j) + entry(h, i, l, i, l) - entry(h, j, l, j, l))/2
    return array(get)


def act(step, col):
    # All coefficients are indexed by square-free subsets.
    # The two entries are projected and raw, with independent receivers.
    def component(b, i):
        return sum(step[b ^ a][i][k] * col[a][k] for a in parts(b) for k in range(2))
    return [(component(b, 0), component(b, 1)) for b in range(len(col))]


def total(steps, col, output):
    for step in steps:
        col = act(step, col)
    return [sum(output[b ^ a][k]*col[a][k] for a in parts(b) for k in range(2))
            for b in range(len(col))]


def restore(steps, col, output, fault=""):
    result = [0]*len(col)
    for t in range(len(steps)+1):
        pos, neg = [], []
        for x, y in col:
            h = x+y
            pos.append((0, h))
            neg.append((x-h, y) if fault == "receiver" else (x, y+h if fault == "sign" else y-h))
        rem = steps[t:]
        emitted = total(rem, pos, output)
        if fault == "complement":
            emitted = [total(rem, [v if a == b else (0, 0) for a, v in enumerate(pos)],
                             output)[b] for b in range(len(col))]
        result = [r+c for r, c in zip(result, emitted, strict=True)]
        col = act(steps[t], neg) if rem else neg
    return [r+c for r, c in zip(result, total([], col, output), strict=True)]


def haar(word):
    # Coordinates of a unit quaternion with uniform surface measure.
    counts = Counter(word)
    if any(k % 2 for k in counts.values()):
        return Q(0)
    return Q(prod(prod(range(1, k, 2)) for k in counts.values()), prod(range(4, 4+len(word), 2)))


def vary(word, other, i, incoming=True):
    # Left multiplication by quaternion unit i and the transported
    # incoming derivative, equivalent to right multiplication by i.
    j, k = 1+i % 3, 1+(i+1) % 3
    images = {0: (-1, i), i: (1, 0), j: (-1, k), k: (1, j)}
    val = Q(0)
    for p, a in enumerate(word):
        sign, b = images[a]
        factor = (2 if a in (0, i) else 0) if incoming else 1
        val += sign*factor*haar(word[:p]+(b,)+word[p+1:]+other)
    return val


class Marginal(unittest.TestCase):
    def test_pins(self):
        evident = {}
        for name, digest in PINS.items():
            file = f"overlap_marginal_{name}_dec27.md"
            self.assertEqual(blob(file), digest, file)
            doc = (ROOT / file).read_text()
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            if name.endswith("_review"):
                self.assertIn(PINS[name[:-7]], doc)
                self.assertIn("ACCEPT", doc.upper())
            for ref, pin in re.findall(r"\]\(([^):]+\.(?:md|py))\)\s+\*\*([0-9a-f]{40})\*\*", doc):
                self.assertEqual(blob(ref), pin, ref)
                evident[ref] = pin
        self.assertGreaterEqual(len(evident), 30)

    def test_restore(self):
        rng = Random(30530)
        errors = Counter()
        for _ in range(16):
            n = 8
            steps = [[array(lambda i, j: rng.randint(-7, 7), 2) for b in range(n)]
                     for t in range(4)]
            col = [(Q(3), Q(-2))]+[(Q(0), Q(0))]*(n-1)
            output = [(rng.randint(-7, 7), rng.randint(-7, 7)) for _ in range(n)]
            exact = total(steps, col, output)
            self.assertEqual(restore(steps, col, output), exact)
            for fault in ("receiver", "sign", "complement"):
                errors[fault] += restore(steps, col, output, fault) != exact
        self.assertEqual(errors, {"receiver": 16, "sign": 16, "complement": 16})

    def test_net(self):
        rng = Random(30531)
        wrong = Counter()
        for _ in range(8):
            n = 16
            row = [array(lambda i, j: rng.randint(-7, 7)) for a in range(n)]
            maps = [array(lambda i, j: Q(rng.randint(-7, 7), 17)) for a in range(n)]
            maps[0] = add(var["identity"], maps[0])
            image = [array(lambda i, j: rng.randint(-7, 7), 6) for b in range(n)]
            image[0] = array(lambda i, j: i+1 if i == j else rng.randint(-4, 4) if i < j else 0, 6)
            inv = inverse(image[0])
            got = {}
            for b in range(n):
                direct = combine(mm(image[b ^ a ^ u], exterior(mm(maps[u], row[a])))
                                 for a in parts(b) for u in parts(b ^ a))
                residual = direct
                for a in parts(b):
                    if a != b:
                        residual = add(residual, mm(image[b ^ a], exterior(got[a])), -1)
                got[b] = recover(mm(inv, residual))
                expected = combine(mm(maps[b ^ a], row[a]) for a in parts(b))
                self.assertEqual(got[b], expected)
                wrong["empty"] += got[b] != add(add(expected, row[b]), mm(maps[0], row[b]), -1)
                wrong["side"] += got[b] != recover(mm(residual, inv))
                if b:
                    wrong["proper"] += got[b] != recover(mm(inv, direct))
        self.assertEqual(wrong, {"empty": 128, "side": 128, "proper": 120})

    def test_both_charges_and_central_error(self):
        rng = Random(30532)
        wrong = Counter()
        for n in range(1, 19):
            a = Q(1, 3**n)
            k, q = Q(7, 9), Q(1)+Q(1, n)
            z = k*3**n
            x = Q(n, 11)
            central = ((x+a)**3 - (x-a)**3)/(2*a)
            ordinary = 3*x**2
            self.assertEqual(a*(central-ordinary), a**3)
            e2, plus, bare = (Q(rng.randint(1, 9)) for _ in range(3))
            parts6 = [Q(rng.randint(-7, 7), 13) for _ in range(6)]
            # The bracket of Current (1) includes the factor a.
            div = -a*central*bare
            e1 = q*e2 + div/k + sum(parts6)
            current = a*bare*ordinary*z/k
            primary = -z*(e1-q*e2+plus)
            g = -z*(sum(parts6)+plus) + a*bare*(central-ordinary)*z/k
            self.assertEqual(primary-g, current)
            wrong["plus"] += primary+z*plus-g != current
            wrong["difference"] += primary+z*(sum(parts6)+plus) != current
            wrong["unit"] += -z*(e1-e2+plus)-g != current
        self.assertEqual(wrong, {"plus": 18, "difference": 18, "unit": 18})

    def test_weights(self):
        self.assertEqual(6 + 24, 30)
        for length in range(1, 9):
            for dims in product((6, 7, 8), repeat=length):
                loss = sum(8-w for w in dims)
                for beta in range(3):
                    self.assertEqual(8-loss-2*beta >= 8, beta == 0 and set(dims) == {8})
                    if 8 not in dims:
                        self.assertEqual(9-loss-2*beta >= 8, beta == 0 and dims == (7,))
        for w in range(-12, 37):
            for b in range(13):
                self.assertEqual(w-2*b >= 9, w-2*b > 8)
        self.assertEqual(-Q(1, 3)+Q(1, 12), -Q(1, 4))
        self.assertEqual(-Q(1, 2)+Q(1, 6), -Q(1, 3))
        for n in range(1, 15):
            roots = [3+j % 4 for j in range(n)]
            lhs = sum(Q(1, prod(roots[l:])**3 * prod(roots[:l])**2) for l in range(n+1))
            rhs = Q(1, prod(roots)**2) * sum(Q(1, prod(roots[l:])) for l in range(n+1))
            self.assertEqual(lhs, rhs)
            self.assertLess(lhs, Q(3, 2*prod(roots)**2))

    def test_weak_link(self):
        wrong = Counter()
        count = 0
        for k in range(4):
            for p in combinations_with_replacement(range(4), k):
                for i in (1, 2, 3):
                    for y in [()] + [(j,) for j in range(4)]:
                        # A Bernoulli draw at fixed link with conditional
                        # probability (1+q_0)/2, read together with y.
                        pull = (y, (0,)+y)
                        direct = sum(vary(w, p, i) for w in pull)/2
                        weak = -sum(vary(p, w, i) for w in pull)/2
                        self.assertEqual(weak, direct)
                        wrong["conditional"] += direct != (vary(y, p, i)+vary(y, (0,)+p, i))/2
                        wrong["incoming"] += direct != sum(vary(w, p, i, False) for w in pull)/2
                        count += 1
        self.assertEqual(count, 525)
        self.assertEqual(wrong, {"conditional": 39, "incoming": 96})


if __name__ == "__main__":
    unittest.main(verbosity=2)
