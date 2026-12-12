# Uniform moments in a neighborhood of the stationary seam

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input __fc8617e36b4fded50171ca4344f3a05209478a91__. Take the last example of the [slab determinant calculation](slab_holonomy_massless_determinant.md). Use its same smeared physical angle $\alpha$, conditional Haar quotient and fundamental link lengths. Keep an interval $I=[-a,a]$ with sufficiently small fixed $a>0$ and take $\alpha_*=a/2$. Each reference field at $\alpha=0$ differs from the stationary two-pulse seed by at most $c'/N$ per unmarked exterior link and by at most $c/N$ in the total length of perturbations on its commutative slab (including boundary spatial links). One can choose these representatives in a local section of the left subgroup action. The constants $c,c'$ below may depend on $a$ and the fixed pulses.

For $R\ge1$ define the measurable angle set $B_R=\{\alpha\in I:T_b(\alpha)>R p_0(\alpha)\}$. The normalized vacuum and full source tails on the original subgroup fibers obey
$$
 \frac{\int_{B_R}w p_0\,d\alpha}{\int_I w p_0\,d\alpha}
 \le C R^{-5/4},\qquad
 \frac{\int_{B_R}w T_b\,d\alpha}{\int_I w p_0\,d\alpha}
 \le C R^{-1/4}.                                                       \tag{1}
$$
The constants are uniform over the specified transverse neighborhoods and sufficiently large $N=32b$. In particular the original vacuum moments of $(T_b/p_0)^p$ on their invertible part are bounded uniformly for $0\le p<5/4$ after division by the vacuum on the same interval. Integrating over such fibers is valid with the original vacuum normalization as in the slab calculation.

### A real second derivative in the fixed Schur space

Use $A=2ND$ and let $P$ be the projection onto the four constant Cartan spinors of the unperturbed seed at $\alpha=0$. In the orthogonal splitting by $P$ and $1-P$ write $S(\alpha)$ for the $4\times4$ Schur matrix eliminating the hard compression. Its inverse is required only on the hard space: at the unperturbed center its norm there is bounded by the isolated fifth scaled singular value. For bounded $|\alpha|\le a$ the change in the full scaled operator is bounded by $C(a+c+c')$. The hard inverse norm stays bounded upon reducing these constants.

Write $S_0$ for the same Schur matrix along the unperturbed family. At its center $S_0(0)=S'_0(0)=0$ by [stationarity in every link direction](stationary_thermal_quartet.md). The third derivatives of all these Schur matrices are bounded: each derivative of the scaled Wilson-sign operator is bounded by $C_l N^{1-l}$ for $1\le l\le3$ by the complex disk for the smeared angle, and differentiation of the hard inverse inserts only bounded factors. Uniformly in the angle, the full scaled operators of the perturbed and unperturbed family differ by at most $C(c+c')$ together with their first two angle derivatives. To check this, extend the angle to the same disk of radius $c_0 L$ about a real angle in both families. The complex Wilson stencils differ in operator norm by $C(c+c')/N$ by their finite shifts and the bounded complex exponentials. The common sign resolvents give the same estimate for the half overlaps. Cauchy's formula gives the difference of their scaled derivatives of order $l$ at most $C_l(c+c')L^{-l}$. Use these real estimates in the hard inverse identity and differentiate the Schur formula to obtain
$$
 \sup_I\|S''-S_0''\|\le C(c+c').
$$

The [physical pole formula](stationary_seam_physical_pole.md) gives $s_{\min}(A_0(\alpha))\ge c_1\alpha^2$ for the original seed after spreading the seam by a site gauge change. For a unit soft vector the vector obtained by completing it with minus the hard inverse times the hard-from-soft block has norm at least one; applying $A_0$ gives exactly its Schur column with zero hard component. Thus $s_{\min}(S_0(\alpha))\ge s_{\min}(A_0(\alpha))$. Taylor expansion at zero gives $s_{\min}(S_0''(0))\ge 2c_1$. Choose a unit column $v$ in $P$ and the unit column $u=S_0''(0)v/\|S_0''(0)v\|$. These can depend on $N$ and are held fixed along the angle. Since $\|S_0''(\alpha)-S_0''(0)\|\le C a$, after reducing $a,c,c'$ the real function $f(\alpha)=\operatorname{Re}\langle u,S(\alpha)v\rangle$ satisfies $f''(\alpha)\ge c_1$ throughout $I$.

Let $\sigma(\alpha)$ be the smallest true singular value of $D$. On the chosen interval exactly four scaled singular values stay below a fixed small threshold, with a uniform gap to the others. They coincide: the low spectral projection of $A^\dagger A$ commutes with $D$, chirality, and the antiunitary, and has one quaternionic line in each chirality by continuity from the seed. The low Cayley operator $D(1-D)^{-1}$ is skew-adjoint and exchanges these lines. Its chiral block is one quaternion and its opposite block is minus its adjoint. Undoing the Cayley transform gives four identical singular values, including at zero. This is the [paired-line argument](smooth_transverse_quartet_transfer.md) on the actual isolated spectral space; $P$ in the Schur formula remains fixed.

The two triangular factors relating $A$ to its Schur and hard direct sum, and their inverses, have bounded norm. The four singular values of $S$ are separated below the hard floor by shrinking $I$ and the perturbations (at the central seed $S=0$). The comparison for the fourth singular value counted from below consequently gives
$$
 |f(\alpha)|\le\|S(\alpha)\|\le C(2N\sigma(\alpha)).
$$
Where $|f|\le s$, split the interval at the minimum of $f$ on the closed interval. On each monotone part the points with $|f|\le s$ form an interval. Between its endpoints a distance $h$ apart the function changes in magnitude by at least $c_1h^2/2$ by integrating the monotone derivative from the endpoint nearest the minimum, including one-sided endpoint minima. Its change is at most $2s$. Consequently
$$
 |\{\alpha\in I:N\sigma(\alpha)\le s\}|\le C\sqrt{s}.                  \tag{2}
$$

### Full physical weight

The gap above the quartet gives $\|D_h^{-1}\|\le CN$ on the hard spectral complement. At nonzero $\sigma$, equation (4) of [the true row bound](neutral_quartet_terminal_visibility.md), with physical readings at most one and $2/(b+1)\le64/N$, gives $T_b/p_0\le C[1+(N\sigma)^{-2}]$. At large $R$ this implies $B_R\subset\{N\sigma\le C/\sqrt R\}$, also allowing exact zeros. Their angular length vanishes by (2). The [slab estimate](slab_holonomy_massless_determinant.md) bounds $wT_b$ by $C w(\alpha_*)p_0(\alpha_*)$ throughout $I$, and the integrated vacuum by at least $c w(\alpha_*)p_0(\alpha_*)$. Now (2) gives the second inequality of (1). On $B_R$, $w p_0\le wT_b/R$, giving the first. For bounded $R$ use the integrated first-moment estimate. Integration of the vacuum tail against $pR^{p-1}$ for $R\ge1$ yields the stated moments. The central fiber has logarithmic divergence at $p=5/4$ by the exact quadratic-pole calculation. It is a null base point of the transverse Haar quotient. Equation (1) supplies upper bounds on the neighborhoods and leaves their unrestricted complement open.

Signed by OpenAI Codex.
