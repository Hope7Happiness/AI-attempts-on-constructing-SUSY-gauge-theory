# A uniform terminal estimate after Haar integration of the thermal holonomy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14 and C18. Li Botao, operator. OpenAI Codex GPT-6, proof. Use the [fluctuating-layer estimates (1)–(4)](overlap_site_layers_dec19.md) at **019d3a088713c3258d5d821028d4d5e470760f7c** for the original $N=32b$, $b=3^j\ge3$, and the [smooth fundamental plaquette weight](gauge_weight.md). Denote the product of this weight with link Haar measure by $d\mu_\beta$. Denote the massless physical vacuum density by $p$ and the actual terminal top density by $T_b$.

## 1. Restriction in the link integral

Fix a spatial spanning tree on the slice at zero and all temporal bonds except those from $N-1$ to zero. These links form a spanning tree of the full lattice. Transport along it to set them to identity. For gauge-invariant integrands this simply deletes their normalized Haar integrals. Indeed at fixed tree links all other links change by left and right multiplication by fixed group elements, and the resulting integrand is independent of the former tree links.

At a chosen spatial root $x_0$ take $R=V_{x_0}$, where $V_x$ are the remaining temporal bonds. Write $V_x=Y_xR$ with $Y_{x_0}=1$. Haar invariance gives the exact reference factor
$$
        dR\prod_{\substack{x\ne x_0\\\mathrm{spatial\ sites}}}dY_x
$$
times the product over the remaining spatial links. In these coordinates take $X_e$ to be the principal logarithms of all spatial links and of $Y_x$ on the seam, zero on fixed temporal links. Use $e_j,h_j$ from the layer calculation, with all fixed links contributing zero. In particular these norms are invariant under the remaining common frame change. Choose $0<\eta<1/4$, $0<H_*<\infty$ and small fixed $c>0$. Restrict to the open set $\mathcal A$ given by
$$
       \sum_{j\ {\rm times}}e_j<c,\qquad
       \sum_{\substack{j\ {\rm times}\\\min(j,N-1-j)<\eta N}}h_j<H_* .
$$
Require the logarithms used here to exist in the principal chart. This gives a gauge-invariant restriction of positive Haar measure at every cutoff. It includes all common holonomies. All faces are strictly inside the positivity set for small $c$, since at zero logarithms they are identity for every $R$.

For fixed $B<\infty$, all sufficiently large $N$ and $0\le\beta\le BN^2$,
$$
 \int_{\mathcal A} F T_b\,d\mu_\beta
          \le C\int_{\mathcal A} F p\,d\mu_\beta .                    \tag{1}
$$
Here $F$ may be any bounded nonnegative measurable function of the sequences $(e_j,h_j)$, and $C$ depends only on $B,\eta,H_*$ and the fixed terminal resolution. The argument works for any nonnegative gauge-invariant multiplier preserved by the rotations below. It does not divide by the vacuum on singular histories.

## 2. A volume preserving change of the output angle

Among integer times satisfying $\eta N/4\le N-1-\ell\le\eta N/2$, select the first minimizing $h_\ell+h_{\ell+1}$. Since each of the near times occurs at most twice in these pairs and there are at least $\eta N/8$ pairs for large $N$,
$$
                     h_\ell+h_{\ell+1}\le 16H_*/(\eta N).
$$
For each $S\in SU(2)$ conjugate the spatial links at $\ell+1,\ldots,N-1$ and each $Y_x$ by $S$, and put $R'=S R$. This sends $V_x$ to $S V_x$. Write $X'$ for the resulting logarithms. The sequences and the selected $\ell$ are unchanged. On each piece with a given $\ell$ the inverse uses $S^{-1}$, and the map preserves reference Haar measure. No fixed spatial tree bond changes.

The plaquette factors are unchanged except on the temporal step based at $\ell$. In fact the transformation agrees with a change of frames by $S$ on the final slices except for the temporal links of this one step, which are kept equal to identity. With $W_\beta$ as in the gauge weight, on a small fixed ball
$$
 0\le\log W_\beta(1)-\log W_\beta(U)
      \le C(1+\beta)\|1-U\|^2 .
$$
Use Cauchy–Schwarz for the autocorrelation at identity, smoothness and inversion symmetry of its positive germ, and $2-\operatorname{Tr}U=\|1-U\|^2$ for the Wilson factor. At the exceptional step the norm of either face minus identity is at most the sum of the two incident spatial logarithm norms. Thus with $w_\beta$ the entire gauge density,
$$
 \left|\log\frac{w_\beta(R',X')}{w_\beta(R,X)}\right|
     \le C(1+\beta)(h_\ell^2+h_{\ell+1}^2)\le C_{\eta,B}H_*^2 .     \tag{2}
$$
This bound requires no extra estimate of the gauge energy at the original seam.

## 3. Vacuum comparison between the two reference histories

First replace both common holonomies by identity, keeping $X'$ and $X$ respectively. Then
$$
 \left|\log\frac{p(D_1(X'))}{p(D_1(X))}\right|\le C.                 \tag{3}
$$
To prove this, use the convergent trace expansion of [layers §2](overlap_site_layers_dec19.md) on the thermal identity reference. The free propagators are identical in the two expansions and scalar in color. Each changed local Wilson matrix is a constant color conjugate of its old value, including the seam change with $R$ set to identity. Thus every one-visit trace is unchanged. At degree $k\ge2$ terms without changed visits cancel. Terms with at least two near visits cost at most $C^k k^2 H_*^2 c^{k-2}$ in absolute sum, using the two Hilbert–Schmidt bounds. With just one near visit, that visit is changed and lies on the final $\eta N/2$ slices, while the remaining times are far. Either neighboring propagator therefore has time ends separated in cyclic distance by at least $\eta N/3$ for sufficiently large $N$, including the possible one-step endpoint shifts. Its trace norm is bounded by [flat (3)](overlap_site_twist_dec19.md). The remaining factors in operator norm give a total at most $C_\eta k C^k c^k$. Summation and the Pfaffian exponent $1/2$ prove (3).

Choose a fixed open ball $\mathcal B$ of positive Haar measure about identity so all eigenphases of $-\operatorname{Ad}R'$ have principal magnitude at least $\pi/2$ there. For $R'\in\mathcal B$ the original flat inverse without the twelve replacements still has uniformly bounded time blocks. Indeed on each restored mode the inverse norm is at most $CN$ and the time Fourier factor is $1/N$. The proof of [layers (3)](overlap_site_layers_dec19.md) hence gives inverse norm at most $CN$ for $D_{R'}(X')$, decreasing $c$ once. Its difference from $D_{R'}^\#+E_{R'}$ at $X'$ has rank at most twelve and norm at most $C/N$. Apply the determinant lemma in the direction starting at the physical inverse, then layers (4) and flat (1), to obtain
$$
 p(D_{R'}(X'))\ge C^{-1}p(D_1(X')) .
$$
Combining this with (3) and layers (2) gives
$$
              T_b(R,X)\le C\,p(D_{S R}(X'))\qquad(SR\in\mathcal B).
$$

## 4. The integrated estimate

Multiply by $F w_\beta(R,X)$ and the indicator of $SR\in\mathcal B$, then integrate in normalized $S$ and in the tree coordinates on $\mathcal A$. The left hand side is the left hand side of (1) times the Haar measure of $\mathcal B$. On the right use (2), change variables for each $S$ and remove the indicator by positivity. This proves (1). The right hand side for $F=1$ is strictly positive by the same ball argument.

For each original terminal coefficient $I_J$, [the pointwise source bound](terminal_normalization_equivalence.md) gives, with $Z_0=\int p\,d\mu_\beta$ and $r=12\cdot32^4$,
$$
 \frac1{Z_0}\int_{\mathcal A}|I_J|\,d\mu_\beta
 \le \frac{2^r3^{r/2}C}{Z_0}\int_{\mathcal A}p\,d\mu_\beta
 \le 2^r3^{r/2}C .
$$
All physical rows, including the blocking contacts, are present. The estimate leaves $\mathcal A^c$ uncontrolled. No lower bound on the cutoff-dependent probability of $\mathcal A$ is used or inferred.

Signed by OpenAI Codex GPT-6.
