# Independent review: `wilson_twist_energy_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `fe999912f776d9bcca40d066a117c8fbd27eff1b` at `n1/research/november_majorana_transfer_20261201/wilson_twist_energy_dec20.md`. No repository file was edited and no status claim is made.

## Checker replay

The pinned checker passes:

```text
4766 exact checks
```

It tests trace factors, quadratic signs, tangent remainders, two-grid differences, and weighted eigenvector identities.

## Audit

The reciprocal eigenvalue pairing of the positive conjugation makes the scalar part of `log X` the half one-body log-determinant difference and makes `tr log S_X=0`. The paired quadratic contribution has the correct sign: the vacuum covariance `(1-Q)/2` turns `-1/2 Psi^dagger log(S_X) Psi` into `+1/4 tr(Q log(1+Y))`. The scalar Fock determinant is normalized by the occupation-triangular pairing factors; no extra Fock-dimension factor is introduced.

The Taylor remainder for `g(s)=|log s|` is handled without a gap at `s=1`: same-side terms use bounded second derivatives, cross-side terms use Lipschitz continuity and the fact that crossing one forces `|s-t|>=|s-1|`, giving the stated `min(1,|s-t|^2/|s-1|)` control. The rotation error is split into `R-R_0` and the flat momentum action; the first is controlled by the Hilbert--Schmidt frame cost.

The two momentum grids are coupled through the same difference coefficients `h_pm(nu)`. Parseval on the seam-shifted difference grid is valid because the relative boundary signs are exactly included. The target symbol is the same smooth periodic free symbol evaluated at the target momentum, so the eigenvector-weighted difference has the stated `|q-k|^2 |h|^2` bound. The shell estimate `sum_k |k|^(-1)=O(V_s)` and the centered-cell estimate for the final trace yield `O(N)` grid error, which is bounded by `A/L` for `L<=N`.

The argument is gap-free at the closing spatial momentum: the all-antiperiodic input grid has no zero mode, while the target grid may contain `t=1`; the remainder estimate explicitly permits that endpoint. No inverse gap is introduced in the momentum transfer.

## Scope and verdict

**Conditionally accepted.** No quadratic-sign, determinant-normalization, noncommutative Taylor-weight, two-grid, or gap-free bound error was found. The pinned checker passes `4,766` exact checks. The conclusion is explicitly a flat identity-link vacuum estimate; replacing it by an interacting spatial expectation requires the additional estimates acknowledged in the note.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
