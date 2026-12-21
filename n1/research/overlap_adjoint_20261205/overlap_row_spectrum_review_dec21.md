# Independent technical review: overlap row spectral concentration

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `7126fa0c20b4779f441753732834e5cd49c475dd`.
Proof blob: `a57f6411adf0f73bd49067b6845d474537fc5ca5`.
Checker blob: `965dda82a56e152166a2cfae06bd9b42334a9d38`.

Human operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_spectrum_dec21.py
```

Receipt: `PASS 322991 exact assertions`.

## Technical audit

The statement distinguishes every fixed-origin projection (P_{a,x}) from
the same-field mean (overline P_a). Their errors use the separate rates
(1/a+\tau) and (1/a+\rho), so no operator-norm replacement of the
normalized trace is made. The simultaneous assertion over widths and origins
is conditional on the common exceptional event and its stated sea,
coefficient, and terminal-top probability transfer. Translation invariance is
used only for the expected mean rate after restoring the spin seam.

The sparse rectangle argument separates all residue classes modulo 27 and
uses cells of side (27d) with the required clearance. The union over offsets,
sides, grids, and classes is polynomial in (N) and is absorbed by increasing
the input exponent. The all-translation estimate uses the separate translated-
tail result and is not conflated with the one-origin estimate.

For neighboring actual columns, the frame difference has squared cost

```text
ell^2 alpha^2 h + ell^4 h^2 epsilon^2,
```

which is bounded by (h\delta) under (h\delta<1/4). The fraction of sites
crossing a ternary boundary of side (d) is at most (3h/d). At fixed parent
position the common upper paths cancel in the norm; the two residual paths
have identical endpoints. Sorting their descending-digit runs into coordinate
order costs only the stated number of adjacent exchanges, each controlled by a
translated fundamental rectangle. The path signs agree on the lift, including
negative directions and the thermal seam.

The ternary sum is consistent: the (d\le\beta) angle term gives the
(\ell^5h/\beta) contribution, the (d>\beta) tail gives (Ch/\beta),
and the two higher-power sums use the stated (q=4,5) dyadic/geometric
estimate. The one-origin and all-origin terms retain their different errors,
(\ell^4d^5s/\beta) and (\ell^4d^4\epsilon^4).

The four-axis smoothing with (L=\lceil1/t\rceil) gives
(CL\delta) for replacing (W_x) and (C\delta/L) for the smoothed first
difference. The free symbol bound then yields (C\delta/t). For (t>\delta),
the bounded-array resolvent estimate applies because (t\ge2\epsilon) on the
relevant scales. Its squared error is bounded by (C\delta/t). For
(t\le\delta), the trace bound is trivial. Finally, the multiplier on
((t,1]) is at least (1/2), and the coisometry identity with
(A^2=D^\dagger D) transfers the free estimate to the physical normalized
trace with the correct factor (1/r).

The checker validates ternary parent and crossing counts, grid divisibility
and clearance, root multiplicities, ordered path prefixes, thermal signs,
common endpoint sorting, Cauchy bounds, exponent sums, seam smoothing, the
spectral trace identity, high-mode domination, and row/trace normalization.
It does not independently establish the common-event probability, sparse
rectangle log moments, physical perimeter transfer, bounded-array resolvent
estimate, or the coisometry and overlap identities imported by the proof.

## Verdict

No finite defect was found in common-event angle costs, grid origins, arbitrary
widths, probability-transfer bookkeeping, path sorting or lifting, thermal
signs, smoothing, or trace normalization. The concentration theorem remains
conditional on the cited event, perimeter, bounded-array, and physical
overlap hypotheses.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
