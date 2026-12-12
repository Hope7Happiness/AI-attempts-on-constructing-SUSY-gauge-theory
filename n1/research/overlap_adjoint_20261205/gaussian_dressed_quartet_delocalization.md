# Delocalization of the actual Gaussian-dressed quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. On the [retuned Gaussian thermal seed](gaussian_neutral_subphysical_pole.md), vary every unfrozen link by fundamental chord at most $2c/N$ for sufficiently small fixed $c$. For every unit vector $w$ in the actual four-dimensional low spectral subspace at every such field,
$$
 \max_x |w(x)|\le C/\sqrt V,\qquad V=N^4.                               \tag{1}
$$
The site norm is the spin-color Hilbert norm. This includes the exact root, arbitrary noise within the stated balls, each frozen spanning tree, and their site-gauge transforms.

### An elliptic estimate with the actual free half-overlap

Use normalized counting measure for lattice $L^p$ norms and let $\nabla_\mu$ be the forward one-step difference. Lift the thermal spinor to the periodic grid with temporal period $2N$ by antiperiodic extension. Links repeat with temporal period $N$. Both the Wilson stencil and its sign preserve that antiperiodic subspace by functional calculus. Norms with normalized counting measure agree in the lift.

For the free operator at dimensionless momentum $k$ let $w(k)=\sum_{\mu\;\mathrm{axes}}(1-\cos k_\mu)-1$, $s_\mu=\sin k_\mu$ and $h=(w(k)^2+|s|^2)^{1/2}$. Write $D_f(k)=[1+(w(k)+i\gamma^\mu s_\mu)/h]/2$ and $G_f=2N\,\mathrm{chir}\,D_f$. For $k\ne0$ modulo $2\pi$ its inverse symbol in the following direction multiplier is explicit:
$$
 (e^{ik_\mu}-1)(2\,\mathrm{chir}\,D_f(k))^{-1}
 =\tfrac12(e^{ik_\mu}-1)
        \left(1-\frac{i\gamma^\nu s_\nu}{h+w(k)}\right)\mathrm{chir}.
$$
Here $h\ge1$ by the free Wilson identity. Near zero $h+w(k)=|s|^2/(h-w(k))$ with $h-w(k)$ smooth and bounded away from zero, while $|s|^2\ge c'|k|^2$. At each remaining sine corner $w(k)>0$. Thus derivatives of the inverse bracket of order $j$ are bounded by $C_j|k|^{-1-j}$ near zero, by the quotient rule. Multiplication by $e^{ik_\mu}-1$ gives derivative bounds $C_j|k|^{-j}$ for the full symbol, including $j=0$. Elsewhere it is smooth on the Brillouin torus.

Cut the symbol off smoothly to zero on $|k|<\pi/(4N)$ and to its original value for $|k|\ge\pi/(2N)$. Its derivative bounds through order five are uniform in $N$, by the same bounds on the cutoff annulus. The discrete multiplier theorem on $\ell^p(\mathbb Z^4)$ therefore gives a uniform operator bound for each $1<p<\infty$, applied entrywise in fixed spin-color dimension. The theorem uses five derivatives in four dimensions and its Calderón–Zygmund constants depend only on those bounds and $p$. [Amri and Kerfaf, Theorem 2.8](https://arxiv.org/pdf/1901.02924#page=6)

For precision this bound transfers to each finite periodic grid as follows. At fixed $N$ the cutoff symbol is smooth, so its Fourier coefficients are absolutely summable. Truncate the convolution kernel to finite support, at a cost in $\ell^p$ operator norm at most its $\ell^1$ tail. Repeat a periodic input across a rectangle of many whole periods, extending by zero outside. Away from the fixed-width boundary of the rectangle the finite convolution agrees with its periodic action. Apply the infinite-grid bound, divide the $p$th powers by the number of copies, and send all side lengths to infinity. Then remove the kernel truncation, whose periodic norm error is bounded by the same tail. This gives the uniform bound on the finite multiplier evaluated at its Fourier grid. All the thermal input frequencies have $|k|\ge\pi/N$ and hence keep the exact symbol. It follows that
$$
 \sum_{\mu\;\mathrm{axes}}\|N\nabla_\mu f\|_p
 \le C_p\|G_f f\|_p                                                   \tag{2}
$$
for every thermal input, including arbitrarily high frequencies.

### Row cancellation on the retuned, noisy fields

Let $F$ consist only of the fast links $\exp(X_\mu/\sqrt\beta)$ in the global trivialization, repeated with their inversion-cell period $L\mid N$. In this paragraph $X_\mu$ are the deterministic cell logarithms, of maximum norm $A$. Let $G_F$ be the corresponding scaled Hermitian half-overlap. The [zero-Bloch cell construction](gaussian_local_charge_four_vacuum.md) gives a periodic site matrix $B_N$ obeying $\|B_N-1\|_\infty\le C\epsilon_N$, $\epsilon_N=L^3 A/\sqrt\beta+N^{-1}$. For every constant column $v$, $G_F(B_Nv)=0$ on the periodic doubled grid: the repeated cell has exactly the same zero-Bloch action on these cell-periodic vectors. Also $G_f v=0$ on that periodic grid. Thus $G_FB_N-B_NG_f$ has zero row sum at every site. Constant columns are used only in the lifted periodic identity.

The Wilson contour gives site-kernel bounds $C N\epsilon_N e^{-a d(x,y)}$ for this last difference, where $d$ is graph distance on the doubled torus. Indeed the difference between the frozen and free Wilson stencils is bounded in each hopping block by $CA/\sqrt\beta$. Insert it between two exponentially localized resolvents and sum sites, reducing the fixed decay exponent if needed. The terms involving $B_N-1$ multiply exponentially localized unscaled overlaps on the left or right. Multiplication by $2N\,\mathrm{chir}$ preserves the asserted bound; the cell corrector commutes with chirality. Subtract $f(x)$ inside each row sum. For each periodic displacement, telescope the translations of $f$ along a shortest path and use the triangle inequality in $L^p$. The first distance moment of the kernel bound divided by $N\epsilon_N$ is uniform, giving
$$
 \|(G_F B_N-B_NG_f)f\|_p
 \le C\epsilon_N\sum_{\mu\;\mathrm{axes}}\|N\nabla_\mu f\|_p.
$$
Write $G$ for the actual scaled noisy dressed operator. Each of its links differs from the corresponding $F$ link by at most $C/N$: the retuned smooth connection ranges within the fixed bounded family in one global periodic trivialization, and any additional noise has chord at most $2c/N$. The same Wilson contour now bounds the kernel of $G-G_F$ by $C e^{-a d(x,y)}$. Both row and column sums of its absolute kernel are bounded, yielding $\|G-G_F\|_{p\to p}\le C$ for all $1\le p\le\infty$. Thus the full row-sum contribution after the smooth retuning and the arbitrary noise costs at most $C\|f\|_p$:
$$
 \|(G B_N-B_NG_f)f\|_p
 \le C\epsilon_N\sum_{\mu\;\mathrm{axes}}\|N\nabla_\mu f\|_p+C\|f\|_p.  \tag{3}
$$

Take an eigenvector $w$ of the actual Hermitian $G$ in the isolated low plane. Its eigenvalue is bounded by a fixed constant throughout the patch. Put $f=B_N^{-1}w$ and combine (2) with (3). Since $\|B_N^{\pm1}\|_{p\to p}\le2$ for large $N$, absorb the gradient term for the three fixed exponents $p=2,3,6$. This yields
$$
 \sum_{\mu\;\mathrm{axes}}\|N\nabla_\mu f\|_p\le C_p\|f\|_p,
 \qquad p=2,3,6 .
$$
On the doubled physical torus use multilinear interpolation on each cube of side $1/N$. Its $L^p$ norm and the normalized lattice norm are equivalent with constants independent of the mesh by norm equivalence on the fixed finite-dimensional space of multilinear polynomials on the unit cube. Its gradient $L^p$ norm is bounded by the sum of the norms of $N\nabla_\mu f$, by the derivative formula and summation over cells. Its supremum is the largest node norm. The four-dimensional Sobolev embeddings on that fixed torus give successively $\|f\|_4\le C\|f\|_2$, $\|f\|_{12}\le C\|f\|_3\le C\|f\|_4$, and $\|f\|_\infty\le C\|f\|_6\le C\|f\|_{12}$. For a unit vector in the original counting Hilbert norm, $\|w\|_2=V^{-1/2}$ in normalized measure. Apply the bounded multipliers $B_N,B_N^{-1}$ and then Cauchy–Schwarz on an orthonormal basis of the four actual eigenvectors. This proves (1) on their entire span.

### True dressed source probability and gap-opening cost

Write $z=2N\sigma_{\min}(D)$ at the actual Gaussian noisy field. On the raw chart, under normalized product Haar on the noise balls with any predetermined coordinates frozen,
$$
 \mathbb E_{\rm Haar} z\le C/N .                                        \tag{4}
$$
At the exact dressed root take a fixed unit kernel vector $v$. Let $P$ be its full four-mode projection, $Q=1-P$, and $R_*$ the hard inverse of the scaled Hermitian central matrix on $Q$, extended by zero. Equation (1) gives $\|PP_x\|\le C/\sqrt V$ on each site projection $P_x$. The [Gaussian graph-form diagonal bound](gaussian_source_opening_square_tail.md), (2), gives $\|R_*P_x\|\le C/N$ by the fixed scaled fifth gap. Write the scaled noise as $E=L(X)+O(N^{-1})$ in operator norm, where here $X$ denotes the centered random small link logarithms. This is the second derivative bound on the Wilson sign contour with link speed at most $Cc/N$.

For either $J=P$ or $J=R_*$ put $a_N=C/\sqrt V$ or $a_N=C/N$, respectively. A single linear mark in $JL(X)v$ has norm at most $C a_N/\sqrt V$: on the right Wilson resolvent leg (1) bounds the two endpoint values by $C/\sqrt V$, and on the left $\|JP_x\|\le a_N$ summed against the exponentially decaying Wilson column costs $C a_N$. The factor $N$ from the scaled overlap cancels the mark size $C/N$. Each mark has mean zero, and different unfrozen marks are independent under product Haar. The Hilbert-valued squared norm therefore has expectation at most $C a_N^2$ after summing at most $4V$ marks. For the actual noisy matrix $G$ use $v-(QGQ)^{-1}QEv$. Its $Q$ residual vanishes, its norm is at least one and $\|(QGQ)^{-1}QEv\|\le2\|R_*Ev\|$ for sufficiently small $c$. Consequently $z\le\|PEv\|+2\|E\|\|R_*Ev\|$. Including the $O(N^{-1})$ Taylor remainder proves (4).

The one-link oscillation of $z$ on the *actual dressed patch* is at most $C/V$. Along a one-link path, transport an orthonormal quartet frame with its derivative perpendicular to the current plane. The plane reduces $G$, so the compressed derivative is just the compression of $\partial_eG$. The two Wilson legs at the hopping endpoints have norms bounded by $C/\sqrt V$ for any unit low vector by (1) and the exponential kernel. Thus the compression costs $CN/V$ per unit chord-length tangent and $C/V$ along a path through its link-ball center. Singular-value perturbation on the four-dimensional compression includes paths through an exact zero.

For clarity, transfer the resulting concentration directly to the true hard density $p_h\,d\mu_\beta$. The [one-link hard force](gaussian_source_opening_square_tail.md) has bound $C$ per unit tangent. Write $m_e$ for the largest chord $\|1-U_p^*\|$ among the faces incident to $e$ at the actual retuned Gaussian root. On either raw chart each such face has chord at most $m_e+C/N$ by the link perturbation bound. The shifted Wilson log derivative per unit face tangent is at most $C\beta$ times that face chord, by the derivative of the fundamental trace on $SU(2)$. The smooth collar log derivative is bounded near identity. Thus the full one-link conditional hard density relative to its Haar ball has log oscillation at most
$$
 \delta_e=C[1+\beta(m_e+C/N)]/N.
$$
Its total variation from Haar is at most $C\delta_e$, uniformly since $\max_e\delta_e$ tends to zero. This also holds conditional only on any previously revealed prefix, by averaging the full conditional law over the other links. The central Wilson energy divided by $V/\beta$ tends to $9/2$ by the [Gaussian microscopic-loop law at the retuned root](gaussian_neutral_subphysical_pole.md). In particular its actual finite-cutoff value is at most $6V/\beta$ for all sufficiently large $N$. The exact squared fundamental chord is twice the Wilson deficit. Each face meets four links, so $\sum_e m_e^2\le4\sum_p\|1-U_p^*\|^2\le48V/\beta$. Cauchy–Schwarz gives
$$
 V^{-1}\sum_{e\;\mathrm{positive\ links}}\delta_e
 \le C d_N,\qquad d_N=(1+\sqrt\beta)/N .
$$
Here $\beta/N$ is bounded on the given trajectory, and restricting to unfrozen links can only decrease the sum.

Reveal the coordinates successively. At step $i$ integrate $z$ over its remaining unrevealed arguments against *product Haar* to make a function of the first $i$ arguments. The difference from the previous step has conditional range at most $C/V$. At the step revealing $e$ its hard-law conditional mean is in absolute value at most $C\delta_e/V$ by the preceding total variation bound and Haar centering of that difference. Summing the at most $4V$ predictable means and applying conditional Hoeffding to the centered increments gives, using (4),
$$
 \mathbb P_h(z>C d_N+t)\le e^{-k Vt^2},\qquad t>0
$$
on the raw chart, also at the slightly enlarged radius of the [tree-slice covering](neutral_concentration_tree_gauge_events.md). Its $CN^{15}$ rotations cover the whole gauge-invariant centered tree saturation $S_c$, each with hard mass at most twice the initial chart's mass. The tail therefore implies $\mathbb E_{h,S_c} z^2\le C(d_N^2+(1+\log N)/V)\le C'd_N^2$. The same Gaussian-loop susceptibility then obeys
$$
 \frac{\int_{S_c}Y\,d\mu_\beta}{\int_{S_c}p_0\,d\mu_\beta}
 \ge\frac{c'}{d_N^2}\ge c''\frac{N^2}{1+\beta}.
$$
This follows from $p_0=p_h z^2/(4N^2)$ and the previously proved two-sided quadratic-source comparison on the full-measure invertible set.

In the [two-endpoint Wilson contour](gaussian_source_opening_cost.md), take the actual dressed quartet as the simultaneous trial plane for any admitted target. Its site maximum bound (1) gives directly
$$
 2N\sigma_4(D(U'))\le z+C\frac{N}{\sqrt V}
     \left(\sum_{e\;\mathrm{positive\ links}}\|U'_e-U_e\|^2\right)^{1/2}.
$$
For $K d_N\le g\le g_*$, with sufficiently large fixed $K$ and the previous fixed small upper gap $g_*$, the cost $\mathcal C_g$ thus satisfies
$$
 \mathcal C_g\le K g^2 V/N^2\quad\hbox{on }S_c,\qquad
 \frac{\int_{S_c\cap\{\mathcal C_g<k g^2 V/N^2\}}F\,d\mu_\beta}
      {\int_{S_c}F\,d\mu_\beta}\le K e^{-k Vg^2},\qquad F=Y,T_b .
$$
Indeed the lower-cost event requires $z>g/2$ for a sufficiently small cost constant. The $N^{15}$ covering and the fixed density comparisons to $p_h/N^2$ are absorbed since $Vg^2\ge K^2N^2$. The smooth-parameter construction of the cited cost proof works for every sufficiently small target $g$, independently of its former lower threshold. Exact zeros, possible gauge reorientations of the target and the fixed physical terminal resolution retain the same scope as in that construction.

Signed by OpenAI Codex, independent calculation `phase_review`.
