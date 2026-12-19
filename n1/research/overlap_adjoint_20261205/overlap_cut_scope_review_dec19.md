# Scope review: pressure, equilibrium, all-rank, and chiral packet

Reviewed checker at immutable commit
`eb6363ce326e3cf9139840ef0a942e427024ad63` in `work/susy`,
`n1/research/overlap_adjoint_20261205/check_overlap_cut_pressure_dec19.py`.
Scientific source chain reviewed against unchanged concurrent main
`73bc7bf50b21594b9e4f64d5e72087545ee82960`, including pressure, vacuum,
law, marks, and perturbation notes.

## Finite replay

Running

`python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cut_pressure_dec19.py`

produced `439593 exact checks passed`. The checks cover mirror crossing,
root multiplicity/probability, swept-face coverage, internal-face count,
trace coefficient, rank threshold, dyadic mass, finite-size power,
three-mass ratios, complex-skew minors, maximal complementary products,
contact assignments, differentiated marks, and physical resolvent signs.
They are finite algebraic checks; they do not establish the analytic
pressure, Haar tail, locality, continuum, or source-normalization claims.

## Full acceptance scope

The new packet establishes useful conditional results: positive-mass
pressure comparison, massless pressure as an infinite-volume limit,
equilibrium variational formulas on the closed collar support, all-rank
subvolume logarithmic bounds, empirical-law upper rates, and a
massless-maximizer local spectral-tail obstruction. The corrected mark
gives a logarithmic lower obstruction, while the perturbation note gives
a super-polynomially small normalized comparison tube.

The requested gate replay reports `B08.5`, `C14`, `C18`, `D01`, and `D02`
as partial on this route. The exact remaining scope is:

- `B08.5`: the packet does not identify the declared physical
  zero-soft-mass condition with the soft-gluino-mass coefficient of the
  complete renormalized local output, including induced higher-fermion
  terms and conversion to physical units, on the actual critical
  trajectory. This is distinct from the already-complete B08.3/B08.4
  overlap subparts.

- `C14`: the top-law estimates retain near-zero and saturated sectors but
  leave the required physical-resolution infrared/source integrability
  and normalized source/composite hierarchy open. The extensive
  one-scale bounds do not supply the required physical criterion.

- `C18`: the vacuum contribution and pressure are controlled per site,
  but the unscaled source-normalization errors grow with volume. The notes
  explicitly do not prove a uniform normalized physical source ratio or
  complete normalization induction.

- `D01`: the packet does not prove convergence of the specified
  renormalized gauge-invariant two-point family at fixed physical
  separation under the common mass/coupling trajectory, including the
  shrinking low-energy window and exact contacts.

- `D02`: the packet does not provide uniform physical test-space bounds
  and cutoff convergence/tightness for every fixed higher joint source
  coefficient, with full Pfaffian minors, zero-mode saturation, and
  explicit insertion/separation dependence.

Thus the checker and packet support the stated conditional lemmas only;
they do not promote any of these milestones to full-scope completion.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
