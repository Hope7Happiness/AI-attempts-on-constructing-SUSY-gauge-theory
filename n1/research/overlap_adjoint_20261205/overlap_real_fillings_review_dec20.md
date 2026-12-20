# Independent technical review of overlap real fillings

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `a199646cba5f84b744437ed8f5e8f5ad5f4f6ab8`
Proof blob: `3d5bb195fb606c4637505ae55b9c0adeb7c675cd`
Checker blob: `f33cb6b981cf6bd505b1f6ee0499804e0f0eb233`
Date: 20 December 2026 UTC

## Exact replay

```text
git show a199646cba5f84b744437ed8f5e8f5ad5f4f6ab8:n1/research/overlap_adjoint_20261205/check_overlap_real_fillings_dec20.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
PASS 24406 {'inverse': 1, 'bilinear orthogonal': 2,
 'degree': 18, 'Haar': 1, 'clearing': 23839,
 'degree total': 12, 'contour': 1, 'ratio': 12,
 'massless kernel': 1, 'sign': 24, 'pole': 24,
 'frozen error': 6, 'zeros included': 3, 'Schur': 72,
 'compression': 72, 'order matters': 6, 'comparison': 48,
 'slots': 240, 'external root': 24}
```

## Frozen error and complex continuation

The contour separation is numerically consistent: the original real spectrum lies in $|h|\in[1/\sqrt2,7]$, the perturbation bound is $6/13$, and the rectangle margin $1/\sqrt2-1/8$ exceeds $6/13$. The same resolvent contours therefore continue the two spectral groups for the complex target and nearby real trials.

Freezing

$$
E=D_m(Z)-D_{m,L}(Z),\qquad A(Y')=D_{m,L}(Y')+E
$$

at the target is the correct device. The difference of the two sign errors is represented by a resolvent difference, whose rank is bounded by the changed-link stencil rank $24k$. Multiplying the scalar rational-sign error by this rank bound gives

$$
\|A(Y')-D_m(Y')\|_1\le Ck\rho^L,
$$

without paying the full volume. At $Z$, the frozen construction gives exact equality $A(Z)=D_m(Z)$.

For real trials, $D_v$ is invertible even at $m=0$, with $v\ge e^{-t}$. The contraction $\|D_mD_v^{-1}\|\le1$ and $\|D_v^{-1}\|\le e^t$ yield the exterior-product factor $e^{Ck+rt/2}p_v(Y')$. This is valid for every $0\le r\le12V$ in the written argument, including the empty-column case.

## Haar chart and per-link powers

The stereographic chart

$$
U'_e=\frac{(1-|y_e|^2)1+2\mathrm{i}y_e^i\sigma_i}{1+|y_e|^2}U_e
$$

has normalized Haar density $4/[\pi^2(1+|y_e|^2)^3]$; the checker verifies the Jacobian identity. The forward and reverse link numerators have degree at most four and denominator $g_e^2$. With at most $24L$ rows involving one link, clearing by $g_e^{48L}$ gives degree

$$
4j'+2(48L-2j')=96L
$$

in each scalar coordinate, including the auxiliary determinant $B$. The checker verifies this identity over all tested row counts and the total $3k$-coordinate degree.

The interval centers and widths are chosen so that the real box stays in the $1/55$ collar, preserves positive face margins up to a factor two, and has Haar volume bounded below by a product of $c'a_e^3$. The polynomial one-variable inequality then costs $\exp[C L(1+\log(1/a_e))]$ per coordinate. The denominator $B$ is paid once through the relative determinant estimate, rather than separately at full volume. Its nonvanishing follows from the imaginary-pole resolvent bound, and the checker verifies the stated chart and external-root inequalities.

## Singular ranks and limits of the finite check

The proof’s singular-rank handling is correct at the formal level: the exterior norm is indexed by every $0\le r\le12V$, the product of the first $12V-r$ singular values is bounded, missing inverse square roots cost at most $e^{rt/2}$, and zero columns use the empty determinant. The target compression may vanish; the polynomial averaging argument then needs no logarithm of the target value.

The checker tests a 2-by-2 model with ranks $r=0,1,2$ and a few mass/target choices. It does not independently certify the all-volume rank range, the $24k$ stencil-rank bound for every overlap stencil, or the contour continuation in the full $12V$ matrix. Those remain analytic consequences of the cited local-fillings and comparison inputs.

## Scope and unresolved conversion

The resulting inequality is a fixed-exterior real-Haar comparison with a complex target and an explicit logarithmic cost in $t$, inverse margins, $\beta$, and moved-link count. It does not itself convert the real trial integral to the original overlap vacuum at $m=0$; the proof explicitly leaves that conversion for a separate step. It also does not establish any interacting continuum or physical source normalization claim beyond the stated finite-spacing comparison.

## Finding

`PASS 24406`. The frozen-error construction, contour/complex continuation, Haar normalization, per-link polynomial powers, denominator control, singular-rank bookkeeping, and finite signs are internally consistent. The finite checker is a small-matrix certificate and does not prove the all-volume analytic rank and contour estimates. The zero-input-mass conversion from the real comparison integral to the original vacuum remains explicitly open, as do any broader continuum or route-completion claims. No concrete finite algebraic or normalization defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
