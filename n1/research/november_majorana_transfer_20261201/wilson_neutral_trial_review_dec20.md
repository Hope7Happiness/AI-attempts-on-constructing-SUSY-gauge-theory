# Independent technical review: Wilson neutral Coulomb trial

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `7bedb350a02c4e340403facd30f26049ed8b832c`.

Proof blob: `4bbaa3cc014d87ce7cd95e76a71cdc6749effe3d`.
Checker blob: `6c025e02da0e1c7a5846487686fa5c26be482488`.

Exact replay:

```text
git show 7bedb350a02c4e340403facd30f26049ed8b832c:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_trial_dec20.py | python3 -I -B -
```

Result: `PASS 6487`.

## Technical check

The finite curl filter is divergence-preserving: `a_{x,n}=a_x-C^dagger c_x`.
The Fourier multiplier, zero-mode projection, support, `l^1` budget, and
transverse decay are consistent with the three-dimensional lattice estimates.
The face detour uses the signed boundary flow, so its first-order detour and
return terms cancel and the derivative is exactly the filtered flow. Repeated
edges and inverse orientations are included in the checker.

The spatial comparison separates common-cell and exceptional translations.
The loop expansion has the orientation-dependent sign `+/- 2 i sqrt(h)` and
the remainder is controlled by the face deficit. The frame rotation is common
on output slots and leaves the singlet at the root invariant. The squared
exceptional fraction is `n/R_0`, while the common-cell errors have the stated
`n R_0 sqrt(h)` dependence.

The derivative comparison is performed after differentiation, so no derivative
of a rotating frame is silently introduced. The direct-sum definition of `U`
and the momentum replacement in `X_p` preserve the bond counting. The three
error powers are arithmetically correct for `n=beta^(1/250)`:
`n^(-3/2)=h^(3/500)`, `n^6 h^(1/4)=h^(113/500)`, and
`n^3 h^(1/50)=h^(1/125)`. Since each exponent is at least `3/500`, the final
bound follows in the stated regime.

## Verdict

No finite sign, transport-order, curl, zero-mode, frame-placement, or power
counting defect was found. The trial proves the displayed one-step variance
and energy estimates for the fixed finite slot shapes under the cited growing
product, mixed-moment, and local-flatness inputs. It is not a proof of the
full physical source hierarchy or of a continuum critical limit.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
