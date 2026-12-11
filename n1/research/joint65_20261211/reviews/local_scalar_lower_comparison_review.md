# Distinct review of the original Wilson local scalar lower comparison

Human operator: Li Botao (李博滔). Reviewer: ChatGPT GPT-6 Astra Pro,
internal agent `/root`. Author: `/root/wilson_research`, the same AI
model family. Date: 11 December 2026, Asia/Shanghai. Issue 270;
Wilson–Majorana, C14/C18. Input main:
`9190bc865d835b542d7673c72288c693a22b77cb`.

**Decision: accept the every-degree local scalar comparison and its stated energy
integral consequences after the exact replay recorded in the adjacent
receipt. No additional gate, grade or score is awarded.** This is a
distinct internal analytic review, not external human refereeing,
different-family grade review, or formal verification.

I did not author the submitted proof or checker. I independently
checked the weighted contraction and inverse-form argument, read the
two imported local-mass source proofs, and checked the original
normalization and every limiting operation below. During development
I suggested retaining the full Clifford unitary formula and emphasized
that a pointwise polynomial comparison does not imply an intermediate
coefficientwise comparison; those contributions do not constitute the
new theorem's derivation.

## 1. The full inverse-form estimate

The four summands of equation (4) are unitary on the entire original
spin, color and lattice space: the covariant shift commutes with its
adjoint and with the indicated Hermitian gamma matrix, and the gamma
matrix squares to the identity. Their norm sum is at most four,
including on a noncommuting gauge field and across the thermal seam.
No simultaneous diagonalization of different covariant shifts occurs.

The weighted Cauchy inequality (7) holds for arbitrary nonnegative,
nonuniform scalar profiles. It does not commute that profile through
any hopping term. Expanding the complete contraction inequality gives
exactly

\[
 D_W(m+\delta)^\dagger(8I+m+\delta)^{-1}D_W(m+\delta)
 \le \operatorname{Re}D_W(m+\delta).
\]

For a strictly positive profile the full original matrix is invertible.
Congruence by its inverse on both sides yields equation (10), because

\[
 D_W(m+\delta)^{-\dagger}\operatorname{Re}D_W(m+\delta)
 D_W(m+\delta)^{-1}
 =\operatorname{Re}D_W(m+\delta)^{-1}.
\]

This identity is valid for a nonnormal matrix. It proves a lower
Hermitian inverse-form bound, not a uniform upper inverse bound or a
massless Dirac gap. The local derivative is one half the full onsite
twelve-coordinate trace, so the exact lower coefficient is six.

The original accretive Pfaffian has positive orientation throughout
the strictly positive profile domain, as established by the imported
local mass-history theorem. Integration along the nonnegative profile
increment therefore gives the stated product of sixth powers. Adding
a positive mass at every site and then taking it to zero proves the
undivided inequality on singular original gauge configurations as well.
No zero-mode or saturated coefficient is removed in that limit.

## 2. What the original denominator comparison proves

The following two exact sources were read at the input main:

- `n1/research/joint60_followup_20261209/wilson/local_mass_history_bound.md`,
  Git blob `30d66b0d14c94e22fc72dc81e2c323fbcdf83b6d`: the original
  normalized Pfaffian, site degree six, nonnegative complete scalar
  coefficients, source conventions and full original gauge measure.
- `n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/bilocal_sources/input/pr93_local_mass_sources.md`,
  Git blob `e6b20fe67c6b3eb77cd533cd5a42bbae62d88544`: equations
  (13)–(14), the complete physical thermal coefficient and radius
  bounds with the original denominator.

The new lower estimate is pointwise in the original gauge field, so
its integration gives the lower half of equation (2) at every positive
coupling. Its upper half is the previously proved, gauge-integrated
thermal estimate. It is not newly attributed to this packet and is
not asserted pointwise.

For the stronger every-degree statement, subtract the positive onsite
matrix `(8I+m+delta)^(-1)` from the full inverse. The new lower inverse
form makes the difference accretive; charge compatibility and
gamma-five Hermiticity are preserved. The previously proved
right-half-plane Pfaffian polynomial lemma therefore applies to this
difference with independent auxiliary scalar variables. Its coefficients
are all nonnegative, every site degree is at most six, and the complete
top coefficient is one.

The reciprocal identity (13c) has the correct Pfaffian sign: its two
squares equal `det(I+D_W(m+delta)^(-1)r)`, and both sides are positive
for strictly positive profiles and radii. No commutation of the local
profile through the full Dirac matrix is used. After the substitution
in (13d), multiplication by the sixth power of every radius gives
nonnegative exponents and nonnegative coefficients. The unique complete
top monomial supplies the product lower polynomial; every other
monomial supplies an additional polynomial with nonnegative coefficients.
This is a separate proof of coefficientwise order, not an inference
from the earlier pointwise value inequality. Equality on positive radii
is polynomial equality; zero radii and arbitrary marked supports follow.
Continuity of the undivided coefficient polynomials also covers singular
baseline fields. These steps establish all degrees in (3a) and (13e).

At a fixed collection of marked sites, the largest possible total
scalar-source degree is six times the number of sites, and exactly one
monomial has that degree. Sending the common positive source to
infinity after dividing by that power extracts precisely the fully
saturated coefficient. This justifies the lower saturation bound
without inferring any unsupported intermediate coefficient inequality.
The coefficient's positivity and the previous upper bound then give
equation (3). The same argument for the full coefficientwise bound gives
(3a), with both binomial factors retained. The pointwise lower comparison
also permits an arbitrary
nonnegative bounded function of the full gauge history in equation (14).

Every mass and source in these statements is nonnegative. The proof
does not extend the pointwise positive Pfaffian law to the unknown
negative critical mass. It also does not turn an onsite scalar
saturation estimate into an estimate for general gluino or current
cofactors.

## 3. Energy integration, locality of the price, and physical scaling

The source profile and bare mass are fixed as the original coupling
varies. The finite-box energy is bounded, and the two normalizers are
strictly positive. Differentiation under each original integral is
therefore legitimate. The derivative of the log ratio is exactly
minus the marked energy expectation plus the vacuum energy expectation.

Every coefficient normalizer is strictly positive after the original
gauge integration by (3a) and the strict physical vacuum normalization.
The binomial factors in its two bounds cancel in the interval width,
giving exactly `(sum_y k_y) log((8+m)/(1+m))` in (17a), including repeated
onsite mass derivatives and full saturation.

The log ratio lies in a coupling-independent interval. The absolute
difference of its values at any two positive couplings is at most
the width of that interval. This proves equations (16) and (17) with
their exact constants. In particular equation (17) costs only
`6s log((8+m)/(1+m))`, independently of the total lattice volume or
the separation of the marked sites.

The statement concerns the absolute value of the signed integral.
It gives no bound for the integral of the absolute energy difference,
no pointwise covariance sign, and no new pressure differentiability
claim at a limiting phase transition.

For the existing physical scalar-source convention, the elementary
inequality `log(1+u) >= u/(1+u)` gives equation (18) with its displayed
factor `a^(-3)`. Its divergence assertion additionally assumes the
displayed Riemann sum tends to a positive physical integral, as the
proof explicitly states. Thus the missing subtraction cannot be
removed merely by sharpening the previous upper bound. No particular
subtraction is proposed or certified by this result.

## 4. Acceptance boundary and exact evidence

The adjacent receipt binds the submitted proof, checker, imported
fixture and source bytes, and records the command actually replayed
by this reviewer. The finite checks exercise complete physical Wilson
fixtures and the local nonuniform matrix inequality. They do not
evaluate the original Haar integral or establish a continuum limit.

The analytic result completes the stated lower comparison for every
local scalar coefficient at nonnegative profiles, including full onsite
scalar saturation. The remaining
C14/C18 acceptance includes ordinary gluino and supercurrent sources,
their physical rescalings and contacts, the critical trajectory, and
normalization through the full scale induction. Those statements
remain open. Both canonical totals are preserved exactly:
Wilson `1502/25`, overlap `287/5`; no additional credit is requested.
