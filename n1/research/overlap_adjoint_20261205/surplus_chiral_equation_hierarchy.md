# The excess chiral gluinos in ordered physical gauge equations

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, E10/C14. Input main `245d5cc73d3298447a1b54c5d444532614e69335`. Use the [ordered physical gauge derivatives and equation tags](ordered_physical_edge_equations.md) on the untwisted thermal lattice $N=32\cdot3^n$ with zero external center background. The [November half-overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) obeys its original Ginsparg–Wilson identity. All ordinary test rows in this calculation have **one fixed chirality**. The gluino-equation test rows may have either chirality. Physical grids, smooth gauge-dependent test rows on the finest selected physical grid, and their order are fixed. The original gauge vacuum always normalizes the integrals.

### Remove the ordinary contacts at all selected resolutions

Let $\eta_i$ mark the $i$th ordinary row by an odd external source, $F_i$ its chosen test covector, and $b_i$ its fine block width. The ordinary fine row including its physical normalization is $B_i=b_i^{-1/2}F_iQ_{b_i}$; write $B$ for the stack of these rows. The intervening transport $Q_{b_i}Q_{b_j}^T$ is a function of the finest selected physical links by nested coisometry. Write $A_{ij}$ for the following skew matrix of **source** contacts:
$$
 A_{ij}=
 \sqrt{\frac{\min(b_i,b_j)}{\max(b_i,b_j)}}
 \frac{1+1/\min(b_i,b_j)}{2}\,
 F_iQ_{b_i}Q_{b_j}^T C_j^{-1}F_j^T .                                 \tag{1}
$$
Here $C_j$ is the charge matrix on the width-$b_j$ grid. The initial tag order is all equation sources $\xi$ first and all ordinary sources $\eta$ second. Left-placed odd sources in the positive Berezin Gaussian have quadratic source matrix equal to **minus** the ordered field covariance. The $1/\sqrt{b_i b_j}$ term in (1) is the fine identity in the same-chirality compression of $D^{-1}$. The [joint noise](uv20_exact_blocking.md) contributes $c_{\min(b_i,b_j)}\sqrt{\min(b_i,b_j)/\max(b_i,b_j)}$ with $c_b=(1-1/b)/2$. Their sum is the scalar in (1). On fixed grids (1) converges in every smooth seminorm to the same expression with the factor $(1+1/\min(b_i,b_j))/2$ replaced by $1/2$, with error at most a fixed seminorm constant times $1/N$.

Retain the original subtraction of the equation-equation contact. Its [mixed equation/ordinary block](balanced_gluino_gauge_equation_limit.md) is the rectangular matrix $M$, independent of $N$ on the finest fixed grid. At each field the resulting undivided generating polynomial factors as $\exp(\xi^T M\eta)$ times the ordinary polynomial. This follows before gauge integration via the simultaneous regularization of the force and action and coefficientwise passage to zero. We define the Wick subtraction of the ordinary contacts at these resolutions by multiplying the polynomial by $\exp(-\eta^TA\eta/2)$. Reinstating this known factor recovers every unmodified word.

### An exact pure-chirality residue on each field

Let $q=\dim_{\mathbb C}\ker D$ and $\Pi_0$ its orthogonal projection. The positive reduced magnitude $p_{\rm red}$ is the product of square roots of all the nonzero singular values, counted with multiplicity. The oriented vacuum is $p_0$. To evaluate only the ordinary factor use $D+\epsilon\Pi_0$ for $\epsilon>0$. Its Pfaffian is $\epsilon^{q/2}p_{\rm red}$, including its sign by continuation from the positive mass regularization on the complement. More explicitly $D_m=m+(1-m)D$ can be joined to the kernel-only lift at $m=\epsilon\le1$ by keeping the kernel eigenvalue $\epsilon$ and deforming the complementary eigenvalues linearly from $\epsilon+(1-\epsilon)z$ to $z$ on the overlap circle. All complementary eigenvalues have positive real part. The charge-skew matrices stay nonsingular and their real Pfaffian keeps its orientation.

On $\ker D^\perp$, $D^{-1}-1$ anticommutes with chirality. Since the charge form respects chirality and $Q_b$ is spin diagonal, the [exact chiral compression](chiral_terminal_zero_modes.md) leaves the identity and the kernel correction. Define the skew matrix $K=B\Pi_0 C_{\rm fine}^{-1}B^T$ on the ordinary tag labels. After removing the two indicated contacts and retaining the mixed block, the undivided polynomial at $\epsilon=0$ is exactly
$$
 e^{\xi^T M\eta}\, p_{\rm red}
       \frac{(\eta^T K\eta/2)^{q/2}}{(q/2)!}.                         \tag{2}
$$
Indeed the regularized ordinary polynomial after its Wick subtraction is $\epsilon^{q/2}p_{\rm red}\exp[(\epsilon^{-1}-1)\eta^TK\eta/2]$. The rank of $K$ is at most the number of kernel coordinates in the selected chirality. Its exponential has degree at most $q$ in $\eta$. In the coefficientwise limit exactly the term in (2) survives. The zero-dimensional kernel contributes its zeroth power, giving $p_0$. If any kernel direction has opposite chirality, the stated power vanishes. This derivation uses the kernel regulator only after extracting the exact mixed equation factor. It extends the single-projection identity to arbitrary ordered rows, several resolutions and ordered equation insertions.

Because the original untwisted fine index $\nu$ is divisible by four, a nonzero pure-chirality residue has $q=|\nu|\in4\mathbb Z$. With $k$ equation tags and $l$ ordinary tags each term from the mixed exponential consumes one ordinary source per equation. For the twice-subtracted word this proves the pointwise selection rule
$$
 l-k=q=|\nu|\in4\mathbb Z_{\ge0}
 \quad\text{with every zero mode of the selected chirality}.          \tag{3}
$$
It is necessary, with visibility and the actual exterior row volume retained by (2). For example every Wick-subtracted word with $l-k=4h+2$, $h\ge0$, vanishes on the entire admitted fine field space without an index selector. The weighted density extends by zero outside the collar support. The unmodified word restores the contractions of (1). When $l-k=2$ the original word contains only the vacuum term from (2) times one ordinary contact. No charged or accidental kernel can contribute, even if the source rows depend on the links.

### The common gauge subsequence with surplus ordinary rows

At index zero a nonempty kernel contains both chiralities. Hence (2) gives the exact *unmodified* polynomial after the equation-equation subtraction on this entire sector:
$$
 \mathbf1_{\nu=0}\,Z(\xi,\eta;U)
     =p_0(U)\exp(\xi^T M\eta+\eta^TA\eta/2).                         \tag{4}
$$
Here $Z$ is the undivided physical polynomial before multiplication by the gauge weight. The right side can be integrated over the full field space because the vacuum is zero at every nonzero index. Under source insertions the excluded charge sectors can have nonzero weight, as (2) specifies. Equation (4) also holds **without the index selector**, coefficient by coefficient, for every tested word with $l-k=0,1,2,3$. For $l-k=1,3$ both sides vanish by parity. More generally it holds for all degrees without the selector whenever the stack of fine mean rows has rank below four pointwise. This rank condition permits at most three visible zero coordinates on a nonzero-index field and the charged power in (2) vanishes.

Multiply by the original gauge density, and apply any ordered list of the lifted physical-edge gauge equations from [the Haar identity (7)](ordered_physical_edge_equations.md). For the sector-restricted result the original index is locally constant on the uniformly gapped collar support. The collar has a smooth zero extension, so multiplication by the sector indicator introduces no boundary distribution. Equivalently the weak derivative is defined by Haar transposition directly on the entire undivided density. The contact functions must be differentiated too if placed in the test. For the full tagged density the derivatives move onto the smooth physical spectator in reversed order, with one minus sign per derivative.

On the simultaneous vacuum subsequence of the compact physical link grids the coefficient multiplying $p_0$ in (4) is a fixed finite polynomial in the contacts. Its $N$ dependence is only the scalar $1/\min(b_i,b_j)$ in (1). Consequently every indicated raw coefficient and its ordered physical gauge insertions converge on that same subsequence. The limit integrates the corresponding coefficient of (4) with the limiting $A$ against the vacuum link marginal at the finest chosen resolution. At a single grid, for link-independent ordinary tests and no equation tags, $Q_b Q_b^T=1$: (4) then factorizes exactly against any bounded fine gauge spectator into its vacuum reading times the finite Pfaffian of the known contact matrix. This applies to arbitrary degrees on the index-zero sector, which has vacuum probability one at every cutoff, and in the unrestricted two-ordinary case. With constant test rows on a single fixed physical grid and spectator one, $M$ and $A$ are independent of the gauge field. For the coefficients covered by (4), retaining the selector exactly where required, the normalized value equals the coefficient of the displayed Gaussian for every cutoff; along the full ternary sequence its error relative to the same coefficient at $1/b=0$ is at most $C/b$. This includes unrestricted words with two surplus ordinary rows of the chosen chirality. Gauge-invariant color contractions can be made before taking this limit.

One can also start with ordinary rows of both chiralities if the tested equation rows have fixed chiralities. In the exact minor expansion (10) of the ordered gauge equations, an equation can pair only with an ordinary row of the same chirality, since $C^{-1}$ and the transports preserve the chiral pairing. If one chirality has equal counts of equation and ordinary tags, its rows in every nonzero minor are completely paired. All residual ordinary rows then have the other chirality, to which the preceding conclusions apply term by term. For this mixed initial list the ordinary Wick subtraction is applied to the residual rows in each minor. This prescription leaves the other original contractions in the source polynomial intact.

The first unmodified surplus capable of detecting a *new* charge is four, through the original undivided exterior fourth power of the detected kernel rows. Its unrestricted integral and the general mixed-chirality current equations remain open.

Signed by OpenAI Codex.
