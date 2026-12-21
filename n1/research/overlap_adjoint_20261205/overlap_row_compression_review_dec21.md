# Independent technical review: transported overlap mass compression

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `a68e742426fe3e3acd7c6b40423c05ade8aa2bfd`.
Proof blob: `7659565b1a3123e6f3e05d8b760081c1d845bd0f`.
Checker blob: `87b6fa2331f7b301d4acaad8d1b2dcfaa0220465`.

Human operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_compression_dec21.py
```

Receipt: `PASS 51224 exact assertions`.

## Technical audit

The mass-response identities are algebraically consistent for the half
overlap: the Hermitian part of (T_m), its squared norm, the (D_m^{-1})
identity, and the (B_m) contraction all retain the original charge and spin
normalizations. The bounds are stated for (0<m\le1/2), with
(t=m/\sqrt{1-m^2}), and the resolvent range (2\epsilon'\le m\le1/2).

The strengthened tail budget (s+a^{-4}) is propagated through the common
event and rectangle estimates. The union over grids, offsets, and orientations
is absorbed by the added (AV(s+a^{-4})) budget. The proof correctly notes
that the resulting rate is uniform over the allowed widths but does not claim
that the second endpoint error vanishes uniformly at the largest width; that
requires the separately stated condition on (a\ell^8/\sqrt\beta).

For the two rectangular endpoint errors, the minimizing isometry is selected
measurably from the finite cell list. The entrywise differences have the same
Hilbert--Schmidt cost after the spin multiplicity and (a^4r=12V)
normalization are included. The translation-mean estimate compares with a
fixed root frame, while the single-origin estimate uses two independent
uniform cell sites as an upper bound for the minimizer. Path joins are sorted
into coordinate order, with signed runs, backtracking cancellation, and
thermal seam signs retained. Adjacent exchanges are bounded by the translated
fundamental rectangle estimate; no unitary prefix or suffix incurs an extra
norm factor.

The resulting endpoint costs are exactly the terms displayed in (2), namely

```text
ell^2 alpha sqrt(a) + ell^2 a epsilon' + E,
```

with (E=0) for origin means and (E=\ell^2a^{5/2}\epsilon^2) for a single
origin. The proof retains the condition that the terminal width (b=N/32)
is not reached by this result.

The inverse transfer uses the ordered decomposition of (mD_m^{-1}) into the
two resolvents of (A=\Gamma D). The signs and scalar factors are correct,
and moving Γ through the adjoint calculation uses the stated intertwining.
The three-term expansion of (GB_m-B_{m,\mathrm f}G) has only contractions
outside the two endpoint errors and the bounded-array resolvent error, giving
the claimed rectangular estimate for both the matrix and its adjoint.

The checker validates mass/resolvent identities, response and unitarity,
inverse normalization, charge and spin factors, coisometry, endpoint equality,
pair counting, displacement bounds, minimizing representatives, negative-run
cancellation, lifted endpoints, and signed runs inside cells. It does not
independently establish the strengthened probability transfer, rectangle
second moments, common-event estimates, or the physical overlap and blocked-
field hypotheses imported by the proof.

## Verdict

No finite defect was found in the strengthened tail budget, signed path joins,
minimizing isometries, rectangular endpoint estimates, spin/charge
normalization, derivative/resolvent decomposition, or seam signs. The result
remains conditional on the cited row-spectrum, rectangle, overlap, and
probability-transfer inputs and explicitly does not reach the physical
terminal width.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
