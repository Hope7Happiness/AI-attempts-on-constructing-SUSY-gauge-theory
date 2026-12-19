# Independent technical and scope audit: corner transfer theorem

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed commit: `896473bd6dbc58d2a1b20a999f54b7cb7bfa4abd`
- Declared input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Pressure input: `2308b625ea94d9812a908e29ab7cac40c6e59246`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_corner_transfer_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_corner_transfer_dec19.py`

## Command and result

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_corner_transfer_dec19.py
```

Result: `60223 exact assertions passed`.

The checker covers finite clipping, cyclic products, ordered quartet coefficients, circle two-sign algebra, terminal-strength powers, and sparse-mask scale inequalities. It does not prove the transfer estimates, source-law moments, thermal exceptional integrals, or continuum limits.

## Audit of the transfer steps

### Small singular values and exceptional integral units

The rank threshold (C_BV\ell^{33}\beta^{-5/2}=C_BVs/\beta) and per-complex-coordinate clip gain (c\beta) produce the desired (e^{-BVs}) exceptional integral after the pressure moment (e^{CVs}) is paid. Deleting at most (2h) skew pairs costs (u^{-h}), and the terminal contact/row degrees are finite. The argument explicitly retains kernel-saturated fields and allows the nonzero-index sectors through the original (p_0) and full reduced Pfaffian. These power and unit conversions are consistent.

The cyclic-product inequality and derivative bound use the stated quartet formula and (Z_k(a)\ge Z_0). They remain conditional on the cited cyclic-product and coefficient laws; the finite checker verifies only the algebraic product bounds.

### Translation and degree choices

The translation bounds use the homogeneous coefficient law, sea law, and terminal-strength law separately, then allow mixtures. The stated (r_b=\lceil V\eta/b\rceil), rank ranges, ternary radices, word counts, (L\ge C\beta), and (M\le Vs) satisfy the checker’s power tests. The terminal choice (K=N) obeys (4K\le N^{12/7-1/2}) eventually. No arithmetic contradiction was found in the degree/rank windows.

The analytic transfer, however, imports the reflected-transfer, longitudinal-run, volume-rank, four-direction, and many-line cancellation estimates. The note states their parameter substitutions but does not reprove their hypotheses for every allowed mixture and field-dependent projection (Pi). Those are actual inputs, not consequences of this checker.

### Ordered source comparison and nonzero sectors

The ordered-quartet estimate (4) keeps the full terminal grid or a fixed subset, includes contacts, and uses a square-root triangle with (U_j), kernel saturation, and the (t^{2z}) kernel volume. The inequalities (U_j\le a^{2j}p_{2j}) and the “later factors” suppression are algebraically sound. The (p_0=0) case is not silently divided by: the note treats zero coefficients as zero and invokes the full reduced Pfaffian/sector law.

The remaining key gap is quantitative: the argument itself states that a uniform bound on the full integrated terminal ratio remains open. Thus (4)--(5) do not yet close the complete C14/C18 source-normalization acceptance statement.

### Inverse window, masks, and logarithmic powers

The sparse-mask estimate (6), the three table choices, and the (b_2+B^{-1}) costs have internally consistent beta/log powers; the checker confirms the displayed exponents, rank inequalities, shell sum (64/49), and geometric group masses. The inverse-trace band estimate uses the pressure exceptional count and the low-mask inputs with both kernel spaces retained.

These are conditional on the cited low-mask, cells, and pressure-cutoff theorems. The current note does not independently prove the passage from homogeneous row/operator bounds to the field-dependent supremum over masks; it records that as an imported transfer estimate.

## C14/C18 full acceptance scope

This revision establishes a conditional physical-mode/translated-source transfer package with explicit exceptional integral units, degree ranges, nonzero-index retention, and sparse-mask powers. It does not by itself establish the full C14 or C18 acceptance conjunction: in particular, a uniform bound on the full integrated terminal ratio and the subsequent physical-source normalization remain open, exactly as acknowledged in §3. It also does not establish continuum/volume reconstruction, supersymmetry-current restoration, the supercharge algebra, or a supersymmetric vacuum.

The future `overlap_corner_transfer_dec19.md` link is not used as an input to this audit; the reviewed artifact is that transfer file itself.

## Verdict

**Conditionally acceptable as a transfer lemma with correct finite algebra and power bookkeeping; not a complete C14/C18 closure.** No concrete contradiction was found in the sectors, degree choices, exceptional-integral units, mask summation, logarithmic powers, or numerical powers. The major unresolved item is the uniform full integrated terminal/source ratio, together with the cited transfer and low-mask hypotheses. No score change follows.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
