# Independent Wilson review: thermal channels, current and complete source Ward law

**Decision:** the revised `wilson/ward/thermal_channels.md`,
`wilson/ward/current_and_ward.md`, and
`wilson/ward/source_link_derivative.md` meet unchanged E01, E02,
E04 and E06 on the `wilson_majorana` route. This verdict uses the
actual Wilson source example in Section 4 below and the corrected
bare-zero-mass kernel statement. It does not infer continuum symmetry
restoration or a charge algebra.

I checked the literal ledger acceptance statements, the common thermal
and mass domain, the complete current/source formulas, and the exact
finite certificate. I independently recomputed the group-character
averages and cubic-spinor tensor rank in the pinned transfer spin basis,
in addition to rerunning the author's certificate.

## 1. Acceptance and the actual symmetry group

| Gate | Full acceptance addressed |
|---|---|
| E01 | All local polynomial gauge-invariant spinor channels through dimension `9/2`, using the actual thermal coordinate group, gluino parity and explicit Wilson chiral breaking; divergences, field equations, algebraic identities and possible residual classes separated |
| E02 | Exact separated two-source current identity with the actual gauge force and fixed coefficient; contacts and all kernel strata retained; positive integrated zero-bare-mass endpoint; nonzero bare defect displayed |
| E04 | First original-link derivative of the full source coefficient, including both rows, all averaging paths, the lifted scalar factor, and every zero-, two- and four-position minor; actual compact-domain Haar identity and an actual Wilson zero-value/nonzero-derivative example |
| E06 | A full four-component untwisted odd variation of the actual regulated fields; every action, measure, source, averaging and domain term; one exact finite-source defect functional with the thermal seam retained |

The common prescription now explicitly takes three equal spatial
periods. The Majorana field is periodic spatially and antiperiodic
temporally; gauge links are periodic. The coordinate group therefore
has order `3! 2^3 2=96`. Time-space exchanges are absent. The printed
single-axis spin lifts preserve the charge matrix, have determinant
one, and induce the required reflections on all four gamma matrices.
Acting on the temporal double cover preserves the antiperiodic spin
condition. The classification does not substitute the isotropic
hypercubic group for this group.

The gauge actions in the common prescription and Ward packet agree:
`S_W=2 sum_p(2-tr U_p)` with weight `exp(-S_W/g^2)` is exactly the
ordinary Wilson weight with `beta=4/g^2`. The hopping-field conversion,
including `(2 kappa)^{6V}` and every inverse square-root source factor,
is the same as in the already reviewed block and mass notes.

## 2. Complete channel count and the meaning of its quotient

Gauge invariance removes a lone adjoint gluino and its traced
derivatives. Through dimension `9/2`, the remaining field content is
`F lambda`, one derivative of that product, and three gluinos. SU(2)
has the quadratic color contraction and the alternating cubic color
tensor, with no symmetric cubic invariant.

The explicit thermal group sums are `192/96=2` for `F lambda` and
`576/96=6` for the derivative tensor at each derivative placement.
The two electric/magnetic dimension-`7/2` operators and the six
listed contractions with the derivative on either field are linearly
independent. Thus the table has exactly twelve derivative operators.
The reflection parity excludes a separate gamma-five multiple of a
true spinor divergence. The two mass descendants are kept at nonzero
bare mass.

For the cubic field, the alternating color tensor and Grassmann
exchange require a symmetric three-spinor tensor. Its four raw
thermal contractions satisfy

\[
 O_S=-O_T,\qquad O_E=O_T,\qquad O_B=-O_T,\qquad O_T\ne0.
\]

I independently formed all 80 tensor entries in the transfer spin
basis: the four columns have rank one and the three displayed
relations hold exactly. The isotropic vector Fierz sum vanishes;
its temporal part alone does not. The surviving thermal cubic
channel therefore cannot be dropped.

The two Bianchi relations, six divergences, two gluino-equation
contractions and one independent gauge-equation contraction have
rank eleven on the thirteen derivative/cubic operators. The
remaining local continuum-jet quotient has dimension two. The
sign of the gauge equation follows from the actual color convention:

\[
 (\nabla^\mu F_{\mu\nu})^a
 =-\frac{g^2}{2}\epsilon_{abc}
                     \lambda^{bT}C\gamma_\nu\lambda^c,
 \qquad
 A2=\frac{g^2}{4}O_T,
 \qquad A1+A3=-\frac{g^2}{4}O_T.
\]

The quotient organizes possible current redefinitions and
counterterms. It is not imposed on clover curvature, finite
differences or fluctuating field equations. The two residual
classes are possible local obstructions, not proved quantum
anomalies. This is exactly the classification scope of E01.

## 3. The actual bare current and the zero-mass strata

The current is constructed from all four oriented clover loops and
the full Majorana spinor. The finite central product identity is
applied before using the Clifford identity. That separates the
printed product, Bianchi and gauge-force defects without setting
any of them to zero. The force is the endpoint-averaged derivative
of the actual Wilson plaquette action, with its adjoint transport.
Its physical scaling is `a^{-3}E`.

The resulting coefficient is exactly

\[
 -\sum_{\nu,a}\gamma^\nu E_\nu^a\lambda^a
 =2\sum_\nu\gamma^\nu\operatorname{tr}(E_\nu\lambda).
\]

The remaining terms include the physical Dirac insertion, the
scalar bare mass, the Wilson term, and all three explicitly
computed defects. The finite Berezin equation
`<(D_W lambda)_i O>=sum_j (C^{-1})_{ij}<partial_j O>`
supplies every ordered contact. Separation of supports removes
only that specified contact. It does not remove the gauge-force
or Wilson defects.

At fixed cutoff all unnormalized coefficients are complete finite
Pfaffian minors. Their continuity in the mass and compact gauge
integration, followed by the strictly positive full thermal
normalization, justify the zero-bare-mass identity. No background
physical inverse is divided out.

The Wilson-specific kernel statement was sharpened during review.
At bare `m=0`,

\[
 \operatorname{Re}D_W
 =\frac12\sum_\mu(T_\mu-1)^\dagger(T_\mu-1),\qquad
 \ker D_W=\bigcap_\mu\ker(T_\mu-1).
\]

The latter is the complete four-spinor tensor the covariantly
constant site-color sections with the actual temporal spin sign.
Every nontrivial kernel therefore has dimension divisible by four,
and its two-source coefficient vanishes. At corank four its color
section is one-dimensional and can be chosen real. For that
parallel section `v`, `v^T ad(T_a)v=0` on each differentiated link.
The restriction of `X D_W` to this kernel vanishes. Thus the first
original-link derivative of the two-source coefficient vanishes
there as well. At larger kernel dimension four inserted positions
cannot saturate it.

This is a statement about the actual bare-zero-mass Wilson kernel,
not a native index theorem. Other masses in the declared interval
have the general skew-minor rules. Every configuration and every
saturated coefficient remains in the source functional; no integer
topological sector selection is imported.

## 4. Complete first derivative and an actual nonzero example

The ordered-moment derivative inserts the pair from `X A` before
the existing rows with coefficient `-1/2`. The full two-source
derivative therefore contains the lifted scalar derivative,
the conditional contraction derivative, both mean-row derivatives,
and the zero-, two- and four-position minors. The inverse appearing
in these formulas is only `G=(D_W+Q^dagger Q)^{-1}`. Derivatives
of `Q`, curvature and every gauge-dependent test row are explicit.
The fixed site charge frame contributes no missing frame derivative.

The four-coordinate skew example in the note is valid algebra,
but it is not an actual bare-zero-mass Wilson kernel example.
The following actual Wilson construction meets the nonzero-derivative
clause of E04 without making that false identification.

Take all links equal to the identity on a common thermal box and
choose `0<m<=1/2592`. Let `A_0=C D_W(m;1)` on the **entire** fine
Majorana space. It is invertible because `Re D_W>=m`. Its normalized
Pfaffian is positive by continuation from the identity inside the
strictly accretive matrices. Choose full source-frame columns `u,v`
with different adjoint colors at the two ends of one spatial link,
and hold the rows

\[
 f_1=u^T A_0,\qquad f_2=v^T A_0
\]

fixed while varying that original link. The free matrix is color
diagonal, so the complete unnormalized two-source coefficient obeys

\[
 P_2(1)=-\frac{\operatorname{Pf}(A_0)}{\operatorname{Pf}(C)}
                         u^TA_0v=0.
\]

Since `f_2^T=-A_0v`, differentiating the exact covariance at this
nonsingular point gives

\[
 (X P_2)(1)=
 \frac{\operatorname{Pf}(A_0)}{\operatorname{Pf}(C)}
                          u^T(XA)v.
\]

The scalar-Pfaffian derivative multiplies the zero coefficient and
drops out only at this chosen point. The last matrix entry is
nonzero: for a link in direction one, generator `T_3=-i sigma_3/2`,
colors one and two, and first spinor coordinates at the two ends,
the pinned transfer basis gives

\[
 [\operatorname{ad}(T_3)]_{12}=-1,\qquad
 \left[C\frac{1-\gamma_1}{2}\right]_{11}=\frac i2,
 \qquad
 (XP_2)(1)=\frac i2
       \frac{\operatorname{Pf}(A_0)}{\operatorname{Pf}(C)}\ne0.
\]

A different explicitly declared spin basis gives an equivalent
nonzero entry. The source rows can be carried as gauge spurions;
they do not replace or restrict the integrated physical fields.
This example keeps the full lattice, includes the physical temporal
condition and lies in the same mass interval. It is an actual
zero coefficient with a nonzero original-link derivative, separate
from the stronger vanishing theorem on bare-zero kernel strata.

The domain is the whole compact product group, so its Haar identity
has collar one and no boundary term. Multiplying the complete
derivative by the actual Wilson weight yields exactly the source
integration-by-parts formula in the note. Normalization occurs only
after the full gauge and Berezin integrations.

## 5. The odd variation and complete Ward order

The commuting four-component parameter `xi` is antiperiodic in
time. The link tangent contains a product of two antiperiodic
spinors and is periodic, while the gluino shift has the required
antiperiodicity. The entire parameter is retained. A constant
global spinor is unavailable on the thermal torus; choosing
constant values only in a fundamental interval leaves the seam
term in its continued difference.

The link-velocity divergence vanishes because
`sum_a ad(T_a)_(a,b)=0`. The fermion shift is independent of the
fermion. Hence the product Haar/Berezin divergence is exactly
zero, without invoking a determinant or an anomaly cancellation.
The actual color and field normalizations give the displayed
`g` and `1/g` coefficients.

The essential graded action formula is

\[
 Q\frac12\lambda^TCD_W\lambda
 =(Q\lambda)^TCD_W\lambda
       -\frac12\lambda^TC(QD_W)\lambda.
\]

Putting the odd link velocity on the left changes the sign of
the second term. Thus its three-fermion contribution has the
**positive** coefficient printed in the action variation. It is
point split and is not removed by the coincident cubic Fierz
identity. Combining the current divergence with this full action
variation gives the single printed local defect `B`, including
the Wilson, mass, geometric and cubic terms.

For any even or odd ordered insertion the correct Ward order is

\[
 \langle Q O\rangle=\langle(QS_{\rm total})O\rangle.
\]

It follows by integrating `Q(exp(-S_total)O)`. Reversing that order
would require the insertion parity sign. An external odd source
held on the left contributes `Q(eta F lambda)=-eta Q(F lambda)`.
All such contacts are retained in the finite-source functional.
Exact antiperiodic summation by parts gives the current term with
`partial^c xi`; there is no omitted thermal boundary contribution.

There is no moving bundle frame in this site regulator. After
blocking, every path, averaging map, source contraction, lifted
scalar factor and remaining minor is differentiated as in E04.
The exact full-source block then transports the same Ward identity
through every non-Gaussian density without deleting higher degrees.

## 6. Executed checks and excluded conclusions

The independently recomputed group and cubic checks gave the exact
values above. I also reran `wilson/ward/verify_wilson_ward.py`:
the full group/Fierz/quotient checks, 24 current Clifford products,
36 spin traces, nine color traces, antiperiodic shifts at periods
three, six and nine, the complete normalized `3C` source and
first-derivative identities, and all sixteen ordered insertions
of the finite odd Ward test passed. Its generic four-coordinate
zero-stratum example remains explicitly an algebra test. The final
certificate uses the pinned transfer spin basis and also verifies
the actual Wilson source-response entry `i/2` from Section 4.
I reread the inserted actual-example equations (8a)–(8d), including
the full thermal momentum product and the covariant external-source
frame convention, before the final acceptance.

These finite tests do not establish a fluctuating-field continuum
estimate. The proofs close the actual finite classification,
current, differentiation and full Ward obligations. They leave
interacting critical-mass tuning, renormalized defect cancellation,
physical-limit anomaly consistency, a conserved supercurrent and
the supercharge algebra open. The heat traces present in the
shared certificate alone do not complete C09; its compact
one-loop bridge has a separate scope review.
