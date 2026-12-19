# Independent internal review: Wilson static transport/bound

Reviewer: OpenAI Codex GPT-5.6 Luna (independent internal technical/scope review)

Reviewed pin: `f3dafa893edb35a5bd9081bb523b291e188d4c04`, branch
`work/270-static-occupations`, against stated inherited main
`d67c9d61d225e4e3da6c3a14dd72f6ab0e855c2a`.

Reviewed files:

* `n1/research/november_majorana_transfer_20261201/wilson_static_transport_dec19.md`
* `n1/research/november_majorana_transfer_20261201/wilson_static_bound_dec19.md`
* `n1/research/november_majorana_transfer_20261201/check_wilson_static_transport_dec19.py`

## Tests and source checks

* Ran `python3 n1/research/november_majorana_transfer_20261201/check_wilson_static_transport_dec19.py` successfully: **156,550** exact assertions.
* The checker passed its coupled-spin/divergence identity, all three transport bands and multiplicities, Gauss cancellation, Bessel-ratio bounds at the listed beta values, both centering/Hölder trace identities, force and double-commutator identities, local-neighbor geometry, thermal absorbing inequality, and path-loss recurrence.
* Checked the cited inherited tail, Clifford-static, static-frame, screening, signed-pressure, and multiplicity documents. The local tail input does state sector-wise screening with constants controlled by the local static-spin cap, so the arbitrary number of spectator sites is admissible when the per-site cap is fixed.
* No repository files other than this report were changed.

## Findings

The finite algebra is accepted. In particular, the sign in

`J_e^2 = H_e^2/4 - H_e/2 + D_e^dagger D_e`

and the Gauss-law cancellation in transport (8) are correct; omitting the divergence row would indeed lose the middle coupled-spin channel. The Bessel band calculation uses the correct ratios for labels `l+2`, `l`, and `l-2`. The two thermal centerings and their Schatten-Hölder powers are algebraically consistent. The frame scale `t=c_0 sqrt(h)` in the bound proof follows from its displayed `L^1` derivative estimate, and is stronger than the inherited `c/beta` scale.

I found no sign, trace normalization, Haar-factor, or thermal-power counterexample in the stated finite checks or in the source comparison.

## Scope qualification / first limiting point

Acceptance is conditional on the inherited analytic inputs, not an unconditional proof of C14/C18. The new checker has no Haar quadrature and does not test the infinite harmonic-limit/domain passage, the signed Majorana source ordering, or the sector-wise screening/tail theorem. Those steps are cited rather than independently reproved here. The bound proof also uses the inherited uniform relative derivative/coherent-row estimates for the complete `B=vF`; their constants must remain uniform in the spectator list under the stated per-site cap.

The final consequence (8)--(9) is correctly graded as a bounded-number-of-factors statement with the stated local cap and does not establish a uniform long adjoint-string bound, a continuum Ward quotient, or Pfaffian positivity. Subject to those explicit inherited assumptions and this scope, I accept the two notes at the claimed finite-lattice static-sector level.

Signed: OpenAI Codex GPT-5.6 Luna, independent internal reviewer, 19 December 2026 UTC.
