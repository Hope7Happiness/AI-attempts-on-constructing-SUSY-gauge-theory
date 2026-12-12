"""Ordered hard products, exact counting and quadratic reserves. No integral simulation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def sorted_path(x):
    return [i for i, t in enumerate(x) for _ in range(t)]


def word(path):
    x = [0]*4
    edges = []
    for i in path:
        edges.append((tuple(x), i))
        x[i] += 1
    return edges


def filling(x, mu, b):
    path = sorted_path(x) + [mu]
    crossing = x[mu] == b-1
    end = list(x)
    end[mu] = (end[mu] + 1) % b
    target = [mu]*b*crossing + sorted_path(end)
    # Follow the physical hop and then each member of a crossing run.
    splits = []
    i = len(path) - 1
    while i and path[i-1] > mu:
        splits.append(i-1)
        path[i-1], path[i] = path[i], path[i-1]
        i -= 1
    if crossing:
        k = sum(x[:mu])
        for j in range(b):
            for pos in range(k+j, j, -1):
                splits.append(pos-1)
                path[pos-1], path[pos] = path[pos], path[pos-1]
    test("ordered boundary", path == target)
    test("swap count", len(splits) == sum(x[mu+1:]) + crossing*b*sum(x[:mu]))
    test("prefix lengths", max(splits, default=0) <= 8*b)
    test("face multiplicities", len(splits) <= 3*b*(b-1))
    return splits


def physical_edge_check(x, mu, b, splits):
    # Compute both products as free words with adjacent inverse cancellation.
    # Encode each (base point, direction) by a distinct positive integer.
    def coord(a):
        return 4*sum(c*(2*b+1)**i for i, c in enumerate(a))
    step = [4*(2*b+1)**i for i in range(4)]
    path = sorted_path(x)+[mu]
    start = [coord(q)+i+1 for q, i in word(path)]
    current = start.copy()
    stack = []
    def add(i):
        if stack and stack[-1] == -i:
            stack.pop()
        else:
            stack.append(i)
    for k in splits:
        i, j = path[k:k+2]
        base = current[k]-i-1
        test("elementary edge", current[k+1] == base+step[i]+j+1 and i != j)
        prefix = current[:k]
        for letter in prefix:
            add(letter)
        add(base+i+1)
        add(base+step[i]+j+1)
        add(-base-step[j]-i-1)
        add(-base-j-1)
        for letter in reversed(prefix):
            add(-letter)
        path[k:k+2] = [j, i]
        current[k:k+2] = [base+j+1, base+step[j]+i+1]
    for letter in current:
        add(letter)
    test("ordered free product", stack == start)


def groups():
    for b in [3, 9]:
        forest, solves = set(), set()
        for x in product(range(b), repeat=4):
            if any(x):
                forest.add(word(sorted_path(x))[-1])
            for mu in range(4):
                if x[mu] == b-1 and sum(x) == b-1:
                    solves.add((x, mu))
                splits = filling(x, mu, b)
                physical_edge_check(x, mu, b, splits)
        test("forest and solves", len(forest) == b**4-1 and len(solves) == 4
             and not (forest & solves))
        test("free links", 4*b**4-len(forest | solves) == 3*(b**4-1))
    b = 27
    for x in product((0, 1, b//2, b-1), repeat=4):
        for mu in range(4):
            physical_edge_check(x, mu, b, filling(x, mu, b))


def measures():
    # Verify each radial branch for a polynomial symmetric partition fixture.
    # The smooth cutoff uses the same reflection argument.
    def weight(x):
        t = min(1, max(0, (x-1)/2))
        return 1-3*t**2+2*t**3
    for i in range(401):
        r = F(i, 100)
        test("radial multiplicity", weight(r)+weight(4-r) == 1 and 0 <= weight(r) <= 1)
    test("radial bound", F(22, 7) < 4 and F(2, 1)-F(10, 7) >
         (F(1, 2)+F(22, 7*32))**2 and F(10, 7)**2 > 2)
    test("clip", F(3)+F(1, 16) < F(27, 8) and F(27, 8)+F(1, 16) < F(7, 2))
    for b in [3**j for j in range(1, 17)]:
        n = 3*b*(b-1)
        D = 9*3*(b**4-1)*n*8*b
        cf = 2*32**2*n*8*b
        alpha = F(1, 2*D)
        h = alpha / cf
        M = F(1000)*D*cf
        tau = h**2/(512*M)
        test("coupled choices", cf*D*tau**2 <= F(1, 2) and
             24*tau <= h/4 and 48*tau*4/(3*h) <= h/(8*M))
        for i in (0, 1, D//2, D-1, D):
            test("positive coefficients", 1-alpha*i >= F(1, 2)
                 and h-alpha*tau**2*i >= h/2)
        test("all cuts", 3*h/(4*M)-2*h/(16*M)-48*tau*4/(3*h) >= h/(2*M))
        test("composed counts", 3*(b**4-1) == (b//3)**4*240+3*((b//3)**4-1)
             and b**4-1 == (b//3)**4*80+(b//3)**4-1)


def cut_fixture():
    # Signed Hessian plus five rank-one positive forms with mixed entries.
    columns = [(3, 4), (4, -3), (1, 0), (0, 1), (1, -1)]
    for i in range(1, 17):
        for j in range(-i, i+1):
            u, v = F(i, 5), F(j, 7)
            full = u*u+v*v
            positive = [(u*a+v*b)**2 for a, b in columns]
            # H_site = 2I, H_- = -(1,-1)^T(1,-1)/4.
            signed = -(u-v)**2 / 4
            B = 2*full + sum(positive) + signed
            for bits in product((0, 1), repeat=len(positive)):
                rest = B - sum(c for c, bit in zip(positive, bits) if bit)
                test("subset reserve", rest >= F(3, 2)*full)


if __name__ == "__main__":
    groups()
    measures()
    cut_fixture()
    print("hard fiber", dict(counts), "total", sum(counts.values()))
