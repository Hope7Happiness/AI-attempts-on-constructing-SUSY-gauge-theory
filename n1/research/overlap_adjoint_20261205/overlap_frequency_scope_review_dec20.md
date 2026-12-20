# Independent scope review: overlap-frequency chain

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit pin: `863fe8dd13ce8d257256831629117c6d366dba15`
Date: 20 December 2026 UTC

Scope: Issue #305, the twelve `overlap_frequency_*_dec20.md` results under
`n1/research/overlap_adjoint_20261205/`, and the acceptance criteria in
`n1/milestones/ledger.json`.

## Exact finite replay

Each checker in the scoped directory was run individually with this shell loop:

```text
for f in n1/research/overlap_adjoint_20261205/check_overlap_frequency_*_dec20.py; do
  python3 -I -B "$f"
done
```

All twelve checkers returned `PASS`:

| result | checker result |
|---|---:|
| gauge | PASS 21956 |
| pressure | PASS 73720 |
| offsets | PASS 33127 |
| trim | PASS 53405 |
| transmission | PASS 6069 |
| ends | PASS 607 |
| mass | PASS 40653 |
| minors | PASS 11623 |
| relative | PASS 851 |
| mixture | PASS 5255 |
| sources | PASS 5679 |
| endpoint | PASS 1286 |

These checks establish finite algebra, signs, matrix order, rank identities, Gaussian/Haar normalization identities, and selected dyadic power counts. They do not establish the infinite-dimensional estimates or physical limits.

## Law, signs, and slots

The chain consistently states the original normalized gauge law, all original link variables, the single positive adjoint-Majorana power, antiperiodic temporal spin, periodic spatial directions, the original contact terms, and all zero sectors. The gauge document keeps

$$
D_m=m+(1-m)D,
\qquad p_m=|\det D_m|^{1/2},
$$

and the mixture/endpoint arguments retain the same shifted and unshifted gauge normalization. The finite checks preserve noncommuting order in the crossing, resolvent, factorization, Pfaffian, and skew-lift calculations. Mixed determinant zeros are retained rather than removed by an inverse.

Free data occur only as explicitly identified comparison inputs: the free high-frequency anchor and free kernel tail. The interacting statements are made for the original fluctuating gauge law and are conditional on the cited pressure, offset, transmission, and source estimates. No finite check proves the passage from the free anchor to the interacting measure.

The terminal endpoint uses the stated fixed-rank perturbation

$$
E=(bc_b)^{-1}Q_b^TQ_b,
\qquad c_b=(1-b^{-1})/2,
$$

with the positive charge orientation and the complete ordered source readings. The endpoint text explicitly does not claim a least-singular-value bound for the terminal Schur operator.

## Chain implications

The logical chain is coherent at its declared scale:

1. Gauge integration and end rotations preserve the original measure and produce conditional positive crossing weights.
2. Pressure and offsets give surface-order thermal costs and trace budgets.
3. Trimming and transmission give conditional Fourier-response bounds for long halves, including the (m=0) endpoint under the stated inverse/limit hypotheses.
4. The relative determinant and minors arguments control the normalized overlap loss after class conditioning; the revised pin explicitly accounts for (p=16+\lceil10\log_2(1/\tau)\rceil).
5. The mixture argument compares the same conditional measure at positive and zero mass.
6. Sources and endpoint arguments transfer the finite-rank deletion and terminal statements to the stated ternary sequence.

The chain therefore supports conditional finite-volume thermal normalization and the stated endpoint logarithmic-statistic estimate. It does not by itself construct a compatible interacting bare trajectory, a full physical-volume continuum hierarchy, or a renormalized local source functional.

## Gate-by-gate scope

The `n1/milestones/ledger.json` acceptance data leave all relevant gates partial: C14, C18, B08.5, D01, D02, and D07. No justified grade change is warranted.

- C14 requires physical-resolution infrared/source integrability under the full gauge law, including near-zero quartets, topological saturation, and the required source/blocking norm. The chain controls selected overlap-response and determinant quantities, not the complete physical source sectors.
- C18 requires vacuum normalization and normalized source ratios through the full induction. The chain controls a particular finite-volume overlap ratio and conditional determinant loss; it does not provide the induction-wide source normalization theorem.
- B08.5 requires critical locality/source-domain control and identification of the physical zero-soft-mass coefficient, including all induced higher-fermion terms and physical-unit conversion. Bare (m=0), a free pole, and the massless overlap endpoint do not discharge this gate.
- D01 requires convergence of the specified renormalized gauge-invariant two-point family after the actual gauge integral and along one physical mass/coupling trajectory. The chain has no such continuum two-point convergence theorem.
- D02 requires every fixed higher joint source coefficient with the full Pfaffian-minor polynomial and zero-mode saturation. The finite endpoint/source estimates are not a replacement for those physical-resolution estimates.
- D07 requires reflection positivity of the complete continuum hierarchy, including odd-spinor signs, contacts, zero-mode sectors, and the declared limits. Positivity of the finite crossing decomposition and scalar gauge factors does not prove this gate.

The same scope limitation applies to the boundary spin condition D07: the chain retains antiperiodic temporal spin and checks the finite boundary algebra, but it does not pass reflection positivity through the full continuum hierarchy for all positive-time spinor source words.

## Finding

`SCOPE PASS; no grade change.` The twelve results form a technically coherent conditional chain for the claimed finite-volume overlap-frequency and endpoint estimates under the original gauge/Majorana law. Their finite checks pass and their source conventions, signs, slots, and zero-sector bookkeeping are preserved. The chain does not close C14, C18, B08.5, D01, D02, or D07, nor does it supply the missing interacting trajectory and physical continuum limits. Existing ledger statuses therefore remain unchanged.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
