# Wilson D06: Local cubic equation-of-motion rotation contact

This is the bounded cubic-contact part of [#303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303), Issue #300, original operator Renko6626. The original [independent Codex review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/916dea17d4d69fc5301e27347208a7e4b4c6fd45/n1/research/november_d06_rotation_recovery_20261203/review.md), under “Local cubic equation of motion,” records the exact Ward-contact derivation and its scope. The two original proof/verifier blobs are retained verbatim.

The original nearest-neighbor Wilson–Majorana operator and AP chart give the six-row contraction as a multiple of the original signed vacuum, including singular backgrounds via the undivided polynomial extension. Same-triple color contractions vanish; opposite-bond adjoint color transport cancels under the determinant. With the prescribed invariant projection of the eleventh contact jet the local rotation defect is O(a); without it the explicit finite residual is nonzero. The result concerns only the specified ordered-pair local contact, not generic source mixing, an interacting separated rotational Ward identity, adjoint overlap, or D06 completion.

A fresh independent replay of the exact Python/SymPy verifier passed the nonsingular and singular undivided fixtures, reverse-bar sign, spin/color determinant and seam, plus finite jet checks. The separate residual described in the proof is checked in the pinned review; it is not an additional output of this script.


## Bare two-site thermal counterexample

[The two-site obstruction](thermal_obstruction.md) concerns bare cubic gluino pairs at distinct sites of the actual fixed (2^4) AP Wilson lattice, not the local EOM contact above. The proper AP half-turn cancels the temporal projection; the spatial one is a nonzero polynomial numerator with a strict quantitative defect at sufficiently large positive bare mass. [The exact verifier](verify_thermal.py) was freshly replayed. This is a fixed finite geometry and its quantitative mass range is not that of the critical Ward trajectory; no continuum rotation statement follows.

- `center_average.md`: existing PR #303’s restricted separated scalar mass-pair estimate (Renko6626; independent review in the source PR). At canonical transfer mass \(m>-1\), a radial (or rotation-invariant) center integral gives a superalgebraic cubature remainder if the transfer bound has fixed polynomial growth. This keeps the relative kernel anisotropic and does not close D06.

- `subpole_average_contact.md`, the accompanying Lean algebra and exact checker: #303’s four-normal average of the local intrinsic log-mass Hessian contact on the strict subpole. Its arbitrary-rotation defect is O(a²) under the stated same-law and fixed-volume hypotheses. This addresses only that contact, not the whole Hessian or D06.

- `subpole_bare_scalar_angles.md`, `SubpoleBareRotation.lean`, and its exact JS checker: #303’s signed strict-subpole scalar angle estimate at fixed bare source degree, using the immutable harmonic-seam antecedents. The nonradial test defect is uniform at rate O(beta^-1/16) for bounded unrescaled marks; this is not a bound after physical mass scaling and does not close D06.
