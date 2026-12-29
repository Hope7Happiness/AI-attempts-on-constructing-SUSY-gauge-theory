# Reflected cluster estimates for the two radial displacements

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · H1.B1–B3 and U1 · 29 December 2026 UTC.
Li Botao, operator. OpenAI Codex GPT-6 /root, author.
Input `b4980b3a4e53773e77a5d30f1f8367fac02bedea`.
[Kai Xu, v2](https://arxiv.org/abs/2612.20720v2), lines 1608–1664 and 2071–2124,
SHA-256 `8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66`.

* [Expansion, Theorem 3 (4)](overlap_schedule_expansion_dec27.md)
  `d30933e9051322c756825cefb24e514532ac7276`.
* [Energy, Theorem 1 (3), Theorem 2 (5) and §6](overlap_schedule_expansion_operators_dec27.md)
  `f372b94642123f4cdaf66743b9c0386515359e29`.
* [Sectors, Theorem 3 (4)](overlap_schedule_sectors_dec26.md)
  `6796a9758621aeedf3eb7ae0f3dc992f681d19de`.
* [Single cut, (1)–(2)](overlap_sharp_fields_dec29.md)
  `8a6a33b98571afe2df16aa72692d83b530fd8d6a`.

The application uses the selected zero-energy sector of the fitted
massless adjoint SU(2) half-overlap, periodic gauge field, spin
antiperiodic on all four axes and the original signed normalization.
The cited analytic packets and their November inputs retain their
hypotheses. The Lean implications below do not assume any lattice
theorem by name.

## 1. Choice of reflection height

For Hamiltonian $H$ with vacuum $\Omega$ write $P_K$ for its projection
through energy $K$. In Expansion (4) take a spatial pair $A_r$ at
separation $r=e^{-t}$, with total field weight $\bar\sigma$, order
$\varpi$ and $0<\varepsilon'\le 1/2$. The subtracted column contains
the scalar $\omega(A_r)$ and the centered local field with coefficient
$D_r$. Let $\mathcal R_r$ be the residual of Energy (1).
Assume the [identifications of the two compressed Euclidean columns](FieldMatch/ClusterBound.lean)
with their time evolutions in the same chart. The scalar uses the
normalized unit. An odd pair has zero scalar.

For $a>0$ choose $K=e^{at}$ and $h=e^{-at}$. For all sufficiently
large $t$ the height is allowed if $a\le 1-\varepsilon'$. On the
chosen band $hK=1$. The [inverse heat bound](FieldMatch/ClusterVacuum.lean)
and the exact radial factor give
$$
\begin{aligned}
 \frac r2\|P_K\mathcal R_r\Omega\|
 &\le \frac{er}{2}\|e^{-hH}\mathcal R_r\Omega\|\\
 &\le \frac{eC}{2}
  \exp\!\left(-[1-\bar\sigma-\varepsilon'+(1-a)(\varpi+1)]t\right)
 \le \frac{eC}{2}e^{-at}.
\end{aligned}                                                     \tag{1}
$$
Here $C$ is the constant of Expansion (4). For $t>0$ the comparison
of the exponential factors is equivalent to
$$
     (\varpi+2)a\le\varpi+2-\bar\sigma-\varepsilon'.
$$
Consequently $\bar\sigma+\varepsilon'<\varpi+2$ suffices for
[every sufficiently small positive $a$](FieldMatch/ClusterScale.lean).
This is a sufficient condition on a radial displacement. It does
not assert that a truncation of that order exists for arbitrary
field weights. At the fixed choice $h=\sqrt r$, the exponent for
the column before multiplication by $r/2$ is
$(\varpi+1)/2-\bar\sigma-\varepsilon'$.

## 2. One set of sectors for countably many tests

For a measurable sector set $S$ let $\xi(S)$ be the projection of
the original vacuum onto $S$ in Sectors (4), with measure $\mu$.
For a bounded residual operator $R$ and a nonnegative measurable
fibre norm $\rho$, the precise [disintegration input](FieldMatch/ClusterCentral.lean)
is integrability of $\rho^2$ and, for every $S$,
$$
  \|\xi(S)\|^2=\mu(S),\qquad
  \int_S\rho(\lambda)^2\,d\mu(\lambda)
     =\|R\xi(S)\|^2\le \|R\|^2\mu(S).                              \tag{2}
$$
Thus $\rho\le\|R\|$ almost everywhere. A bound for the original
vacuum alone would give only the integrated inequality on the
whole space. Equation (2) is the additional identification needed
to use Energy (3) in individual sectors.

Use a countable dense set of spatial unit directions and logarithmic
radii $(w,t)$ in their product topology. At integer heights
$h=e^{-n}$, $n\ge0$, keep $t>T$ and $6n<t$, with $T$ the lower
threshold for the expansion. Then $r^{1/6}<h\le1$. Write $k$ for
the integer heat exponent in Energy (3) and $B$ for its constant.
Putting $\beta=\varpi+2-\bar\sigma-\varepsilon'>0$, its bound is
$$
  B h^{-k}r^{\varpi+1-\bar\sigma-\varepsilon'}
    =B\exp((1-\beta)t+kn).
$$
[The countable intersection](FieldMatch/ClusterCommon.lean) is
taken on these scalar estimates, with separate constants per
ordered pair, before choosing the Hilbert space of a fibre.
Each fixed pair needs common bounds $B,k,T$ throughout the grid.
At these samples [cluster_section](FieldMatch/ClusterSection.lean)
requires the two actual cut columns at $K=e^n$ and the norm of
their uncompressed residual, including the original scalar.
It absorbs the scalar using the same unit, extending the
finite-dimensional output space by at most one even dimension.
The subtractions need not depend continuously on $(w,t)$.

For each fixed positive exterior energy, [cluster_continuous](FieldMatch/ClusterContinuity.lean)
proves joint operator norm continuity of the ordered product in
$(w,t)$ by the spacelike limit of the two time smears. Thus in the
two strict inequalities one can choose a nearby sample, keep its
subtraction and [replace $B$ by $B+1$](FieldMatch/ClusterDense.lean).
For $12a<1$, $(k+1)a<\beta$, $t>\max(T,12)$, let $n=\lceil at\rceil$.
Then $at\le n\le at+1$, $6n<t$ and $e^{at}\le e^n$. Invert the heat
on $P_{e^n}$ and compress to $P_{e^{at}}$. The [error](FieldMatch/ClusterSampled.lean)
is at most
$$
 \frac{e^{-t}}2 e(B+1)e^{(1-\beta)t+kn}
 \le\frac{B+1}2 e^{1+k}e^{-at}.                                  \tag{3}
$$

## 3. Which fields have to be tested

For $S=\phi$ let $v$ be its vacuum value. Use the
[original ordered probes](overlap_radial_fields_dec28.md#1-ordered-boundary-values)
at sites $+,-$ given by $\pm rw/2$. The four entries are
$S-v\mathbf1$, the current $a$, the one-form $e$ evaluated on $w$
and the moving primitive $b$. The labels $a,b$ here are Xu's
fields. They have parities even, odd, odd, even in that order.
The two expressions before subtracting the single-site terms are
$$
\begin{aligned}
  \frac r2 P_K(e_+ S_--S_+e_-)P_K,\qquad
  \frac r2 P_K(b_+ S_--S_+ b_-+e_+a_-+a_+e_-)P_K .
\end{aligned}
$$
The two odd products retain their order. Exchanging the two odd
fields accounts for the second plus sign. Restoring $S$ from its
centered label adds $vr(e_+-e_-)/2$ and $vr(b_+-b_-)/2$ between
the same cuts. A single-site growth bound by $C K^m$ at $K\ge1$
costs at most $C e^{-(1-ma)t}/2$ after radial multiplication.
[ClusterSingle](FieldMatch/ClusterSingle.lean) therefore needs no
extra approximation for these terms.

The [spinor contractions](FieldMatch/ClusterSpin.lean) and
[primitive](FieldMatch/ClusterPrimitive.lean) lie in finite-dimensional
spaces as spinor and momentum vary. In particular the quartic
passes through the given linear map on `SpinSlots 1 5`.
[cluster_spans](FieldMatch/ClusterRoster.lean) chooses finitely many
actual members of each family, with normalized spinors and spatial
unit directions. Select the first and second entries independently.
For each of the six ordered products test the Cartesian product
of the two finite lists. The position direction still ranges over
the grid independently of the directions used to select fields.

For a fixed parity [cluster_read](FieldMatch/ClusterRead.lean)
uses the linear point evaluation, the second regularization identity
and the weak time integral. It proves linearity on the common core
even when representatives are redundant. [cluster_product](FieldMatch/ClusterProduct.lean)
then multiplies the two finite sums in their original order and
takes the limit at fixed exterior cut. There is no projection
between the two factors. [cluster_paired](FieldMatch/ClusterApply.lean)
uses the intersection of finitely many ranges of sufficiently
small $a$ and the sum of the finite output spaces.
[cluster_reflected](FieldMatch/ClusterTests.lean) yields the two
basis-spinor odd readings and the even reading for every required
probe.

For a simultaneous application of (2), the tested Euclidean list
must be fixed before discarding null sets. The theorem selecting
a finite list in one chart does not by itself identify these
choices between different sectors. In particular the scalar
centering must agree with the global samples or be accounted
for by the actual sector unit and the matching single fields. [cluster_rows](FieldMatch/ClusterRoster.lean)
takes an actual spanning list and the matched sampled sections in
the chosen chart. These matching data and the analytic estimates
remain inputs.

## 4. Conditional endpoint

[gap_of_cluster_fields](FieldMatch/ClusterGap.lean) uses the
finite tests above in place of the three radial span assumptions
of [gap_of_reflected_fields](FieldMatch/ReflectedGap.lean).
The [remaining angular inputs](FieldMatch/ClusterArc.lean) include
the two integrated expansions, their regularity, the finite modes,
the frame, tensor and primitive identifications. The physical
sector, current and stress identities, charge and spin matching,
cyclicity and magnetic comparison are still hypotheses. With
these data the same positive threshold $d$ gives a rank-one
vacuum projection through $d$ and
$$
    p_0^2-\|\mathbf p\|^2\ge d^2
$$
at every nonzero point $(p_0,\mathbf p)$ of the common joint
spectral support. No unconditional mass gap or grade change
is asserted.

## 5. Verification

The [independent internal AI review](cluster_fields_review_dec29.md)
covers the exact proof `aa7b4ffde39ace5bb52f127048d565d08fd04587`.
It records 68 new individual axiom reports. The subsequent wording
in §§1–3 specifies the exponential comparison, uniformity on the
grid and the matching of the centered scalar. The Lean tree
`95e1f6c12d664c9800f25d2e61de9596f108723e` is unchanged.

I ran [the matching verifier](FieldMatch/verify_match.py) with
`--sources-only` and then `--jobs 2 --union` against the previously
rebuilt 1,267-module, 6,219-report parent. Lean 4.19.0,
`6caaee842e94`, `--trust=0`. For the full source procedure see
[reproduction](overlap_angular_fields_dec28.md#reproduction).

| Modules | Reports | Inputs SHA-256 | Audit SHA-256 |
|---:|---:|---|---|
| 1,267 | 6,219 | 9ffe194a6945ec11639c35298f9eae103f8d6d7d9083fcb3dcb373d63b6069e0 | 45fab8b1b1f62dea831e3387c660b10059b86a992b8bfa1b36474a04cbb44bcf |
| 352 | 1,128 | 56d28fbef76f63eb26e3368ecb7c3e8bfaa964c7ae9dcfa462921564e476eda7 | 1755aaa6fb580114fe718c584cb096913f47acbec23a0b9bf22777a22dd8fa41 |

The endpoint depends only on `propext`, `Classical.choice` and
`Quot.sound`.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
