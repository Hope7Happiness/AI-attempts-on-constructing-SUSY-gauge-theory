"""Exact arithmetic for the open Gaussian comparison in four dimensions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

n = Counter()


def verify(key, ok):
    if not ok:
        raise AssertionError((key, n))
    n[key] += 1


def add(x, i):
    return tuple(a+(j == i) for j, a in enumerate(x))


def nontree(x, i):
    return any(x[i+1:])


def gaussian(L):
    # One color. Enumerate the open incidence directly, with fixed tree.
    points = list(product(range(L), repeat=4))
    cols = [(x, i) for x in points for i in range(4)
            if x[i]+1 < L and nontree(x, i)]
    idx = {e: j for j, e in enumerate(cols)}
    verify('dimension', len(cols) == 4*(L-1)*L**3-(L**4-1))
    inner = set()
    for i, (x, k) in enumerate(cols):
        if min(x) > 0 and max(add(x, k)) < L-1:
            inner.add(i)
    verify('removed', len(cols)-len(inner) <= 32*L**3)
    H = [Counter() for _ in cols]
    face_rows = []
    for x in points:
        for i, j in combinations(range(4), 2):
            row = [(x, i), (add(x, i), j), (add(x, j), i), (x, j)]
            if max(x[i], x[j])+1 == L:
                wrapped = [(tuple(t % L for t in a), b) for a, b in row]
                verify('outside face', all(idx.get(e) not in inner for e in wrapped))
                continue
            r = {idx[e]: v for e, v in zip(row, (1, 1, -1, -1)) if e in idx}
            for k, t in r.items():
                for l, u in r.items():
                    H[k][l] += t*u
            face_rows.append(r)
    for seed in range(14):
        vec = [(i*i+seed*i+seed*seed) % 17-8 for i in range(len(cols))]
        value = sum(sum(vec[k]*t for k, t in r.items())**2 for r in face_rows)
        form = sum(vec[k]*v*vec[l] for k, r in enumerate(H) for l, v in r.items())
        verify('Hessian', F(value, 8) == F(form, 2*4))
        verify('individual curl', max(t*t for t in vec) <= (4*L)**2*value)
    # Each signed link contributes a first-order imaginary quaternion
    # and a second-order scalar. Include all six cross products.
    for seed in range(17):
        angles = [[((i*i+1)*(seed+j*L)) % 11-5 for j in range(3)] for i in range(4)]
        for i in (2, 3):
            angles[i] = [-t for t in angles[i]]
        diag = sum(F(t*t, 8) for a in angles for t in a)
        cross = sum(F(x*y, 4) for a, b in combinations(angles, 2) for x, y in zip(a, b))
        verify('fundamental face', diag+cross == sum(F(sum(c)**2, 8) for c in zip(*angles)))


def elimination(a, n):
    a = [[F(t) for t in row] for row in a]
    determinant = F(1)
    for i in range(n):
        d = a[i][i]
        verify('pivot', d > 0)
        determinant *= d
        for j in range(i+1, len(a)):
            ratio = a[j][i]/d
            for k in range(i, len(a)):
                a[j][k] -= a[i][k]*ratio
    return determinant, [row[n:] for row in a[n:]]


def schur():
    for l in range(2, 11):
        for seed in range(5):
            x = [[(i*(j+1)+seed*(i+1)) % 7-3 for j in range(l)] for i in range(l)]
            a = [[sum(t*u for t, u in zip(row, col))+int(i == j)
                  for j, col in enumerate(x)] for i, row in enumerate(x)]
            full = elimination(a, l)[0]
            for k in range(1, l):
                d, b = elimination(a, k)
                v = elimination(b, l-k)[0]
                verify('Schur ratio', d*v == full)
                for j in range(l-k):
                    verify('compression', 1 <= b[j][j] <= a[k+j][k+j])


def translation():
    for N in range(8, 55):
        for L in range(3, N//2+1):
            for w in range(1, (L-1)//2+1):
                keep = [k*L+i for k in range(N//L) for i in range(w, L-w)]
                # A period with a nonempty unused tail is allowed.
                hist = Counter((j+a) % N for j in keep for a in range(N))
                verify('translates', len(hist) == N and set(hist.values()) == {len(keep)})
                p = F(len(keep), N)**4
                verify('center', F((N//L)**4*(L-2*w)**4, 1)/p == N**4)
                verify('discarded sites', N**4-(N//L)**4*L**4 <= 4*L*N**3)


def powers():
    r, l, z, t = F(1, 500), F(1, 22), -F(8, 22), -F(19, 500)
    verify('small action', 7*l+z == -l and 6*l-1 < -l)
    verify('tail', 1+2*z > 4*l)
    verify('quadratic', t+9*r < 0 and t+8*r < 0)
    target = t-r/4
    verify('loss', -l < target and 2*t+18*r < target)
    verify('rate', -target == F(77, 2000))
    for i in range(1, 24):
        x = F(1, 2**i)
        # Absolute sum of all powers >= 2 of a log determinant expansion.
        verify('log error', x*x/(2*(1-x)) <= x*x)
        for a in (-1, 1):
            # Relative Gaussian variance at the two tilt signs.
            v = 1/(1-a*x)
            verify('tilted variance', v-1-a*x == x*x*v and 0 < v <= 2)


if __name__ == '__main__':
    for size in (3, 4, 5, 6):
        gaussian(size)
    schur()
    translation()
    powers()
    print(dict(n))
    print(sum(n.values()), 'exact checks passed')
