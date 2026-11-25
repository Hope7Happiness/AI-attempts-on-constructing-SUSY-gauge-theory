# One positive mass probe controls the complete finite source polynomial

## Scope and the outstanding estimate

This note proves an exact identity for the **complete** source polynomial of
the native adjoint Majorana gluino. It retains the original gauge integration,
every source degree, and every kernel-saturated sector. The identity applies
separately to the original and four-corner gauge actions; their partition
functions are not identified.

The new result is a reduction of milestone C14, not its completion. The
unproved estimate is a bound, uniform in the gauge cutoff, for one explicitly
defined ratio of positive finite-rank-mass partition functions. The result
does not infer that estimate from a gapped fine covariance, an eigenvalue
count, a lower bound on a separated mass correlation, or a bounded number of
source rows.

All operators below are those of
[the original finite source formula](../../../fermion_refinement.md) and
[the bordered source formula](../../../gluino_source_mass_endpoint.md).
The temporary mass used here is a finite-rank **probe in the integrand**.
The target gauge law remains the original exactly massless law.

## 1. Source class and normalization

At a fixed admissible link field, let `F` be a finite list of smooth continuum
spinor row functionals in the original cell units. Its output has a fixed
Hermitian inner product, a chirality operator, and the adjoint charge
antiunitary. Require `F` to intertwine both chirality and the charge
antiunitary. Arbitrary finitely many rows can be enlarged to a finite list
with these properties by including their chirality and charge transforms.
Keeping the enlarged list changes neither the original insertions nor the
physical fields. Gauge-dependent rows are allowed, provided their output
transforms unitarily, so that `F`-dependent norms are gauge invariant.

Write `eta` for the external Grassmann source coordinates. Define
`P_U(eta)` to be the unnormalized generating polynomial for the original
continuum gluino measured by `F`. At an invertible field its coefficients
are those of

\[
 P_U(\eta)=\mathcal W(\not D_f)
  \exp\!\left[\tfrac12\eta^T
       F\not D_f^{-1}C^{-1}F^T\eta\right].                 \tag{1}
\]

At a kernel use the full bordered Pfaffian, including its source contact
block, from the source formula cited above. Thus the scalar coefficient
is zero there, but higher coefficients can be nonzero. Equation (1) alone
is not used to define those coefficients.

For an ordered subset `I` of the output coordinates, `P_{U,I}` denotes the
coefficient of the corresponding ordered Grassmann monomial. The empty
coefficient is `W(not D_f)`. For a real `t>0`, define its exterior Hilbert norm
by

\[
 \|P_U\|_t^2=\sum_I t^{|I|}|P_{U,I}|^2 .                 \tag{2}
\]

This norm is invariant under unitary changes of the external source basis.
It is defined directly on the finite polynomial; it is not a norm defined
by choosing a representation of that polynomial.

The added mass operator is `t F^dagger F`, a positive smoothing operator of
finite rank. Its heat weight uses the same local heat subtractions as the
unperturbed operator. A finite-rank smoothing perturbation changes none of
those local coefficients. Singular perturbed operators have weight zero,
with the positive-mass orientation fixed as in the original construction.

**Exact identity.** On every admissible field and for every real `t>0`,

\[
 \boxed{\displaystyle
   \sum_I t^{|I|}|P_{U,I}|^2
     =\mathcal W(\not D_f+tF^\dagger F)^2 .}              \tag{3}
\]

No physical spinor mode has been removed in (3).

## 2. Proof at invertible fields

The finite output operator `F not D_f^{-1} F^dagger` is skew Hermitian,
exchanges chiralities, and intertwines the charge antiunitary. In compatible
output bases its two chiral off-diagonal blocks are `h` and `-h^dagger`.
Each nonzero singular value of `h` has complex multiplicity two. Count those
singular values once per quaternionic pair and denote them by `sigma_j`.
The full skew Hermitian output operator consequently has each `sigma_j`
with complex multiplicity four.

The intertwining assumptions also give
`F^T C_output = C_fine F^dagger`, with each charge matrix acting in its
stated spinor space. Consequently the skew matrix in (1) is
`(F not D_f^{-1} F^dagger) C_output^{-1}`. This is the specific relation
used below; it would fail for an arbitrary list of unrelated complex rows.

For a complex skew matrix, unitary congruence puts its two-form into
orthogonal two-variable blocks. If the nonnegative block values are
`alpha_j`, the squared exterior Hilbert norm of its Grassmann exponential
is exactly

\[
 \left\|\exp\!\left(\tfrac12\eta^T K\eta\right)\right\|_t^2
       =\prod_j(1+t^2\alpha_j^2).                       \tag{4}
\]

Indeed in that basis the exponential is the product of
`1+alpha_j eta_{2j-1} eta_{2j}`. Its distinct monomials are orthogonal in
(2), so multiplying their squared norms proves (4). Unitary congruence
preserves (2). The canonical skew form is the result of
[Youla, *A normal form for a matrix under the unitary congruence group*,
Canadian Journal of Mathematics 13 (1961), 694–704](https://doi.org/10.4153/CJM-1961-059-8).

For `K=F not D_f^{-1} C^{-1} F^T`, the intertwining relation moves the unitary
charge matrix to the output. Thus its singular values are those of
`F not D_f^{-1} F^dagger`. Each `sigma_j` occurs in two canonical skew
blocks. Equations (1) and (4) give

\[
 \|P_U\|_t=\mathcal W(\not D_f)
                  \prod_j(1+t^2\sigma_j^2).             \tag{5}
\]

The original finite-rank determinant identity, with its heat normalization
held fixed, gives

\[
 \begin{aligned}
 \frac{\mathcal W(\not D_f+tF^\dagger F)}{\mathcal W(\not D_f)}
 &=\left|\det_{\mathbb C}(1+tF\not D_f^{-1}F^\dagger)\right|^{1/2}\\
 &=\prod_j(1+t^2\sigma_j^2).                            \tag{6}
 \end{aligned}
\]

The real path has no singularity, since the compressed inverse is skew
Hermitian. Its logarithmic derivative is precisely the finite-rank trace
in the existing heat-variation proof. Combining (5) and (6) proves (3).

The proof uses the full covariance and all of its Pfaffian minors. A bound
on a single covariance entry raised to the source order would not prove
(3), and can require divergent raw inverse moments.

## 3. Exact kernels and topological saturation

Let the complex kernel dimension be `n_0`, which is divisible by four in
this adjoint theory. First suppose `F` fails to be injective on the kernel.
A nonzero kernel vector is then annihilated by `F`. No monomial in the
given source list saturates that vector, so every coefficient of `P_U`
vanishes. The same vector remains in the kernel of
`not D_f+t F^dagger F`, and its heat weight vanishes. This proves (3) on
these strata.

Now suppose `F` is injective on the kernel. Choose orthonormal kernel
columns, and call their positive Gram matrix after applying `F` the kernel
Gram matrix. Its determinant is positive. Choose a compatible unitary
output basis whose first `n_0` vectors span the image of those columns;
complete that basis on the full output space. This is only a change of
external source coordinates.

Berezin integration over **all** kernel variables gives their complete
saturation wedge. Its degree is `n_0`; its ordinary exterior Hilbert norm
is the square root of the determinant of the kernel Gram matrix. Any
subsequent Gaussian term containing one of these already saturated source
variables is identically zero. The remaining source rows therefore give
an ordinary Gaussian exponential on the remaining source coordinates.
All monomials of the full original source polynomial are retained by this
exact factorization.

Let `W'(not D_f)` be the original positive scalar-mass coefficient after
removing `m^{n_0/2}`. Then (5) becomes

\[
 \|P_U\|_t
  =t^{n_0/2}\mathcal W'(\not D_f)
       \det(\text{kernel Gram matrix})^{1/2}
       \prod_j(1+t^2\sigma_{j,\mathrm{remaining}}^2).     \tag{7}
\]

The same factors appear in the mass determinant. In the kernel and its
orthogonal complement, the added positive operator has blocks
`R_{00}, R_{01}, R_{10}, R_{11}`, with `R=F^dagger F` and `R_{00}` equal to
the kernel Gram matrix. The finite-rank Schur identity leaves

\[
 \not D_{f,\mathrm{nonzero}}
     +t(R_{11}-R_{10}R_{00}^{-1}R_{01})                  \tag{8}
\]

on the complement, and contributes
`t^{n_0/2} det(R_{00})^{1/2}` from the kernel. The operator in parentheses
is positive, commutes with chirality and charge conjugation, and is exactly
the Gram operator of the remaining source rows in the output basis just
chosen. Applying (6) to (8) proves that its weight equals the right side of
(7). This proves (3), including nonzero index and accidental balanced
kernels, without an assumption that singular strata have zero Haar
measure.

The finite-rank Schur operation uses the same local heat subtractions on
both sides. It is an exact determinant identity, not a replacement of the
physical regulator by its nonzero-mode restriction. The kernel factor in
(7) is essential; omitting it would erase precisely the saturated sectors
required by C14.

These steps apply directly to the infinite-dimensional reconstructed
continuum operator at the fixed gauge cutoff. Its kernel is finite, and
its restriction to the orthogonal complement has a positive singular gap
at the fixed field by compact resolvent. Every varying perturbation above
is smoothing and finite rank. Its differentiated heat logarithm is the
ordinary trace of an inverse times that finite-rank perturbation, and the
same convergent heat prescription defines the primed factor. Thus the
Schur and determinant ratios involve finite matrices even though the
physical operator remains infinite dimensional. No limit of physical
mode truncations, and no cutoff-uniform gap for the physical operator,
is assumed here.

This argument also proves pointwise that the mass weight is an even
polynomial in `t` with nonnegative coefficients. At invertible fields this
is (6). At a kernel it follows from (7) and `4` dividing `n_0`.

## 4. Integration over the actual gauge law

For either native action let `Z_0` be its original source-free partition
function, and define the positive probe partition function

\[
 Z_F(t)=\int_{\mathrm{admissible}}
       e^{-S_g/g^2}\mathcal W(\not D_f+tF^\dagger F)\,\mathrm dH .
                                                               \tag{9}
\]

The fundamental-link Haar integral and the full admissible domain are
unchanged. The denominator in every statement below is `Z_0`, including
for source coefficients on components with zero scalar weight.

For every gauge test `O` with `|O|<=1`, the triangle inequality in the
finite exterior Hilbert space and (3) give

\[
 \left(\sum_I t^{|I|}
   \left|\frac1{Z_0}\int e^{-S_g/g^2}O(U)P_{U,I}\,\mathrm dH\right|^2
         \right)^{1/2}
     \le\frac{Z_F(t)}{Z_0}.                              \tag{10}
\]

There is a sharper estimate for all nonempty source monomials together:

\[
 \boxed{\displaystyle
 \left(\sum_{I\ne\varnothing} t^{|I|}
   \left|\frac1{Z_0}\int e^{-S_g/g^2}O(U)P_{U,I}\,\mathrm dH\right|^2
       \right)^{1/2}
 \le\left[\left(\frac{Z_F(t)}{Z_0}\right)^2-1\right]^{1/2}.}       \tag{11}
\]

For the proof, their pointwise norm is
`[W(not D_f+tF^dagger F)^2-W(not D_f)^2]^{1/2}`. Both factors in the
difference of squares are nonnegative by (5) and (7). Apply
Cauchy–Schwarz under the **unmodified** positive gauge measure
`exp(-S_g/g^2) dH`; its two resulting integrals are `Z_F(t)-Z_0` and
`Z_F(t)+Z_0`. This proves (11). No cancellation of a volume factor has
been postulated.

With an indicator of any measurable gauge event inserted, the same proof
gives (10) using its restricted probe integral on the right. Thus this
criterion can also control exceptional backgrounds, but only after their
actual source-weighted probe integrals have been estimated.

## 5. Physical units and what would close the gate

For a fixed physical smooth spinor row the cell row has norm equal to
`sqrt(a)` times its physical norm, as in the existing source conventions.
Accordingly `F_N^dagger F_N` is `a` times the corresponding positive
finite-rank physical operator under unitary identification of coordinates.
Since `not D_f` is also `a` times the physical Dirac operator, fixing `t`
in (9) is a fixed physical finite-rank probe. It is not a scalar mass on
every ultraviolet site. The rank of a fixed finite source family does not
grow under refinement. For curvature-dependent rows or a growing source
family, their actual norms and ranks must remain in the estimate.

For a specified physically normalized source family, one concrete
sufficient bound for all its normalized coefficients is

\[
 \sup_{N\in3\mathbb N}\frac{Z_{F_N}(t)}{Z_{0,N}}<\infty
 \quad\text{at one fixed }t>0.                          \tag{12}
\]

Equation (11) then bounds every degree simultaneously, with its declared
physical row normalization. Additional endpoint uniform-integrability
or convergence requirements must be proved for the family used in the
actual blocking norm. They are not supplied just by boundedness in (12).

The existing gapped-factor and finite-minor estimates give an extensive
bound `exp(C_F N^4)` for (9) divided by `Z_0` on the logarithmic trajectory.
They do not prove (12). The new identity exposes the denominator that
still needs control; it does not cancel it by definition.

**Milestone assessment: C14 remains partial, with zero additional points.**
The theorem is a source-complete criterion and an exact positive envelope.
It proves neither the required uniform ratio nor a positive limiting
chiral amplitude nor reflection positivity.
