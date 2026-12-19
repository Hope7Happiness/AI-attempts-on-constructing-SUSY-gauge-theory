# Independent adversarial review: Wilson spatial decay

## Pin, identity, and replay

The checked revision is exactly
`1d0d21b73f0f7f413c32b8586de1a208924052a0`. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed as OpenAI GPT-5.6 Luna.

Reviewed:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_decay_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_decay_dec19.py`

Replay:

```sh
git show 1d0d21b7:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_decay_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson spatial decay: 708341 exact checks passed.
```

## Accepted components

The exact tests cover the first-passage bookkeeping, arbitrary backtracking,
odd/even periods, repeated crossings, the tilt margin, and the displayed
scale inequalities. The local good-row construction is analytically coherent:
the cube gap, signed coordinate tilt, compressed polynomial inverse, and
residual estimate produce the weighted local row bound when `Q` vanishes on
the tested cube. The first-passage lengths are nonnegative, sum to the chosen
lifted distance, and assign each exceptional cell only once even with repeated
visits.

The common-label and signed-product treatment is also consistent with the
preceding spatial-cuts proof. Compatible bad rows are charged to their active
deciding cell; the coefficient `beta^(3/4)` is `o(beta/ell^8)`, so the stated
integer tail majorant would be sufficient if the support bookkeeping below
were valid. The Neumann expansion at fixed cutoff has the claimed residual
and numerical row-count bounds under the supplied global inverse estimate.

## Concrete blocking gap: bad-row support radius

Section 1 defines the local good-row support scale
`R_1=ceil(beta^(8/5))`. Section 2 then defines `Q_*(t)` on a bad row by the
**global dilation row of spatial cuts §1**, whose support scale in
`wilson_spatial_cuts_dec19.md` is
`R=ceil(beta^2)`. Nevertheless the decay proof immediately states:

“All entries have range and recorded support at most `R_1` eventually.”

That statement is false for the bad rows as constructed: the inherited global
row has range `R`, and `beta^2` is larger than `beta^(8/5)`. The displayed
inequality involving `C L_a beta ell+C(S+L_a)` only bounds the good-row
polynomial support; it does not bound the substituted bad-row support.

This is not merely cosmetic. The first-passage charge in (8) and the claim
that a deciding cell sees at most `C s R_1` weighted distance use the support
radius for every selected entry. A bad entry with range `R` can require a
charge of order `sR`, not `sR_1`. Since `s` is at least order `beta^(-1)`,
the resulting exponent can be order `beta`, which is not the required
`o(beta/ell^8)` coefficient. The checker does not inspect polynomial support
or bad-row range, so it cannot detect this mismatch.

To close the proof one must either construct a separate bad-row inverse with
support at most `R_1`, or keep the `R=beta^2` support and redo the first-
passage majorant and rate calculation. Simply retaining the old global row
does not justify (8)–(9) at the advertised rate.

## Other scope conditions

The tilted adjoint identity and compressed polynomial are accepted for good
rows under the inherited spatial-phase gap. The arbitrary-word statement is
conditional on the repaired inverse support, the spatial-cuts signed
majorant, and the common-label tail. No independent issue was found in the
Neumann residual or in the finite first-passage partition itself.

## Verdict

**Not closed at the advertised stronger rate.** The checker passes 708,341
exact checks and the good-row analytic mechanism is coherent, but the bad-row
fallback has support `beta^2`, contradicting the claimed universal `R_1`
support `beta^(8/5)`. This blocks the first-passage weighted bound for the
full product until the bad-row support or its rate accounting is repaired.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
