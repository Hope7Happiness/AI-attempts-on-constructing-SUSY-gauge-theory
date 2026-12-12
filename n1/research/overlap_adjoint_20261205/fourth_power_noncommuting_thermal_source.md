# A fourth-power bound for noncommuting fluctuations on physical holonomy fibers

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `fc8617e36b4fded50171ca4344f3a05209478a91`. Keep the [rough thermal fiber and its diagonal perturbations](sparse_noncommuting_thermal_source.md). At link $\ell$ multiply the parallel-displaced reference on the left by $\exp(v_\ell)$, where $v_\ell$ is perpendicular to its common diagonal generator. Write
$$
 \|v\|_4=\left(\sum_{\ell\ {\rm positive\ links}}\|v_\ell\|^4\right)^{1/4}.
$$
If $\|v\|_4\le c(1+\beta+\log N)^{-1/2}$ for a sufficiently small fixed $c$, then for the original massless vacuum $p$, terminal top $T_b$ of fixed rank $r$ and the same unnormalized conditional gauge measure,
$$
 2^{-r/2}\le
 \frac{\displaystyle\int_{\mathcal B}T_b\,d\mu_\beta(\alpha\mid v,y^\parallel)}
      {\displaystyle\int_{\mathcal B}p\,d\mu_\beta(\alpha\mid v,y^\parallel)}
 \le C_r .                                                               \tag{1}
$$
Here $\mathcal B$ is the fixed four-ball of physical holonomies. In particular, given any $k\ge1$ positive links, each may carry an arbitrary perpendicular displacement of norm at most $c k^{-1/4}(1+\beta+\log N)^{-1/2}$ simultaneously. For all $N^3$ positive temporal links at one time, the factor is $N^{-3/4}$.

**A weighted inverse bound.** Let $P_x$ be the site projection and $D_m^{\rm per}$ the massive half overlap on the period-three reference at central thermal cancellation, as in the [sparse-defect estimate](sparse_noncommuting_thermal_source.md). For $m=\sqrt j/N$, $j=1,2,3$, its squared inverse Hilbert–Schmidt trace is at most $CN^4$. Its fourth inverse trace is at most $CN^4(1+\log N)$: the $\sigma\le1/N$ cluster has bounded multiplicity, and each of at most $C(1+\log N)$ dyadic shells beginning at $2^k/N$ costs at most $C2^{4k}(N2^{-k})^4$, by the [periodic counting bound](thermal_resonance_conditional_source.md). Write $A=(D_m^{\rm per})^{-1}$. Translation covariance on each three-site residue class gives, uniformly in $x$,
$$
 \operatorname{Tr}P_x A^*A P_x\le C,\qquad
 \operatorname{Tr}P_x(A^*A)^2P_x\le C(1+\log N).
$$
For a site array of scalars $b$, let $M_b$ be site multiplication and use unnormalized counting norms for $b$. With $\|\cdot\|_{S_p}$ the Schatten norm,
$$
 \|A M_b\|_{S_p}\le
 \begin{cases}
 C\|b\|_p,&1\le p\le2,\\
 C(1+\log N)^{1/4}\|b\|_4,&p=4 .
 \end{cases}                                                           \tag{2}
$$
For $p\le2$ apply scalar Jensen to each diagonal matrix element of the positive matrix $M_b^*A^*AM_b$ in a site-spin-color basis and the concave power $p/2$. Its trace after taking this power is bounded above by the sum of the diagonal entries raised to $p/2$. Each such entry is at most $C|b(x)|^2$. For $p=4$ the trace of its square is
$$
 \sum_{x,y\ {\rm sites}} |b(x)|^2|b(y)|^2\,
                 \|P_x A^*A P_y\|_{\rm HS}^2.
$$
Bound the scalar product by $(|b(x)|^4+|b(y)|^4)/2$ and use the second local trace bound. Site-wise matrix multipliers follow from a scalar weight $b(x)$ equal to their operator norm followed by a block-diagonal contraction. If a single coordinate shift precedes a site multiplier the same bound holds, by translating its weights and absorbing the unitary site maps. Inserting a uniformly exponentially decaying Wilson resolvent between $A$ and a site multiplier preserves both bounds: decompose its kernel over displacements as shifts times site multipliers with norms at most $Ce^{-a|n|}$, and sum (2) over $n$. A spin chirality on either side of that resolvent only changes the site matrices. All these arguments are uniform on the finite thermal torus.

Let $B$ be the overlap at physical holonomy $\alpha$, including the allowed parallel shifts and helix, at one of the three masses. It obeys $\|B^{-1}D_m^{\rm per}\|\le C$ since $\|B-D_m^{\rm per}\|\le C/N$ and $\|B^{-1}\|\le N$. On the fixed outer annulus the reference massless gap is $d/N$, so the same assertion holds for the *massless* $B$ using $m=1/N$ only in $D_m^{\rm per}$. Thus (2) and its resolvent version hold with $B^{-1}$ in place of $A$.

**Derivatives through the deformed overlaps.** At $0\le s\le1$ turn on the transverse factor $\exp(sv_\ell)$ and write $D_m(s)$ for the resulting overlap at the mass of $B$. Its first $s$ derivative, multiplied on the left by $B^{-1}$, has Schatten-four norm at most $C(1+\log N)^{1/4}\|v\|_4$. Indeed the Riesz integrand is a multiple of $B^{-1}\mathrm{chir}\,R H'R$ with the gapped Wilson resolvent $R$ and $H'$ the nearest-neighbor stencil derivative. Its finitely many shifts have coefficients bounded linkwise by $C\|v_\ell\|$. Apply (2) and right multiplication by the bounded $R$. This estimate bounds also its operator norm. By integrating in $s$ and taking $c$ sufficiently small,
$$
 \|B^{-1}(D_m(s)-B)\|\le \tfrac12,\qquad
 \|D_m(s)^{-1}D_m^{\rm per}\|\le 2\|B^{-1}D_m^{\rm per}\|\le C.        \tag{3}
$$
Consequently (2) holds with $D_m(s)^{-1}$ and with any of the same gapped resolvents immediately to its right. The massless version of (3) on the annulus preserves half the reference gap. On the whole ball, use (3) at $m=1/N$ to bound each ordered singular value of $D_m(s)$ below by half the corresponding one of $B$. This follows from $D_m(s)=B[1+B^{-1}(D_m(s)-B)]$. Applying the mass law shows that for $t\ge1/N$ every perturbed massless singular value at most $t$ corresponds by order to a reference massless singular value at most $Ct$. The number for $t<1/N$ is bounded by the count at $1/N$. The resulting count is at most $C(1+Nt)^4$ everywhere on the deformed fiber.

Now consider two physical holonomy derivatives and two $s$ derivatives of $\log p_m$, with $p_m=|\det D_m(s)|^{1/2}$ and $m>0$ one of the three masses. Each trace term in its derivative is a cyclic product of groups consisting of $D_m(s)^{-1}$ followed by a derivative of $D_m(s)$ of positive order. Across all groups the four derivatives occur once each. The differentiated Riesz integrals further expand each group into Wilson stencil insertions separated by bounded resolvents. A stencil insertion hit by $a$ holonomy and $b$ transverse derivatives, $q=a+b\ge1$, has coefficients on its finitely many oriented shifts bounded by $C N^{-a}\|v_\ell\|^b$. Their unnormalized counting norm of order $4/q$ is at most $C\|v\|_4^b$ by Hölder, since the constant link array $1/N$ has bounded fourth norm. Each first stencil insertion following an inverse and a resolvent has $S_{4/q}$ norm at most this bound times $(1+\log N)^{1/4}$ if $q=1$, and just a fixed constant times the bound for $q=2,3,4$. This is exactly (2) for $p=4,2,4/3,1$. Each further insertion in the same Riesz integrand has the same Schatten bound without the logarithm, since it only follows bounded resolvents and has finite-range shifts. Rightmost resolvents also cost a fixed factor. Schatten Hölder over all insertions gives trace norm because their $q/4$ sum to one. There are at most four factors carrying a logarithm and exactly two transverse derivatives. After the fixed contour integrations,
$$
 |\partial_{\alpha_\mu}\partial_{\alpha_\nu}\partial_s^2 \log p_m|
 \le C(1+\log N)\|v\|_4^2 .                                              \tag{4}
$$

**Original gauge integral.** For the gauge weight $w_s$, the corresponding derivative of its logarithm costs at most
$$
 C(1+\beta)N^{-2}
    \sum_{f\ {\rm faces}}\left(\sum_{\ell\in\partial f}\|v_\ell\|\right)^2
 \le C'(1+\beta)\|v\|_4^2 .
$$
The local derivatives through order four of the collar logarithm are bounded on this common positive neighborhood. The Wilson part costs $C\beta$ per face. Each link meets a bounded number of faces, and $\sum_\ell\|v_\ell\|^2\le (4N^4)^{1/2}\|v\|_4^2$. Conjugation by $\operatorname{diag}(i,-i)$ fixes the diagonal reference and reverses all the perpendicular components. Thus the first $s$ derivative at zero of every holonomy Hessian above vanishes. At $s=0$ the reference holonomy Hessian of $\log(G_3 w_0)$ is uniformly bounded by [the diagonal periodic determinant calculation](thermal_resonance_noncommuting_fibers.md), with $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$. Equation (4) and the gauge estimate preserve a fixed bound on this Hessian at $s=1$ by the assumed fourth norm.

On the ball, the final log weight $\log(G_3w_1)$ is consequently affine up to a uniformly bounded remainder. The angular average of the exponential of a real linear form is nondecreasing with radius by antipodal pairing. The outer annulus therefore receives a fixed fraction of the final weight. There the preserved count and gap give $p\ge c'G_3$. On the full ball the [exact compensated source inequality](compensated_physical_mass.md) gives $T_b\le C_rG_3$, including at zeros. The conditional Haar Jacobian is holonomy independent by the [marked-link coordinate calculation](thermal_resonance_conditional_source.md). Integrating proves (1), with its lower bound supplied by the fieldwise terminal identity. The exterior of this collection of fibers still requires an original-measure estimate for C14.

Signed by OpenAI Codex, independent calculation `spatial_review`.
