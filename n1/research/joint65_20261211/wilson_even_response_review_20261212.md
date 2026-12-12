# Independent review of the Wilson state and logarithmic mass curvature

Date: 12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Author: ChatGPT GPT-6 Astra Pro `/root/wilson_mass_response`.
Reviewer: ChatGPT GPT-6 Astra Pro `/root/review_open_prs`, a separately
assigned internal AI reviewer. This is not external human refereeing,
different-model-family review, or formal verification. No acceptance
criterion, scientific grade or score is changed.

## Verdict and exact reviewed scope

**Accepted after the temporal-period clarification described below.**
On the original signed Wilson--Majorana thermal construction with
\(\beta>0\), \(m>-1\), and even \(N_t\ge2\), the proof establishes

\[
\|\partial_\tau\rho_m\|_1^2
\le\partial_\tau^2\log Z_m
=(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m,
\qquad \tau=\log(1+m).
\]

The coefficient one is optimal under the stated positive transfer
polynomial hypotheses. The optimality example is explicitly an abstract
two-state example and is not asserted to be a physical Wilson state.
The finite mass-segment and exceptional-mass consequences follow with
their stated volume costs. The pressure-measure limit uses the actual
previous fixed-bare-parameter pressure theorem at its stated periods.

Scientific input: `bd90f3b276f005664e51824c187ce37bf34cb9d9`.
The review covers the entire proof, exact checker and regenerated receipt.
The checker Git blob is `7ec6879b56a6d58ca2203eda82c6c71a7528493a`.
The final accompanying review receipt pins the accepted proof bytes.

## 1. Inherited hypotheses were checked at their actual pins

I read the source arguments and independently fetched the following
blobs at the declared input commit:

| Source | Git blob |
|---|---|
| `n1/research/team_20261124/b08/mass_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `n1/research/stage41_physical_20261125/mass/thermal_state_mass_response.md` | `23fdfe029212e1ea07a638a82aeb67a2a63dc7e4` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `n1/research/shaoyang-verified-evidence-20261126/C14/c14_signed_mass_curvature_susceptibility.md` | `ec5b43e002138210b8cece18e0f5eb494203df9d` |
| `n1/research/november_majorana_transfer_20261201/signed_pressure_dec12_inputs/Runs.lean` | `b12a6b350499b95c4c2f7d7b79d8650ce16da347` |

The first source proves positive, mass-independent coefficients of the
complete kinetic-centered transfer in powers of \(1+m\). These are
positive operator coefficients, not an assumption that every coefficient
of an arbitrary trace of a noncommuting product is positive. Every
occupation sector occurs in the original exterior factor. Its pairing,
spatial Wilson multiplier and kinetic congruence are mass independent.
The physical Hilbert space is common to all masses.

The second source supplies injective trace-class transfer at positive
coupling, the bounded extensions of the relative quadratic forms, the
full ordered normalized-state derivative and the mandatory derivative
of a mass-dependent observable. The fourth source already contains the
additive-mass second-derivative contact identity; the new proof credits
it and does not claim that old identity as a new result.

The copied November donor was read at the actual `Budget`, `jointFit`
and `pressure` declarations. Its zero-free analytic scalar and complex
relative upper bound are genuine hypotheses. The present real-mass
curvature statement does not supply either hypothesis or the donor's
common mass selection. The proof retains that distinction.

## 2. Contact inequality and complete derivative

For each positive transfer-polynomial coefficient, the exact sum

\[
\sum_j e^{j\tau}
 \|(T_m)_j^{1/2}(jf-g)\|^2
\]

is the full block quadratic form with entries
\(\partial_\tau^2T_m\), \(\partial_\tau T_m\) and \(T_m\).
Its positivity gives equation (8) on the dense inverse-half-power
domain and then on the full Hilbert space by the bounded relative forms.
No lower spectral bound for the compact transfer is assumed.

I independently expanded the ordered first and second derivatives of
the complete \(N_t\)-fold transfer product. The distinct-slice terms are
exactly the interpolation terms with indices from one through
\(N_t-1\). Adding the zero-index term restores the squared first
insertion; the remaining same-slice term is precisely the positive
Schur contact in equation (11). Centering subtracts the entire square
of \(\partial_\tau\log Z_m\). Noncommuting insertions have not been
reordered without a trace cyclicity justification.

The conversion back to the original negative Majorana exponent is
correct:

\[
\partial_m\log Z_m=-\langle\Sigma\rangle_m,
\qquad
\partial_\tau^2=(1+m)^2\partial_m^2+(1+m)\partial_m.
\]

It produces the displayed negative scalar contact, which cannot be
replaced by zero. At \(N_t=2\) in the exact optimality example the
additive-mass curvature vanishes while the squared trace-norm response
equals one, explicitly detecting the omitted-contact error.

## 3. Sharp trace-norm and thermodynamic steps

The Schatten factorization in equation (12) is valid on the full
physical space because the insertion is bounded and the density is
trace class. The Hilbert--Schmidt inner product used for equation (13)
is exactly the interpolation at the average exponent, after cycling
the trace. This proves its midpoint convexity, including the endpoints.

For even \(N_t\), adjoint pairing and scalar Cauchy--Schwarz give
twice \(N_t\) times the sum of the odd interpolation points. Their
midpoint comparison with the even points, using equality of the zero
and one endpoints, bounds that expression by the full sum in the
second derivative. The positive Schur contact then proves the claimed
constant one. The calculation uses the entire infinite-dimensional
physical state; the finite examples only test the algebra separately.

The logarithmic scalar slope lies in \([0,6V]\). Integrating its
nonnegative derivative gives the exact mass-segment estimate and total
susceptibility mass at most six after division by volume. Locally
uniform convergence of the previously proved pressures permits
integration by parts against smooth compact tests. The uniform total
mass extends that convergence to compactly supported continuous tests.
No pointwise limit of the finite-volume second derivatives is claimed.

One scope issue was corrected during review: the new finite-state
inequalities admit \(N_t=2\), whereas the pinned pressure theorem
states all rectangular periods at least three. The amended pressure
corollary therefore explicitly uses fixed even \(N_t\ge4\) and
spatial periods at least three. It does not import an unproved
\(N_t=2\) pressure extension. The jointly diverging even-period
conclusion is unchanged.

## 4. Independently executed checker

Executed from the repository root:

```sh
python3 -I -B n1/research/joint65_20261211/wilson_even_response_20261212_check.py
```

Observed: **PASS, 1,795 exact rational assertions**. I read the checker.
It verifies three noncommuting positive-coefficient families, full
ordered first and second product derivatives, the Schur contact,
the normalized connected subtraction, midpoint/trapezoid comparisons,
the sharp norm inequality, exact equality examples and six failures
of the contact-free bound. These are finite algebraic controls, not
physical Haar integration or a proof of a new critical susceptibility
bound. The period clarification changes prose only; the checker code
and its mathematical fixtures are unchanged.

## 5. Remaining scientific obligation

The original signed vacuum denominator, temporal holonomy and complete
physical Hilbert space are retained. Trace duality applies to fixed
bounded physical insertions. A moving source map, temporal clover,
intervening transfer, or contact requires its own complete mass
derivative. The proof expressly retains that term and does not identify
arbitrary original Ward insertions with uniformly bounded fixed tests.

The pressure results remain at fixed bare parameters. A useful bound
on susceptibility or scalar endpoints along one calibrated critical
trajectory, admission and normalization of the complete physical source
family, the full even-block source norm and next-input admission are
still required. This review accepts a new connected response supplier
for the existing B08/C14/C18 work; it does not close those gates.
