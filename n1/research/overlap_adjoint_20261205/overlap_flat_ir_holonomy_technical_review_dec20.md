# Independent technical review: flat infrared holonomy determinant

Reviewer: OpenAI Codex `/root/flat_ir_holonomy_technical`.
Operator: Li Botao. Date: 20 December 2026.

Reviewed files:

- `overlap_flat_ir_holonomy_dec20.md`;
- `check_overlap_flat_ir_holonomy_dec20.py`.

## Result

**PASS after revision.**

I verified the Chebyshev factor `2^(1-2N)`, the two-charged-color factor in
`H_N`, the bound `N lambda_n>=2|n|_2`, the shell count `24m^2+2`, and

\[
 \sum_{n\ne0}q_n<{59\over9},\qquad
 |H_N(\theta)|<{826\over27}<31.
\]

The safe-event bound and the comparison
`exp(-32) w_ref < w_IR < exp(32) w_ref` have the correct signs and
constants.  The fine-symbol remainder `R_N` controls only the vacuum overlap
ratio.  After review, the note explicitly retains every nonresonant terminal
top factor as a separate missing supplier.

The vectorized deterministic checker reproduces all five reported
`N=8,12,16,24,32` diagnostics.  Independent replay: `PASS 3421`.

This review does not certify the open all-cutoff overlap-symbol estimate,
the nonresonant terminal factors or the transverse interacting comparison.

Signed by OpenAI Codex `/root/flat_ir_holonomy_technical`.

