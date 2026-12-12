# Independent internal AI review of PR #381

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/overlap_review`. This is an independent internal AI review of the
Claude-authored mathematical notes. It is not external human refereeing or
Lean verification.

Repository: `lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory`.
Issue: #305, task `overlap-adjoint-20261205`, route `adjoint_overlap`.
Reviewed research head: `0ae32e7b874cee486488de96dfae989af05de275`.
Observed integration main: `4c934edfed5e3e78bb7998defb6ad66a91ef0ce0`.
The unchanged target is C15, the complete quantitative physical blocking
step. Its full physical-domain acceptance remains open; it is already
recorded as partial on the observed assessment.

The repair below was implemented by this reviewer; it is not described as
an independent review of its own implementation. `/root` separately
reviewed the frozen-alias, trigonometric, and regular fine-symbol changes.
The fast congruence implementation was contributed by `/root` and reviewed
independently by `/root/gate_audit`.

`source_exact_manifest.json` records source Git blob hashes obtained from
the connector and checked against decoded base64 bytes. The initial cached
copies have one extra final newline; their local SHA256 hashes are labeled
separately. No source Git blob is inferred from those normalized copies.

## Algebraic verdict

The finite-dimensional Theorem F is correct with the hypotheses stated in
`fine_coarse_overlap.md`: the two orthogonal spectral operators commute
with the same antiunitary map of square minus one. The positive sign of
their anchored Fock overlap is essential and is proved rather than inferred
from a squared determinant.

I independently checked the Pfaffian expansion against the donor definitions
at `yang-mills-group/OpenAI-chiral-20261115`, commit
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`:

| File | Git blob | Checked definition |
|---|---|---|
| `YM/CF/Fock/Pairs.lean` | `e4f3dc46613098ba26c09d9777bc14336c402e24` | `coupl`, `pairTerm`, `pairWave`, `pair_pull`, `pull` |
| `YM/CF/Fock/Compressed.lean` | `600b261d9c206dd09cd0323c2e173e01b868a137` | `filled`, `anchored` |
| `YM/CF/Fock/Line.lean` | `8893cc0f03745e877208fae40b0ed769078d3f1c` | `lineOp`, `act_twistLine`, `Sea.scalar` |
| `YM/CF/Fock/Quant.lean` | `42764137bf0ed6ab283e0dadee83949153a3c847` | `wedge`, `quant`, `quant_mul` |

The annihilation formula has the correct minus sign because
\(S^T=-S\). The Pfaffian recurrence then has the correct positive first-row
expansion. In a paired orthonormal frame the Pfaffian is
\((-1)^{m(m+1)/2}\); both reference states carry the same factor.
The overlap frame matrix commutes with an antiunitary map of square minus
one. Its real generalized eigenspaces have even dimension and its other
eigenvalues occur in conjugate pairs. Consequently its determinant is
nonnegative, which fixes the otherwise missing phase.

The remaining determinant identity is also correct:

\[
X_K^*X_K=1-(P_f-W)^2,
\qquad
\langle J(W),J(P_f)\rangle
=\det(1-(P_f-W)^2)^{1/4}
=\det(X_K)^{1/2}.
\]

The complementary principal-angle multiplicities are equal when
\(\|P_f-W\|<1\). The eigenvalues of the product of the two involutions
pair by complex conjugation. Thus the last square root is the positive
one. The factorization over the coarse and complementary subspaces in
Theorem O preserves both Pfaffian factors. Theorems S and L follow by
the full determinant identity and the principal logarithm on the stated
invertible domain. The site density coefficient is correctly
\(-6\log\|X_K^{-1}\|\), since there are twelve spin-color coordinates
per site and the logarithm enters with coefficient one quarter.

These checks establish the algebraic results under the exact input
hypotheses. The numerical curved-domain values of \(B_b\), the displayed
decay constants, and the resulting numerical field threshold inherit
uncertified numerical free-kernel bounds. The original W31 note
`along_levels_uniform.md`, blob
`3d893c5f06cc0274f81a954093c9cb7c2a6fd40c`, already proves qualitative
all-level invertibility, uniform moments, and a positive common curved
threshold without the numerical strip certificate. Its existence theorem
must be distinguished from the unevaluated constants and sampled tables.
The original claimed free-field certificate at \(b=1\) does not discharge
those curved or all-level hypotheses, and its proof has the defect below.

## A defect in the original numerical certificate

The original `along_certified_constants/w39_cert.py`, blob
`c2471778594ba4b186cefc31793b552ff4c1b295`, selects the retained aliases
again on each call to `kprime`. `box_test` calls that function first on
the interval box and then on its center. Those calls can choose different
sets, not merely different orderings.

For the center
\((1/5,200001/1000000,100001/500000,3)\) and half-widths
\((1/100,1/400,1/1600,1/1600)\), the original code uses aliases
\((0,2,54,18)\) on the box and \((0,2,6,18)\) at its center. The direct
test fails but the mean-value test accepts. The center coefficients of
aliases 54 and 6 differ, so this cannot be justified as a reordering.

A 72-box diagnostic contains 26 accepted set mismatches. Eighteen are
accepted only through the mean-value branch. The portable
`along_certified_constants/regression_fixed_alias.py`, with its
`--historical-certifier` argument pointing to the exact pinned old
script, reproduces this against
`along_certified_constants/alias_accepted_audit.json`.
This is a defect in the certificate argument, not a counterexample to the
claimed free-field lower bound. The original stored cover contains no
per-box alias receipts from which to repair the issue without a replay.

The corrected `kprime` accepts an explicit retained alias array and returns
the array chosen for a box. `box_test` passes that identical array to the
center call. The actual comparison is then between the same functions:

\[
K'_S(k)-K'_S(k_c)
=\sum_\mu(k-k_c)_\mu
\int_0^1\partial_\mu K'_S(k_c+t(k-k_c))\,dt.
\]

The same stored alias array is used for every derivative and center matrix
within a box. It may change between boxes, as permitted by the Schur
complement proof. The corrected code validates its shape, range,
distinctness, and inclusion of the regular zero alias.

## Arithmetic repair and exact acceleration

The original trigonometric enclosures padded platform `sin` and `cos`
without supplying a platform error theorem. The replacement helper
`rigorous_trig.py` uses no platform transcendental value as an enclosure.

The rational alternating series for
\(16\arctan(1/5)-4\arctan(1/239)\), with respectively 24 and 6 terms,
bracket \(\pi\). Rational-to-binary64 conversions are rounded outward
after exact `Fraction` comparisons.

For each endpoint with \(|x|\le8\), evaluate the degree-23 sine and
degree-22 cosine Taylor polynomials at \(x/8\). The finite sums of
absolute coefficients are less than three. Every monomial of the Horner
evaluation has fewer than forty rounded factors, including coefficient
conversion, the square, repeated multiplication and addition, and the
final sine multiplication. With binary64 unit roundoff \(2^{-53}\), the
code checks the following strict rational inequality:

\[
3\frac{40\,2^{-53}}{1-40\,2^{-53}}
+100\,2^{-1074}+\frac1{24!}<2^{-45}.
\]

The second term bounds gradual underflow. The last term bounds either
Taylor remainder on \(|x/8|\le1\). The computed polynomial value enlarged
by \(2^{-45}\) therefore encloses the exact sine or cosine of the reduced
argument. Three outward interval double-angle steps give the endpoint
enclosure at \(x\). Including every possibly intersected stationary point
gives the interval range. Arguments outside \([-8,8]\) receive the valid
range \([-1,1]\).

Padded `hypot` calls have also been replaced by outward interval squares,
addition, and square root. The declared machine assumption is IEEE 754
binary64 basic arithmetic and square root, with `nextafter` for directed
enlargement. Eigenvectors only choose congruence matrices; interval
arithmetic checks their nonsingularity and the inertia conditions.

At \(b=1\), the exact identities

\[
\alpha=\frac{\omega+\kappa}{2\omega},\qquad
\beta_\mu=\frac{\sin p_\mu}{2\omega},\qquad
\omega^2-\kappa^2=\sum_\mu\sin^2p_\mu
\]

avoid the singular intermediate reciprocal in every fine alias. They are
the continuous extension of the original formula and are differentiated
directly by the same interval operations. Only the mean-value acceptance
test is used in the full replay. This omits a computational shortcut,
not any part of the cover or any proof hypothesis.

The requested threshold is the exact rational \(3/20\). Its binary64
representative is rounded upward before the proof calculation. The
initial grid extends to the proved upper bound on \(\pi\).

The active replay also uses `interval_congruence_fast.py`. Its endpoint
products split a fixed matrix into its positive and negative parts and
enlarge every dot product by the proved \(16n\,2^{-53}\) error envelope
and an underflow allowance. The independent review states the exact
IEEE binary64 standard-dot assumptions and proves the enclosure for
\(n\le4096\). Its 21,512 exact rational assertions are recorded in
`interval_congruence_fast_review_receipt.json`; they supplement the
analytic error bound. This acceleration retains every matrix coordinate.

## Verification and acceptance status

`along_certified_constants/regression_fixed_alias.py` passes the 26 formerly mismatched boxes with
identical alias arrays in their interval and center calls. It also checks
636 high-precision endpoint/interior diagnostics. These diagnostics do not
replace the Taylor proof or certify the complete torus.

Full replay command:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I along_certified_constants/w39_cert.py . 1 3/20 8 16 along_certified_constants/cert_b1_mu3over20.json 4
```

The completed cover receipt, when available, must be read before accepting
the strict torus lower bound. The corrected full cover was stopped after complete depth 3: 24,896 boxes
tested through that depth, 7,151 accepted, and 11,023 unresolved depth-3
parents. The last completed-depth timing was 499.3 seconds. Depth 4
was interrupted before its progress was persisted. No successful full
replay or numerical target acceptance is asserted here.
The replacement historical receipt has `certified: false`, records the
invalidated original claim, and labels its previous consequences as
historical unverified claims. Exact original bytes remain accessible at
the source commit and in the local provenance record.

If that replay succeeds, the exact consequences of its threshold are

\[
\inf_k\lambda_{\min}(\operatorname{Re}\widehat X_K(k))>\frac3{20},
\qquad
\sup_k\|\widehat X_K(k)^{-1}\|<\sqrt{\frac{20}{3}},
\]
\[
\sup_k\|H_1(k)\|<\sqrt{\frac{17}{3}},\qquad
\delta_{\rm free}(1)<\sqrt{\frac{17}{20}},\qquad
\inf_k\sigma_{\min}(\widehat X_K(k))>\sqrt{\frac3{20}}.
\]

The `gauge_side_ample.md` note correctly distinguishes generic gauge
specialization from the thermal geometry and fermionic interfaces. Its
G1-R, G2-R, G3-R and thermal symmetry variants are stated as open. The
polymer hypotheses H1–H3 of `fine_coarse_overlap.md` are also open.

No complete C15 acceptance follows. No grade, criterion, weight, or route
score change is requested. The algebra can be integrated at its stated
conditional scope. Numerical certification needs the corrected replay
and a separate review of this repair.

## Separate analytic progress

The new `all_level_free_gap_exact.md` proves, without interval numerics,

\[
\sup_{b\in\{1,3,9,\ldots\}\cup\{\infty\},\,k}
\|\widehat X_K(k)^{-1}\|\le\frac{702027}{256}.
\]

Its proof retains all 81 aliases, all four spin coordinates, and the full
three-dimensional adjoint color identity. It proves the normalization of
the original weights, controls every nonzero ternary alias by six, treats
the pole and infinite level, and uses the exact cancellation in the
complete Woodbury inverse. The separate AI reviewer `/root/gate_audit`
accepted the proof and ran 811 exact Clifford/rational assertions. The
proof and its review have their own pinned receipt. This unconditional
analytic bound is weaker at \(b=1\) than the still-unproved repaired
\(3/20\) claim, and applies uniformly at every level.

The further companion notes `all_level_free_second_moments_exact.md` and
`all_level_curved_inverse_exact.md` address the analytic kernel moments
and qualitative common curved-field threshold by an independent
alternative real-momentum proof of those existing W31 conclusions.
They are not new qualitative closure claims. Their separate internal AI
review has accepted both derivations. They do not import numerical maxima
from the old five-level tables or close C15's remaining physical requirements.

## Evaluated analytic continuation and interface bounds

The separate `all_level_evaluated_constants_exact.md` evaluates new exact
constants left unspecified by W31. Its 110-assertion rational checker and
separate full analytic review accompany the proof. The actual level field
condition and complete operator bounds are

\[
\eta_b\le2^{-7001}
\quad\Longrightarrow\quad
\|X_K(V)^{-1}\|\le2^{3585},
\qquad
\delta_b(V)\le\sqrt{1-2^{-7170}}<1.
\]

On every finite allowed thermal lattice, the already-reviewed anchored
Fock identities give the actual positive overlap and site density bounds

\[
\langle\Gamma_{Q^*}(J_c)\wedge J(R),J(P_f)\rangle
\ge2^{-21510|\Lambda|},
\qquad -21510\log2\le a_x\le0.
\]

The complete original source operator satisfies both original `Hops`
operator conditions whenever \(\|A\|<2^{-3585}\). The original
complementary Fock and determinant factors remain. This reviewer suggested
that corollary and checked its formulation against Theorems F/O/S/L;
`/root/gate_audit` separately reviewed the full evaluated proof and the
corollary. The scalar implication is documented in
`all_level_evaluated_constants_scalar_review.md`.

These evaluated bounds are independent of the incomplete repaired
interval cover. They concern the actual coarse field at each level;
they do not assert that one fixed fine-field condition automatically
persists under arbitrarily many blocking steps. No infinite-volume Fock
determinant, physical source-integrated polymer theorem, critical Ward
root, full C15 closure, or score increase is inferred.
