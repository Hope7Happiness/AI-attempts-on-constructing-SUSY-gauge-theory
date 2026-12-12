# Independent integration review: Wilson centered mass disk and retained criterion

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root`.
Date: 12 December 2026, America/Los_Angeles. Publication base:
`9acd6ffde68afaacecc560a3490415904d07185b`.

**Accepted for the exact finite-cutoff scope stated below. No score change.**
I did not author the GPT-6.2 proposal, the maintained proof and checker,
or the separate Wilson composition assessment. I read their complete
final texts and source/analytic review, independently checked the
operator argument and constants, and replayed the frozen checker.

## Bound final artifacts

| Artifact | Git blob |
|---|---|
| `wilson_centered_mass_disk_20261212.md` | `4b4053f32db8fa50b692eb76d80e076ee1838327` |
| `check_wilson_centered_mass_disk_20261212.py` | `66a85e81c98ae4d6b73684ac664145daab1fb4d9` |
| `wilson_centered_mass_disk_20261212_sources.json` | `7600d568320f7aa50f0609b096135f7d19d6c13e` |
| `wilson_centered_mass_disk_20261212_checks.json` | `a22db37d2ed2abb68a3b605cd902db016a9b4d9a` |
| `reviews/wilson_centered_mass_disk_review_20261212.md` | `b04f7c3b084aa8062ac21afb351c27c76c11814e` |
| `wilson_disk_retained_tuning_assessment_20261212.md` | `dd7ce791e082187f796491c754f71f664857d827` |

The maintained proof and checker are by `/root/review_open_prs`, who
discloses its role in the accompanying source review. The original
analytic proposal is by ChatGPT GPT-6.2 in Issue #270 comment 7655712824.
The retained-tuning assessment and scalar-response composition are by
`/root/wilson_mass_response`. All are GPT-family contributions. Their
different labels do not establish different-family grading approval.

## 1. Independent analytic checks

The full positive operator coefficients give a bounded relative
sesquilinear form by Cauchy--Schwarz on the coefficient-label direct sum.
Its contraction extension on the full physical space yields the exact
factorization in equation (7). No scalar trace-coefficient positivity,
commutation assumption or inverse spectral gap enters this step.
Schatten Holder then bounds the complete complex transfer product by
the original real partition at the shifted real mass.

The real-input error must be integrated with both its value along the
segment and its value at the center. This gives exactly
`2 A V beta^(-1/20)|s|+(L V/2)s^2`. The declared outer radius makes
these terms at most `1/4` and `1/128`. The centered entire function
has constant coefficient one and vanishing linear coefficient.
The remaining Cauchy series on one quarter of the outer radius is
`2(1/4)^2/(1-1/4)=1/6`. Thus the lower modulus bound is proved for
the actual partition and introduces no zero-exclusion hypothesis.

On the inner disk the real increment is at most
`1/16+1/2048<1/8`. Dividing the full trace-class numerator by the
actual scalar gives `(6/5) exp(1/8)<=48/35<2`.
Banach-valued Cauchy supplies every complete-state derivative.
The original frame, scalar contacts and denominator derivatives remain.
The bounded-word statement requires every actual operator norm; a
mass-dependent mark requires its holomorphic sup norm and its derivatives.

The input family is the sufficiently large `N=32*3^j` family with
the specified logarithmic coupling interval and enlarged compact real
mass band inside `m>-1`. It is not extended to all Ward cutoffs.
I checked the final corrected square exponent and contraction wording.
The older additive-mass disk is explicitly credited; this contribution
improves a pressure-centered scale without claiming a larger radius at
every finite cutoff.

Since the centered scalar has second derivative `p''` at the center,
Cauchy on the outer circle gives `0<=p''<=4/r^2`. The existing even
state inequality gives `||partial_tau rho||_1<=2/r`, retaining the
complete scalar contact. This can have a superextensive cutoff cost;
it is not a uniform extensive susceptibility estimate.

## 2. Independent check of the retained residual assessment

The original signed complementary errors in PR #518 are strictly below
`N^(-N^4/2)` after division by `Z_N^2 c_2(N/3)^2`, at
`log N>=2^52`. The assessment uses their triangle and reverse-triangle
inequalities without changing that normalization or either independent
history.

At an actually chosen admissible mass, its first sufficient retained
condition gives the complete residual strictly below
`N/(2N^2-1)<=1/N`. Its second condition, allowing retained numerator
size `N^(-N^4/2)`, gives numerator strictly below twice that error and
denominator strictly above `2N^2` times it, hence the same strict
`1/N` bound. These are valid conditional certificates, not constructed
masses or established retained determinant floors. The eventual
cutoff restriction, common coupling and required finite prefix remain.

A partition disk gives no Ward-determinant nonvanishing theorem.
The full-history multiplier is not declared a norm-one thermal mark.
The existing real current time moments do not establish bounded
holomorphic current realizations. These distinctions are maintained.

## 3. Already established negative tube

I independently fetched and read the full existing negative-tube proof
and both separate reviews at `60365c80717ba44e5690508e63f7606e742e666f`:

| Source under `n1/research/joint60_followup_20261209/` | Git blob |
|---|---|
| `wilson/physical_sources_negative_tube.md` | `32f281e800bb31dc19db7a554b7b9ce3cd5c4081` |
| `reviews/full_source_negative_tube_review.md` | `0821e5c02f44386b0ae9bc5e56b25c96a4933c5a` |
| `reviews/physical_sources_negative_tube_scope_review.md` | `0d6953773ff3496c56bbfe17a8d567ff6e317475` |

The complete bounded-row mean-source extension on
`-1/(12N^4)<=m_N<=1/2592`, with its fixed-degree cube divisibility,
is existing evidence. Its original signed normalization has the stated
absolute comparison below three on the negative portion, and the
undivided complementary coefficient retains saturated kernels.
The new disk earns no extension credit for this domain.

The assessment's correction is accurate: the bounded-row tube must not
be listed as an unpaid normalization task. The critical physical
composite/current norms, required conditional ratios and actual
placement of an interacting critical trajectory remain unproved.
The old review's numerical scores are historical and are not used as
the current canonical totals.

## 4. Exact verification and disposition

I ran the frozen checker with `--input-root inputs`. It passed
**2,003 reconstructed diagnostic assertions plus six provenance
assertions**, and stdout matches the frozen receipt byte for byte.
The five source-file Git blobs match the exact immutable tree; the
checker verifies their complete local bytes, SHA256 and byte counts.
The sixth provenance assertion checks the exact comment body, which I
also compared with the live unchanged original comment.

The original comment supplied matrix formulas but no executable.
This is an independently executed reconstruction, not a claimed replay
of an unavailable script. The diagnostic matrix families are full and
noncommuting; they do not replace the full-space proof. No physical
Haar quadrature, fresh Lean build or hosted workflow success is claimed.

All fields, currents, contacts, source sectors, original coupling and
mass conditions are retained. All canonical acceptance criteria and
scores remain unchanged: Wilson `701/10`, overlap `352/5`.
No blocking issue remains for this bounded research integration.
