# Complete source cost of a strong local curvature compensator

**24 November 2026. Human operator: Li Botao. AI author: ChatGPT,
GPT-6 Astra Pro, coordinating agent. Wilson–Majorana, Task 27, C12 input.**

Input proof: `87d00813a98f6242ccf32d16198f39d3de8b7e2f` and the new
[all-compact reference theorem](../review/all_compact_curvature_gap.md).
This is a finite-support source estimate before the remaining correlated
gauge integral. It is not a connected rough-block theorem and earns no
milestone point by itself.

## 1. Reference and the complete field identity

Use `L_j` for the corrected lifted matrix in equation (17) of the linked
reference theorem, and `G_j=L_j^{-1}` as in the existing Gaussian source
convention. Every spinor and color index remains in these full matrices.
The multiplier in that theorem's equation (5) acts as a scalar on them.
The change in reference is canceled by the exact even polynomial

\[
 \exp\left[\frac12\sum_{x\in\Gamma_B}
          (5)(x)\lambda(x)^T C\lambda(x)\right].                 \tag{1}
\]

Here `Gamma_B` is an entire fine-site collar containing all sites assigned
to this particular strong factor. All other compensator terms remain in
their respective good or rough factors; (1) does not remove them. Its
declared background support includes every plaquette and joining path in
(5), including the additional radius `6R` required by the reference proof.
All winding-offset multiplicities are preserved.

At each site there are twelve independent Majorana coordinates. Therefore
the exponential of its on-site bilinear terminates after degree twelve;
the product (1) terminates after degree `12|Gamma_B|`. This is the exact
exponential, with every nonzero coefficient retained.

Complete the fine Gaussian square using the same left-placed odd-source
convention as
[global_compact_interaction_algebra.md](../../stage40_followup_20261124/extraction/global_compact_interaction_algebra.md):

\[
 \lambda=\xi+\sqrt3 G_jQ_3^\dagger\chi-G_jC^{-1}\eta_* .        \tag{2}
\]

The covariance of the normalized fine Gaussian is `G_j C^{-1}`. The full
fine Pfaffian, `3^{-6V_c}`, the retained Gaussian, the source cross term,
and the source-source contact remain exactly as in equation (13) of that
source. This argument only estimates the additional factor (1).

## 2. All-degree coefficient estimate

Choose the common positive background radius and support exponent from
the new reference's finite-support inverse theorem. Its full covariance
atoms have a finite common scalar-entry row and column bound `Lambda>=1`,
including the reserved attachment weights. Retain the existing constants

\[
 Q_{\rm row}=9e^{1152a},\qquad
 h=1+2\sqrt\Lambda+\Lambda(2\sqrt3 Q_{\rm row}+1).              \tag{3}
\]

All original source rows have their actual marked norm at most one;
the retained radius is exactly two. Equations (6) and (8) of the cited
complete interaction theorem imply, for any polynomial of the full field,
that Gaussian integration after the complete shift (2) is bounded by its
canonical coefficient norm at radius `h`. This assertion includes all
source and background coefficients in the attachment norm. It does not
discard the scalar coefficient, and introduces no inverse of the
uncompensated physical operator.

The four-spinor charge-conjugation matrix has operator norm one. Its
entrywise absolute sum is at most eight, by Cauchy–Schwarz in its four
rows. Tensoring with the adjoint color identity multiplies that bound by
three. Consequently, without expanding the spinor tensor in the proof,

\[
 \left\|\frac12(5)(x)\lambda(x)^TC\lambda(x)\right\|_h
       \le12h^2\|(5)(x)\|_s .                                \tag{4}
\]

For any fixed even coefficient polynomial, submultiplicativity and the
finite exponential series give its norm at most the ordinary scalar
exponential of that bound. Applying the full coefficient Gram estimate
to every term before summing proves

\[
\boxed{\quad
 \left\|\int d\mu_{G_jC^{-1}}(\xi)\,
  \exp\left[\frac12\sum_{x\in\Gamma_B}(5)(x)
       \bigl(\xi+\sqrt3G_jQ_3^\dagger\chi-G_jC^{-1}\eta_*\bigr)(x)^T
       C\bigl(\xi+\sqrt3G_jQ_3^\dagger\chi-G_jC^{-1}\eta_*\bigr)(x)
       \right]\right\|_{\rm attachment;,2,\rho}
 \le\exp\left[12h^2\sum_{x\in\Gamma_B}\|(5)(x)\|_s\right].
 \quad}                                                       \tag{5}
\]

Every generated fourth, sixth and higher retained degree is included.
In particular (5) is stronger than separate fixed-source-degree bounds.
Source saturation at a zero of an uncompensated Pfaffian is retained.

The preceding inequality is a single-collar attachment estimate. The
covariance atoms can extend its actual support. They attach to the
original field sites and carry their complete background paths. No claim
is made that the result is supported only on the geometric collar, or
that several results factor after the common Gaussian integration.

## 3. An explicit volume- and depth-independent collar cost

In the notation of the reference theorem, equation (6) there has complete
coefficient norm at most `8 exp(12s)` at every real compact center. Its
offset count and multiplier therefore give

The real constant coefficient is at most eight, and the complete
nonconstant coefficient sum is at most `8(exp(12s)-1)`. Adding them
gives exactly the sharper `8 exp(12s)` used here.

\[
 \|(5)(x)\|_s\le
 48e^{12s}M_fR^2[72S_1(e^{-\sigma})+288]^2(12R+1)^4.            \tag{6}
\]

Combining (5) and (6) yields the explicit bound

\[
 \exp\left[
 576h^2e^{12s}M_fR^2[72S_1(e^{-\sigma})+288]^2
                       (12R+1)^4\,|\Gamma_B|\right].           \tag{7}
\]

If the collar is counted in complete side-three cells, replace its fine
site count by at most eighty-one times its cell count. Thus the multiplier
`576` in (7) becomes exactly `46656`. This cost is independent of the
exterior volume and the reference depth. It is finite, and need not be
small. The background support enlargement and its rooted combinatorics
must also be paid in a connected application.

For example, an already proved integrated rough factor with bound
`exp[-alpha r^2 |B|/4 + A |Gamma_B|]`, and
`|Gamma_B|<=n|B|`, can absorb (7) once

\[
\begin{split}
 \frac{\alpha r^2}{8}\ge n\Bigl[
 A+576h^2e^{12s}M_fR^2[72S_1(e^{-\sigma})+288]^2
                                      (12R+1)^4\Bigr].        \tag{8}
\end{split}
\]

It then has the remaining bound `exp[-alpha r^2 |B|/8]`.
This is an implication for that exact integrated estimate, not an
assertion that the later-depth physical gauge law already obeys it.
If `r=g^{-1/8}` and the bracket and collar geometry are fixed first,
(8) has an explicitly nonempty positive coupling interval: its left
side is `alpha g^{-1/4}/8`.

## 4. Why the source bound is not a denominator bound

The Gaussian integral in (5) can have zero scalar coefficient. For the
complete single-site field, take the uncompensated quadratic operator to
be `m` times the identity and the added multiplier to be any positive
`v` times the identity, with `m+v>0`. In this finite control use the
canonical real charge form `C^{-1}=-C`. The corrected operator has gap
`m+v`; with the fixed orientation and complete original source the exact integral is

\[
 (m+v)^6\int d\mu_{(m+v)^{-1}C^{-1}}(\lambda)
       e^{v\lambda^TC\lambda/2+\eta^T\lambda}
 =\sum_{k=0}^{6}\frac{m^{6-k}}{2^k k!}
                         (\eta^TC\eta)^k .                   \tag{9}
\]

At `m=0` its scalar coefficient is zero and its fully saturated source
coefficient is nonzero. There is no normalized scalar logarithm of that
single factor at this point. The source polynomial and the unnormalized
identity remain valid. Dividing the source bound by a putative positive
lower bound on the compensated scalar would be invalid.

The finite verification program below also checks non-diagonal full-color
quadratic controls, a singular physical operator, and an indefinite
physical operator, while keeping the corrected reference strictly
positive. It checks every source coefficient by exact Pfaffian minor
convolution. It does not test the all-volume field theory theorem.

The two-site control keeps twelve complete Majorana coordinates at each
site. Its reference site matrix is `[[3,1],[1,3]]`, tensored with the full
spinor-color identity. Subtracting the scalar compensator one at both
sites gives the site matrix `[[2,1],[1,2]]`. Their determinants are eight
and three. Subtracting it at just one site gives determinant five.
The normalized Gaussian integrals therefore obey the exact inequality

\[
 \left(\frac38\right)^6-\left(\frac58\right)^{12}
       =-\frac{53037649}{68719476736}\ne0 .                    \tag{10}
\]

Thus even with strictly positive uncompensated matrices, the common
Gaussian expectation of both strong factors differs from the product
of their separate expectations. The program checks this exact rational
difference as well as every one of the 12,288 single-site source subsets.

## 5. Remaining connected estimate

Two distinct collars still share the same complete fine Gaussian. The
quadratic compensators can contract across them, and the covariance
coefficients themselves have background supports. Consequently the
product of individual bounds (5) is not a factorization identity.
The needed next result is a joint connected expansion with the complete
bad measures, strong compensators, all original marks, and all covariance
attachment supports, after the same gauge integration. A tree/Gram
argument must preserve its small integrated rough activity rather than
assume a small global norm for the compensator. The reference gap and
the exact collar cost remove two inputs to that task, but do not supply
that argument or the later scalar reference-compensator stability.

No C12/C13 completion, tuned mass trajectory, continuum functional, or
supercharge algebra follows from this note.
