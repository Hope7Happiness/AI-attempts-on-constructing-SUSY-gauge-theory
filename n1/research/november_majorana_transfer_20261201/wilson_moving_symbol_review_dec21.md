# Independent technical review: moving Wilson symbol

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `3f27618e2d8f1de1a9e457dcd4ff264ff351fea7`.
Technical commit: `4eeea8129b64694a9b8a5d0a898217ee08f3fb78`.
Proof blob: `1262ad52549925e2cb5f461dc6974034f33c2716`.
Checker blob: `e966ab793fe3f3971eb17f8279cb214aa4dd5a94`.

Human operator: Li Botao.
Proof author: OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_moving_symbol_dec21.py
```

Receipt: `PASS 43284 exact assertions`.

## Technical audit

The free-symbol estimate keeps noncommuting order in
`B=f(L)-f(A)`. The grouped identity with `R_S=1-S/M` is exact, and the
checker verifies it for noncommuting matrix tags and tested powers. The
Maxwell first-variation and residual scales give the stated
`C(rho^(-1)+rho/n)` form error. The argument remains conditional on the cited
spatial-symbol, contact, and Fourier-integrability estimates.

The divergence construction starts from a zero-sum face row, transports it
with signed coordinate paths, and applies the multiplier
`1-(hat q^2 1-d^dagger d)/16`. It preserves divergence and longitudinal
components while damping the transverse component. The support radius and
absolute-sum estimate are consistent with the stated `epsilon^(-117)` power.
The checker verifies the divergence, transverse identity, norm contraction,
and retained-box orthogonality.

For ordered products, the proof keeps the full endpoint matrices and inserts
the symmetrized face differences only after the exact product identity. The
high power is controlled by grouped derivatives rather than an absolute-word
sum. Endpoint and midpoint paths use unitary prefixes, signed run sorting, and
the stated derivative powers. The checker confirms ordered telescoping and
noncommutative symmetry.

The rough-column restriction is imposed before the power estimates on the
remaining good sites. The original form is restored afterward using its
range-two support. The high polynomial power is controlled by the precise
semidefinite statement `L-f(L) >= 0` on the relevant spectral interval.
The quadratic and two-difference terms are retained, including the onsite
order-two contribution. Witness-face errors and coordinate projections
receive the displayed powers, and the tile boundary loss is negligible for
`r >= epsilon^(-6000)`. The mean contact bound retains the original `b_B`
with the stated uniformity in box positions.

The checker validates ordered products, divergence and transverse iteration,
box Fourier orthogonality, rough-support restrictions, the range-two band
estimate, the semidefinite minorant identity, and all displayed exponent
arithmetic. It does not independently establish the cited spatial-symbol,
contact, feature, Maxwell-mean, locality, or gauge-integration estimates.

## Verdict

No finite ordering, boundary-attribution, divergence, rough-site-cut, or power
counting defect was found. Independently of checker coverage, the analytic
argument is consistent at its stated scope when the cited spatial-symbol,
contact, feature, Maxwell-mean, locality, and gauge-integration theorems are
assumed.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
