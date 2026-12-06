# Two real normal directions under the original product Haar measure

Task __overlap-adjoint-20261205__, [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input __fc8617e36b4fded50171ca4344f3a05209478a91__. Use the [stationary two-pulse seed](stationary_full_seam_pivot.md), with a slab of $L$ temporal layers and a macroscopic padding strictly inside its flat region after the pulses as in the [slab estimate](slab_holonomy_massless_determinant.md). The original half overlap is $D$, the Majorana vacuum $p_0=|\det D|^{1/2}$ and $w$ the full gauge density. Keep its original $N=32b$, antiperiodic spin, fixed terminal rank and gauge trajectory.

On all marked links use a common **left** fundamental multiplier
$$
 h=\exp[i(t_1T_1+t_2T_2+t_3T_3)/L],\qquad (t_1,t_2,t_3)\in[-a,a]^3 .
$$
Here $T_i=\sigma_i/2$ are the same fundamental generators and $a>0$ is fixed sufficiently small. This box is an open-chart restriction (up to its boundary) of the diagonal $SU(2)$ left action on product Haar space. Its conditional law is $dh$, with density in the displayed coordinates between positive multiples of $L^{-3}$, by the factor $(\sin(|t|/(2L))/(|t|/(2L)))^2$. Choose representatives at $h=1$ in one local quotient section, for example by fixing one marked pivot. Permit fundamental link changes up to $c'/N$ on each exterior link. Inside the slab require
$$
 \sum_{\ell\ {\rm slab\ links}} e_\ell\le c,                              \tag{1}
$$
where $e_\ell$ is the fundamental geodesic distance from the seed's identity link, and the sum includes all marked temporal links and spatial links on both boundary layers and all intervening layers. All other links count as exterior here. The constants $c,c'$ are sufficiently small, independent of $N$, and can depend on $a$ and the two pulses.

On each such box let $Z_{\rm box}=\int wp_0\,dh$. For all sufficiently large cutoffs and $R\ge1$,
$$
 \frac{\int_{\{T_b>Rp_0\}} wp_0\,dh}{Z_{\rm box}}\le C R^{-3/2},
 \qquad
 \frac{\int_{\{T_b>Rp_0\}} wT_b\,dh}{Z_{\rm box}}\le C R^{-1/2}.        \tag{2}
$$
The integrals are over the specified box. In particular (2) covers a bounded number of noncommuting links of small fixed strength inside the otherwise nearly flat slab. The boxes have positive transverse Haar volume at each cutoff, and their total restricted moments satisfy the same bounds after division by the unrestricted vacuum integral. No lower bound for their total probability is used.

### Relative determinant based at a zero

First set all slab links of the representative to identity, leaving its exterior unchanged. Denote this comparison overlap along the orbit by $D(t)$ temporarily, and let $P$ be the four-dimensional projection onto the **seed's** constant Cartan columns. At the seed center $P$ reduces the overlap, the quartet is exactly zero, and its hard gap is at least $d/N$. Thus $D(0)+P/N$ has inverse $G$ of norm at most $CN$ also for the comparison exterior: the operator change costs $Cc'/N$. Use $|\det(D(0)+P/N)|^{1/2}$ as an auxiliary number. Equation (2) will use only the original vacuum as denominator.

For each unit direction of $t$ apply the [fifth regularized determinant calculation](slab_holonomy_massless_determinant.md) along that radial line with $E=(D(t)-D(0))G$. In the proof of its equation (2) the identity $D(0)G=1-PG/N$ adds one bounded term to the cutoff estimate. All five Schatten estimates and the bound on the fifth derivative of the four trace subtractions therefore still hold. At the five radial positions $4\pi j$, $j=0,\ldots,4$, the site gauge ramp about this very direction is identity at the slab ends. It gives a unitary conjugacy from $D(0)$ to $D_j$. Transport $P$ by that same conjugacy to $P_j$. Then the relative lifted matrix at node $j$ is
$$
 (D_j+P_j/N)G=1+E_j+(P_j-P)G/N.
$$
Its determinant has modulus one, its inverse is bounded by writing it as $1$ plus the operator difference $O(1/N)$ times $(D_j+P_j/N)^{-1}$ (for this expression take the inverse relative matrix), and its added trace norm is bounded by $8\|G\|/N$. Hence the four subtracted traces at that node change by at most a constant, and its regularized log modulus is bounded on both sides. The slab proof's five-point interpolation now bounds $Q(E)$ on the box, with the same constants for every unit ray. The comparison gauge weight is constant on these rays since every affected plaquette is identity. For
$$
 B(t)=D(t)+P/N
$$
the smallest singular value is at least $d'/N$ on the box by $O((a+c')/N)$ proximity to the seed center. The relative matrix $B(t)G=1+E$ and its inverse are uniformly bounded. Its regularized log determinant and $Q(E)$ are bounded. Consequently $|\det B(t)|^{1/2}$ lies between positive fixed multiples of $|\det B(0)|^{1/2}$ throughout the box.

### Local inverse columns and small total link displacement

For $K=B(t)$, or $K=D(t)-\zeta/(2N)$ with $\zeta$ on a fixed circle enclosing the four scaled low eigenvalues alone, $\|K^{-1}\|\le CN$. For the contour, choose its radius strictly between zero and the seed's scaled hard gap. At the seed center this estimate follows from normality. The estimate persists under the small scaled perturbation on the box. It also holds for complex parameters at fixed small distance from this real box by the analytic Wilson sign and $O(1/N)$ first holonomy derivative. All bounds below hold on a smaller such complex neighborhood. Choose the spatially constant cutoff $\chi$ equal to one on the slab links with another padding and supported inside the weak-field region. The right-handed cutoff estimate is
$$
 K^{-1}\chi(D_f+N^{-1})
 =\chi+K^{-1}\big[\chi D_f-D(t)\chi+\chi/N-(K-D(t))\chi\big],
 \qquad \|K^{-1}\chi(D_f+N^{-1})\|\le C .
$$
The bracket is $O(1/N)$ by the padded Wilson truncation, the commutator and $\|K-D(t)\|\le C/N$. The left-handed bound $\|(D_f+N^{-1})\chi K^{-1}\|\le C$ follows from the same calculation with factors reversed. These truncation bounds hold for complex holonomies by the uniform complex Wilson gap contour. The Fourier integral on the free thermal grid also gives
$$
 \sup_x\|(D_f+N^{-1})^{-1}P_x\|_{\rm HS}^2
 \le C N^{-4}\sum_{\substack{0\le j\le C'N\\\mathrm{momentum\ shells}}}
               (1+j)^3 N^2/(1+j)^2\le C ,
$$
where $P_x$ projects onto a site's twelve complex spin-color entries, and the same bound holds for its row. This proves uniform column and row norms of $K^{-1}$ on the inner padding. Outside it the crude $CN$ operator norm suffices.

Restore the perturbed slab representative along its link geodesics, carrying each temporal displacement along with the common left multiplier $h$. Call the resulting overlap $\widetilde D(t)$. For small $c$ every Wilson stencil stays in the common gapped sign contour. Differentiate its resolvent integral in the link path. For an individual link the Wilson derivative is a sum of bounded-rank endpoint shifts with coefficient at most $C e_\ell$. The uniform exponential decay of the Wilson resolvent on each side follows by conjugating the nearest-neighbor stencil by $e^{\kappa\,\mathrm{dist}(\cdot,x)}$ with small fixed $\kappa$ and using the resolvent identity. Against $K^{-1}$ these endpoint columns and rows cost a fixed constant: sum the exponential kernel in the inner padding, and bound the tail by $CN$ times an exponentially small polynomial in $N$. The fixed spin chirality factor preserves these site bounds. Integration of the differentiated contour and of the link path gives the trace norm estimates
$$
 \|K^{-1}(\widetilde D-D)\|_1+\|(\widetilde D-D)K^{-1}\|_1
 \le C\sum_{\ell\ {\rm slab\ links}} e_\ell\le Cc.                      \tag{3}
$$
This argument uses the inverse of the comparison $K$ only. Uniformity in the complex physical angles follows since the fundamental matrix exponential and its inverse stay bounded on the same complex neighborhood. Backward hops use the holomorphic inverse.

For the true terminal operator $\widetilde D+t_bQ_b^*Q_b$ use (3) with $K=B(t)$: its difference times $B(t)^{-1}$ from the identity in the relative determinant has trace norm at most $C(c+4+r)$, since $t_b\le96/N$ and $Q_b$ is the physical coisometry of rank $r$. The absolute determinant is at most the exponential of this trace norm, even at an exact zero. Therefore $T_b\le C|\det B(0)|^{1/2}$ on the box. For a fixed smaller open ball about $(a/2,0,0)$ the unperturbed two-pulse massless gap is at least $d_a/N$ by the [pivot singular value](stationary_full_seam_pivot.md) and continuity with bounded scaled derivative. Choose $c'$ sufficiently small for this gap to persist for $D(t)$. On this ball, $D(t)B(t)^{-1}$ is a bounded-rank change of identity with uniformly bounded inverse, so $|\det D(t)|^{1/2}\ge c_a|\det B(0)|^{1/2}$. Apply (3) with $K=D(t)$ there (the same cutoff proof applies). Taking $Cc<1/2$ gives a uniform positive lower bound for $|\det(\widetilde D(t)D(t)^{-1})|$, by the convergent trace logarithm. The original $p_0$ therefore has this same lower bound in units of $|\det B(0)|^{1/2}$ there.

Write $\widetilde w$ for the original gauge product of the perturbed orbit. Only the mixed plaquettes containing marked temporal links change with $t$. In changing the slab data back to the comparison, a mixed derivative of their log weight, once in $t$ and once in the link geodesic parameter, costs at most $C(1+\beta)L^{-1}\sum_{\ell\in\partial f}e_\ell$ per affected face $f$. These faces stay in a fixed compact positive collar, and the comparison has zero angular derivative. Summing and integrating gives
$$
 \sup_{t}\left|\log\big(\widetilde w(t)/\widetilde w(0)\big)\right|
 \le C(1+\beta)c/L .
$$
Thus the true weighted source is at most $C\widetilde w(0)|\det B(0)|^{1/2}$ everywhere, and the integrated true vacuum is at least $c_a L^{-3}\widetilde w(0)|\det B(0)|^{1/2}$. This is a uniform first moment even before the two-direction estimate.

### Two-dimensional sublevel area

Use the fixed contour above for the scaled matrix $A=2ND$. At real angles it is normal. Its Riesz projection $P(t)$ onto the four inner eigenvalues is orthogonal and reduces $A$. The same construction applies to $\widetilde A=2N\widetilde D$. Indeed (3) on the contour, with $Cc<1/2$, bounds the inverse of the perturbed relative operator by two. The resolvent identity gives
$$
 \|(\zeta-\widetilde A)^{-1}-(\zeta-A)^{-1}\|\le Cc .
$$
Integrate against $1$ and $\zeta$ to compare the spectral projections and the scaled operators times these projections within $Cc$. The holomorphic contour also gives this comparison through two $t$ derivatives on the real box by Cauchy's inequality with fixed small radius. The comparison field and original seed differ in scaled norm by $Cc'$ throughout the complex neighborhood (their elementary links differ by at most $Cc'/N$). The same contour estimates give a $C(c+c')$ difference in the first two derivatives of the low matrices from the seed's. Their third derivatives are uniformly bounded by the same fixed complex neighborhood. At real angles the four enclosed singular values coincide by the two chiral quaternionic lines and their Cayley block; the other singular values of $2N\widetilde D$ are at least the fixed contour radius. Continuity along the real perturbation paths preserves the ranks of the chiral summands.

In fixed seed frames consider the soft matrix $P\widetilde A\widetilde P(t)P$. Its norm is at most $2N\sigma(t)$, where $\sigma(t)$ is the smallest true singular value. At the seed center, the Hessian of this soft matrix equals that of the fixed-space Schur matrix. Indeed near zero the moving spectral space is the graph of $X$ from $P$ to $1-P$, with $X=O(|t|)$. Denoting the hard block by $A_{hh}$, the soft-from-hard block by $A_{lh}$ and the low graph action by $M$, graph invariance gives $S=(1-A_{lh}A_{hh}^{-1}X)M$ for the fixed Schur matrix $S$, and $P A P(t)P=M PP(t)P$. The extra factors are identity at zero, and $S(0)=S'(0)=0$ by stationarity. This proves equality of second derivatives. Spreading the holonomy on equal layers or with a smooth temporal profile after the pulses gives site-gauge conjugate seed families. Their gauges equal identity at the center and differ from it by $O(|t|)$. For the projected low matrix the change of frame costs $O(|t|)\|A P(t)\|=O(|t|^3)$ along either normal direction or their sum, by the [quadratic singular calculation](stationary_full_seam_pivot.md). Thus its oriented Hessian is the one in that proof.

At $t_3=0$, the scalar and the third-color quaternion coordinates $x,z$ of the displaced seam have linear parts $-t_1/2$ and $\pm t_2/2$. A reversal of the seam convention only changes these signs or gives the conjugate spin frames. In the fixed oriented frames of equation (3) of the pivot calculation, take minus the imaginary part of the lower Weyl, spin-up diagonal entry of the soft matrix and call the resulting real function $f$. At the seed its quadratic form in $t_1,t_2$ is, up to a uniform matrix error $C/N$ in the coefficients,
$$
 \frac{(\cosh u\cosh v+1)t_1^2+(\cosh u\cosh v-1)t_2^2}
      {2\sinh u\,\sinh v}.
$$
Both eigenvalues are strictly positive because the pulse integrals $u,v$ are positive. The derivative bounds, first reducing $a$ and then $c,c'$, give $\nabla_{(t_1,t_2)}^2 f\ge\lambda\,1$ throughout the full perturbed box for some $\lambda>0$. Also $|f|\le2N\sigma$ there.

For each fixed $t_3$ take a minimum on the closed square in $t_1,t_2$. Along any ray into the square from that minimum the initial directional derivative is nonnegative and the radial derivative at distance $\rho$ is at least $\lambda\rho$. Thus the integral of $\rho\,d\rho$ on that ray where $|f|\le s$ is at most $2s/\lambda$. Integrating the angles and then $t_3$ yields
$$
 |\{t:N\sigma(t)\le s\}|\le C s
$$
in ordinary three-coordinate volume. This bound also shows that exact zero angles have zero conditional Haar mass. At nonzero $\sigma$ the hard gap and the [true row determinant](neutral_quartet_terminal_visibility.md) bound $T_b/p_0$ by $C[1+(N\sigma)^{-2}]$. Hence the large-$R$ event is contained in the displayed sublevel with $s=C R^{-1/2}$. The Haar density bound, the uniform top and the same-box vacuum lower bound give the source inequality of (2). Division by $R$ on the event gives its vacuum inequality. For bounded $R$ use the first moment. On the central seed the map from $t$ to the displaced fundamental seam has nonsingular local Jacobian in the box, and the exact full-pivot calculation gives logarithmic divergence at the vacuum moment $3/2$ at each fixed sufficiently large cutoff. The endpoint behavior after integration over all transverse data is open.

Signed by OpenAI Codex.
