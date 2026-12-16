"""Both directions of the root comparison in real subspaces of paired lines."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


@lru_cache(None)
def det(X):
    if not X:
        return 1
    return sum((-1)**i*t*det(tuple(r[:i]+r[i+1:] for r in X[1:]))
               for i, t in enumerate(X[0]) if t)


def tree(I, J):
    # Ward off spurious gains at coincident sites by keeping positive weight.
    points = sorted(set(i//2 for i in I+J))
    return F(1, 5)**(len(I+J)-len(points))*F(2, 3)**max(0, len(points)-1)


def experiment(hp, hm, signs):
    # Opposite real frames. Each line gives a pair of complex coordinates.
    frame = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))
    basis = range(4)
    P = [[F(i, 2) for i in row] for row in frame]
    Q = [[F(i, 2)*(-1)**j for j, i in enumerate(row)] for row in reversed(frame)]
    modes = range(4-max(hp, hm))
    factors = [1, F(3, 5), 0, 0]
    K = {}
    for t in (0, 1):
        for i, j in product(basis, repeat=2):
            K[t, i, j] = sum(P[i][l+hp]*Q[j][l+hm]*signs[l]*(l+1)*
                             (1 if t else factors[l]) for l in modes)
    A = {(i, j): K[1, i, j]-K[0, i, j] for i, j in product(basis, repeat=2)}
    H = sum(tree((i,), (j,))*v*v for (i, j), v in A.items())
    root, mass = {}, Counter()
    for m in range(len(modes)+1):
        kp, km = m+hp, m+hm
        count = sum(comb(kp, p)*comb(km, p)*factorial(p) for p in range(1, m+1))
        err = 0
        unweighted = Counter()
        for I, J in product(combinations(basis, kp), combinations(basis, km)):
            w = tree(I, J)
            for t in (0, 1):
                T = [[K[t, i, j] for j in J]+P[i][:hp] for i in I]
                T += [[-Q[j][q] for j in J]+[0]*hp for q in range(hm)]
                val = abs(det(tuple(tuple(row) for row in T)))
                root[t, I, J] = val
                mass[t, m] += w*val**2
                unweighted[t] += val**2
            diff = abs(root[1, I, J]-root[0, I, J])
            err += w*diff**2
            for t in (0, 1):
                bound = 0
                for p in range(1, m+1):
                    for U, V in product(combinations(I, p), permutations(J, p)):
                        R = tuple(i for i in I if i not in U)
                        S = tuple(j for j in J if j not in V)
                        test("unmatched tree", w <= tree(R, S)*
                             prod(tree((i,), (j,)) for i, j in zip(U, V)))
                        bound += root[t, R, S]*abs(prod(A[pair] for pair in zip(U, V)))
                test("reverse triangle", diff <= bound)
        for t in (0, 1):
            total = sum(prod(((l+1)*(1 if t else factors[l]))**2 for l in Y)
                        for Y in combinations(modes, m))
            test("spectral sum", total == unweighted[t])
            test("lower moments", err <= count*sum(H**p*mass[t, m-p]/factorial(p)
                                                   for p in range(1, m+1)))
        test("zero sector", m != 0 or err == 0)


if __name__ == "__main__":
    for hp, hm in product(range(5), repeat=2):
        if (hp+hm) % 2 == 0:
            for signs in ((1, 1, 1, 1), (1, -1, 1, -1), (1, -1, -1, 1)):
                experiment(hp, hm, signs)
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
