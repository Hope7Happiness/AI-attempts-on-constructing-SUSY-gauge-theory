"""Finite comparisons for the bordered and mixed determinants of window_border.

OpenAI Codex GPT-6 /root under Li Botao, 25 December 2026 UTC.
Use the two Gaussian-rational specializations to F_1009 of occupied_words.
These checks compare algebraic coefficients, without estimating integrals.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import runpy


lib = runpy.run_path(str(Path(__file__).with_name("check_overlap_occupied_words_dec24.py")))
P, I, mat, mul, inv, frame, transpose, sign, spin, wedge, X, add, read = (
    lib[k] for k in "P I mat mul inv frame transpose sign spin wedge X add read".split()
)
stats = Counter()


def equal(name, v, w):
    if (v-w) % P:
        raise ValueError((name, v % P, w % P, dict(stats)))
    stats[name] += 1


def determinant(M):
    a = [list(row) for row in M]
    ans = 1
    for j in range(len(M)):
        pivot = next((i for i in range(j, len(M)) if a[i][j] % P), None)
        if pivot is None:
            return 0
        if pivot != j:
            ans = -ans
            a[pivot], a[j] = a[j], a[pivot]
        ans = ans*a[j][j] % P
        for i in range(j+1, len(M)):
            r = a[i][j]*inv(a[j][j]) % P
            for t in range(j+1, len(M)):
                a[i][t] = (a[i][t]-r*a[j][t]) % P
    return ans


def pfaffian(a):
    @lru_cache(None)
    def rec(mask):
        if not mask:
            return 1
        i = mask[0]
        return sum(sign(j-1)*a[i][mask[j]]*rec(mask[1:j]+mask[j+1:])
                   for j in range(1, len(mask))) % P

    result = rec(tuple(range(len(a))))
    rec.cache_clear()
    return result


def mixed(G, m, k, weights):
    # The homogeneous polynomial has at most m degrees in the test
    # variables only after all border columns have been selected.
    # Extract total degree m first by univariate interpolation.
    n = len(G)
    gt = transpose(G)
    total = 0
    for subset in range(1 << m):
        w = [sum(weights[j][e] for j in range(m) if (subset >> j) & 1)
             for e in range(3)]
        samples = []
        for t in range(m+k+1):
            diag = [t*x for x in w]+[1]*k
            z = mat(n, len(gt), lambda i, j: -sign(j)*G[i][j ^ 1]*diag[j//2])
            samples.append(pfaffian(mul(z, gt)))
        for t, y in enumerate(samples):
            poly = [1]
            for t2 in range(m+k+1):
                if t == t2:
                    continue
                poly = [(x-t2*z)*inv(t-t2) % P
                        for x, z in zip([0]+poly, poly+[0])]
            total += sign(m-subset.bit_count())*poly[m]*y
    return total % P


def test(seed, k, m, sigma, dependent):
    # k mismatching kernel lines on each side. The remaining lines use
    # two different rational angles or an exact height degeneracy.
    n = 6
    c, sn, pp = [], [], 1
    for j in range(3):
        u, v, w = (3, 4, 5) if (seed % 2 or j == 0) else (5, 12, 13)
        c.append(0 if j < k else u*inv(w) % P)
        sn.append(1 if j < k else v*inv(w) % P)
        if j >= k:
            pp = pp*c[-1]**2 % P
    ket = wedge(mat(n, 2*n, lambda i, j:
                    int(i == j % n)*(c if j < n else sn)[i//2]))
    equal("vacuum", read(2*n, ket), pp if k == 0 else 0)

    F = frame(n, seed+4, I)[:2*m]
    E = frame(n, seed+7, I)
    # Nonorthogonal complete lines in the output, including repeats.
    for i in range(2*m):
        F[i] = [x*(2+i//2) % P for x in F[i]]
    if m > 1:
        for j in (0, 1):
            F[-2+j] = F[j].copy() if dependent else [
                (a+4*b) % P for a, b in zip(F[-2+j], F[j])]

    # Evaluate the bra directly in the microscopic paired bases.
    def direct(A, B):
        v = ket
        for rows, offset in ((B, n if sigma == 1 else 0), (A, 0 if sigma == 1 else n)):
            for r in reversed(rows):
                v = add((x, X(2*n, offset+i, v)) for i, x in enumerate(r) if x)
        return sign(m)*read(2*n, v) % P

    R = mat(n, n, lambda i, j: 0 if i < 2*k else
            sn[i//2]*inv(c[i//2])*spin(i, j))
    r = mul(mul(F, R), transpose(E))
    G = [r[i]+F[i][:2*k] for i in range(2*m)]
    G += [list(t)+[0]*(2*k) for t in transpose([e[:2*k] for e in E])]
    weights = [[(i+2)**(j+1)+seed*(j+3) for j in range(3)] for i in range(m)]
    value = 0
    for choice in permutations(range(3), m):
        ix = [2*j+u for j in choice for u in (0, 1)]
        slots = ix+list(range(n, n+2*k))
        expected = direct(F, [E[i] for i in ix])
        result = pp*determinant([[row[i] for i in slots] for row in G]) % P
        equal("bordered", result, expected)
        if expected:
            stats["nonzero"] += 1
            stats["zero vacuum nonzero"] += int(k > 0)
            stats["all kernel nonzero"] += int(k == m)
        if dependent or k > m:
            equal("forced zero", result, 0)
        for j, e in enumerate(choice):
            expected *= weights[j][e]
        value += expected
    equal("mixed Moore", value, pp*mixed(G, m, k, weights))
    if m > 1:
        equal("same fine line", direct(F, E[:2]*(m)), 0)


if __name__ == "__main__":
    for seed in (1, 2, 7, 12):
        for k in range(4):
            for m in (1, 2, 3):
                for sigma in (-1, 1):
                    for repeat in ((False, True) if m > 1 else (False,)):
                        test(seed, k, m, sigma, repeat)
    if min(stats["zero vacuum nonzero"], stats["all kernel nonzero"]) == 0:
        raise ValueError(dict(stats))
    print(dict(stats))
