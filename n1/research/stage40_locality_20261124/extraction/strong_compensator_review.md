# Independent AI review: complete strong compensator and soft labels

**24 November 2026. Human operator: Li Botao. AI reviewer: ChatGPT,
GPT-6 Astra Pro, operator-extraction agent.**

I did not author the coordinating agent's
[`complete_strong_source_bound.md`](../compensator/complete_strong_source_bound.md)
or the background agent's
[`analytic_soft_partition.md`](../background/analytic_soft_partition.md).
I independently checked their algebra, support statements and the estimates
below. This is an AI scope review, not external human refereeing or formal
verification. I authored the separate conditional covariant-extraction note;
that note has its own differently attributed review.

Input earlier proofs are pinned at
`87d00813a98f6242ccf32d16198f39d3de8b7e2f`. The new reference gap is the
scope-review agent's separately authored
[`all_compact_curvature_gap.md`](../review/all_compact_curvature_gap.md);
this review uses its stated complete inverse/attachment bounds and does not
present itself as a second independent review of that entire reference proof.

## 1. The exact compensator and the full Gaussian shift pass

Adding the positive scalar operator (5) of the reference proof to the
quadratic reference changes the exponent by
\(-\lambda^TC(5)\lambda/2\). The displayed compensating exponent has
the opposite sign, so the physical density identity is exact before all
gauge and Berezin integrations.

With the original odd source placed on the left, the complete shift is

\[
 \lambda=\xi+\sqrt3G_jQ_3^\dagger\chi-G_jC^{-1}\eta_*.
\]

Its source term therefore has the correct minus sign. The source-source
contact remains \(-\eta_*^TG_jC^{-1}\eta_*/2\), together with the
complete cross term and retained quadratic. No physical inverse is used.

For a monomial containing any number of full fine-field coordinates,
expand its exact shifted product. A term with residual Gaussian fields
uses the complete coefficient-Gram radius \(\sqrt{2\Lambda}\), and
each remaining field uses the complete mean/source radius at most
\(\Lambda(2\sqrt3Q_{\rm row}+1)\). The sum over these choices is bounded
by the same monomial's canonical coefficient norm at

\[
 h=1+2\sqrt\Lambda+\Lambda(2\sqrt3Q_{\rm row}+1).
\]

This is valid for the whole polynomial. It introduces no factorial
depending on the fermion degree, no excluded saturated coefficient and no
division by the uncompensated physical Pfaffian. The spatial/background
attachment weights are exactly the ones assumed in \(\Lambda\).

## 2. Constants 12, 576 and 46656 pass

For the unitary four-spinor charge matrix, each scalar row has absolute
sum at most two. Its four rows therefore give at most eight; the adjoint
color identity gives a factor three. The canonical skew two-form has one
half this complete ordered entry sum, hence

\[
 \left\|\frac12\lambda^TC\lambda\right\|_h\le12h^2.
\]

For one real-centered adjoint curvature penalty the constant Taylor
coefficient lies between zero and eight. The full sum of its nonconstant
coefficient majorants is at most \(8(e^{12s}-1)\): write the penalty as
\(8-2(\operatorname{Tr}_{\rm fund}U_p)^2\), retain both four-link trace
words, and sum every positive total degree. Therefore its complete
coefficient norm is bounded by \(8e^{12s}\). This slightly sharper bound
is valid even though the reference note also records the sufficient
looser bound \(16e^{12s}\) for another use.

There are at most \(6(12R+1)^4\) plaquette offsets at a site. The
multiplier in the strong-source note therefore has the complete norm
stated there, with coefficient \(8\cdot6=48\). Multiplying by the
two-form constant gives

\[
                  12\cdot48=576.
\]

A complete side-three cell contains 81 fine sites, giving

\[
                  81\cdot576=46656.
\]

The coefficient at one collar thus has the exponential size cost (7) of
the reviewed note. Its smallness is not asserted. The original collar
support and every additional covariance/background attachment must still
be included in any connected application.

## 3. The scalar-zero control and all finite source checks pass

For the repository's real charge convention \(C^{-1}=-C\), and
\(m+v>0\), completing the full single-site Gaussian gives

\[
 \begin{split}
 &(m+v)^6\int d\mu_{(m+v)^{-1}C^{-1}}(\lambda)
             e^{v\lambda^TC\lambda/2+\eta^T\lambda}\\
 &\qquad=m^6\exp\left[\frac1{2m}\eta^TC\eta\right]
       =\sum_{k=0}^{6}\frac{m^{6-k}}{2^kk!}(\eta^TC\eta)^k.
 \end{split}
\]

The last expression is the polynomial identity, including \(m=0\);
the middle expression is used only where \(m\ne0\). At zero mass its
scalar coefficient vanishes and its fully saturated coefficient remains.
The corrected reference gap cannot supply a positive lower bound on the
scalar coefficient after the compensator is integrated.

I independently executed:

```sh
python3 -I -B n1/research/stage40_locality_20261124/compensator/verify_complete_compensator.py
```

The program uses exact integer Pfaffian-minor recursion and an exact
Grassmann sign convolution. It checks every one of the 4096 source subsets
for each complete twelve-coordinate field, not a selected source degree.
The three controls give:

| Physical operator | Source subsets checked | Nonzero coefficients | Physical scalar | Corrected reference scalar |
|---|---:|---:|---:|---:|
| Positive, with nondiagonal color couplings | 4096 | 324 | 1 | 8281 |
| Singular | 4096 | 100 | 0 | 5625 |
| Indefinite | 4096 | 144 | 9 | 2304 |

All **12288** direct-versus-compensated source differences are exactly zero.
The canonical real skew matrix used in this finite check satisfies the
same full orientation and \(C^{-1}=-C\) convention. It represents all
twelve spinor-color coordinates. The proof itself keeps the spinor tensor.

The two-site control acts on the full twenty-four coordinates. Its site
matrix has determinant eight. Subtracting the compensator at both sites
gives determinant three; subtracting it at just one gives determinant
five. The complete spinor-color Pfaffian ratios are consequently

\[
 \left(\frac38\right)^6,
 \qquad
 \left(\frac58\right)^6\left(\frac58\right)^6.
\]

Their exact difference is

\[
                    -\frac{53037649}{68719476736}\ne0.
\]

This independently confirms the stated nonfactorization warning. These
finite controls certify the algebra they execute, not an all-volume
interacting compact gauge estimate.

## 4. Support, normalization and the conditional absorption inequality

The original strong factor is supported on its fine collar enlarged by
every curvature-penalty path. The subsequent full covariance contracts
fields across collars and adds its actual background supports. The note
correctly refrains from calling the integrated factor collar-supported.

The full fine Pfaffian and every Gaussian/source normalization remain
outside the estimated compensator exactly where the original source
identity puts them. No logarithm of a potentially vanishing integrated
strong factor is used. In particular the bound is not a bound on a
normalized physical source ratio.

If the displayed complete rough integral already has the assumed
negative bad-center exponent and collar size cost, adding the complete
strong-factor cost gives

\[
 -\alpha r^2|B|/4+(A+\text{strong cost})|\Gamma_B|.
\]

Using \(|\Gamma_B|\le n|B|\) and the exact condition (8) in the note
leaves \(-\alpha r^2|B|/8\), as claimed. This is a valid implication
for an already proved integrated rough estimate. It does not establish
that premise for a later interacting reference or prove a connected
factorization between different collars.

**Verdict on the strong-compensator note: pass at its stated single-collar
full-source attachment scope. It gives no C12/C13 completion or new point.**

## 5. The analytic soft weights and their complete coefficient tail pass

I separately checked the local staircase chord identity, its 108
background-dependent boundary links, and the corresponding coefficient
variation \(216(e^{3\rho/2}-1)\). The soft weights are analytic functions
of those exact local coarse arguments; no coarse conjugate or moving
principal logarithm occurs.

The complex scalar inequality in section 2 of the soft-partition note is
valid in both stated regimes. The stationary-mean shift is retained in
the real positive lifted moment estimate; its factor three for the
complete gauge vector is included. The half-radius Cauchy cost is exactly
\(2^{12}\), since all four coarse links and all three coordinates per
link occur.

The moment-binomial calculation is exact:

\[
 \sum_{j=0}^k\binom{k}{j}
    \frac{1}{(2t_0r^2)^{k-j}}
    \frac{j!}{(2t_0r^2)^j}
 =\frac{k!}{(2t_0r^2)^k}\sum_{l=0}^k\frac1{l!}
 \le e4^{-k}.
\]

It gives the complete simultaneous bound (17), including all coarse
Taylor coefficients of the **weights**, integrated against the frozen
real lifted law. Multiplying by a declared complete local decoration norm
has the stated cost. The note correctly does not apply that local cost
to an arbitrary extensive source polynomial.

The measure in this expectation is fixed at the real coarse center.
Thus (17) is not, by itself, the full Taylor norm of a background-varying
integrated physical density: the law's kernel, reference, and source
responses would also have to be included. This is consistent with the
explicitly limited claim in the reviewed note.

## 6. Soft labels cannot inherit the old hard-label algebra

Equation (19) in the soft-partition note is exactly the omitted term if
a soft good weight is inserted twice in the old hard-indicator identity.
It is generally nonzero. Neither positive weights nor an exponentially
small integrated bad weight makes this an exact identity.

A weighted product estimate can allocate powers of good weights to
incident Mayer factors while leaving those factors themselves unchanged.
The relevant finite-incidence lemma is developed in the background
packet and is checked in section 7 below.
Its use requires an actual product reference. In the original local
coordinates the Gaussian Hessian is correlated. A finite whitening can
restore a product Gaussian, but its background-dependent compact hard
domain must still be handled. The soft-weight estimate alone does not
resolve both requirements simultaneously.

Also, after dividing a soft bad weight by a good reference, the ratio
\((1-G)/G\) grows as \(e^t-1\) when \(G=e^{-t}\). Giving it only a
fraction \(G^\theta\) with \(\theta<1\) does not make it bounded.
Actual bad-label measures and their full stability/decorations must be
kept explicitly; the proposed good-factor power allocation cannot replace
that step.

**Verdict on the analytic soft-partition note: pass for the stated local
analytic weights and full integrated coefficient tail; the connected
contraction and its actual application remain open.**

## 7. Check of the completed weighted product lemma

I read the final
[`weighted_product_contraction.md`](../background/weighted_product_contraction.md),
including the explicit restriction that its reference measures and good
weights do not depend on the formal coefficient marks. I proposed the
half-power allocation used in that note. Accordingly this section is a
cross-check of its completed proof, with independent checks of the author's
normalization and weighted maxima; it is not presented as an independent
second derivation of my own allocation idea.

For any selected set of distinct labels, at most \(M\) factors use the
weight of one cell. Allocating \(G_x^{1/(2M)}\) to each leaves exponent
\(1-d_x/(2M)\ge1/2\) in that cell's original good measure. The integral
therefore has exactly the local ratio cost

\[
             \prod_{x\in\cup A} Z_x(1/2)/Z_x(1).
\]

The original Mayer factors have never been changed in the partition
identity. Disjoint components factor under the declared product reference.
After charging each support its normalization factor, the source theorem's
two tree inductions have the claimed weights. Thus equations (4)--(9) of
the weighted note pass at the stated abstract scope, for the complete even
coefficient algebra.

For the standard 732-dimensional Gaussian, its radial density has the
exact coefficient \((2^{366}365!)^{-1}\). Its full \(2k\)-moment is
\(2^k 366\cdot367\cdots(365+k)\). If \(k\ge366\) and \(r^2\ge8k\),
then \(2(365+k)/r^2\le1/2\), proving the stated normalization loss
\(1-Z_x(1)\le2^{-k}\). The integer selection in (14) consequently
gives both the ratio cost and the exact singleton logarithm bound (15).

I differentiated both scalar functions in (17). Their maxima occur at

\[
 t^{2k}=(2Mp/k)r^{2k},\qquad
 t^{2k-p}=(2Mp/k)\varepsilon r^{2k},
\]

respectively. Substitution gives exactly the two constants printed there.
Splitting each allocated weight into two equal parts yields (18) with
its explicit \(|A|\) factor. This is a genuine small weighted estimate
for an interaction obeying its **global** polynomial majorant.

The note now explicitly distinguishes a fixed real background parameter
from a formal coarse Taylor mark in the measure. Real positivity and
the ratio \(Z(1/2)/Z(1)\) alone do not control measure derivatives or
an analytic inverse normalizer. The new restriction makes the proof's
coefficient-norm contraction justified. Its Gaussian example satisfies
that restriction exactly.

The separate soft bad measures, the correlated original Gaussian, and
the transformed compact hard domain still prevent an actual Wilson
application. The divergence in (19) is correct and excludes treating
the complete bad/good ratio as another weak factor. The bounded product
lemma therefore receives no construction point by itself.
