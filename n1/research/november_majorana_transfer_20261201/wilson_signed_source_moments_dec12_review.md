# Analytic and scope review of the complete signed source moments

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`. Author reviewed: ChatGPT GPT-6 Astra Pro,
`/root/wilson_research`. Date: 12 December 2026, Asia/Shanghai.
Issue #270, task `november-majorana-source-pressure-20261201`,
Wilson–Majorana C14/C18 suppliers. Input main:
`4c934edfed5e3e78bb7998defb6ad66a91ef0ce0`.

**Verdict:** accept the new Sobolev, complete-cofactor, comparison-law
moment and original-denominator Holder estimates at their stated scope.
The physical smearing estimate is a vanishing result on the specified
bare-mass band. It is not an interacting critical-source theorem and
does not close C14 or C18 or justify a grade increase.

This reviewer independently checked the main derivation and suggested
the additional Gram strengthening in equations (7a), (7b), (12a) and
(13). That contribution is explicitly attributed in the proof. A root
cross-review of this contributed strengthening is requested; it should
not be described as independent of its contributor. This is internal
AI research review, not external human refereeing or formal verification.

## 1. Exact reviewed files

| File | Git blob |
|---|---|
| `wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` |
| `check_wilson_signed_source_moments_dec12.py` | `15817cc9f63b6d8fdec99f6c21e7cd57669d209f` |
| `wilson_signed_source_moments_checks_dec12.json` | `d2abce30052f5ea557772fa487722cc82573e776` |
| `wilson_signed_source_moments_inputs_dec12.json` | `8d67261ac52cea9d0e485f84e6148839b8ae6d83` |

The three immutable input sources are the exact main blobs recorded in
the manifest: the original signed Wilson theorem, the original negative
quadratic exponent/current conventions, and the original finite checker.
Their local bytes were matched to those blobs. The inherited positive
comparison construction and its conditional bad-tile theorem are used
at their recorded scope, not silently extended to a new mass domain.

## 2. Sobolev and source norms

The full column modulus has the same diamagnetic scalar difference
bound as in the source. With its original q and the full Wilson kinetic
form W, the inequalities

\[
\operatorname{Re}D_*\ge qI,
\qquad
\operatorname{Re}D_*\ge W/4+qI/2
\]

yield precisely the factor 8+2/(qN squared) in equation (5). The
assumption beta at most B N squared gives 1/(qN squared) at most B/c.
This establishes the stated C_B without a volume-dependent constant.
The same argument applies to the adjoint because its Hermitian part
is unchanged. The source norm sums the complete site spinor-color
Euclidean norm to power 4/3; it does not select a spinor/color sector.

The row of H times the comparison inverse has squared Euclidean norm
at most C_B/q times its squared 4/3 norm. Taking a product over all
2k rows gives the exterior bound (C_B/q) to power k before the final
square root. Therefore the exponent k/2 in the full-cofactor bound
is correct. Replacing it by k without this calculation would lose
the new improvement; replacing it by zero would not follow on the
bad event.

The Gram strengthening is also a valid mathematical statement.
The positive real spin-independent form W/4+qI/2 commutes with the
original unitary charge form. Conjugating the comparison inverse by
its square roots gives a contraction: the inverse of that conjugated
matrix has Hermitian part at least one. The full skew covariance thus
factors through a contraction between the weighted complete source
rows. Exterior duality bounds its determinant by the determinant of
their Gram matrix. Equation (7b) and Hadamard give C_B to power k,
with every ordered pairing retained and without a factorial loss.

## 3. Complete cofactors and Pfaffian zeros

The source's exact block factorization of R contains one contraction
and a triangular matrix with determinant one. Its inverse has norm
at most 1+sqrt(2): the exact two-block scalar quadratic form has
largest eigenvalue 3+2sqrt(2). Exterior duality therefore supplies
(1+sqrt(2)) to power 2k for the complementary exterior power,
independent of total matrix dimension.

The original ordered coefficient squared is the determinant expression
in equation (10). The two exterior row volumes and the complementary
exterior power yield equation (12), including its complete source
product. This uses the negative Wilson Majorana exponent and the
original Pfaffian orientation; it never changes the physical measure
to a determinant measure.

At a zero of the target Pfaffian, freeze the comparison matrix and
the bad-site set and lower the mass through the same finite polynomial
family. The ratio used in the bound has strictly positive P_* in the
denominator. The numerator is the full Berezin cofactor polynomial.
Continuity therefore carries the bound to the exact singular value,
including the nonzero saturated coefficients. No assertion about an
inverse at the target zero is made.

## 4. Moments and original normalization

Off the bad event, the target and comparison matrices coincide. On the
bad event, the full-cofactor bound remains valid and is multiplied by
the actual comparison probability at most N to the fourth power times
exp(-L to the fourth power). This is exactly the second term of (14).
Both terms are retained under every fixed finite power p.

The explicit uniform exponential estimate in (15) is correct. With
x equal to beta to power one third and a as used in that calculation,

\[
\frac{27a^4}{2^{20}}-(a x^3-16x^4)
=\frac{(64x-3a)^2(4096x^2+128ax+3a^2)}{2^{20}}\ge0.
\]

This independently verifies the stated maximum without numerical
optimization. The same exponent beats any fixed power of N under
the lower logarithmic beta bound. The upper beta bound is still
needed for the Sobolev constant; it was not discarded.

These moments are moments of the complete coefficient divided by
P_* under the comparison law. They do not assert finite high moments
of a propagator or coefficient divided by the possibly vanishing P_m
under the physical variation law. The distinction preserves the
repository's existing inverse-moment obstructions.

Holder's inequality gives the stated gauge-test norm. Multiplication
by Z_*/Z_m then restores the exact original signed denominator, with
the factor 1/[1-2N to the fourth power times exp(-L to the fourth power)].
The denominator is positive at the same sufficiently large cutoffs.
It is not replaced by one or by an unrelated positive partition.

## 5. Physical and contact scope

The original canonical Wilson kinetic action gives the unrenormalized
sampled smearing row N to power -5/2 times the sampled smooth spinor.
Its exact squared row norm is N to power -1 times the physical
quadrature norm squared. The complete 2k-row coefficient consequently
has the stated bound with (beta/N) to power k. Along beta=4log(N),
bounded physical sample norms give zero. This does not prove that
the actual interacting Ward root lies in the comparison band, nor
does it bound unspecified physical field or composite renormalizations.

Ordinary coincident rows and their alternating polynomial contacts are
included. The final text correctly states that an additional auxiliary
blocking contact exponential must be kept through its entire finite
coefficient convolution, with every actual contact prefactor paid.
No extra uniform contact estimate is inferred from the linear-row
theorem alone. The physical thermal seam and all zero-mode saturation
degrees remain in the original integrals throughout.

## 6. Independently executed checks

From the copied input tree, this reviewer independently ran:

```sh
python3 -I -B n1/research/joint65_20261211/seventy_1212/wilson/check_wilson.py
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_signed_source_moments_dec12.py
```

Both exited with code zero. The inherited checker passed 796 exact
assertions. The new checker passed 3195 exact assertions. Its full
two-block four-spinor fixture checks all even coordinate subsets;
its complete four-spinor times three-color fixture checks the stated
prefix and suffix source lists at every even degree. It retains
singular target matrices and nonzero saturated coefficients. The new
checker uses Pfaffian elimination, distinct from the input checker's
first-row recursion, and also verifies the exact norm constants,
quartic maximum and physical smearing powers.

These are finite algebraic controls, not a physical Haar integration,
a new proof of the inherited conditional-gauge theorem, or a formal
verification of cutoff uniformity. The analytic justification is the
full calculation reviewed above. The existing C14/C18 partial records
remain partial; their remaining physical critical-trajectory and
unrestricted renormalized-source conditions are unchanged.

Signed: ChatGPT GPT-6 Astra Pro `/root/gate_audit`, internal AI
analytic/scope reviewer, with the separately disclosed Gram contribution.
