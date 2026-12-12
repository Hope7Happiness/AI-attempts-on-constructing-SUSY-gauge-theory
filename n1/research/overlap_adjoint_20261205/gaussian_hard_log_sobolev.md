# Logarithmic Sobolev inequality for the true hard law on link balls

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Let $d\nu$ be normalized original gauge times hard Majorana density $p_h$ and product Haar on the Gaussian tree patch, in scaled logarithm coordinates $X_e$. The conclusion holds for each predetermined frozen mask and throughout the small four-parameter family, including the slightly enlarged product used for tree saturation. With $\operatorname{Ent}_\nu u=\int u\log(u/\int u\,d\nu)\,d\nu$ for $u\ge0$,
$$
 \operatorname{Ent}_\nu f^2\le C_c\int|\nabla_X f|^2\,d\nu .               \tag{1}
$$
The constant is independent of the number of links and cutoff. At the [retuned zero of the four hard mean Weyl components](retuned_mean_weyl_entry.md) its entire centered-tree saturation $S_c$ satisfies
$$
 \min_{F=Y,T_b}
 \frac{\int_{S_c}F\,d\mu_\beta}{\int_{S_c}p_0\,d\mu_\beta}
 \ge c'\frac{V}{1+\log N},\qquad V=N^4 .                                 \tag{2}
$$

### Pulling the true density back to a uniformly convex potential

Each free coordinate is a Euclidean three-ball of bounded radius $r=2N\arcsin[c/(2N)]$ or its stated small enlargement. Write
$$
 b(s)^3=\sqrt{2/\pi}\int_0^s t^2 e^{-t^2/2}\,dt,\qquad
 T(x)=r b(|x|)x/|x|,\qquad T(0)=0.
$$
The distribution function of the standard Gaussian radius is $b^3$, while the uniform ball radius has distribution function $(s/r)^3$. Both directions are uniform on the sphere, independently of radius, so $T$ pushes the former three-vector to the latter. With $a=\sqrt{2/\pi}$ and $s>0$,
$$
 b'=\frac{a s^2 e^{-s^2/2}}{3b^2},\qquad
 b''=\frac{a(2s-s^3)e^{-s^2/2}}{3b^2}-\frac{2(b')^2}{b}.
$$
At zero $b(s)/s=[a\int_0^1 t^2 e^{-s^2t^2/2}\,dt]^{1/3}$ is analytic in $s^2$, with value $(a/3)^{1/3}$ and derivative in $s^2$ equal to $-(a/3)^{1/3}/10$. Thus $b'(0)=(a/3)^{1/3}$, $b''(0)=0$, $DT(0)=r(a/3)^{1/3}1$ and $D^2T(0)=0$. At infinity $b\to1$ and both displayed derivatives tend to zero. The radial and tangential eigenvalues of $DT$ are $rb'$ and $rb/s$. For $u=x/s$ and a tangent vector written $h=vu+h_\perp$,
$$
 D^2T[h,h]=r\big[b''v^2 u+(b'/s-b/s^2)(|h_\perp|^2u+2v h_\perp)\big].
$$
The coefficient $b'/s-b/s^2$ tends to zero at both endpoints by these formulas. Therefore $\|DT\|$ and $\|D^2T\|$ are uniformly bounded by $C r$ over all $x$.

Write the true density as proportional to $e^{-W(X)}$ against product uniform ball measure, including the original Haar Jacobians in $W$. The [hard, gauge and Haar derivative bounds](gaussian_hard_hessian_poincare.md) give
$$
 \nabla^2 W\ge -C(1+\beta)N^{-2}1,\qquad
 \sup_e|\nabla_{X_e}W|\le C(1+\beta)/N .
$$
In the second inequality only incident faces contribute to the gauge part; the marked hard force costs $C/N$ in scaled coordinates. Apply $T$ separately in every free block. The product Gaussian reweighted by $e^{-W(Tx)}$ then has Euclidean potential $U(x)=|x|^2/2+W(Tx)$ up to a constant, and its image is exactly $\nu$. In a product direction $h$,
$$
 \nabla^2 U[h,h]=|h|^2+\nabla^2 W[DT h,DT h]
       +\sum_{e\;\mathrm{free\ links}}\nabla_{X_e}W\cdot D^2T_e[h_e,h_e]
 \ge [1-C_c(1+\beta)/N]\,|h|^2 \ge \tfrac12 |h|^2
$$
for all sufficiently large cutoffs. The blockwise second-derivative term costs the supremum of the one-link force, independent of the number of blocks.

For the normalized pulled-back probability $\widetilde\nu$ the [Bakry–Émery diffusion inequality](https://numdam.org/item/SPS_1985__19__177_0/) gives $\operatorname{Ent}_{\widetilde\nu}v^2\le 2\kappa^{-1}\int |\nabla v|^2d\widetilde\nu$ with $\kappa=1/2$. In the generator $\Delta-\nabla U\cdot\nabla$ the entropy derivative of a positive normalized heat flow is minus its Fisher information, and the information derivative is at most $-2\kappa$ times the information by the squared Hessian term and the displayed curvature bound. Integration along the flow gives this inequality and the entropy decays at least as $e^{-2\kappa t}$. The potential is smooth with Gaussian confinement at each finite cutoff. For $v=f\circ T$ the entropies coincide and $|\nabla v|\le C_c|(\nabla_X f)\circ T|$. This proves (1), first for smooth $f$ and then by approximation. In the original scaled ball coordinates the Neumann heat flow likewise contracts entropy at rate at least $4/C_c$ by (1) and the same entropy dissipation identity.

### Integrating the retuned saturation

On the enlarged product the true scaled gap $z=2N\sigma_{\min}(D)$ has Lipschitz constant $C/\sqrt V$ and hard mean at most $C/\sqrt V$ by the [retuned quartet calculation](retuned_mean_weyl_entry.md). Put $H(\lambda)=\log\mathbb E_\nu e^{\lambda z}$. Substitution of $f=e^{\lambda z/2}$ in (1) gives $\lambda H'(\lambda)-H(\lambda)\le C\lambda^2/V$. Integrate $(H/\lambda)'$ from zero and optimize the exponential Markov bound. Then $\nu(z>s)\le C e^{-kVs^2}$ for all $s\ge0$, absorbing its mean into the constant. The full saturation is covered by $CN^{15}$ residual-root rotations of this product, whose hard mass is at most twice that of the original chart. For $B=\max(1,C'N^{15})$ its conditional hard second moment is at most
$$
 \int_0^\infty 2s\min(1,B e^{-kVs^2})\,ds
 =\frac{1+\log B}{kV}.
$$
The retuned comparison $p_0=p_h z^2/(4N^2)$ and $Y,T_b\ge c'p_h/N^2$ almost everywhere gives (2). The estimate applies to that gauge-invariant event, whose absolute mass in original vacuum units has the upper bound in the retuned calculation.

Signed by OpenAI Codex, independent calculation `phase_review`.
