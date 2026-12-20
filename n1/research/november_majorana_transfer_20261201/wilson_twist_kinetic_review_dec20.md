# Independent review: `wilson_twist_kinetic_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `bb15ba6ca92339f9f19f9456989a2b985fecfe10` at `n1/research/november_majorana_transfer_20261201/wilson_twist_kinetic_dec20.md`. No repository file was edited and no status claim is made.

## Checker replay

The pinned checker passes:

```text
45608 exact checks
```

It covers cycling, common traces, orthogonality, damped contractions, congruence, spatial signs, product tensorization, energy bands, support, product widths, tails, small-width cases, and rate powers.

## Tangent inequality and signs

The Schatten construction has the correct order. From `U^dagger K U >= K exp(-D)`, the singular-value min--max comparison yields the lower bound by `||X^(1/2)G exp(-D/2)||_(2N)^(2N)`. Three-lines convexity at the common mass gives the derivative `N(<log X>_s-<D>_k)` with the stated sign, hence `0 <= N^(-1)log(Z_4/Z_eta) <= <D>_k-<log X>_s`. The original signed scalar and charge normalization are not altered. The periodic-to-all-antiperiodic comparison uses the unitary parity insertion and trace-norm bound, conditional on the cited positive transfer lemma.

## Infinite-dimensional tangent control

The proof works first on the finite harmonic core. The one-bond eigenvalue ratio gives energy variation `delta=O(ad(H+d)/beta)` for inputs below `H`; the rational conjugation `V_i=K_loc^(-1/2)U_iK_loc^(1/2)` then differs from `U_i` by `O(delta)` on that band. Above the cutoff, the output energy is at most `j+d`, and the prescribed `D_i` gives an exponentially damped norm. The low/high split and the beta-dependent tail extend the damped maps by boundedness, so no unproved inverse square root is applied on the full Hilbert space.

The local `D_i` construction is tensorized over disjoint bond lists. The gates are even, so their products commute with the required fermion grading; each `D_i` is Casimir/electric-label measurable and the contraction descends to Gauss-invariant states. No independence of electric readings is used in the tail union bound.

## Thermal signs and all-antiperiodic tails

The transfer argument is performed with all-antiperiodic spatial signs, while moved seams are restored by site signs on Fock modes. These signs multiply unitary hops by `+/-1`, preserve the one-body band and multiplicity bounds, and do not change the reflected-cell volumes. The marked-trace and one-bond screening estimates therefore apply with the same constants, conditional on the cited all-periods and screening lemmas. The high-label tail has the stated regimes: `j<=beta` gives `exp(-c j^2/beta)`, and `j>beta` gives `exp(-c j)`; `H^2/beta >= (log beta)^2` makes the high contribution superpolynomially small for fixed moments.

## Scope and verdict

**Conditionally accepted.** No sign, electric relative-ordering, disjoint tensorization, infinite-core extension, or all-antiperiodic thermal-tail error was found. The pinned checker passes `45,608` exact checks. The interacting trace estimates, positivity/transfer comparison, and screening inputs remain imported analytic hypotheses; the note explicitly leaves the spatial term in the tangent inequality to a separate estimate.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
