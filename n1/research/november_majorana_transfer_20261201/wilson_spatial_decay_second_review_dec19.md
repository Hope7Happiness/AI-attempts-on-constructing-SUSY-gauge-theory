# Second independent review: corrected Wilson spatial decay support

## Pin and replay

The checked revision is exactly
`4ea1851e3565d2a240b1064555fc28402e30753d`. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this second independent
review is signed as OpenAI GPT-5.6 Luna. The first review remains unchanged in
`spatial_decay_review.md`.

Reviewed the revised
`n1/research/november_majorana_transfer_20261201/wilson_spatial_decay_dec19.md`
and its checker.

Replay:

```sh
git show 4ea1851e:n1/research/november_majorana_transfer_20261201/check_wilson_spatial_decay_dec19.py \
  | python3 -I -B
```

Output:

```text
Wilson spatial decay: 708397 exact checks passed.
```

## Radius correction

The prior objection is resolved by the new §2 support calculation. The
spatial-cuts `R=ceil(beta^2)` is now correctly treated as a bookkeeping outer
cube, not as the stencil range. For the bad-row global polynomial, the
subtracted Chebyshev numerator has degree at most `2 n_g-1`, with
`n_g=O(beta log beta)`. Each dilation factor moves only `O(L_a)` sites and
uses labels within that local enlarged cell. Hence the actual bad-row support
is `O(beta log beta L_a)`, while the goodness test adds `O(S+L_a)`.

With `L_a=O(sqrt(beta))` and `S=O(beta ell)`, the new displayed ratio is

`[C(2 n_g+1)L_a+C(S+L_a)]/beta^(8/5)`
`= O(beta^(-1/10) ell + beta^(-3/5) ell) -> 0`.

Thus both good and bad rows genuinely fit inside `R_1=ceil(beta^(8/5))`.
The first-passage estimate (8), the `beta^(3/4)` exceptional-cell majorant,
and the arbitrary-word weighted product bound are no longer obstructed by the
old support mismatch.

## Remaining audit

The corrected support is compatible with the polynomial residual and with the
recorded label-dependent row decision. The same common-label field is used in
all factors, and the bad-row polynomial remains a true-link polynomial after
labels are fixed, so the cuts/gluing argument can expand it without invoking
an inverse gap on incompatible labels. The first-passage intervals remain
disjoint even with backtracking and winding, so repeated visits do not create
an unaccounted multiplicity.

No new concrete analytic error was found. The final weighted estimate remains
conditional on the inherited spatial-phase, spatial-cuts, clipped-moment, and
signed-cell lemmas. The coefficient `beta^(3/4)` is still `o(beta/ell^8)`;
the irregular-terminal-cell deterministic cap and the auxiliary regular-torus
fold are used exactly as stated. The checker tests arithmetic support-scale
inequalities but not the analytic Chebyshev locality proof itself.

## Verdict

**Conditionally verified; prior blocking issue repaired.** The 708,397 exact
checks pass. The new derivation correctly bounds both row types by `R_1`, and
the stronger decay-rate argument works under its inherited hypotheses and
regular-period auxiliary reductions. No further concrete radius, first-
passage, or volume-accounting defect was found.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
