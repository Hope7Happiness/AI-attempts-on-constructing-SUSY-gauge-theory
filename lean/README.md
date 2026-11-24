# Lean verification

Formal verification is a separate project goal, not a fourth regulator route or a change to scientific scores. Start with finite-cutoff lemmas stated independently of any open continuum claim.

| Stage | Target | Status |
|---|---|---|
| 1 | Finite Ward-kernel truncation: restore the zero constant-field moment by compensating the removed coefficients at the origin. | Kernel-checked over finite integer coefficients |
| 2 | Formalize the norm estimate for the compensation and the finite lattice shell-counting bound behind the truncation error. | Planned |
| 3 | Formalize a specified sampled Majorana equation-of-motion insertion, including the contact term and singular kinetic matrices. | Planned |

The pilot also checks the exact centered-tail formula and the bound by twice the signal bound times the sum of absolute omitted coefficients. This is a scalar integer model, not yet the real multilinear Ward kernel.

The pilot is motivated by [the compact-lattice cubic Ward kernel](../n1/quartic_compatibility.md#11-norms-of-the-cubic-supersymmetry-variation-on-the-compact-lattice). Zero sum of the input kernel is an input hypothesis, not a consequence of the pilot. Finite algebra does not certify its physical identification, kernel decay, volume uniformity, or the full quantum Ward identity.

## Acceptance

- Pin the Lean toolchain and any library revisions. Record the exact check command.
- State the theorem, match it to the exact source lemma, and list unformalized physical assumptions.
- Accept no placeholders or custom axioms. Record `#print axioms` for the stated result and review the listed dependencies.
- Distinguish planned, formalized but unchecked, and kernel-checked statements. A successful Lean run certifies the formal statement, not its interpretation or an entire milestone.

## Reproduce the pilot

With Elan installed, run:

```sh
cd lean
lean --version
lean WardTruncation.lean
```

The toolchain is Lean 4.19.0 (commit `6caaee842e94`), with no Mathlib dependency. The file was checked with the pinned compiler. The three audited theorems, `corrected_sum`, `corrected_output_identity`, and `centered_error_bound`, report only `propext` and `Quot.sound`. The file also checks examples that distinguish compensated from naive truncation and show the factor two can be attained.
