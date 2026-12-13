"""Exact positive two-mass bridge diagnostics for Issue #305.

OpenAI Codex GPT-6 /root, under Li Botao. All tests on finite rational laws.
No logarithmic rounding: ratios represent exponentials of centers and sums.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

checks = 0


def check(test):
    global checks
    assert test
    checks += 1


def bridge_grid(last, assess):
    """Return the selected pairs. assess(i,j) returns data or None for a rejection."""
    start = 0
    while start < last:
        info = assess(start, last)
        if info is not None:
            yield start, last, info
            return
        low, high = start, last
        selected = None
        while high - low > 1:
            mid = (low + high) // 2
            info = assess(start, mid)
            if info is None:
                high = mid
            else:
                low, selected = mid, info
        if low <= start:
            raise ArithmeticError("adjacent bridge rejected")
        yield start, low, selected
        start = low


def weighted_median(values, probabilities):
    partial = 0
    for val, prob in sorted(zip(values, probabilities)):
        partial += prob
        if partial >= F(1, 2):
            return val
    raise ArithmeticError("probabilities sum to less than a half")


def variation(p, q):
    return sum(abs(x-y) for x, y in zip(p, q))/2


def verify(rank, last, fields):
    # fields lists the complete positive terms (A,B,weight) in each gauge state.
    # For this rational grid (1+1/(8R))^R < 8/7. No rounded exponentials.
    step = 1 + F(1, 8*rank)
    # Piecewise linear dyadic grid, with multiplicative mesh bounded by step.
    def grid(i):
        power, part = divmod(i, 8*rank)
        return (2**power)*(1+F(part, 8*rank))
    t = 1/grid(last)
    check(step**rank < F(8, 7))
    check(all(0 <= a <= rank and b >= 0 and (a+b)%2 == 0 and w > 0
              for field in fields for a, b, w in field))

    @lru_cache(None)
    def state(i):
        s = t * grid(i)
        terms = [[w*s**a*t**b for a, b, w in field] for field in fields]
        densities = list(map(sum, terms))
        total = sum(densities)
        law = [v/total for v in densities]
        marks = [sum(v for row, field in zip(terms, fields)
                     for v, (a, b, w) in zip(row, field) if a == k)/total
                 for k in range(rank + 1)]
        mean = sum(k*p for k,p in enumerate(marks))
        check(sum(law) == sum(marks) == 1 and min(law) > 0)
        return total, densities, law, marks, mean

    def endpoint(i, terminal):
        total, densities, law, _, _ = state(i)
        raw = [sum(w for a, b, w in field if b == 0 and (terminal or a == 0))
               for field in fields]
        readings = [F(v)/d for v,d in zip(raw, densities)]
        check(min(readings) >= 0 and max(readings) <= 1)
        result = sum(v*p for v,p in zip(readings, law))
        check(result >= F(1, 2) and result*total == sum(raw))
        return result

    trials = 0
    rejected = set()

    def assess(i, j):
        nonlocal trials
        trials += 1
        left, u, p, a, m = state(i)
        right, v, q, b, n = state(j)
        ratio = right/left
        scores = tuple(y/x for x, y in zip(u,v))
        check(1 <= min(scores) <= ratio <= max(scores) <= (grid(j)/grid(i))**rank)
        dist = variation(p,q)
        check(dist <= variation(a,b) <= n-m)
        check(dist <= 1-(grid(i)/grid(j))**rank)
        check(all(sum(b[k:]) >= sum(a[k:]) for k in range(rank+1)))
        check(sum(x*r for x,r in zip(p,scores)) == ratio)
        check(sum(y/r for y,r in zip(q,scores))*ratio == 1)

        def means(center):
            first = sum(x*min(1, r/center) for x, r in zip(p, scores))
            second = sum(y*min(1, center/r) for y, r in zip(q, scores))
            check(first*center == second*ratio)
            return first, second

        check(means(ratio) == (1-dist, 1-dist))
        center = weighted_median(scores, p)
        first, second = means(center)
        if dist <= F(1,8):
            check(ratio/8 <= center <= ratio*8)
            check(min(first,second) >= F(7,64))
        if min(first,second) >= F(1,16):
            return center, first, second
        check(dist > F(1,8))
        rejected.add((i,j))
        return None

    reconstructed = F(1)
    extended = []
    for i, j, (center, first, second) in bridge_grid(last, assess):
        reconstructed *= center*first/second
        check(reconstructed == state(j)[0]/state(0)[0])
        if j < last:
            check((i,j+1) in rejected)
            check(state(j+1)[4]-state(i)[4] > F(1,8))
            extended.append((i,j+1))
    check(len(extended) < 16*rank)
    check(trials <= (16*rank+1)*(2+(last-1).bit_length()))
    check(all(sum(left <= i < right for left,right in extended) <= 2
              for i in range(last)))
    corrected = reconstructed*endpoint(last,True)/endpoint(0,False)
    vac = sum(w for field in fields for a,b,w in field if a+b == 0)
    top = sum(w for field in fields for a,b,w in field if b == 0)
    check(corrected == F(top)/vac)
    return len(extended)+1


def main():
    # One vacuum, one forced terminal state, one mixed, one complementary.
    # Scan residues in both gauge fields and count labels.
    moves = []
    for rank in (2,4,6):
        for scale, seed in product((1, 32, 2**17, 2**31), range(1,5)):
            states = [[(0,0,1),(0,2,seed),(2,0,seed)],
                      [(rank,0,scale),(rank-1,1,seed)],
                      [(1,1,seed),(0,4,1)],
                      [(0,2,seed),(2,2,1)]]
            moves.append(verify(rank, 480, states))
    check(max(moves) > 1)

    # Widely separated gauge transitions at four different log masses.
    fields = [[(2*j,0,2**power)] for j,power in enumerate((0,39,70,90,100))]
    moves.append(verify(8, 1600, fields))
    check(moves[-1] >= 3)
    # All deterministic tilt, including very large log ratios with no TV change.
    moves.append(verify(4, 480, [[(0,0,1),(4,0,2**50)]]))
    check(moves[-1] == 1)

    # Rejected and accepted trial outcomes need not be monotone.
    for last in range(1, 48):
        for salt in range(13):
            def assess(i,j):
                return (i,j) if j-i == 1 or (11*i+7*j+salt)%5 < 2 else None
            path = list(bridge_grid(last,assess))
            check(path[0][0] == 0 and path[-1][1] == last)
            check(all((i,j) == info and i < j and
                      (j == last or assess(i,j+1) is None) for i,j,info in path))
            check(all(a[1] == b[0] for a,b in zip(path,path[1:])))

    # Geometric log estimator. For a cap n, E[H_min(F,n)] and E[min(F,n)^2]
    # from the exact probability mass function and tails, censoring at n.
    for numerator in range(1,33):
        p = F(numerator,32)
        for n in (1, 2, 5, 11, 23, 64):
            mass = [(1-p)**j*p for j in range(n)]+[(1-p)**n]
            harmonic = [F(0)]
            for j in range(1,n+1):
                harmonic.append(harmonic[-1]+F(1,j))
            check(sum(mass) == 1)
            check(sum(h*w for h,w in zip(harmonic,mass)) ==
                  sum((1-p)**j/j for j in range(1,n+1)))
            check(sum(h*h*w for h,w in zip(harmonic,mass)) <=
                  sum(j*j*w for j,w in enumerate(mass)) <= (1-p)*(2-p)/p**2 <= 2048)
    print(f"{checks} exact bridge checks passed, {len(moves)} laws, "
          f"longest selected path {max(moves)}")


if __name__ == "__main__":
    main()
