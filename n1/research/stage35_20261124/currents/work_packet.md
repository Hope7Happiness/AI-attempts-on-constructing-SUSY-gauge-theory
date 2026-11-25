# Wilson current contact and high-energy subtraction: work packet

**24 November 2026. Baseline:** published commit
`5ce61df976bb7d80a6744d244f2cd1f00f0fe7d5`, map 1.0.0.

The proposed gates are Wilson E03 and E05, one point each. Their
acceptance conditions are unchanged. The physical model is the compact
Wilson gauge action and the full single adjoint Majorana field of
`../../stage30_20261124/wilson/scope_and_packets.md`, with periodic
spatial and antiperiodic temporal fermions. Every gauge link is
integrated. The statements below use the compatible subinterval
`0 <= m <= 1/2592`; in particular they include bare mass zero.

## Statements to establish

1. E03: compute the coincident contact of the actual current and the
   Clifford-curvature gluino spectator, identify its complete spin
   matrix at zero total momentum, and subtract its exact vacuum mean
   against arbitrary smooth physical profiles with a quantified error.
2. E05: decompose the actual current pairing by a smooth bounded
   spectral multiplier, construct its high part as a local differential
   expression before gauge integration, bound its normalized remainder
   on a specified cutoff trajectory, and retain the complete residual
   Pfaffian coefficient. State a shrinking radius of dependence on
   gauge links and bounds on the highest derivative coefficient.

The new mechanism is a direct sign theorem for the Wilson Pfaffian at
nonnegative bare mass. It follows from the actual full matrix, not from
positivity of the transfer trace alone. Consequently any pointwise
bound on a bounded gauge observable also bounds its normalized
expectation on this subinterval. Uniform compact clover bounds are
enough; a transplanted native action-moment theorem is unnecessary.

## Counterexample and scope checks

- The sign theorem is not asserted for negative bare mass. No critical
  interacting mass trajectory is inferred.
- The conditional inverse used in the high part is a smooth bounded
  spectral function. The complete low part is the original Pfaffian
  minor minus that high contribution, including kernel saturation.
- No geometric topological sector is excluded. No exact Wilson
  lattice index or charge-zero support is assumed.
- The gauge-field locality radius tends to zero in physical units,
  while its lattice radius grows. The physical theory and its source
  list are not truncated.
- E03 is one vacuum contact theorem. Additional fermionic spectators,
  restored supersymmetry, interacting mass tuning and continuum
  convergence of the residual current pairing remain separate gates.

The proof files are `positive_mass_contact.md` and
`local_high_energy_subtraction.md`. The exact script
`verify_current_subtraction.py` checks the finite Clifford, reality,
quadrature and scaling identities only. Independent review is required
before any completion credit.
