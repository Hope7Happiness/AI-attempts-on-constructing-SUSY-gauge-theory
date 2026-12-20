"""Issue #305. Exact ordered physical rows. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

from sympy import I, Matrix, Rational as R, cancel, diag, eye, zeros

hits = Counter()


def test(name, condition):
    if not condition:
        raise AssertionError(name)
    hits[name] += 1


def pf(a):
    if not a.rows:
        return 1
    return sum((-1)**(i+1)*a[0, i]*pf(a.minor_submatrix(0, 0).minor_submatrix(i-1, i-1))
               for i in range(1, a.rows) if a[0, i])


def norm2(x):
    return cancel(x*x.conjugate())


def mixed():
    # Direct coefficient extraction in the exterior algebra. A bit per variable.
    def multiply(a, b):
        c = Counter()
        for u, x in a.items():
            for v, y in b.items():
                if u & v:
                    continue
                swaps = sum((u >> (i+1)).bit_count()
                            for i in range(v.bit_length()) if v >> i & 1)
                c[u | v] += (-1)**swaps*x*y
        return {u: x for u, x in c.items() if x}

    # sqrt(3^l) chi_l cancels the radicals. The innovation in this
    # coordinate has covariance -3^(l-1) C^-1 and a normalized density.
    rows = []
    for l, spin in product(range(4), range(2)):
        rows.append((l, {1 << (2*u+spin): Q(1) for u in range(l+1)}))
    rows += [(2, {1 << (2*u+spin): Q([3, 4][spin], 5)
                  for spin in range(2) for u in range(3)}), rows[2]]
    for a in (0, 1):
        density = {0: Q(1), 3: Q(a)}
        for t in range(3):
            density = multiply(density, {0: Q(3**t), 3 << (2*t+2): Q(1)})
        for k in (0, 2, 4, 6, 8):
            for choice in combinations(range(len(rows)), k):
                f = density
                rev = density
                for i in choice:
                    f = multiply(f, rows[i][1])
                for i in reversed(choice):
                    rev = multiply(rev, rows[i][1])
                z = f.get(255, Q(0))
                test('reversal', rev.get(255, 0) == (-1)**(k//2)*z)
                if 2 in choice and 9 in choice:
                    test('repeated row', z == 0)
                weight = prod((1+3**rows[i][0])//2 for i in choice)
                test('mixed complement', z*z <= weight*(a*a if k == 0 else 1))
                if choice == (0, 1):
                    test('finest saturation', z == 1)
                if a and k:
                    def pair(i, j):
                        return sum((3**max(0, t-1))*(
                            rows[i][1].get(1 << (2*t), 0)*rows[j][1].get(2 << (2*t), 0)
                            - rows[i][1].get(2 << (2*t), 0)*rows[j][1].get(1 << (2*t), 0))
                                   for t in range(4))
                    mat = Matrix(k, k, lambda i, j: pair(choice[i], choice[j]))
                    test('joint contacts', z == pf(mat))
    for l, h in product(range(9), repeat=2):
        cost = sum(3**t for t in range(min(l, h)))
        test('accumulated noise', 2*cost == 3**min(l, h)-1)
        test('row norm', 2*(1+cost) == 1+3**min(l, h))


def physical():
    c = Matrix([[0, 1], [-1, 0]])
    charge = diag(c, c)
    color = Matrix([[3, 0, 4*I, 0], [0, 3, 0, -4*I],
                    [4*I, 0, 3, 0], [0, -4*I, 0, 3]])/5
    test('paired unitary', color.H*color == eye(4) and color.T*charge*color == charge)
    q = (3*eye(4)).row_join(4*eye(4))/5
    test('coisometry', q*q.T == eye(4))
    for b in (3, 9, 27):
        s, v, t = R(b+1, 2*b), R(b-1, 2*b), R(2, b-1)
        for u, w, f, g in ((0, 1, 2, 3), (1, 2, 4, 1), (3, 3, 3, 3),
                           (None, 1, 2, 3), (None, None, 2, 3), (None, 1, None, 2)):
            def z(m):
                return 0 if m is None else (1-I*m)*R(1, 1+m*m)
            def d(l, h):
                return (color*diag(z(l), z(l), z(h), z(h))*color.H).applyfunc(cancel)
            fine = diag(d(u, w), d(f, g))
            big = diag(charge, charge)
            test('circle', (fine+fine.H-2*fine.H*fine).applyfunc(cancel) == zeros(8))
            lift = fine+t*q.T*q
            test('fine skew', (big*lift).T == -big*lift)
            body = cancel(v**2*pf(big*lift))
            if not body:
                test('invisible zero', (q.col_join(fine)).rank() < 8)
                for k in (0, 2, 4):
                    p = color[:, :k]*color[:, :k].H
                    test('all words killed', (fine+t*q.T*p*q).det() == 0)
                continue
            a = (1+t)*(eye(4)-t*q*lift.inv()*q.T)
            a = a.applyfunc(cancel)
            test('retained circle', (a+a.H-2*a.H*a).applyfunc(cancel) == zeros(4))
            aa = (color.H*a*color).applyfunc(cancel)
            test('paired eigenbasis', aa == diag(aa[0, 0], aa[0, 0], aa[2, 2], aa[2, 2]))
            order = sorted((0, 2), key=lambda i: norm2(aa[i, i]))
            for k in (0, 2, 4):
                values = []
                for chosen in combinations((0, 2), k//2):
                    cols = [j for i in chosen for j in (i, i+1)]
                    keep = color[:, cols] if cols else zeros(4, 0)
                    p = keep*keep.H
                    test('paired projection', p*p == p and p.H == p and p.T*charge == charge*p)
                    if k == 2:
                        test('nonreal projection', p.T != p)
                    test('rank exactly', (t*q.T*p*q).rank() == k)
                    val = v**(k//2)*pf(big*(fine+t*q.T*p*q))
                    rest = [j for j in range(4) if j not in cols]
                    retained = body*pf((charge*aa/s).extract(rest, rest))
                    test('physical coefficient', cancel(val-retained) == 0)
                    values.append(norm2(val))
                exact = norm2(body)*prod(norm2(aa[j, j]/s) for j in order[k//2:])
                test('extremum', max(values) == exact)
                if not fine.det() and exact:
                    test('saturated zero', k >= 8-fine.rank())
            test('all degrees', max(norm2(body)*prod(norm2(aa[j, j]/s)
                  for j in order[k:]) for k in range(3)) ==
                 norm2(body)*prod(max(1, norm2(aa[j, j]/s)) for j in order))


mixed()
physical()
print(dict(hits))
print('PASS', sum(hits.values()))
