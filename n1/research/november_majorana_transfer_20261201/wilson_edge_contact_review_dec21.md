# Independent review of the Wilson edge-contact proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `36242b78c3725d2ec12b3c8c3c99ff5b175afa76`.

Base commit claimed by the proof: `035f63a16d01120ddf89b6474b41fbacd49fc285`.

Proof blob: `73157a7f29836cf8c286ff5552089d88e7239a84`.

Checker blob: `e24d6e2060a8589a39780e4393d93e991b73eb41`.

The checker was extracted from the pinned commit into a scratch directory and
replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_edge_contact_dec21.py
PASS 335514 exact assertions
```

The finite replay checks the radial Bessel multiplier and Casimir identities,
temporal-leg orientation, radial and imaginary face choices, ordered-face
reconstruction, initial and final endpoint signs, force-generator sign,
two-sided product-rule and skew identities, fixed-time and four-row powers,
long-side Holder exponents, and diagonal Taylor differences.

The temporal orientation is consistent. Transporting the next-time link back
gives `R_e=Vtilde_e U_e^{-1}`. The initial and final endpoint derivatives have
opposite signs, inversion contributes the displayed minus, and the force
generator produces the same sign as the final endpoint. The checker tests both
orientations and all tested quaternion links. The expansion
`R_e=1+2q_e^j T_j-(1-q_{0,e})1` separates radial and imaginary increments
with the correct signs.

The kinetic radial split is sound under the cited radial estimate. The
multiplier `-sqrt(beta) partial_beta log lambda_l` has the stated
`beta^(-1/2)` factor with a uniformly bounded residual multiplier after the
Casimir correction. The two distinct-bond derivative places on the two
outside ends of the temporal convolution. The direct-sum construction retains
the open static indices and endpoint weights, and the product-rule movement
uses the correct signs for derivatives crossing central multiplication. The
finite checker detects noncommuting central hits and verifies the two-kernel
placement rather than a same-kernel shortcut.

The static-slot argument retains bounded fundamental and adjoint entries in a
direct sum. The stated Schatten `2N` estimate pays only the bounded number of
static blocks and cancels the partition factors after both ends are paired.
The proof keeps unscaled link insertions outside kernel differentiation and
retains open generator indices until their final contraction. This is valid
under the stated fixed-degree, bounded-separation, and bounded-profile scope.

The face-moving argument is consistent at both temporal ends. A single
imaginary increment gives the transported temporal face, while radial or
distinct-bond double increments have the `C/sqrt(beta)` cost. Integration by
parts in the central bond includes the derivative of the entire central
multiplication and preserves all orientation signs. The proof does not use a
smooth gauge history.

The exceptional physical terms have the correct powers. For `p=4` the spatial
root estimate and neighboring-time costs yield decay. For `p=2`, the spatially
weighted reading is first shown to be `o(1)`, while the remaining `a^(-1)` is
absorbed by the diagonal test difference of order `a`. The undifferentiated
diagonal term is retained as `D_a` and is not claimed bounded. The stated
conclusion therefore leaves exactly the `l=k+1`, `k>=1` contact unresolved.

No finite temporal-orientation, radial-split, static-slot, endpoint-operation,
direct-sum, skew-sign, unscaled-insertion, p=4, or p=2 power defect was found.
The analytic result remains conditional on the cited tree-Ward estimate,
thermal contacts, radial bound, physical products, local sheets, and kinetic
centering. For the one-breaking setup it includes the treated equation-
assigned cases `q=1,2,3` through the preceding table and the two-partner
analysis. It does not extend to arbitrary time-changing transports or determine
the value of the surviving undifferentiated contact.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
