# Independent technical review: Wilson Gauss-law patch

Issue: #270

Repository commit: `b23ea06fd5225e1232ec570fa5ade9f2a520b499`

Proof: `n1/research/november_majorana_transfer_20261201/wilson_gauss_patch_dec20.md`

Checker replay command:

```text
git show b23ea06fd5225e1232ec570fa5ade9f2a520b499:n1/research/november_majorana_transfer_20261201/check_wilson_gauss_patch_dec20.py | python3 -I -B
```

Replay output:

```text
{'least even ceiling': 34, 'polygon': 1088, 'singlet': 1088,
 'shell bonds': 44, 'face count': 44, 'full Gram': 5,
 'Taylor scaling': 165, 'chart determinant': 15,
 'coefficient bound': 15, 'nonproduct exterior': 1,
 'tensor bound': 1, 'packing': 1, 'Markov': 1,
 'tree sorting': 1, 'volume damping': 1, 'disjoint cubes': 30,
 'return cost': 30}
PASS 2564
```

## Audit

The cube estimate uses the changed spatial measure from the Gauss-law
window with the original state hypothesis retained.  Convexity, removal of
the internal Fock hops, and the return estimate give the stated logarithmic
comparison before the spectral cutoff.  With `M` of order `L^90`,
`h <= L^(-24000)`, and `beta` in the declared window, division by `beta`
indeed yields

$$
\sum_{f\ \mathrm{internal}}\langle E_f\rangle
\le C(M^2+hM^3\log\beta).
$$

The exterior-representation replacement keeps one admissible singlet per
block.  The parity and polygon construction supplies three large incident
spins at each tiled vertex, and the boundary labels are bounded by the
declared `C beta` cutoff.  The multiplicity estimate is charged by the
`(C beta)^(3|I_0|)` count, whose logarithm is within the `M^3 log beta`
budget.  The finite checker tests the least-even ceiling, polygon,
singlet, shell, and face counts; its finite ranges do not replace the
analytic all-label argument.

The product restriction is correctly applied only to links whose two ends
are outside the boundary tiles.  The finite-dimensional one-link Taylor
Gram lower bound tensors over these links, while the remaining variables
are left unrestricted.  The nonproduct exterior test in the checker is
consistent with this tensor argument.  On the product chord balls,
telescoping four links gives `E_f <= 8/beta`; the `O(M^2)` boundary faces
are bounded separately.  Restoring the Fock hops through the relative form
bound preserves the stated exponential comparison.

The min--max direction is correct at finite volume: the original compressed
positive eigenvalues are bounded below by the stated factor times the
detached compressed eigenvalues, and the full original operator dominates
its compression.  Applying the `N`th power and taking roots produces the displayed
`log(tau_det/tau_R)` bound at finite volume; no infinite-volume limit is used
in this min--max step.  No product assumption is made for the exterior
components.

The deterministic small-cube selection has the right powers.  Packing
`L^6` cubes in an `M` cube gives an average of order `L^18/M`, hence

$$
\langle E_*\rangle\le C L^{-72},
\qquad
\Pr(E_*>L^{-64})\le C L^{-8}.
$$

The tree rotation is used only for configuration evaluation; taking
derivatives before the frame change avoids a configuration-dependent
derivative error.  The loop count and face-chord powers are consistent with
the stated `L^12` and `L^(-32)` scales.

## Scope and qualifications

No decisive defect was found in cube uniformity, deletion/return order,
exterior representations, tiling, product restriction, magnetic estimate,
or Haar variation.  The exact replay is a finite certificate and does not
prove the supplied all-label representation count, one-link Gram uniformity,
or the relative Fock/Haar form bounds.  The proof is conditionally accepted at its stated finite-cutoff
and controlled-transfer scope; it does not itself establish a continuum
C14/C18 closure or any ledger grade change.

Signed by OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao.
