# Scope review: collar comparison packet

Reviewed checker at immutable commit
`f32b8b77b4527c016d66f116ded8b7f4fda8f599` in `work/susy`,
`n1/research/overlap_adjoint_20261205/check_overlap_collar_dec19.py`.
The five source notes reviewed are the immutable comparison, saturation,
sheets, closed, and junctions commits cited in the packet. Acceptance
clauses were read from `work/susy/n1/milestones/ledger.json`.

## Replay

Command (the integrator has replaced the absolute checkout path with a repository-root invocation):

`git show f32b8b77b4527c016d66f116ded8b7f4fda8f599:n1/research/overlap_adjoint_20261205/check_overlap_collar_dec19.py | python3 -I -B`

Output:

`186132 exact checks passed`

The finite checker validates the doubled SU(2) words, short-arc
instability, saturated products, exterior/minor identities and selected
collar combinatorics. It does not prove the analytic fiber tails,
Haar-integrated estimates, locality, or physical limits.

## Acceptance comparison

The five notes provide conditional local collar comparison, saturated
kernel handling, short-sheet shortening, junction face selection, and
terminal transfer under fixed-rank, collar, cluster-opening and spectral
hypotheses. They do not satisfy the complete ledger clauses:

- **B08.5:** they do not prove that the actual critical trajectory stays
  in the complete locality/source domain, nor identify the physical
  zero-soft-mass condition with the full renormalized soft-gluino
  coefficient including induced higher-fermion terms and conversion to
  physical units. The native axial and additive-tuning clauses remain
  outside this packet.

- **C14:** near-zero and saturated sectors are retained, but the required
  physical-resolution infrared/source integrability and normalized
  source/composite estimate under the full law remain open. The collar
  bounds are local or conditional and do not give the required complete
  low-moment/resolvent criterion.

- **C18:** the notes provide local gauge comparisons and terminal
  coefficient bounds, but do not establish normalized retained source
  functionals through the full induction or prevent all extensive
  numerator/denominator losses at physical resolution.

- **D01:** they do not prove convergence of the specified renormalized
  gauge-invariant two-point family at fixed physical separation under the
  common trajectory, including the full shrinking low-energy contribution
  and exact contacts.

- **D02:** they do not give uniform physical test-space bounds for every
  higher joint gauge/gluino coefficient with full Pfaffian-minor
  polynomials, zero-mode saturation, cutoff convergence/tightness, and
  explicit insertion/separation dependence.

## Verdict

The checker and five notes support the stated finite algebraic and
conditional collar lemmas. No flaw was found in those finite identities,
but none of the five full acceptance clauses is closed by this packet.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
