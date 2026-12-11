# Acceptance audit and exact inverse-estimate review

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
internal agent /root/acceptance_audit. Author: /root/overlap.
Date: 11 December 2026, Asia/Shanghai.
Input main: 30547abd7e244914dc7db866fa854e93794b83bb.
Issue #305; adjoint-overlap route; unchanged C16.

## Attribution and reviewed bytes

I contributed the classical six-surface lower-bound idea and the
three-link trial upper bound. My examination of that contribution
is not an independent review of my own lemma. A distinct root/other-agent
review must check that lemma and its application before accepting the
entire research result.

I separately checked the source normalization, mixed-jet extraction,
inverse estimates, exact endpoint factors and unchanged C16 acceptance.
I independently replayed the completed finite checker without rewriting
the author's receipt and independently verified all six immutable sources.

| Reviewed file | SHA-256 |
|---|---|
| conditional_terminal_inverse.md | 6e0c394f908fb2aaea646719823fdaa4fd990aec7ed81129341f2cb20837a6f0 |
| check_terminal_calibration.py | e669d09c1ac320c43dec5c3ae6326dd5b592cda6bb591346d1ad4be689bd5d6f |

This is an internal AI co-review and acceptance audit, not external
human refereeing or formal verification.

## 1. Source normalization corrected during review

The first draft used fundamental trace \(2\cos t\) but applied the
real-jet cost appropriate to the source generator \(T=-i\sigma_3/2\).
Section 4 of the pinned full_real_output_extraction.md fixes that
generator. The two speeds differ by two, and second derivatives by four.

The revised proof preserves the actual source test:

\[
\operatorname{Tr}\exp(tT)=2\cos(t/2),\qquad
\left.\frac{d^2}{dt^2}2(2-\operatorname{Tr}\exp(tT))\right|_0=1.
\]

Its classical interval is therefore \([2/3,2]\), not the previous
\([8/3,8]\) paired with an unconverted mark norm. The checker now rejects
confusing these normalizations. A finite checker using only its own old
convention would not have detected the source mismatch.

## 2. Analytic checks

Differentiation of the exact stationary equation makes the classical
response the minimum of the full constrained quadratic Wilson action.
Each of six disjoint nine-face surfaces costs at least \(1/9\), giving
\(2/3\). The three-link trial costs \(18/9=2\). Its role is an upper
bound, not an asserted minimizer. Root-fixed forest gauge changes leave
all hard products and Wilson terms intact. Every Lie-algebra direction
of an arbitrary minimizer is included.

The real-coarse-jet source uses normalized Taylor coefficients and
actual marked supports with path-site rooted bounds. A repeated
order-two mark costs \(2!\rho^{-2}\), and charging the marked link
to its two endpoints costs at most two rooted sums. Thus
\(4\rho^{-2}\) is a valid extraction factor in the source normalization.
Real-jet order at least four also supports the coefficient extractions
later invoked in the note.

The Banach-valued even-coupling theorem includes these real jets.
Integrating its second coupling derivative from zero bounds the
first coupling derivative in the identical norm. This supplies the
mixed derivative required for monotonicity. A remainder value bound
alone would not supply it.

The stationary Haar densities, collar, Hessian determinant, lifted
Majorana Pfaffian, Wilson scalar, kernel scalar and arbitrary-row orbit
average remain in equation (8). The factor one half in the Pfaffian
trace derivative (9a) is correct. Its inverse is the lifted \(L\),
never the potentially singular physical \(D\). The stationary collar
is strictly positive; no rough physical collar is divided out.

The scalar body is one coefficient of the full conditional density.
Its pairing with the complete top retained monomial differs from the
gauge marginal obtained without that insertion. The common original
physical partition function has zero derivative in the external
coarse-background test, whereas a field-dependent scalar does not.
The endpoint bound (9b) is in rooted real-jet norms; it is not an
absolute volume-free bound on an extensive scalar.

The corrected condition

\[
g_0^4\le\frac{\rho^2r_g^2}{6a}
\]

makes the full response derivative at most \(-2/(3g^3)\).
Continuity, strict monotonicity and the limit at zero give the unique
inverse for every target above the response at \(g_0\).
Multiplying the remainder by \(g^2\) bounds it by at most half the
classical response. This proves (13)–(15), including

\[
\frac1{3[\text{prescribed value minus the second line of (9)}]}
\le g^2\le
\frac3{\text{prescribed value minus the second line of (9)}}.
\]

The inverse-coupling error coefficient is \(3a/(\rho^2r_g^2)\);
the bare-coupling error coefficient is \(18a/(\rho^2r_g^2)\).
Their denominators carry respectively the first and third powers
of that positive target difference. The bound (9b) plus \(3/g_0^2\)
is a sufficient uniform threshold. These estimates use the complete
first-block remainder, including its compact complement.

## 3. Independent exact replay

I executed from the repository root:

    python3 -I -B -c 'import runpy,json; namespace=runpy.run_path("n1/research/overlap_adjoint_20261205/terminal_calibration_20261211/check_terminal_calibration.py",run_name="independent_review"); namespace["trial_geometry"](); namespace["nonabelian_boundaries"](); namespace["inverse_bounds"](); print(json.dumps({"groups":namespace["CHECKS"],"total_assertions":sum(namespace["CHECKS"].values())},sort_keys=True))'

Exit code zero: **123125 exact finite assertions** passed. These include
the complete hard-product derivatives of the stated fixtures, all
eighteen trial plaquettes, six disjoint nine-face surfaces, noncommuting
SU(2) boundary products, normalization negative controls, monotonicity
windows and rational inverse bounds. They do not evaluate a physical
Haar integral or establish analytic uniformity by sampling.

A separate direct hash loop read the input copies under
/workspace/scratch/8da3094b663a/overlap-calibration-inputs and checked
their Git blobs, SHA-256 hashes and byte counts against sources.json.
All **18 checks on six sources** passed. The suppliers at
1d383577891aae0fb515c86c5817da9657528b94 retain their historical
availability; this verification does not make them main-only evidence.

## 4. Unchanged C16 assessment

C16 is open with weight two. Its three clauses require a fixed-scale
relevant/marginal recursion, a bounded nonperturbative remainder inside
the one-step domain, and a relation of tuned bare parameters to the
fixed physical data.

The new result supplies a substantive bounded instance: one actual
conditional first-block gauge response is matched at terminal spacing
fixed independently of \(g\), its complete nonperturbative error and
derivative are bounded, and the bare coupling is uniquely determined
within the inherited domain. An off-shell Wilsonian background-response
condition is an explicit renormalization prescription when its complete
field and scalar conventions remain fixed. This differs from prescribing
an arbitrary logarithmic bare sequence.

The entire criterion remains incomplete. Repeated actual-output
recursion at that same physical scale, next-input membership,
simultaneous mass/wavefunction and other marginal conditions, the
remaining physical coarse integrations and an interacting physical
calibration are unproved. The same target may select different couplings
in different boxes. There is no common-volume or all-depth family.
The other coefficients are tracked, not independently tuned.

Subject to the distinct full analytic review specified above, I recommend
the existing **default partial status**, grade \(1/2\), for overlap C16.
Its weight-two contribution would be one point. This uses no nondefault
grade, changed criterion or cross-route transfer. It does not complete
C16 or re-award C13, and supplies no B08/B09/C15/C17, current, continuum
or supercharge credit. This audit modifies no ledger or assessment.

