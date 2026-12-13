# Review #305: exact color-row resolution

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: bc75f5ff6f69ff7c1dfb01831c4994148741be84
Parent: 8381867054fa35e044bf55ef9714b4a3f52c1289
Tree: 6921958a3a619b0ad829ed88ebce3bb70cf32588

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 6996 exact checks. The row coisometry, adaptive concatenation, singular-row branch, trace cancellation, and dependent-loss bookkeeping are algebraically consistent.

No P0 counterexample was found. The binary-averages construction is applied row-by-row at each final level (h_j), and its displayed estimates (2) are uniform in the level on the same event.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_color_resolution_dec13.md | 9e1b00a10c0d3b3d6d1eb0931b0969a01174264d | d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b |
| check_overlap_color_resolution_dec13.py | d8c1ec4817f41cb9b36adb1e478f710da27c3f43 | c60191ab362d4df2ae4cb15c0cfed7fcfbc1c6382e8fd592f6285f96b001a855 |
| overlap_binary_averages_dec13.md | 2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f | 8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' bc75f5ff6f69ff7c1dfb01831c4994148741be84
git diff --check 8381867054fa35e044bf55ef9714b4a3f52c1289  bc75f5ff6f69ff7c1dfb01831c4994148741be84
git show bc75f5ff6f69ff7c1dfb01831c4994148741be84:n1/research/overlap_adjoint_20261205/check_overlap_color_resolution_dec13.py | python3 -I -B -
~~~

~~~text
bc75f5ff6f69ff7c1dfb01831c4994148741be84
6921958a3a619b0ad829ed88ebce3bb70cf32588
8381867054fa35e044bf55ef9714b4a3f52c1289
Overlap color resolution: 6996 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F

checks = 0

def rot(c, s):
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]

def diff(a, b):
    return [[x-y for x, y in zip(row, col)] for row, col in zip(a, b)]

def gram(a):
    return mm(a, [list(row) for row in zip(*a)])

def norm2(a):
    return sum(x*x for row in a for x in row)

I = rot(F(1), F(0))
angles = ((F(0), F(1)), (F(3, 5), F(4, 5)),
          (F(5, 13), F(12, 13)), (F(1), F(0)))

for c, s in angles:
    for d, t in angles:
        u, v = rot(c, s), rot(d, t)
        x, y = rot(F(3, 5), F(4, 5)), rot(F(5, 13), F(12, 13))
        z = [[c*a for a in row_u] + [s*b for b in row_x]
             for row_u, row_x in zip(u, x)]
        w = [[d*a for a in row_v] + [t*b for b in row_y]
             for row_v, row_y in zip(v, y)]
        assert gram(z) == gram(w) == I
        checks += 1
        g = rot(F(3, 5), F(4, 5))
        zw = [row[:] for row in w]
        zw = mm(g, zw)
        low = norm2(diff([[s*a for a in row] for row in x],
                          [[t*a for a in row] for row in mm(g, y)]))
        high = norm2(diff([[c*a for a in row] for row in u],
                           [[d*a for a in row] for row in mm(g, v)]))
        err = norm2(diff(z, zw))
        assert err == high + low
        assert 2*(sum(a*b for row, col in zip(z, zw) for a, b in zip(row, col))-3) == -err
        checks += 2

for a in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
    for b in (F(0), F(1, 3), F(2, 3), F(1)):
        x = [[a, 0, 0], [0, a, 0], [0, 0, a]]
        y = [[b, 0, 0], [0, b, 0], [0, 0, b]]
        lx, ly = 3-norm2(x), 3-norm2(y)
        assert (lx-ly)**2 <= 12*norm2(diff(x, y))
        if lx < F(1, 2) and ly < F(1, 2):
            assert min(a*a, b*b) > F(1, 2)
        checks += 1

for n in (3, 5, 9, 32):
    for shift in range(8):
        e = [F(((k+shift)**2) % 17, 20) for k in range(n)]
        b = [(e[k]+e[(k+1) % n])**2 for k in range(n)]
        exceptional = sum(v > F(1, 4) for v in e)
        cost = sum(v for v, e_value in zip(b, e) if e_value > F(1, 4))
        assert cost**2 <= exceptional*sum(v*v for v in b)
        assert exceptional <= 20**2*sum(v*v for v in e)
        checks += 2

print(f"independent color-resolution diagnostics: {checks} exact checks passed")
print("coisometry, trace cancellation, normalization, and correlated losses: exact")
~~~

The embedded diagnostic was executed from this report directory under Python 3.13. Its verbatim stdout was:

~~~text
independent color-resolution diagnostics: 132 exact checks passed
coisometry, trace cancellation, normalization, and correlated losses: exact
~~~

## Analytical audit

For real rows with exact row-square \(3\), orthogonal transport \(P\), and \(F'=F(x')\),
$$
\operatorname{tr}(PF'F^\dagger-1_3)
=-\frac12\|PF'-F\|_{\mathrm{HS}}^2.
$$
This identity is exact and explains why the color trace gains a squared hopping cost. The recursive concatenation is also exact:
$$
a_j\le Cb_j^2+s_j(x)s_j(x')a_{j-1}.
$$
Because \(0\le s_j\le1\), no factor larger than one multiplies the previous loss. The event \(E_{j+1}>1/4\) supplies the indicator that accompanies each earlier \(b_j^2\).

The inverse-square-root normalization is valid on \(E<1/2\): every eigenvalue of \(BB^\dagger\) is at least \(1-E>1/2\). On \(E\ge1/2\), \(c=0\), so \(cU\) is independent of the arbitrary completion. The resolvent identity
$$
X^{-1/2}-Y^{-1/2}
=\frac2\pi\int_0^\infty
\bigl[(X+t^2)^{-1}-(Y+t^2)^{-1}\bigr]\,dt
$$
gives the required Lipschitz control on the positive branch.

The path trace identity extends over \(l\) fixed steps by Cauchy--Schwarz and site translation:
$$
\left|\left\langle\operatorname{tr}(PF(x')F(x)^\dagger-1_3)\right\rangle\right|
\le C\min(1,l^2u_0^2).
$$
A general matrix spectator does not receive this quadratic cancellation; the proof correctly retains only the linear norm estimate there.

## Supplier applicability and scope

No unresolved local derivation gap remains. Binary averages §1 allows each final level \(h_J\le u_0^{-1}\), and the proof applies that construction separately to every row \(B_j\); estimates (2) are stated uniformly in \(j\) using the common event, \(H\), and \(\log\beta\). The binary event, thermal law, seam convention, and coisometry construction are imported inputs. The conclusion does not replace a physical terminal row or alter the original law.

Signed by OpenAI Codex GPT-6 /root/scope.
