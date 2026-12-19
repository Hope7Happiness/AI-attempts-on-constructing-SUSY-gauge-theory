# Independent technical review: signed Wilson spatial phase

## Pin and replay

The checked revision is exactly
`4604f09f87101eb9ba51a2c1cac796c3f091d6fb`. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed as OpenAI GPT-5.6 Luna.

Reviewed:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_phase_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_phase_dec19.py`

Replay:

```sh
git show 4604f09f:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_phase_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson spatial phase: 31723 exact checks passed.
```

## Analytic audit

The checker verifies the Chebyshev identities and splitting counts, translated-
grid wall counts, composition enumeration, and the strict scale inequalities.
The signed integration strategy is consistent with the plane-phase and
signed-cell references: the shifted imaginary operator supplies a gap, the
Pfaffian phase is integrated along an invertible skew path, and the rank-(h)
phase is expanded only after the singular slots have been clipped.

The phase estimate has the correct rank dependence. The first two path
segments have derivative rank `O(h)`, and on the mass segment the imaginary
trace is reduced to a rank-`h` factor with norm `O(1/b)`. This yields the
stated `|Theta|<=C h ell` under the inherited inverse-difference estimate.
The reference-field filling and finite net are used only on successful
sectors; their `exp(C h ell)` count is then paid by the sector tail. No
division by the unshifted Pfaffian is introduced.

The short-factor placement is also logically sound. Chebyshev differences are
bounded on the fixed spectral interval, the phase/index tails are truncated
before any stencil expansion, and leaves are inserted at their supports.
Choosing a grid translation after fixing each scalar uncut integral is valid:
the scalar supports and path parameters are link-independent, while the
estimate (6) is asserted for every allowed translation. Wall hits are then
charged by the signed-cell majorant rather than by a pointwise signed
comparison.

The volume bookkeeping in the displayed exponents is consistent. In
particular, with `d=beta^(1/2000)` and `L_a=O(sqrt(beta))`,
`D^4 beta^(-221/220)=beta^(2+1/500-221/220)=o(beta)`, so the repeated-cell
second-moment cost is smaller than `beta/ell^8`. The regular-period condition
`2D|N` and the later `2L|N` are explicit and must be retained.

## Parameter correction and inherited conditions

The earlier possible qualification about the Chebyshev cutoff is already
resolved in this pinned proof. Section 2 defines `T` and `d` as the least
powers of two above `beta^(1/4000)` and `beta^(1/2000)`. Dyadic rounding gives
`T <= 2 beta^(1/4000)`, `d >= beta^(1/2000)`, and `T^2 <= 4d`.
Since every fixed positive power of beta dominates every power of
`ell=1+log beta`, these definitions imply `T/ell^11 -> infinity` and
`T ell^11/d -> 0`. Thus the displayed
`C h ell^3(1+beta/T+beta T/d)=o(h beta/ell^8)` estimate is supported by the
explicit dyadic choices; no missing parameter declaration remains.

All other analytic steps remain conditional on the inherited plane-phase
gap, signed-cell slab inequalities, clipped second-moment bound, and upper
kinetic rank majorant. The finite checker cannot establish those analytic
inputs. The construction also remains restricted to regular periods and the
stated `beta/log N` compact regime.

## Verdict

**Conditionally verified.** The 31,723 exact checks pass, and the signed
integration, h-dependent phase truncation, locality of short factors, grid
choice, majorant placement, and volume exponents are internally consistent.
The previously raised cutoff-scaling concern is withdrawn: the stated dyadic
definitions already imply the required limits. The proof works under its
exact inherited hypotheses, and no concrete sign or volume counterexample was
found.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
