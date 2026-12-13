# Review #305: all-rank inverse comparison

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: c720f617939ffea9ca4d7cd21dee574395b60ed8
Parent: aaf9072e95881a14d4fcecc373c4a749a0cd5b24
Tree: 4d1b0b62d4de5b6a3b267e486de7c0b3076230d0

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 7210 exact checks. The all-rank projection estimate, free-copy multiplicity, variable output projection, mass dependence, and zero-mass high-subspace split are consistent.

No P0 algebraic counterexample was found. The result is conditional on the momentum-trace residual, fourth-moment resolution supplier, rectangle event, and thermal free-gap assumptions. It does not claim the inverse on the complementary massless low subspace.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_all_rank_inverse_dec13.md | 225d9ac643890565229223ee7e157bb6db3b8901 | 8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba |
| check_overlap_all_rank_inverse_dec13.py | ba7f4912038a53d2cc45964c48be85f26d81fef9 | 4c649658ea9a756962e620b4090750f23a4e6fe5b4bd109555b5d0f3818ceb7f |
| overlap_momentum_trace_dec13.md | 91f4a6c1681606ccdc75c2fa8e0da525261d2b0c | 4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8 |
| overlap_resolution_fourth_dec13.md | d5a7f2ac563c08e315a742af23c68bcad7e8d632 | d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6 |
| overlap_repeated_continuum_dec13.md | 55f545fb44eae53dff68655b03c04dc28a06e692 | c85d4954ef88b122d1ece35f1b953d4d94b639fdc279cb248c7e6a5a23c10f9a |
| overlap_rectangle_moments_dec13.md | f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8 | 8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' c720f617939ffea9ca4d7cd21dee574395b60ed8
git diff --check aaf9072e95881a14d4fcecc373c4a749a0cd5b24 c720f617939ffea9ca4d7cd21dee574395b60ed8
git show c720f617939ffea9ca4d7cd21dee574395b60ed8:n1/research/overlap_adjoint_20261205/check_overlap_all_rank_inverse_dec13.py | python3 -I -B -
~~~

~~~text
c720f617939ffea9ca4d7cd21dee574395b60ed8
4d1b0b62d4de5b6a3b267e486de7c0b3076230d0
aaf9072e95881a14d4fcecc373c4a749a0cd5b24
Overlap all rank inverse: 7210 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F

checks = 0

bands = [F(1, 2**j) for j in range(18)]
for i in range(14):
    for j in range(11):
        a = F(5, 2**i)
        b = F(j, 128)
        low = [t for t in bands if b <= a*t]
        high = [t for t in bands if b > a*t]
        assert len(low)+len(high) == len(bands)
        assert sum((b/t)**2 for t in low) <= 4*a*a/3
        assert sum(t*t for t in high) <= 4*(b/a)**2/3
        checks += 3

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]

def ad(a):
    return [list(row) for row in zip(*a)]

N = 16
H = [[F((-1)**((x & y).bit_count()), 4) for y in range(N)] for x in range(N)]
for i in range(N):
    for j in range(N):
        assert sum(x*y for x, y in zip(H[i], H[j])) == (i == j)
        checks += 1

for copies in (1, 3, 7):
    for step in (1, 2, 5):
        rows = [[F(((x+r+step)**2) % 19-9, 16)
                 for r in range(copies)] for x in range(N)]
        mvals = [sum(v*v for v in row) for row in rows]
        fourth = [value*value for value in mvals]
        for t, labels in ((F(1), range(1, N)), (F(1, 2), range(1))):
            for a in (F(1, 3), F(1), F(2)):
                heavy = sum(sum((rows[x][r]/t)**2 for r in range(copies))
                             for x in range(N) if sum(v*v for v in rows[x]) > (a*t)**2)
                assert heavy <= 100*sum(fourth)/(a*a)
                checks += 1
            for k in range(1, N+1):
                mass = sum(mvals[:k])
                assert (mass*len(labels)/(N*t*t))**2 <= k*sum(fourth)
                checks += 1

for v in range(1, 17):
    for u in range(1, 13):
        for w in range(1, 9):
            volume, rank = v**4, u**4
            a2 = F(v*v, u*u*w*w)
            assert rank*a2 == volume*F(1, w**4)/a2
            checks += 1

for m in (F(0), F(1, 4), F(1, 2), F(1)):
    V = [[F(3, 5), F(4, 5)], [-F(4, 5), F(3, 5)]]
    I = [[F(1), F(0)], [F(0), F(1)]]
    D = [[(I[i][j]+V[i][j])/2 for j in range(2)] for i in range(2)]
    Dm = [[D[i][j]+m*(I[i][j]-D[i][j]) for j in range(2)] for i in range(2)]
    dd = mm(ad(D), D)
    assert mm(ad(Dm), Dm) == [[(m*m if i == j else F(0))+(1-m*m)*dd[i][j]
                                for j in range(2)] for i in range(2)]
    checks += 1

print(f"independent all-rank diagnostics: {checks} exact checks passed")
print("band split, copy multiplicity, projection costs, rectangular products, and masses: exact")
~~~

The embedded diagnostic was executed from this report directory under Python 3.13. Its verbatim stdout was:

~~~text
independent all-rank diagnostics: 2600 exact checks passed
band split, copy multiplicity, projection costs, rectangular products, and masses: exact
~~~

## Analytical audit

For a rank-\(k\) output projection \(P\), the multiplication/free-inverse split uses the dyadic shell count:
$$
\#\{p:s(p)\le t\}\le CVt^4,\qquad
\sum_{t:\,b\le at}(b/t)^2\le \frac{4a^2}{3}.
$$
The light rows cost \(Cka^2\). The heavy rows cost
$$
C\sum_x b(x)^2\sum_{t:\,at<b(x)}t^2
\le \frac{C}{a^2}\sum_xb(x)^4
\le \frac{CVw^4}{a^2}.
$$
Choosing \(a^2=w^2\sqrt{V/k}\) gives
$$
\|PYA_{\mathrm f}^{-1}\|_{\mathrm{HS}}^2
\le Cw^2\sqrt{kV}.
$$
The estimate is uniform in the field-dependent choice of \(P\), because no step uses a fixed basis for \(P\).

For \(K=FA_{\mathrm f}^{-1}\), \(L=R A_{\mathrm f}^{-1}\), and \(\Pi_t=\mathbf1_{\{|A|\le t\}}\),
$$
\sqrt{k}=\|\Pi_tF\|_{\mathrm{HS}}
\le t\|\Pi_tK\|_{\mathrm{HS}}+\|\Pi_tL\|_{\mathrm{HS}},
$$
so \(k\le C V(t^4+u_0^4)\). The positive-mass split at \(v=\max(m,u_0)\) yields
$$
V^{-1}\|A^{-1}F-K\|_{\mathrm{HS}}^2
\le C\left[u_0^2\log(2/v)+\frac{u_0^4}{m^2}\right].
$$
At \(m=0\), the proof explicitly restricts \(A^{-1}\) to \(\Pi_>=1-\Pi_{u_0}\); it does not claim the inverse on the low subspace.

The mass identity used for the original sea laws is
$$
D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D,\qquad 0\le m\le1.
$$
The output projection may be chosen after observing the field, while the free copies are all retained inside \(K\) and \(L\); no copy is silently dropped.

## Supplier applicability and scope

The momentum-trace residual, fourth-moment resolution, rectangle event, and thermal free-gap are imported inputs. Their failure probability and polynomial exceptional bounds are used only after the deterministic rank/projection estimates. The theorem does not provide a massless low-subspace inverse, a fixed physical separation, or a singular source moment.

No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
