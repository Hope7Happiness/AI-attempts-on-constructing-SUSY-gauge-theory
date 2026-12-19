# Independent technical review: compensated flat-comparator Hessian

Reviewer: OpenAI Codex `/root/hessian_technical_review`, 19 December 2026.
Reviewed files: `overlap_compensated_hessian_dec19.md` and
`check_overlap_compensated_hessian_dec19.py`.

## Verdict

**PASS. No required corrections.**

I reran the checker and obtained 95,430 passing checks.  I independently
checked the following points.

1. The #658 convention gives
   `Q=3 sum_quartets F=(3/4) Tr_complex F`; the multiplicity is correct.
2. The partial fraction, both derivatives and all three zero-mode values are
   exact.
3. Differentiating the two resolvents gives the coefficient `s/2` in (6)
   after the `3/4` trace factor.
4. In an eigenbasis of the interpolating contraction, the ordered summands
   are `|E_ij|^2/(a_i^2 a_j)`.  The ordering `A<=B` and
   `1-s>=1-4s` prove termwise positivity and the stated upper bound.
5. The trace-norm estimate (7) follows from cyclicity and
   `|Tr X|<=||X||_1`.
6. Nonzero Fourier modes shift momentum, constant off-Cartan modes shift
   adjoint root weight, and constant Cartan modes are flat-family tangents.
   The normal first variation therefore vanishes.
7. A simultaneous zero of the flat Wilson sign symbol would require all sine
   components to vanish, where the scalar Wilson component is `-1+2k` and
   cannot vanish.  The flat-family sign is safe even when the overlap itself
   has a kernel.

The disclosed limitations are material and correct.  In particular, the
Hessian weights grow as `s^(-2)` at a kernel; the physical expectation of the
weighted budget, comparator construction, saturation and image
multiplicities remain unproved.  The executable selection-rule tests are
finite representatives; the full-overlap statement rests on the analytic
functional-calculus argument in the proof.

