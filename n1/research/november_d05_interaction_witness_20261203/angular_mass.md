# A separated mass-score bound on the entire certified signed sea

For $\beta=4\log N$, $3\mid N$, $|m|\le1/2592$, $m\ge-b/\beta$ at any fixed $0<b<77/100$, the original AP one-adjoint-Majorana mass score in lattice units satisfies
$$
 0\le C_M(p)\le C_b\beta^{-1}\qquad(\min(p,N-p)>4\lceil\beta^{1/4}\rceil+2).
$$
Together with the complete-star spectral estimate this gives $|\operatorname{Cov}_m(S_x,J_y)|\le C_b\beta^{-3/2-1/192}\log\beta$ at fixed physical temporal gaps, for the original 24-leaf adjoint star and local scalar gluino mass bilinear. The same estimate holds for separately normalized nonnegative spatial and temporal smears with this separation. Here the $1/192$ can be replaced by half any certified improvement in the exponent $1/96$ of the preceding $\beta^2 C_S$ bound. Physical powers of lattice spacing and scheme mixing remain open.

Use the pinned [all-period angular clipping proof, including the proof of Eq. (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/all_period_clipped_normalization.md) and the [angular-window one-face moment in the proof before Eq. (2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/072ca694f1453f0c7ffad646e29ef974d94dbd35/n1/research/openai_november_reproduction_20261201/majorana_elimination/separated_center_ward_covariance.md) within their common angular window. Call $v$ the number of angularly marked sites and $W_U=\operatorname{Re}D_U(0)$ the covariant Wilson half-Laplacian. On $v=0$ the pinned result gives positive Pfaffian orientation and $\operatorname{Re}D_U(m)\ge(77/100-b)I/\beta$. Also $\operatorname{Re}D_U(m)=W_U+m\ge W_U-bI/\beta$. Taking a convex combination with weight $\theta_b=(77/100-b)/(2\cdot77/100)$ on the latter inequality gives $\operatorname{Re}D_U(m)\ge\theta_bW_U+\eta_b I/\beta$ for $\eta_b=(77/100-b)/2$. At $v>0$, every original cofactor of fixed degree $2j$ for unit source rows is bounded in magnitude by $p_{\rm aux}(C_b\beta)^j e^{C_bdv}$, and the positive auxiliary law has $E_{\rm aux}[\mathbf1_{\{v>0\}}e^{C_bdv}]\le C_b e^{-c_b\beta^2}$, with $Z_{\rm aux}/Z=1+O_b(e^{-c_b\beta^2})$. These facts apply to each of the finitely many components of a local mass score and a product of two scores. The original absolute law has $E_{\rm abs} e^{c\beta(1-\operatorname{tr}_2 U_P/2)}\le C_b$ on every face and $Z_{\rm abs}/Z\le C_b$.

For any test vectors $a,z$, on $v=0$ the dual estimate is
$$
 |\langle a,D_U(m)^{-1} z\rangle|\le C_b L(a)L(z),\qquad
 L(a)=\|a\|_{4/3}+\sqrt{\beta/N^4}\|a\|_1 .
$$
Indeed $\|\nabla |h|\|_2^2\le2\langle h,W_U h\rangle$, and the mean-zero periodic four-dimensional Sobolev inequality gives $\||h|-\overline{|h|}\|_4\le C\|\nabla |h|\|_2$. This uses unnormalized counting measures with a constant independent of period, by multilinear interpolation on unit cubes and continuum rescaling. The mean is bounded by $N^{-2}\|h\|_2$. Therefore $|\langle a,h\rangle|\le C_b L(a)\sqrt{\operatorname{Re}\langle h,D_U(m)h\rangle}$. Apply this twice with $h=D_U(m)^{-1}z$. All inverse computations below occur on $v=0$.

Use the infinite-lattice free Wilson Green matrix $G_*$ at the reference mass $m_*=\max(m,0)$. It solves the point-source equation and has $|G_*(z)|\le C(1+|z|)^{-3}$ uniformly in the cap. Its symbol is the inverse of $m_*+\sum(1-\cos k_\mu)+i\sum\gamma_\mu\sin k_\mu$; near $k=0$ derivatives of order $l$ are bounded by $C_l |k|^{-1-l}$ by Clifford squaring. A smooth dyadic band of radius $h$ contributes at most $C h^3(1+h|z|)^{-5}$ by integration by parts. Sum these bands and the smooth region off zero. This also establishes the distributional inverse at $m_*=0$.

Fix $R=\lceil\beta^{1/4}\rceil$. At each source choose an ordered tree gauge on its nonwrapping radius-$(2R+1)$ box, moving any AP seam away by a local sign change. For two separated centers use disjoint charts. A local edge at distance $d$ from its center equals a product of at most $C(1+d)$ conjugated plaquettes, by moving its added unit step past the later coordinate runs. For the adjoint color difference $A_e=\mathrm{Ad}U_e-I$, telescoping and the angular one-face moment give
$$
 \|\|A_e\|\|_{L^4({\rm abs})}\le C_b(1+d)\beta^{-1/2},\qquad
 \|\mathrm{tr}_3 A_e\|_{L^2({\rm abs})}\le C_b(1+d)^2/\beta .
$$
The second bound uses $\mathrm{tr}_3 A_e=-\|A_e\|_F^2/2$. Rows with opposite orientation obey the same estimates.

For a basis source column $e$ at $y$, let $u_R,v_R$ be $G_*^\dagger e,G_* e$ multiplied by a real cutoff equal to one on $|z-y|\le R$, zero on $|z-y|>2R$, with successive differences $O(1/R)$. Define $b_R=e-D_U(m)v_R$ and $b_L=e-D_U(m)^\dagger u_R$. The free cutoff commutator has size $O(R^{-4})$ in the annulus and vanishes elsewhere. The gauge perturbation has pointwise $L^4$ size at most $C_b\beta^{-1/2}(1+d)^{-2}$. The mismatch $m-m_*$ multiplies the cut free column and is at most $b/\beta$. By summation over four-dimensional shells and Minkowski,
$$
 \|L(b_R)\|_{L^4({\rm abs})},\ \|L(b_L)\|_{L^4({\rm abs})}
 \le C_b\left[
 R^{-1}+R/\sqrt\beta+\beta^{-1}(\log(2+R))^{3/4}
 +\sqrt{\beta/N^4}\,(1+R^2/\sqrt\beta+R/\beta)\right]
 \le C_b\beta^{-1/4}.
$$
For example $\|(1+d)^{-2}\mathbf1_{\{d\le2R\}}\|_{4/3}=O(R)$; its 1-norm is $O(R^2)$. The analogous norms of $(1+d)^{-3}$ are $O((\log(2+R))^{3/4})$ and $O(R)$. The cutoff commutator costs $O(R^{-1})$ and $O(1)$.

Write $G_U=D_U(m)^{-1}$ on the good event only. The exact parametrix identity is
$$
 \langle e,G_Ue\rangle
 =\langle e,v_R\rangle+\langle u_R,e\rangle-\langle u_R,D_U(m)v_R\rangle
  +\langle b_L,G_Ub_R\rangle .
$$
Let $\bar j=\frac12\operatorname{Tr}G_*(0)$, a real uniformly bounded deterministic constant. Summing the identity over spin and color gives
$$
 \|\mathbf1_{\{v=0\}}(j_U(y)-\bar j)\|_{L^2({\rm abs})}\le C_b\beta^{-1/2},
 \qquad j_U(y)=\tfrac12\operatorname{Tr}G_{U,yy}.
$$
Indeed the residual-residual contribution is bounded by $C_b L(b_L)L(b_R)$. The two explicit free terms plus the principal free matrix element leave an $O(R^{-3})$ boundary error, since $u_R$ has size $O(R^{-3})$ on the cutoff annulus. In the first-order hopping error both reference columns are color-diagonal, so only $\mathrm{tr}_3 A_e$ occurs. Its $L^2$ contribution is at most $C_b\beta^{-1}\sum_{d\le2R}(1+d)^3(1+d)^{-6}(1+d)^2=O_b(\beta^{-1}\log(2+R))$. The mismatch in bare mass costs $O(1/\beta)$ by square summability of the free columns. Between two centers with $\min(p,N-p)>4R+2$ the three explicit local terms of the polarized identity vanish by support disjointness. Hence also $\|\mathbf1_{\{v=0\}}\|G_{U,xy}\|\|_2\le C_b\beta^{-1/2}$.

At separated sites, on $v=0$, the exact shifted two-mass cofactor divided by the original Pfaffian is
$$
 (j_U(x)-\bar j)(j_U(y)-\bar j)-\tfrac12\operatorname{Tr}(G_{U,xy}G_{U,yx}).
$$
Its contribution to the normalized physical pairing is $O_b(\beta^{-1})$ by the preceding bounds. On $v>0$ keep the entire shifted two-mass polynomial undivided. It is a sum of boundedly many degree-zero, degree-two and degree-four unit-row cofactors with bounded coefficients, so its normalized absolute contribution is $O_b(\beta^2e^{-c_b\beta^2})$ by the cited source clipping proof. The centered mass autocorrelation equals the shifted pairing minus $(EJ-\bar j)^2$, which gives its upper bound; its nonnegativity follows from the positive thermal transfer.

Finally set $M'=X_y-E X_y$, $B'=B-E S_x\,T^2$. The full ordered trace for the mixed covariance at center distance $p$ is $Z^{-1}\mathrm{Tr}(B'T^{p-1}M'T^{N-p-1})$. Pair the Hilbert-Schmidt operators $T^{(p-2)/2}B'T^{(N-p-2)/2}$ and $T^{p/2}M'T^{(N-p)/2}$. Their squared norms divided by $Z$ are the positive star and mass autocorrelations at lag $p$, respectively. This gives the claimed mixed bound without discarding any temporal leaves or replacing the physical measure by its absolute counterpart.
