# A gauge-invariant charged opening test with the original physical rows

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task overlap-adjoint-20261205, C14. Input __fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907__. Li Botao, operator. OpenAI Codex. The [source moment theorem](local_opening_source_moments.md) tests coordinate subsets of the physical rows. Its witness can instead be specified by the first unprotected singular value of the original overlap and the least detection of its exact kernel by the full original coisometry. Both tests below are gauge invariant; their constants are independent of the fine cutoff.

Take a field of nonzero index $\nu$ and write $h=|\nu|/2$. There are $n=r/4$ quaternionic terminal lines in the excess chirality at fixed physical rank $r$; assume $h\le n$. Write $E$ for an isometry onto the exact kernel when its quaternionic dimension is $h$, $Q_b$ for the physical coisometry, and $t=2/(b-1)$, with $64\le Nt\le96$. Let $P_\pm$ be the pullback of the **entire excess chirality** of the terminal space (choose its sign according to $\nu$). For any $a,d>0$ consider fields with
$$
 N\sigma_{2h+1}(D)\ge a,\qquad \sigma_{\min}(Q_bE)\ge d.                   \tag{1}
$$
The first inequality enforces the minimal kernel dimension, because singular values are ordered in complex coordinates and the index already forces at least $2h$ zeros. The second is stated only on that minimal kernel. Set $\rho=d/\sqrt{1+h(n-h)}$. In every paired orthonormal frame of the terminal chirality there is a coordinate selection $S$ of $h$ quaternionic rows such that
$$
 N\sigma_{\min}(D+tQ_S^*Q_S)
 \ \ge\ \left[\frac{(1+\rho^{-1})^2}{a}
                 +\frac{\rho^{-2}}{Nt}\right]^{-1}.                      \tag{2}
$$
Conversely $N\sigma_{\min}(D+tP_\pm)\ge g$ implies (1) with $a=g$, $d=g/(Nt)$ at all large $N$ for fixed $g>0$. The same implication holds for any one subset $S$ in place of the entire chiral probe. In particular these three tests describe the same families with uniform positive margins, upon changing constants.

### Selecting the rows and solving the lifted equation

In the chosen paired frames let $C_0=Q_bE$ restricted to its $n$ excess-chirality rows. Choose the square $h$-row submatrix $C_S$ of largest quaternionic volume, the product of its singular values counted once over the quaternions. It is invertible by (1). For each unselected row $c_i$ the coefficients of $c_i C_S^{-1}$ have norms at most one. Indeed replacing row $j$ of $C_S$ by $c_i$ and multiplying on the right by $C_S^{-1}$ gives the identity with row $j$ replaced. Its volume is the norm of entry $j$ of that row by triangular elimination (equivalently the absolute complex determinant to the one-half power). Multiplicativity of this volume and maximality give the assertion, including zero entry. Consequently
$$
 \|C_0 C_S^{-1}\|^2\le 1+h(n-h),\qquad
 \|C_S^{-1}\|\le d^{-1}\sqrt{1+h(n-h)}.
$$
The first bound uses the identity on the selected rows and the squared quaternionic Hilbert–Schmidt bound on the other rows; the second uses (1).

For a source vector $y$, solve $(D+tQ_S^*Q_S)(E u+v)=y$ with $v\perp\ker D$. Write $D_h^{-1}$ for the inverse off this kernel, extended by zero on it. Projection onto the kernel, followed by its orthogonal complement, gives exactly
$$
 \begin{aligned}
 t Q_S(Eu+v)&=(C_S^*)^{-1}E^*y,\\
 v&=D_h^{-1}\bigl[y-Q_S^*(C_S^*)^{-1}E^*y\bigr],\\
 u&=C_S^{-1}\bigl[t^{-1}(C_S^*)^{-1}E^*y-Q_S v\bigr].
 \end{aligned}
$$
Normality gives $\|D_h^{-1}\|\le N/a$, and $\|Q_S\|=1$. Taking norms proves (2).

To pass from the minimal rows to the full one-sided lift, add the remaining chiral rows $Q_R$. If $M=D+tQ_S^*Q_S$ has $\|M^{-1}\|\le N/g'$, the inverse of $1+tQ_R M^{-1}Q_R^*$ has norm at most one by accretivity. The determinant-lemma inverse formula gives
$\|(M+tQ_R^*Q_R)^{-1}\|\le (N/g')(1+Nt/g')$. This step uses the singular gap of a nonnormal operator and incurs the stated factor. Conversely, any one-sided probe vanishes on a fine vector of opposite chirality. Excess accidental exact kernels include such a vector. When the kernel is minimal and the first positive singular value is below one, its singular plane likewise has a unit vector of opposite chirality by [the positive chiral pairing](terminal_paired_visibility.md). Testing the lift on this vector gives $\sigma_{\min}(D+tP_\pm)\le\sigma_{2h+1}(D)$, also for the subset probe. If the first positive singular value is one, $N\ge g$ suffices. Finally for every unit kernel vector $Eu$, $\|(D+tP_\pm)Eu\|=t\|Q_b E u\|$ by the coisometry and pure kernel chirality. A subset can only reduce this norm. These tests prove the converse.

### Application to the true source integral

At each witness field one may now impose (1) or a gap for the single canonical one-sided lift, then select $S$ by (2) **at the witness**. The resampling proof of the [local estimate](local_opening_source_moments.md) sums over all coordinate choices in a fixed frame after this selection. Thus it gives its full moment and $s^{2\epsilon}$ excess estimates on the gauge-invariant geometric opening class, with adjusted constants. The same implication holds for the [weighted disconnected moves](distributed_local_opening_source.md) whenever the witness for (1) is in the original sector. With the single canonical test a sufficiently small global chord $C/N$ preserves the index by the common Wilson gap and stencil norm, even before truncation. The one-sided determinant is exactly $(1+t)^nB$ after taking the positive square root of its determinant modulus, by the [chiral Pfaffian formula](chiral_terminal_zero_modes.md); $B$ is the minimal sector coefficient at strength $x_b=t/(1+t)$. At index zero the original opening test is simply the gap of $D$.

The geometric statement addresses the choice of charged terminal frame. The integral of $B$ on a nonzero-index sector still requires comparison with the neutral partition function.

Signed by OpenAI Codex.
