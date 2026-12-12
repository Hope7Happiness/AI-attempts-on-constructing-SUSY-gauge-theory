# Supplemental analytic review of every Wilson scalar degree

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
agent `/root/scope_audit`. Author: `/root/wilson_research`.
Date: 11 December 2026, Asia/Shanghai.

**Decision: accept the reciprocal-polynomial extension in Section 4,
including equations (3a), (13a)--(13e) and (17a), at its stated
nonnegative-mass scope. No additional credit.**

Reviewed proof: `wilson/local_scalar_lower_comparison.md`, SHA-256
`7493482a8a4632a2de19f49c73e59749a9b501ea7e580cd2287d6dcaf561e789`.
The separate full review by `/root` is
[local_scalar_lower_comparison_review.md](local_scalar_lower_comparison_review.md).
This supplement checks the strengthened every-degree argument
independently of that review. The reviewer did not author the result
or checker. This is same-family AI analytic review, not human or
different-family grade approval, and not formal verification.

## Charge, reality and the full multivariable coefficient sign

The imported relation `D_W^T C = C D_W` gives

\[
 D_W^{-T}C=CD_W^{-1}.
\]

Inversion also preserves gamma-five Hermiticity. The subtracted
onsite scalar multiplication in (13a) commutes with the charge and
gamma-five matrices. Consequently the entire matrix (13a) retains
both identities. Equation (10) makes its Hermitian part nonnegative.
Adding any scalar profile with strictly positive real part therefore
makes it invertible. The complete normalized Pfaffian polynomial
(13b) has no zero on the product of open right half-planes.

For real scalar profiles its squared polynomial is real by
gamma-five Hermiticity. The polynomial ring has no zero divisors:
the polynomial and its coefficientwise conjugate must agree up to
sign. Its leading coefficient, one, fixes that sign to plus. Its
positive-orthant sign is likewise positive by the large positive
uniform-profile limit and nonvanishing.

I read Sections 3--4 of the imported local mass-history theorem,
Git blob `30d66b0d14c94e22fc72dc81e2c323fbcdf83b6d`. Its coefficient
lemma requires precisely these properties and does not require a
Wilson hopping representation. The zero-free leading-coefficient
limit prevents degree loss when other arguments are in their open
half-planes. Gauss--Lucas then preserves that nonvanishing property
under each partial derivative, unless it vanishes identically.
Real linear and conjugate quadratic factors fix each derivative's
positive-orthant sign. Repeated derivatives followed by their
continuous zero-profile limit prove nonnegativity of every mixed
coefficient. This is a multivariable conclusion, not only a
statement about uniform-profile specializations.

## Reciprocal identity and the coefficient lower bound

Squaring (13c) reduces it to

\[
 \det(I+D_W^{-1}r)=\det(I+rD_W^{-1}).
\]

This identity needs no commutation of the scalar profile with
the Wilson matrix. All oriented normalized Pfaffians in (13c)
are positive for strictly positive profiles, so the determinant
identity fixes the Pfaffian sign as written. The onsite factor
is exactly the sixth power per site, because the complete
Majorana block has twelve coordinates.

For every auxiliary monomial of site degree at most six,
substitution in (13d) gives

\[
 \prod_y r_y^{6-k_y}
 \left(1+\frac{r_y}{8+m+\delta_y}\right)^{k_y}.
\]

This is a polynomial with nonnegative coefficients. The unique
complete auxiliary monomial of degree six at every site has
coefficient one and contributes the entire product on the right
of (1). All remaining monomials add nonnegative coefficients.
Thus (13e) follows coefficient by coefficient, with its exact
binomial factors. This argument supplies the missing implication
that a pointwise polynomial inequality alone would not supply.

The equality is polynomial after the displayed substitution,
so sites with zero radius are valid specializations. Adding a
positive mass at every site and then taking it to zero extends
the undivided coefficient inequality to singular baselines.
No zero Pfaffian is divided out in that extension.

## Normalization and scope

Integrating the pointwise coefficient inequality gives the lower
half of (3a). Its upper half is the prior integrated thermal
coefficient estimate and is not asserted pointwise. The lower
bound makes each stated coefficient's original gauge normalizer
strictly positive. The logarithm of its ratio to the vacuum
normalizer lies in an interval of width exactly

\[
 \left(\sum_y k_y\right)\log\frac{8+m}{1+m}.
\]

Differentiation in the original coupling therefore yields (17a)
for the absolute value of the signed energy integral. It does
not bound the integral of the absolute energy difference.

The author's final exact receipt records 633 new assertions and
568 inherited assertions. `/root` separately replayed that
checker; this supplemental review does not claim an additional
execution. Its contribution is the independent analytic check
of the reciprocal identity, its sign, the multivariable argument
and the limiting operations above.

All twelve onsite generators and the complete original field
space remain. Negative critical masses, ordinary gluino and
current source coefficients, and their physical normalization
remain outside this supplier. C14/C18 and both canonical scores
are unchanged: Wilson `1502/25`, adjoint overlap `287/5`.
