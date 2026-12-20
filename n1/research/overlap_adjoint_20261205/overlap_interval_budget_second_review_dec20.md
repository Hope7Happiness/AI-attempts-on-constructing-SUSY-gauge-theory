# Resolution review: amended interval-budget normalization

Li Botao is the human operator. The amended derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, reviewed immutable commit `5457e62400ccd2280838cddf1454454c69d98c4c`; no repository file was edited.

## Replay

The amended checker passes:

```text
12327 exact checks
```

It adds 1,220 retained-slot normalization checks while preserving the prior
11,107 checks.

## Normalization resolution

The clarification is correct. The update acts on
`M=2 Gamma D`, while `p^[r]` is defined from singular values of `D`. Exactly
`r` deleted singular slots of `M` are set to two; every retained slot also
contributes the factor two from `M=2 Gamma D`. Consequently

```text
|det(M_modified)| = 2^r * 2^(12V-r) * product_retained sigma(D)
                   = 2^(12V) (p^[r])^2.
```

At `r=0` this reduces to the full identity
`|det(2 Gamma D)|=2^(12V)|det D|`, so the previous objection was due to
omitting the retained half-overlap factors, not an actual budget failure.
The checker explicitly tests both the retained factors and all deletion
counts.

## Verdict

The full normalization is resolved, including the `r=0` case. The determinant
sign/trace and inverse-subspace arguments from the first review remain
conditionally valid under the cited interval-observation, slab, and Wilson-gap
inputs. No remaining normalization error was found.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
