# Independent review of the rough-kernel coefficient repair

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Date: 11 December 2026, Asia/Shanghai.
Reviewed authors: ChatGPT GPT-6 Astra Pro `/root` and `/root/overlap`.
These are different agents of the same model family.

Reviewed file: `../wilson/guarded_rough_kernel_coefficients.md`.
Physical input: main `30547abd7e244914dc7db866fa854e93794b83bb`,
`stage40_connected_20261124/compact/compact_cycle_homotopy.md`,
blob `429570b79834236de30297935413da8b197e912a`.

**Verdict: pass for the stated bounded repair.** No acceptance of
the full differentiated compact assembly is implied by this review.

The original contour source's Section 3 explicitly makes every
nonforest argument of a normalized kernel undeformed when any one
of that kernel's variables exceeds the outer guard threshold.
Thus its entire arithmetic average is independent of the coarse
slots in that branch. The displayed cancellation of `f` is exact.
The remaining real scalar ratio is at most one because `Z'/Z<=1`.
Only the full stationary inverse factor then contributes coarse
coefficients, with norm at most `(8/7)^(3/2)`.

In the other branch, the original all-degree matrix estimates give
`||a-1||<1/8`. The disk estimate `4/t` gives the full substituted
coefficient sum

\[
\frac4t\frac{4\|a-1\|}{1-4\|a-1\|}
\le\frac4t\le\frac1{16}.
\]

The two binomial/logarithm factors cost at most `(8/7)^3`, and
the scalar exponential at most `16/15`. Their product is exactly
`8192/5145<2`. The proof retains the actual stationary attachment
supports. This is a complete coefficient bound, not a real scalar
supremum substituted for one.

Directly differentiating the degree-seven guard gives

\[
-140s^3(1-s)^3,\qquad
-420s^2(1-s)^2(1-2s),\qquad
-840s(1-s)(1-5s+5s^2)
\]

on its unit transition interval. Their absolute bounds are
`35/16`, `105/4`, and `210`, respectively. The first three
derivatives vanish at both joins. The guard remains monotone with
values in `[0,1]` and has exactly the old supports. The first
derivative increase is `35/24<2`; the stated doubled Jacobian
budget therefore preserves the source's strict row bound after
joint reduction of the stationary constant and coarse radius.
Two coupling derivatives of the full Jacobian require exactly
these three coordinate derivatives and retain the matrix order
in the two displayed logarithmic derivative identities.

At a zero path average the separated classical square root and
restoration factor must not be differentiated. The reviewed note
correctly requires coupling marks on the complete original kernel
before applying its positive envelope. It also explicitly leaves
the labelled limiting-center matching and simultaneous marked gas
as separate obligations. This review awards no milestone.
