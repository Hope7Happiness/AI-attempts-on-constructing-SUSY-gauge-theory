"""Exact finite checks of the original intersecting product calculations, #305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
The small exterior algebra tests identities on shifted polynomials. The
finite power counts and translation tests check specific steps only.
They do not test analytic estimates or imply convergence of the theory.
"""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parent
COUNT = Counter()
PINS = {
    "registry": (17, "83d1e2117f7a077d4a060be1e04f6446dfe6a533"),
    "costs": (17, "67612a1688c5ef9ef4ceeae9ade6bdd9af2f9c33"),
    "numbers": (13, "14a67341612bd4fc85a2af28399f8f97ed5a08b6"),
    "components": (17, "c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced"),
    "parity": (9, "be7104b94ba2f0e395163d7a4281e9b13b0cdd86"),
    "column": (11, "8b53a6305e4ed052d2781c6b56e5a587eae67f4f"),
    "local": (8, "a3fd7fa824880797a5f6365857712b812c2504fe"),
    "averages": (12, "aa41eaf2c711b2c2e00d93df95cd6ac2a6d46d05"),
    "terminals": (15, "d68eb15dcf4a7dc647e71e778c2013fb599f8c3e"),
    "orbit": (11, "c9c2336e1a2e414f79ea107b0c6085b9b06830f0"),
    "singlets": (14, "620df1fb147ddb32333107c16c7fad3d9828ae4d"),
    "measured": (17, "7cb809012ee2ecf5376540631c5a1e0511b2ef3d"),
    "limits": (19, "8fe3adbef42a26484a463615a3003f1d0d25aedf"),
}
REVIEWS = {
    "numbers": ("02d5d0bc01f48dcfa23774bb2307ea46979d5c35", "registry costs numbers"),
    "column": ("ae28efa5541762e9a9409a5480d6d65ee508bbee", "components parity column"),
    "terminals": ("f8655e3b21fe90c2bbdb9ab203d545581c3726d2", "local averages terminals"),
    "limits": ("1540b134275b9b978fb9665e8c3fdc2c0c0b13cc", "orbit singlets measured limits"),
    "scope": ("90cd37f0ab835ac7d6f272bc487aefe866653c8a", " ".join(PINS)),
}


def check(tag, truth):
    if not truth:
        raise AssertionError((tag, COUNT))
    COUNT[tag] += 1


def blob(p):
    raw = p.read_bytes()
    return sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def sources():
    for key, (n, digest) in PINS.items():
        note = ROOT / f"overlap_collision_{key}_dec28.md"
        check("proof", blob(note) == digest)
        data = note.read_text(encoding="utf-8")
        paths = re.findall(r"\]\(([\w./-]+\.md)\)", data)
        refs = re.findall(r"\]\(([\w./-]+\.md)\)\s+\*\*([a-f0-9]{40})\*\*", data)
        check("coverage", len(paths) == len(refs) == len(set(paths)) == n)
        for path, sha in refs:
            check("input", blob(ROOT / path) == sha)
    covered = Counter()
    for group, (digest, keys) in REVIEWS.items():
        note = ROOT / f"collision_{group}_review_dec28.md"
        data = note.read_text(encoding="utf-8")
        check("review", blob(note) == digest and "ACCEPT" in data)
        for key in keys.split():
            check("reviewed proof", PINS[key][1] in data)
            covered[key] += 1
    check("technical and scope", covered == Counter({key: 2 for key in PINS}))
    helper = ROOT / "check_overlap_local_pairs_dec28.py"
    check("helper", blob(helper) == "0c2e395cc971142912b9d05364e60e373cb9851d")
    return runpy.run_path(str(helper))


def contacts(ext):
    """Use four fine generators and one external algebra on every history.

    The two bilinears use commuting square-zero labels (adjacent pairs).
    One is passive. A compact odd term can compete with the active double
    for its position. An auxiliary two-valued variable is kept jointly
    with a path scalar. All three saturation ranks enter a single linear
    functional, with no division on its singular summands.
    """
    add, mul, scale, exp = (ext[k] for k in ("add", "mul", "scale", "exp_even"))
    unit = {0: 1}
    a, b, c, d, rho, x, y, z, r, s, eta, out = (
        {1 << i: 1} for i in range(12))
    left, right = {3 << 12: 1}, {3 << 14: 1}
    labels = (rho, x, y, z, r, s, eta, left, right)

    def mask(*items):
        return sum(next(iter(item)) for item in items)

    def drop(poly, omitted):
        return {key: val for key, val in poly.items() if not key & omitted}

    def word(*args):
        return reduce(mul, args, unit)

    def neg(poly):
        return scale(poly, -1)

    def logarithm(poly):
        check("vacuum", poly.get(0) == 1)
        inc = add(poly, neg(unit))
        total, power = {}, unit
        for k in range(1, 10):
            power = mul(power, inc)
            total = add(total, scale(power, F((-1)**(k+1), k)))
        check("finite logarithm", not power and exp(total) == poly)
        return total

    densities = (unit, exp(mul(a, b)), exp(add(mul(a, b), mul(c, d))))

    def read(poly, density):
        return {m ^ 15: t for m, t in mul(density, poly).items() if m & 15 == 15}

    def integrate(poly):
        return add(*(read(poly, q) for q in densities))

    check("one normalization", [read(unit, q) for q in densities] == [{}, {}, unit])
    check("saturation", all(read(word(a, b, c, d), q) == unit for q in densities))
    # Symbols for the two physical subtractions and a passive replacement.
    base = scale(mul(left, right), 31)
    direct = mul(rho, add(x, scale(z, -3)))
    attach = mul(direct, add(mul(a, c), scale(mul(b, d), 2)))
    extra = mul(direct, add(scale(left, 37), scale(right, -11),
                            scale(mul(left, right), 7)))
    check("zero singleton", integrate(attach) == {})
    check("no reuse", mul(extra, attach) == {})
    local = word(left, x, y)
    seen = []
    for g in (-1, 1):
        v = scale(r, g)
        shifts = (add(x, v), add(y, z, eta), add(y, s), add(z, s, eta))
        u, w, t, h = (add(i, j) for i, j in zip((a, b, c, d), shifts))
        # Three local equations, two transported, one ordinary, one output.
        background = exp(add(mul(add(x, z, s), eta), mul(eta, c),
                             mul(add(y, r, d), out)))
        row = mul(rho, add(scale(w, 3), word(u, w, h)))
        active = word(left, u, t)
        passive = word(right, b, d)
        compact = scale(word(rho, left, h), 5)
        scalar = word(left, v, s)
        check("polarized double", active[mask(left, x, y)] == 1 and
              active[mask(left, r, s)] == g)
        check("compact competition", not mul(compact, scalar))
        check("passive", drop(passive, mask(x, y, z, r, s, eta)) == passive)
        # Factor before reading the coefficient. This keeps all disjoint
        # placements, including the compact term of the raw product.
        factors = [background, add(unit, row), add(unit, active),
                   add(unit, passive), add(unit, compact)]
        raw = word(*factors)
        untreated = integrate(raw)
        check("local pair", untreated.get(mask(left, x, y)) == 1)
        check("pure corrected", not any(untreated.get(mask(i, j))
                                         for i, j in combinations((x, y, z, r, s), 2)))
        check("active test", not untreated.get(mask(right, x, y)))
        check("simultaneous cohit", bool(untreated.get(mask(rho, x, y, z))))
        check("local cohit on paths", bool(untreated.get(mask(rho, r, y, s))))
        check("discarded compact detected", integrate(word(*factors[:-1])) != untreated)
        check("passive change detected",
              integrate(word(*factors[:3], add(unit, word(right, w, h)),
                             factors[-1])) != untreated)

        residual = word(raw, exp(neg(attach)))
        vacuum = drop(integrate(residual), mask(r, s, out))
        connected = logarithm(vacuum)
        check("centered identity", mul(exp(neg(connected)), vacuum) == unit)
        check("connected local double", connected[mask(left, x, y)] == 1)
        check("pure triple unchanged", connected[mask(rho, x, y, z)] ==
              untreated[mask(rho, x, y, z)])
        elementary = mask(x, y, z, eta)
        K = {m: t for m, t in connected.items()
             if m & mask(rho) and (m & elementary).bit_count() == 1}
        check("mixed extraction", any(m & mask(left, right) for m in K))
        check("passive term matters",
              connected != logarithm(drop(untreated, mask(r, s, out))))
        check("proper sublist matters", any(vacuum.get(m) != v for m, v in K.items()))
        for keep, path, subtract in product((0, 1), repeat=3):
            fine = add(scale(attach, keep-1), scale(scalar, path-1))
            numbers = add(base, K, scale(extra, keep), scale(local, subtract))
            before = word(raw, exp(fine))
            result = word(exp(neg(numbers)), integrate(before))
            check("integrand inverse", mul(before, exp(neg(fine))) == raw)
            check("number inverse", mul(result, exp(numbers)) == integrate(before))
            check("untouched physical", drop(result, mask(x, y, z, r, s, eta)) ==
                  drop(mul(exp(neg(base)), untreated), mask(x, y, z, r, s, eta)))
            # Independent construction with the path scalar erased inside
            # its own occurrence, and the full passive physical coefficient.
            chosen = add(active, scale(scalar, path-1))
            remaining = word(background, add(unit, chosen), add(unit, passive))
            sub = integrate(word(remaining, add(unit, row, compact, neg(attach))))
            common = exp(neg(add(base, scale(local, subtract))))
            restored = add(integrate(mul(remaining, attach)),
                           neg(mul(extra, integrate(remaining))))
            expected = mul(common, add(mul(exp(neg(K)), sub),
                                        scale(restored, keep)))
            check("complete restoration", result == expected)
            check("wrong scalar sign detected", result != mul(exp(scale(extra, 2)), result))
            check("double on complement",
                  result.get(mask(left, x, y), 0) == 1-subtract and
                  result.get(mask(left, r, s), 0) == g*path)

            for choose in range(1 << len(labels)):
                omitted = mask(*(item for i, item in enumerate(labels) if choose >> i & 1))

                def restrict(poly):
                    return drop(poly, omitted)

                changed = add(mul(exp(neg(restrict(K))), restrict(sub)),
                              scale(restrict(restored), keep))
                check("every restriction",
                      drop(result, omitted) == mul(restrict(common), changed))
            if (keep, path, subtract) == (1, 1, 0):
                seen.append((g, result[mask(left, r, s)]))
    check("joint history", sum(t for _, t in seen) == 0 and
          sum(g*t for g, t in seen) == 2)


def powers():
    # Use twice the M exponents where possible. Check the connected
    # reading on each interval endpoint and scale interpolation between.
    E = {(0, 0, 2, 0), (0, 0, 1, 1), (0, 1, 2, 0), (1, 0, 3, 0)}
    found = set()
    for u, k, h, j in product(range(2), range(9), range(10), range(7)):
        n = h+j
        if n == 0:
            continue
        initial = u-2*k-3*n-2*j
        for i in range(13):
            cut = F(i, 12)
            gain = 2*k+n+u
            level = initial+(1-cut)*gain
            check("root interpolation", level == 2*(u-n-j)-cut*gain)
            # If the physical slot carries a local label, keep it
            # inside that part. Otherwise use the pure slot price.
            separate = u*cut-2*n-2*j-cut*(2*k+n)
            check("separate parts", separate <= level)
            if u and n == 1:
                # Vacuum with one equation uses the stronger price,
                # and one ordinary already has this profile order.
                if not j:
                    level = -2-2*k*cut
                    check("unshifted equation", separate == level)
                w = 3-j-k
                check("critical exponent", level+8*cut == -2+2*cut*(w+1))
                for l in range(max(0, w+1)):
                    check("Taylor order", level+(8-2*l)*cut <= 2*(w-l))
                if w >= 0:
                    check("Taylor remainder", level+(6-2*w)*cut == -2)
                else:
                    check("already small", level+8*cut <= -2)
            elif (u+n) % 2 == 0:
                key = (u, k, h, j)
                if level+8*cut > -2:
                    found.add(key)
                if key not in E:
                    check("higher logarithm", level+8*cut <= -2)
            if n+j >= 2:
                check("local suppression", max(level, separate) <= (-2 if u else -4))
        if h == 1 and not j and not u and k:
            check("one shifted bilinear", initial == -4+1-2*k)
    check("vacuum exceptions", found == E)
    check("column even", -F(4, 5)+F(9, 2)/10 == -F(7, 20))
    check("column odd", -F(4, 5)+F(11, 2)/10 == -F(1, 4))
    check("wrong odd price detected", (F(7, 5)-F(1, 2))/10 < F(1, 10))
    for u, p in product((0, 1), range(6)):
        sigma = F(-3, 2) if not u and p % 2 else F(1, 2) if u and p else 0
        # Worst charged contribution of one still available equation.
        direct = (0 if p else -F(1, 2)) if u else -2
        column = -F(8, 5) if not u and p % 2 else (0 if u and p else -F(1, 10))
        check("local comparison", max(direct, column) <= sigma-F(1, 10))

    # Every endpoint can seek a fixed target (-1) or any different
    # walk, even if the two meet at their physical insertion.
    for n in range(1, 6):
        for arrow in product(*[[j for j in range(-1, n) if j != i]
                               for i in range(n)]):
            live = set(range(n))
            while True:
                targets = {arrow[i] for i in live}
                if live <= targets:
                    break
                live.intersection_update(targets)
            cycles = []
            while live:
                start = i = min(live)
                length = 0
                while i in live:
                    live.remove(i)
                    length += 1
                    i = arrow[i]
                check("cycle", i == start and length >= 2)
                cycles.append(length)
            leaves = n-sum(cycles)
            # Four times each exponent. Charge four plus a quarter
            # per remaining vertex on a cycle and a quarter per leaf.
            count = leaves+sum(16+t-1 for t in cycles)
            excess = 10*n-count
            check("compact", excess-2 >= 1)
            check("unconsumed", excess-2 >= 1)
            check("improvement", excess+4-6 >= 1)
            if excess-6 < 1:
                check("exception", not leaves and cycles in ([2], [2, 2]))
                # Direct hit on U, or a designated double. A terminal
                # either removes a slot or supplies one centered letter.
                for start in (1, 3):
                    for hits in range(n+1):
                        check("one odd group", (start+n-2*hits) % 2 == 1)
                check("odd price", excess-6+6 >= 1)
    for i in range(21):
        H = F(1, 2)+F(i, 200)
        check("short slot", F(7, 2)*H-F(3, 2) >= F(1, 4))
        check("short gauge", 3*H >= F(3, 2))
        check("inspection margin", F(2, 3)-H >= F(1, 15))


def placements():
    # Count each charged variable in the prefix of cuts at which it
    # has arrived. A column exit can change the parity on all later cuts.
    ratios = (3, 9, 3, 27)
    choices = [(n, e, a) for n in range(4) for e in range(min(1, n)+1)
               for a in range(n-e+1)]
    missed = 0
    for history in product(choices, repeat=len(ratios)):
        wanted = left = right = exits = 0
        demanded = available = 1
        for jump, (arrive, leave, first) in zip(ratios, history):
            wanted += arrive
            left += first
            right += arrive-leave-first
            exits += leave
            check("complementary parity", (left+right+exits-wanted) % 2 == 0)
            demanded *= jump**(3*(wanted % 2))
            available *= jump**(3*(left % 2 + right % 2)+5*exits)
            check("paid exits", available >= demanded)
            if not exits and not (left+right) % 2 and available > 1:
                missed += 1
    check("total parity insufficient", missed > 0)

    # A numerical extraction at an intermediate cut is neutral on
    # that prefix and every subsequent prefix. Keep its older charges.
    def weight(mask, through):
        value = 1
        for i in range(through+1):
            prefix = (1 << (2*i+2))-1
            if (mask & prefix).bit_count() % 2:
                value *= ratios[i]**3
        return value

    old = 0
    for final in range(4):
        table = [weight(i, final) for i in range(1 << (2*final+2))]
        for m, price in enumerate(table):
            if not m.bit_count() % 2:
                check("earlier scalar", price == weight(m, 3))
                old += int(price > 1)
            piece = m
            while True:
                check("join", price <= table[piece]*table[m ^ piece])
                if not piece:
                    break
                piece = (piece-1) & m
    check("later scalar charged", old > 0)

    # One-dimensional residue enumeration, with arbitrary anchors and
    # a flattened cell bump. Take the tensor fourth power for the volume.
    for side, factor, depth in product((3, 9), (3, 9), (1, 3, 9)):
        H = factor*depth
        M = side*H
        for cell in range(side):
            lo = cell*H

            def bump(v):
                t = (v-lo) % M
                return 2 if t < H else int(t == H or t == M-1)

            measured = sum(bump(v) for v in range(M))
            check("cell support", measured == 2*H+2)
            for anchor in (-M, -4, 0, 3, M+1):
                total = 0
                for v0 in range(factor):
                    for translated in range(M//factor):
                        v = v0+factor*((translated-anchor) % (M//factor))
                        test = factor*translated+v0-factor*anchor
                        check("residue lift", bump(v) == bump(test))
                        total += bump(test)
                check("translated bump", total**4 == measured**4)
        # Formula (3) before absorbing the first-step ratios. The
        # weight-three propagation costs H/factor once in four dimensions.
        cost = F(factor**4 * depth, M**4)
        check("charged cell", cost == F(factor**3, side**4 * H**3))
        volume = F(1, side**4)
        check("two readings", cost*volume*side**8*F(1, side**3) ==
              F(factor**3, M**3))
        check("wrong placement detected", cost*side**8*F(1, side**3) >
              F(factor**3, M**3))


if __name__ == "__main__":
    contacts(sources())
    powers()
    placements()
    for name, n in sorted(COUNT.items()):
        print(f"{name:32} {n:7d}")
    print(f"PASS {sum(COUNT.values())} finite checks. No analytic limit tested.")
