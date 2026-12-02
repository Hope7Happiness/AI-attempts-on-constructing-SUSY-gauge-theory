# Local Wilson cofactor estimates and a volume obstruction to a global singular-pair floor

For #145, #153 and C14/C18. Wilson–Majorana, operator Li Botao, derivation by the ChatGPT saturation lane and distinct internal AI review. Input `2bc49aaff6fcbe8e9540c05a3938772989327073`. Companion to the active #278/#280 packets; no change of ownership, regulator, source dictionary or milestones.

- [Saturation](proof.md): exact top-kernel then complement test for source saturation. Degree alone does not guarantee a nonzero coefficient. A sharp Takagi-product bound retains the original signs and all source degrees, including singular strata.
- [Local Green-metric bound](local_low_modes_and_gram.md): a deterministic low singular-mode overlap estimate and a uniform weighted cofactor estimate through exact kernels. The local row price need not carry the inverse of the global floor.
- [Actual-law obstruction](global_floor_obstruction.md): imposing a fixed floor on every singular pair nevertheless costs exponentially in volume at fixed coupling, even at zero bare mass with nonnegative Pfaffian. The proof uses disjoint compact cap events with uniform conditional probabilities against the original vacuum law at zero mass. Small negative masses use the absolute law only for a one-sided bound against the original signed divisor. No claim along the physical logarithmic trajectory.

## Review and replay

Three separate internal analytic passes checked the singular-value/cofactor estimate, `gamma5` reality and orientation, paired Green weighting and complement covariance, and original-law cap/trial estimates including min–max and conditional iteration. The cap argument does not require independence. Ran `node replay.js` and `node replay_second_round.js` for exact finite exterior, mass-shift, packing and coefficient checks. No interacting Haar simulation or Lean proof.

This rules out a volume-free **global** positive-floor shortcut at fixed coupling. It does not supply a localized marked estimate on the running same-history flow or a new point.

## Same-history next-step continuation

[The carried Green metric](carried_green_metric.md) gives one exact Schur/positive-conditional-body source recurrence. Explicit generated quadratic and mixed corrections enter the next radius budget. It controls neither the signed terminal scalar nor higher gauge cumulants, and the charge-contact negative control rules out paying for contacts from unused row radius alone.
