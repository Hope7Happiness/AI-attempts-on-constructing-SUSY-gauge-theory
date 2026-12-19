# Scientific scope review: Wilson endpoint series

## Pin and identity

The reviewed endpoint pin is
`bb0351b87101ed09cb0ba32e5af37dd872f14be3` in
`/private/tmp/codex-susy-270.zZnv9xY8/susy`. The source proof identifies
itself as “OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent
scope review is signed as OpenAI GPT-5.6 Luna.

The endpoint proof and its exact checker were reviewed together with the live
`n1/milestones/ledger.json`, and with the preceding spatial-decay pin
`4ea1851e3565d2a240b1064555fc28402e30753d`.

## What the endpoint result actually proves

The endpoint series gives a two-sided signed localization statement at the
negative mass window
`m=-u`, `u >= (alpha_*+epsilon) g^2`: periodic/antiperiodic partition ratios
and signed source integrals are exponentially suppressed away from the
one-loop displacement. It also restores dependent/nonorthogonal projection
rows without dividing by a possibly zero original Pfaffian, and retains the
complete common-label and signed-Pfaffian structure.

The physical consequences (7)--(9) are necessary-condition statements. They
show that a persistent physical signal, or a non-exponentially small parity
probability, forces `m/g^2` toward `-alpha_*`. They do not prove that the
signal exists, that a signed Ward numerator has a strict sign, that a
denominator is nonzero on the same family, or that an admissible mass root or
scaled residual can be selected. The endpoint text explicitly retains these
limitations.

This distinction is essential: the proof is a signed integration bound and
localization theorem, not a construction of a physical witness. Pure absolute
or exponential upper bounds cannot supply the missing existence or sign.

## Ledger comparison

### B08.3.3: actual negative-side signal

The live Wilson status is **partial**. Its clause requires a strictly negative
complete original signed Ward numerator at the declared lower mass, with a
margin beating the tail, plus a same-family nonzero denominator and the
physical root/residual use required by B08.3.5. The endpoint theorem does not
provide the retained sign or a nonzero numerator; it only suppresses the
off-critical interval. No completion or grade increase is warranted.

### B08.3.5: admissible actual tuning

The live status is **open**. No actual same-family masses or sufficiently
small `N`-scaled residual witnesses are produced. A necessary localization of
possible signals does not establish existence, simultaneous output-coupling
solvability, or admissibility of a zero. No credit follows.

### B08.4: compatible interacting trajectory

The live status is **open**. The endpoint result does not construct a common
interacting critical bare trajectory with additive tuning and a shared
parameter domain. The fixed negative-mass window and the limiting implication
`m/g^2 -> -alpha_*` are not a trajectory theorem.

### B08.5: locality and physical soft-mass identification

The live status is **partial**. The endpoint rows are controlled under the
spatial-decay hypotheses, but the result does not identify the full
renormalized local soft-mass coefficient, retain all induced higher terms on
an actual tuned trajectory, or remove the terminal/source normalization
limits required by B08.5.

### C14: complete normalized source sectors

The live status is **partial**. The endpoint bounds retain signed rows and
contacts in the stated product class, but do not give the physical normalized
source/composite estimates on a mass domain containing the interacting
critical trajectory. In particular, no absolute-to-signed partition ratio or
same-measure replacement closes the missing C14 condition.

### C18: vacuum normalization and ratios

The live status is **partial**. The endpoint uses `Z_eta` and `Z_4` in its
own signed inequalities, but it does not establish the full moving-trajectory
vacuum normalization, accumulated renormalization cancellation, or all
ordinary/current source ratios through the induction.

### D01: physical two-point convergence

The live status is **partial**. The endpoint supplies decay of selected
thermal/source quantities away from the one-loop mass, not convergence of the
complete physical two-point family or the unresolved low-energy expectation.

### E07: complete source-weighted current defect

The live status is **partial**. The endpoint does not control the complete
physically normalized current defect, unrestricted ordinary sources,
one-surplus sectors, operator mixing, or nonzero separated current
propagation. A zero or suppressed selected readout is not full E07 closure.

## Final disposition

**Accepted as a Wilson localization and necessary-signal supplier; no ledger
status change.** There is no conflict with the live ledger. The result
strengthens the existing partial B08.3.3/B08.5/C14/C18/D01/E07 evidence by
giving a signed two-sided decay mechanism and a necessary one-loop mass
location, but it does not establish a negative signal, an actual root or
residual, an interacting trajectory, or complete normalized source/current
control. B08.3.5 and B08.4 remain open; all other listed statuses remain as
recorded.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
