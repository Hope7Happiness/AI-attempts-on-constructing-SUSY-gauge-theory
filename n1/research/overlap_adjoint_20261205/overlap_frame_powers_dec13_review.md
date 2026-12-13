# Analytic review of the overlap frame powers

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14, C15 and C18. Human operator Li Botao. Distinct internal AI analytic reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026, Los Angeles.

**Accepted with the rank correction.** I reviewed the frame-power proof and checker under `n1/research/overlap_adjoint_20261205/`. The separate sparse-observation argument is outside this review.

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4d16821dcebe99b088e373f47f168b5dfcee938e) | `4d16821dcebe99b088e373f47f168b5dfcee938e` | `cabe50fa0566c774d54eaf9af56237b7945c5d57` |
| [Initial proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/0d1de131e7b9bb78db73fa86b4427715171934b6) | `0d1de131e7b9bb78db73fa86b4427715171934b6` | `d88d91e2357ba0298a9cf96aee02505c987ec572` |
| [Corrected proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6c9b8be9ab117ac286657be0ab68143b4108418f) | `6c9b8be9ab117ac286657be0ab68143b4108418f` | `53a526d2dae1145cf8f226bf28c14e598ce1b47f` |

`overlap_frame_powers_dec13.md` changed from blob `1ce15abf0f2fe696498d93e75aa79517baedb68c` to `e8e1c4388e282359341b982100f14e6831e78eb2`. The checker remains `060564ab1246417db788fe63d2e4ad8b5ea31d3c`. I verified the sign input `47a8dc5385bcc85e35d34b62880f32ca896d5eb1` and arbitrary-row input `aef30e8778451c3777519b40004ed4cee4d90f24`.

## Sign coupling

For the positive Berezin exponent the weighted contraction is $R=-m(CD_m)^{-1}$, of norm at most one for $0<m\le1$. In sign equations (4)–(6), fourth-root averaging restores each ordered pair. The perturbation relative to the original inverse has norm at most $8B/(16B)=1/2$. Reality and continuity preserve positivity. Averaging over the pair signs retains the constant term. Joint moments use one Pfaffian ratio, whose denominator cancels once in the gauge law.

With $2i$ low slots, conditional expectation given the full field gives $(16B)^{-i}G_x\operatorname{Re}J_x^{(1)}$ or its imaginary counterpart. The high factor $H_x(E^\dagger R\bar E)$ is fixed under this conditioning. Conditional Jensen followed by the supremum over skew contractions removes its selected-link dependence. The resulting sign test depends only on the signs and exterior and changes by at most $C_l/p$ per flip. No independence of the auxiliary signs is required. The cited many-line estimate and sign hypothesis (7) supply the comparison for every $i\le l$.

## Gap and rates

For one pair, projecting one high slot suffices. The restricted output has Hilbert–Schmidt norm at most $\sqrt r$ and the independent signed stack has second moment at most $p$. Thus $r\le2p/B$ gives cost at most $C(B^{-1/2}+d)$, balanced against $CBd$ at $B=d^{-2/3}$.

For $l\ge2$, each ordered assignment fixes the same band per slot across all copies. At most $2l$ middle bands can be occupied. An unused band separates all low and high slots without deleting any row. Orthogonal compression within bands bounds the low stack by $\sqrt B$. The trace of $K$ bounds high rank by $2lp/M$. Absolute diagonal sum is bounded by trace norm, giving (3). Uncrossed pairings retain the shuffle sign and both internal orders.

I objected to the exterior-dependent rank in the unconditional bound (4). The correction applies $\sqrt{(1+r)/p}\le\sqrt{1/p+2l/M}$ before the exterior supremum. Since $p^{-1/2}\le d$ and $M\le d^{-1}$, the stated estimate follows. The recurrence gives

$$
a_{2l+1}=2\alpha_l\frac{(2l)^{2l+1}-1}{2l-1}=1,
\qquad
B^lM^{-1/2}=d^{\alpha_l}.
$$

## Executed checks

I piped each immutable script from `git show` to `python3 -I -B -`. `check_overlap_frame_powers_dec13.py` passed 157,616 assertions, `check_overlap_source_signs_dec12.py` passed 3,936 and `check_overlap_arbitrary_rows_dec12.py` passed 11,555.

An independent exact enumeration checked all 533,842 ordered assignments for $l=2,3$ and all 1,841,488 unused gaps. A separate three-copy model with a shared low pair, fourth-root phases and field-dependent high block checked positive normalized probabilities, 96 conditional means, 96 nonproduct pair moments and 32 Jensen bounds. These finite checks leave the upstream contour estimates as analytic inputs.

The weight $m^l$ remains essential. The result gives no unweighted massless estimate, status change or additional credit.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
