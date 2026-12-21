"""Finite checks for perpendicular runs and both Wilson limit prescriptions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()


def check(label, value):
    if not value:
        raise AssertionError(label)
    checks[label] += 1


def turns(d, y):
    first = axis = None
    z = [0, 0, 0]
    h = length = 0
    place = d//3
    while place:
        for i in range(3):
            step = (y[i]//place % 3)*place
            if not step:
                continue
            if first is None:
                first = i
            if axis is None and i != first:
                axis = i
                h = place
            if axis is None:
                z[i] += step
            elif i == axis:
                length += step
            else:
                return tuple(z), h, axis, length, i, place
        place //= 3
    return tuple(z), h, axis, length, None, 0


def verify_turn(d, y):
    z, h, i, length, j, u = turns(d, y)
    if h:
        diff = tuple(y[k]-z[k] for k in range(3))
        check("initial difference", 0 <= min(diff) <= max(diff) < 3*h)
        check("initial multiple", sum(z) >= h and sum(z) % h == 0)
        if u:
            tail = [diff[k]-length*(i == k) for k in range(3)]
            check("two axes", i != j and 1 <= u <= h)
            check("run length", h <= length < 3*h and length % u == 0)
            check("tail at turn", min(tail) >= 0 and u <= tail[j] <= max(tail) < 3*u)
        else:
            check("one final direction", all(diff[k] == 0 for k in range(3) if k != i))
    else:
        check("no second move", sum(bool(x) for x in y) <= 1)
    return z, h, i, length, j, u


def geometry():
    for d in (3, 9, 27, 81):
        hist = Counter()
        placements = Counter()
        for y in product(range(d), repeat=3):
            z, h, i, length, j, u = verify_turn(d, y)
            hist[h, u] += 1
            if u:
                placements[h, u, length, i, j] += 1
        for h in {h for h, u in hist if h}:
            for t in (1, 2, 3, 5, 7):
                missing = sum(n for (v, u), n in hist.items() if v == h and u < t)
                check("omitted by place", missing <= 3*3*d//h*3*h*(3*t)**2)
        for (h, u, length, i, j), n in placements.items():
            check("fiber at fixed length", n <= 3*d//h*(3*u)**3)
    rng = Random(2702121)
    for H in (1, 3, 9, 27, 81):
        for _ in range(1800):
            d = H*3**rng.randrange(8, 13)
            N = d*rng.choice((1, 3, 4, 12))
            y = [rng.randrange(d) for _ in range(3)]
            z, h, i, length, j, u = verify_turn(d, y)
            if u < 1024*H:
                continue
            shift = [rng.randrange(N) for _ in range(3)]
            seen = []
            for axis, r, start in ((i, h, z), (j, u, [z[k]+length*(i == k) for k in range(3)])):
                low = (r+7)//8
                high = r//4
                first = low+(-(low+start[axis]+shift[axis])) % H
                count = (high-first)//H
                check("complete choices", 16*H*count >= r)
                for offset in (first, first+(count-1)*H):
                    w = [start[k]+offset*(k == axis) for k in range(3)]
                    check("positive coordinates", sum(x > 0 for x in w) >= 2)
                    check("block aligned", (w[axis]+shift[axis]) % H == 0)
                    for end in (0, H):
                        diff = y[axis]-w[axis]-end
                        check("two seam buffers", 4*diff >= 3*r and 8*(N-diff) >= r)
                        check("terminal separation", min(diff, N-diff) > 80*H)
                seen.append(tuple((start[k]+first*(axis == k)+shift[k]) % N for k in range(3)))
            plane = 3-i-j
            check("common plane", seen[0][plane] == seen[1][plane])
            check("recover turn", (seen[1][i]-length) % N == (z[i]+shift[i]) % N
                  and seen[0][j] == (z[j]+shift[j]) % N)


def incidence():
    # A block is counted by its beginning. H=1 retains arbitrary correlated masks.
    # In a periodic h-box every first line and second line is sampled uniformly.
    rng = Random(210072)
    for h in range(2, 9):
        cells = list(product(range(h), repeat=3))
        labels = [(i, point) for i in (0, 1) for point in cells]
        for trial in range(2**len(labels) if h == 2 else 300):
            if h == 2:
                mask = {e for k, e in enumerate(labels) if trial & (1 << k)}
            elif trial % 3 == 0:
                mask = {e for e in labels if e[1][2] == 0}
            elif trial % 3 == 1:
                mask = {e for e in labels if e[1][1-e[0]] in (0, 1)}
            else:
                mask = set(rng.sample(labels, rng.randrange(len(labels)+1)))
            q = len(mask)
            planes = Counter(pt[2] for axis, pt in mask)
            u = 1+trial % h
            length = h+(trial//h) % (2*h)
            # First offset ranges over a full period, the second over u steps.
            on_first = Counter((pt[1], pt[2]) for axis, pt in mask if axis == 0)
            on_second = Counter((pt[0], pt[1], pt[2]) for axis, pt in mask if axis == 1)
            bounds = Counter()
            for x, y, plane in cells:
                r = planes[plane]
                n1 = on_first[y, plane]
                n2 = sum(on_second[(x+length) % h, (y+v) % h, plane] for v in range(u))
                bounds[r, 0] += 1
                bounds[r, 1] += n1
                bounds[r, 2] += n2
                bounds[r, 3] += n1*n2
            for r in set(planes.values()) | {0}:
                check("empty side", r*bounds[r, 0] <= q*h*h)
                check("first", bounds[r, 1] <= q*h)
                check("second", bounds[r, 2] <= q*h)
                check("both", bounds[r, 3] <= q*r)
    # Ternary scales. Check the product estimate for opposite placements,
    # including the repeated first sizes and distinct counts on either side.
    for h in (3, 9, 27, 81, 243):
        for u in (3**i for i in range(6) if 3**i <= h):
            for q in (h, 2*h, h*h, h**3):
                for r in (h, 2*h, h*h):
                    for initial in (False, True):
                        if initial and r != h:
                            continue
                        empty = F(1) if initial else min(1, F(q, h*r))
                        gamma = F(q, h**3)
                        rho = F(u, h)
                        for left, right in ((empty, F(q*r, h**4*u)),
                                            (gamma, gamma/rho)):
                            check("complementary plane bands", left*right <=
                                  gamma*(gamma+F(1, h))/rho)


def normalized_intervals():
    # The actual early intervals, their translated partitions and denominators.
    # Keep every beginning on a torus with one full aligned period of offsets.
    random = Random(2702122)
    for H, h0 in product((1, 3, 9), (3**7, 3**8, 3**9)):
        h = h0*H
        for u in (3**j*H for j in range(7, 10) if 3**j <= h0):
            for phase1, phase2 in product(range(H), repeat=2):
                length = u*random.randrange(h//u, 3*h//u)
                first = list(range(((h+7)//8+phase1+H-1)//H*H,
                                  h//4+phase1-H+1, H))
                second = list(range(((u+7)//8+phase2+H-1)//H*H,
                                   u//4+phase2-H+1, H))
                n1, n2 = len(first), len(second)
                check("full first probability", F(1, n1) <= F(16*H, h))
                check("full second probability", F(1, n2) <= F(16*H, u))
                # A fixed arbitrary mask on each run. Sample uniformly, including
                # wrap and alignment. The shared plane is fixed in this count.
                shift = random.randrange(3*h)*H
                high1 = sum(((x+shift) % (3*h)//H) % 7 < 2 for x in first)
                high2 = sum(((x+shift+length) % (3*h)//H) % 5 == 0 for x in second)
                check("sample probability sum", F(high1, n1)+F(n1-high1, n1) == 1
                      and F(high2, n2)+F(n2-high2, n2) == 1)
                check("randomized joint probability",
                      F(high1*high2, n1*n2) <= F(16**2*H**2*high1*high2, h*u))
                rho = F(u, h)
                for q in (h, h**2, h**3):
                    for r in (h, h**2):
                        gamma = F(q, h**3)
                        a1 = F(q*h, h**3*n1)
                        a2 = F(q*h, h**3*n2)
                        a12 = F(q*r, h**3*n1*n2)
                        check("normalized split", a1 <= 16*H*gamma and
                              a2 <= 16*H*gamma/rho and
                              a1*a2 <= 16**2*H**2*gamma**2/rho)
                        check("normalized nonfirst pair", a12*F(q, h*r) <=
                              16**2*H**2*gamma**2/rho)
                        if r == h:
                            check("normalized first pair", a12 <=
                                  16**2*H**2*gamma/(h*rho))
                        for left, right in ((a1, a2), (a2, a1)):
                            check("error after lengths", rho**3*left*right/rho**2
                                  <= 16**2*H**2*gamma**2)
                            check("polynomial after lengths",
                                  rho**6*(rho**3*gamma*left*right)**7/rho**16
                                  <= rho**4*(16**2*H**2*gamma**3)**7)


def powers():
    for N in (36, 108, 324, 972, 2916, 8748):
        check("one continued half", F(1, 2*N)+F(N-1, 2*N) == F(1, 2))
        check("orientation", 3*(N**2//3) <= N**2 < 3*(N**2//3+1))
        for j in range(1, 7):
            a = F(1, 36*3**j)
            for d in (3**i for i in range(j+1)):
                for h in (3**i for i in range(j+1) if 3**i <= min(N, d)):
                    check("physical weight squared", (a*d)**3*F(h, d)**4/a**2 ==
                          a*h**3*F(h, d))
                    if h*h >= N:
                        check("large error", h**3*(F(1, N)+F(1, h*h))*
                              (F(N*N, h**3)+F(1, h)) <= 4*N)
                        check("large polynomial", h**24*((F(1, N)+F(1, h*h))**2*
                              F(N*N, h**3))**7 <= 4**7*N**3)
                    else:
                        check("small error", h**3*(F(1, N)+F(1, h*h)) <= 2*N)
                        check("small polynomial", h**24*(F(1, N)+F(1, h*h))**14
                              <= F(2**14, h**4))
    check("length sum for error", -1+F(3-1, 2) == 0)
    check("length sum for polynomial", -1+F(3, 8)+F(7*(3-1), 16) == F(1, 4))
    check("volume power", F(3, 16)-F(1, 2) == -F(5, 16))
    for signs in product((-1, 1), repeat=3):
        for freq in product(range(-6, 7), repeat=3):
            shifted = [x+6*y for x, y in zip(freq, signs)]
            check("three shifts", all(2*max(abs(x), abs(y)) >= 3
                                      for x, y in zip(shifted, freq)))
    for n in range(1, 9):
        for signs in product((-1, 1), repeat=n):
            check("continued signs", -2*sum(-s*(s*3) for s in signs) >= n*6)


if __name__ == "__main__":
    geometry()
    incidence()
    normalized_intervals()
    powers()
    for label, count in sorted(checks.items()):
        print(f"{label}: {count}")
    print(f"PASS {sum(checks.values())} exact assertions")
