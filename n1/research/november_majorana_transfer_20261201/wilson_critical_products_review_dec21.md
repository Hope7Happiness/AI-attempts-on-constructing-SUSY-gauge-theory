# Independent review of the Wilson critical-products proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `e1dc7adcd7354f623292858a175ddbafae19699e`.

Base commit claimed by the report: `035f63a16d01120ddf89b6474b41fbacd49fc285`.

Proof blob: `a71f928510b93ca042d71b72a31e3ead6c82b118`.

Checker blob: `a7e093f790df3991aad6e05dce2af7ff434f9771`.

Checker dependency blob:
`check_equation_surplus_defect_dec09.py` at
`dccfb2bc6596e4bdb57fd501543dac5eeab2b485`.

The checker was extracted from the pinned commit without changing repository
state and replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_critical_products_dec21.py
PASS 86254 exact assertions
```

The finite replay checks the skew and nullity fixtures, vacuum zero sectors,
ordered contact signs, all-paired determinants, degree and parity selection,
the residual sign detector, SU(2) fusion dimensions and parity, graph pairing,
the physical spacing and coupling powers, physical pairing signs, the complete
contact exponent arithmetic, the Taylor coefficients and exact remainder
identity. It does not prove the interacting static transfer estimate.

The signed trace setup is consistent with the stated negative Majorana
exponent and the original charge divisor. The static central rotation kills
odd total doubled spin. Tensor-product decomposition preserves site parity,
has no larger total doubled spin, and has total multiplicity bounded by the
tensor-product dimension. The product of the static partition factors gives
the stated `Z_1` normalization. The pairing length enters with the positive
`C L_t/beta` cost, while the charge-factor replacement has the stated
`exp(2 p beta^(-1/24000))` form under its cap.

The ordered contact formula has the correct structure. The equation
counterterm cancels the negative-exponent equation block, the remaining mixed
block is `-F C^{-1} G^T`, and the field-ordering sign is
`(-1)^(d k+k(k-1)/2)` with the partner-interlacing factor shown in the proof.
The polynomial continuation in a scalar shift correctly makes this a fixed-
cutoff identity on singular fields. At `k=l+3r`, all linear defect choices
are excluded by degree, leaving the cubic terms with the original positive
`g^2/4` sign. The finite checker tests these signs over singular and regular
fixtures and detects omission of the global contact counterterm.

The physical powers are exact. At saturation,
`-r/2+3k/2+5l/2+4h=4(r+l+h)`, so the spacing power cancels the remaining
site counts. The coupling contribution is `g^r`. The coefficient bound is
therefore conditional only on the stated bounded cubic coefficient and the
static signed estimate, with no absolute Pfaffian comparison silently added.

The unsaturated sector is scoped correctly. The contact expansion assigns
`q` equations to defect slots and leaves `p=l-k+q` ordinary rows. The net
power is `-s_0`, with
`s_0=P+3(3r+l-k)/2`, and the Taylor remainder has one extra power of `a`.
The parity assumption makes `s_0` integral. The bound is conditional on
the fixed support margin and on `a beta^(D+r/2)` tending to zero. The proof
does not claim convergence of the contact coefficients or identification of a
complete renormalized mixing matrix.

No finite sign, contact, static-sector parity, physical-power, or stated-scope
defect was found. The analytic conclusion remains conditional on the cited
static projection, distance, Gauss-power, joint-block, and Wilson coefficient
estimates. It does not impose a physical Wilson spectral gap, prove an
unrestricted continuum limit, or close the full renormalization problem.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
