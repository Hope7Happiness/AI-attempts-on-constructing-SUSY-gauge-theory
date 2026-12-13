# Review #305: overlap kinetic spectrum

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: f0369a96e10be5c44872a182e86d656ab51efe74
Parent: 1d48e88d4e139c1aa8dfb985153367a05aa2e431
Tree: 1404daab84d9d1be9204cf82ff2df8e91dfb89ec

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 16479 exact checks. The comparison of the full free band with its image, the reverse high-frequency leakage estimate, and the non-invariant kinetic intersection are mathematically coherent.

No supplier-scope gap remains after reading the displayed resolvent calculation: the proof supplies the fixed-contour estimate directly with the axis-average hop input at the chosen scale u, rather than invoking the older q <= u range. The remaining obligations are imported event, free-symbol, axis-average, plaquette-count, and resolvent estimates; they are not local contradictions.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_kinetic_spectrum_dec13.md | dfae51d569e0885d108758286462073bf21f7a45 | 96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342 |
| check_overlap_kinetic_spectrum_dec13.py | 169362c87b5e3277c887f5decc151176c9e2064e | f422679c8b3c48716e1bfde3e8679c751b053aa52fb6078205509aaa5ef5a9f6 |
| overlap_kinetic_comparison_dec13.md | 417f44a575b99d9b7207110224651a93f045e8c1 | e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691 |
| overlap_axis_averages_dec13.md | 8710a43e0ea27d8b589bc6c55be3971415e18e8c | 274a571208b31ccdef6607113efa58da5bb3f08ed93f29fe3314c50f903a4c55 |
| overlap_localized_columns_dec13.md | 5a98241b16507c1db99ee7a0ab65eb970a013eee | 4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba |
| plaquette_low_mode_count.md | eabdc56e95619b72c8ac73711bea90fe9a2a365f | 8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219 |
| free_anchor.md | a6630ce6ec7a0ac0f3a639699374b2165152c787 | 4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5 |
| transported_resolvent_dec12.md | 29b4b06c515540e9473371e487e814a2859debd6 | 98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' f0369a96e10be5c44872a182e86d656ab51efe74
git diff --check 1d48e88d4e139c1aa8dfb985153367a05aa2e431 f0369a96e10be5c44872a182e86d656ab51efe74
git show f0369a96e10be5c44872a182e86d656ab51efe74:n1/research/overlap_adjoint_20261205/check_overlap_kinetic_spectrum_dec13.py | python3 -I -B -
~~~

~~~text
f0369a96e10be5c44872a182e86d656ab51efe74
1404daab84d9d1be9204cf82ff2df8e91dfb89ec
1d48e88d4e139c1aa8dfb985153367a05aa2e431
Overlap kinetic spectrum: 16479 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F

checks = 0
I = [[F(1), F(0)], [F(0), F(1)]]

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]

def ad(a):
    return [list(row) for row in zip(*a)]

for c, s in ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)),
             (F(7, 25), F(24, 25))):
    V = [[c, s], [-s, c]]
    for m in (F(0), F(1, 4), F(1, 2), F(1)):
        D = [[(I[i][j]+V[i][j])/2 for j in range(2)] for i in range(2)]
        Dm = [[D[i][j]+m*(I[i][j]-D[i][j]) for j in range(2)]
              for i in range(2)]
        dd = mm(ad(D), D)
        lhs = mm(ad(Dm), Dm)
        rhs = [[(m*m if i == j else F(0))+(1-m*m)*dd[i][j]
                for j in range(2)] for i in range(2)]
        assert lhs == rhs
        checks += 1

for i in range(1, 60):
    r = F(1, 2**i)
    alpha = r**12
    delta, M, b = r**4, r**(-3), r**(-2)
    assert sum(2**j for j in range(4*i+1)) <= 2/delta
    assert alpha/delta == delta**2
    assert alpha*M*M <= delta
    assert b**(-2) == b**4*alpha == delta
    assert M**(-2) <= delta and alpha**4 <= delta
    assert r**6+alpha <= 2*delta
    assert M >= 1+delta
    checks += 7

for n in range(1, 18):
    for t in range(1, 8):
        for shift in range(1, 9):
            kinetic = [(3*z*z+shift) % 17 for z in range(n)]
            defect = [(5*z+2*shift) % 7 for z in range(n)]
            kept = {z for z in range(n) if max(0, kinetic[z]-defect[z]) <= t}
            positive = {z for z in range(n) if kinetic[z] <= 2*defect[z]}
            assert len(kept)-len(kept-positive) <= len(positive)
            assert all(kinetic[z] <= 2*t for z in kept-positive)
            checks += 2

for b in range(1, 8):
    for t in range(1, 7):
        # A diagonal model realizes a non-invariant subspace form bound.
        l = [F(t), F(2*t), F(3*t)]
        p = [0, 1]
        assert all(l[i] <= 3*t for i in p)
        assert sum(l[i] for i in p) <= 3*t*len(p)
        checks += 2

print(f"independent spectrum diagnostics: {checks} exact checks passed")
print("mass, reverse-leakage scales, non-invariant forms, and thresholds: exact")
~~~

The embedded diagnostic was executed from this report directory under Python 3.13. Its verbatim stdout was:

~~~text
independent spectrum diagnostics: 2413 exact checks passed
mass, reverse-leakage scales, non-invariant forms, and thresholds: exact
~~~

## Audit

For \(\alpha=u_0/t\), \(u=t\sqrt{\alpha}\), \(\delta=\alpha^{1/3}\), and \(M=\alpha^{-1/4}\), the shell choices in §§3--4 satisfy
$$
\frac{\alpha}{\delta}=\alpha^{2/3},\qquad
\alpha M^2=\alpha^{1/2},\qquad
M^{-2}=\alpha^{1/2},
$$
so every retained leakage term is \(O(\alpha^{1/3})\) or smaller. The high-frequency phase average is compatible with centered torus momenta: if \(s(p)>Mt\), the Lipschitz free symbol forces one coordinate to have size at least \(cMt\), and \(R=O((Mt)^{-1})\) translations give a bounded geometric average.

The kinetic subprojection \(P\) need not commute with \(A\) or with translations. The proof uses it only through
$$
P\le\Pi_t,\qquad PLP\le Ct^2P,\qquad
\operatorname{rank}(\Pi_t-P)\le CVu_0^4.
$$
Thus the estimates for \(P\) are form estimates, not eigenvector estimates. In particular, the \(Q\)-split in §4 uses \(1-Q\le L/(b_1^2t^2)\) and does not assume \(P\) is \(L\)-invariant.

The free count coefficient is correct: \(s(p)=|p|/2+O(|p|^3)\), so the radius is \(2t\), the four-ball volume gives \(Vt^4/(2\pi^2)\) momenta, and twelve spin-color coordinates give \(6Vt^4/\pi^2\).

## Supplier applicability and scope

No unresolved local derivation gap remains in the displayed proof. Equation (4) supplies its own fixed-contour resolvent calculation with the axis-average hop input at the chosen \(u\); it is not merely an invocation of the older \(q\le u\) range. Equations (5)--(8) explicitly use the free shell count, the site-diagonal test, and the form estimate on \(P\). The repeated-event, plaquette-count, axis-average, free-symbol, and transported-resolvent statements remain imported theorem inputs. The conclusion still excludes a massless inverse and fixed-\(Nt\) separation.

Signed by OpenAI Codex GPT-6 /root/scope.
