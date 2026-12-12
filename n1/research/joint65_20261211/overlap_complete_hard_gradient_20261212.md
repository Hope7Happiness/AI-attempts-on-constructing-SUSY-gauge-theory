# Complete overlap source gradients over all hard gauge links

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro `/root`.
Date: 12 December 2026, Asia/Shanghai. Issue #305, task
`overlap-adjoint-20261205`; unchanged gates C14, C15, C17, C18 and B08.5.
Input main: `bd90f3b276f005664e51824c187ce37bf34cb9d9`.
Output scope: this proof, its exact checker and separately signed review
in the existing `n1/research/joint65_20261211/` directory.

The first missing estimate is a joint gauge-fiber covariance bound. The
one-link inequalities already proved in the original collar do not imply
that bound. This note proves a cutoff-independent **sum over all hard-link
source gradients**, before taking any expectation. It supplies the
coefficient-gradient side of a joint covariance argument without a factor
counting links. Its conditional Poincare consequence is stated separately.

## 1. Exact input and retained variables

Use the original tree coordinates, unit-three-sphere metric and complete
Wilson hopping marks of
[`original_collar_one_link_connected.md`](../overlap_adjoint_20261205/original_collar_one_link_connected.md),
sections 3--5. The local gauge frames are held fixed in this calculation,
as is the prescribed coarse field. Every one of the 240 free links per
81-site cell remains variable. Every frame variable is still present in
the subsequent original Haar integral. The temporal seam, original
convolution collar and unsquared lifted Pfaffian are unchanged.

The complete fine matrices retain the input notation

\[
 D_m=m+(1-m)D,\qquad
 D=\tfrac12(1+\mathrm{chir}\operatorname{sign}H),\qquad
 L_m=D_m+Q_3^TQ_3,\qquad G_m=L_m^{-1},\qquad 0\le m\le1.
\]

The full-collar input proves

\[
 H^2\ge\tfrac12 1,\qquad \|G_m\|\le156,\qquad Q_3Q_3^T=1.
\]

The three orthonormal left-invariant tangent directions on a free link
are the original fundamental generators of operator norm one. A
derivative in any such direction will be called one link mark. Its
full operator \(\partial H\) has both endpoints in that link and
\(\|\partial H\|\le4\). No fine spinor or color coordinate is removed.
In these tree coordinates \(Q_3\) does not change under any free-link
mark. All derivatives below are taken at one common admitted gauge field.

## 2. The common-endpoint estimate

For any complete fine vectors \(f,g\), including complex vectors, the
pointwise assertion is

\[
\boxed{
 \sum_{\text{all free-link marks}}
       |f^T(\partial G_m)g|^2
 \le192(1-m)^2 156^4\,\|f\|^2\|g\|^2.
}\tag{1}
\]

Indeed every fine site belongs to at most eight geometric links, and
each link has three orthonormal marks. For any one complete fine vector,
the sum over all these marks of its squared norm on the two marked
endpoints is at most 24 times its full squared norm. Restricting the
sum to free links only reduces it. This is an inequality for entries
of a complete vector; it changes no operator, field or measure.

The resolvent derivatives of the original full sign operator give

\[
\begin{aligned}
 \partial D_m={}&-\frac{1-m}{2\pi}\,\mathrm{chir}
  \int_0^\infty
  \big[(H-it)^{-1}(\partial H)(H-it)^{-1}
      +(H+it)^{-1}(\partial H)(H+it)^{-1}\big],dt,\\
 \partial G_m={}&-G_m(\partial D_m)G_m.
\end{aligned}\tag{2}
\]

Both resolvents in each term have norm at most
\((1/2+t^2)^{-1/2}\). For fixed sign and \(t\), the right vector
\((H\pm it)^{-1}G_mg\) is identical for every mark. Bound the complete
left row by \(156\|f\|/(1/2+t^2)^{1/2}\), apply the endpoint
incidence inequality to that common right vector, and use
\(\|\partial H\|\le4\). The Euclidean norm of the list of all
marked bilinears is at most

\[
 \frac{4\sqrt{24}\,156^2}{1/2+t^2}\,\|f\|\|g\|.
\]

Minkowski's integral inequality and the two signs in (2) now give

\[
\begin{aligned}
 \left(\sum_{\text{all free-link marks}}
 |f^T(\partial G_m)g|^2\right)^{1/2}
 &\le\frac{(1-m)4\sqrt{24}\,156^2}{2\pi}
   \|f\|\|g\|\int_0^\infty\frac{2\,dt}{1/2+t^2}\\
 &=4\sqrt{12}(1-m)156^2\|f\|\|g\|.
\end{aligned}
\]

Squaring proves (1). The integral is absolutely convergent. Complex
transpose rows satisfy the same Euclidean norm inequalities, so no
reality assumption on the test vectors is used. Taking a separate
supremum over gauge fields before summing endpoint norms would lose
this estimate and is not part of the proof.

## 3. Every fine, retained and mixed source coefficient

Use the complete joint skew matrix \(B\) and original source quadratic
\(A_U\) from the one-link input, equations (17), (19), (25), equivalently
equation (3) of
[`charge_fiber_connected_sources.md`](../overlap_adjoint_20261205/charge_fiber_connected_sources.md):

\[
 B=
 \begin{pmatrix}
 3C'(1-Q_3G_mQ_3^T)&-\sqrt3(G_mQ_3^T)^T\\
 \sqrt3G_mQ_3^T&G_mC^{-1}
 \end{pmatrix}.
\]

The full matrix obeys \(\|B\|\le159\), and its marked variation is
the exact skew congruence

\[
 \partial B=(\sqrt3\,C Q_3^T,1)^T
                  (\partial G_m)C^{-1}
                  (\sqrt3\,C Q_3^T,1).
\tag{3}
\]

The rectangular row map in (3) has norm two. This follows directly
from \(Q_3Q_3^T=1\) and unitary charge conjugation. Apply (1) to its
two transformed complete rows, retaining \(C^{-1}\), which is
unitary. For every pair of the original fixed joint test rows
\(F_i,F_j\),

\[
\boxed{
 \sum_{\text{all free-link marks}}
 |F_i(\partial B)F_j^T|^2
 \le3072(1-m)^2 156^4\,\|F_i\|^2\|F_j\|^2.
}\tag{4}
\]

The factor 16 between (1) and (4) is the fourth power of the row-map
norm two. The exact constants without the mass improvement are
\(192\cdot156^4=113710252032\) and
\(3072\cdot156^4=1819364032512\). They contain no link count,
source count, volume or cutoff. All source contacts and retained/fine
mixed coefficients appear in this same complete matrix.

## 4. Precisely conditional joint-covariance and all-degree conclusion

For this section only, suppose the **actual joint hard-link law** at
the stated frames and coarse field has a positive spectral gap with
respect to the sum of all unit-metric link derivatives. Write that
quantity explicitly as \(\operatorname{gap}(\text{joint hard-link law})\);
it is not the previously proved one-link gap. The probability must be
the original gauge product times \(\operatorname{Pf}(CL_m)\), with
its original support and normalized by its own integrated scalar.
No arbitrary relative-sector multiplier is permitted.

Poincare applied to (4) gives

\[
 \operatorname{Var}(F_iBF_j^T)
 \le\frac{3072(1-m)^2 156^4}
 {\operatorname{gap}(\text{joint hard-link law})}
 \|F_i\|^2\|F_j\|^2.
\tag{5}
\]

Keep the input nonnegative source weights \(h_i\), its complete
weighted exterior-coefficient norm, and its total source budget

\[
 \sqrt{159}\sum_i h_i\|F_i\|\le\tfrac12.
\tag{6}
\]

The scalar \(L^2\) triangle inequality, followed by the unordered-pair
sum, proves

\[
 \mathbb E\|A_U-\mathbb EA_U\|_h^2
 \le\frac{768(1-m)^2 156^4}
 {\operatorname{gap}(\text{joint hard-link law})}
 \left(\sum_i h_i\|F_i\|\right)^4.
\tag{7}
\]

Independently, the same expectation is at most
\(159^2(\sum_i h_i\|F_i\|)^4\); also the centered norm is at most
\(159(\sum_i h_i\|F_i\|)^2\le1/4\) pointwise. The exact centered
exponential has zero linear expectation. For \(0\le x\le1/4\),

\[
 e^x-1-x\le\frac{x^2}{2(1-x/3)}\le\frac6{11}x^2.
\]

Consequently
\(\|\mathbb E e^{A_U-\mathbb EA_U}-1\|_h\le3/88\), and its
complete logarithm costs at most \(88/85\). Even exterior elements
commute, so the unchanged finite nilpotent logarithm satisfies

\[
\boxed{
\begin{aligned}
 \|\log\mathbb E e^{A_U}-\mathbb E A_U\|_h
 \le{}&\min\left\{
 \frac{36864(1-m)^2 156^4}
 {85\operatorname{gap}(\text{joint hard-link law})},
 \frac{48\cdot159^2}{85}\right\}
 \left(\sum_i h_i\|F_i\|\right)^4.
\end{aligned}}
\tag{8}
\]

Every generated exterior degree is retained. Equation (8) is not a
fourth-degree replacement of the density. Its finite logarithm
exists under (6), regardless of the size of the first term in its
minimum. At \(m=1\), all hard gauge derivatives vanish and the
connected term is exactly zero at fixed frames, as (8) records.

## 5. Moving rows and the unperformed integrations

For a gauge-dependent source row, the derivative remains the exact
input product rule

\[
 \partial(F_iBF_j^T)
 =(\partial F_i)BF_j^T+F_i(\partial B)F_j^T
   +F_iB(\partial F_j)^T.
\]

Equation (4) bounds its middle term only. The two row derivatives
need their actual squared-sum budgets. A source transform tied to
the held frames is constant in the hard variables and therefore
does satisfy (4); an arbitrary moving row does not.

Even a joint hard estimate at fixed frames leaves the exact
conditional-mean covariance under frame integration. Likewise a
bound inside one prescribed coarse fiber leaves variation of the
coarse-fiber means. Neither term is discarded here. The estimate
does not divide by an original background Pfaffian that can vanish,
and does not replace the final original physical partition function
by the positive lifted conditional denominator.

The proved new result is (1)--(4) on the full original real collar.
Equations (5)--(8) explicitly require a separate actual joint-gap
theorem. Their total source budget is not a fixed radius per site
at arbitrary volume. A uniform finite-coupling joint gap, physical
source scaling on the calibrated trajectory, all remaining gauge
integrations, next-input admission and arbitrary-depth iteration
remain open. This proof changes no gate, grade, criterion or score.

## 6. Reproduction and attribution

The adjacent checker uses exact rational arithmetic for complete
source congruences, marked resolvent identities and nonzero higher
connected source grades. It also checks endpoint incidences and
all displayed rational constants. Its finite fixtures do not
evaluate the original Haar integral or establish a spectral gap.
Input Git blobs and the exact proof/checker hashes are recorded in
the accompanying receipt. A separate internal AI review is required
before research integration; that review is not external human
refereeing or formal verification.
