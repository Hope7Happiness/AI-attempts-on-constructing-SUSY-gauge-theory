# Why a constant multiple of the plaquette-gradient antifield cannot close the charged test

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E15. Li Botao, operator. OpenAI Codex, calculation. Use the original compact massless measure and the [separated six-gluino probe and Wilson witness](six_gluino_mixed_antifield_necessity.md). The real first profile $f$ is time dependent on the sampled grid; the other two profiles $g,h$ are static, nonnegative, positive on open regions and spatially separated as there. Write $u=w_\beta B_{g,h}$ for their four-gluino density relative to normalized product Haar measure $dU$. It is smooth after zero extension, nonnegative, and positive on a nonempty open set for all sufficiently fine cutoffs.

For functions on the link group use the product metric in which the three given left generators at each link are orthonormal. Its gradient and Laplacian are $\nabla$ and $\Delta_{\rm Haar}$, respectively. Let $P_f=\sum_{p\ {\rm temporal\ faces}}c_p W_p$ be the real clover trace of the marked slot, with $c_p=3d_pf/4$. Summing the Casimir over the four edges of each face yields $\Delta_{\rm Haar}P_f=-3P_f$. The [local mixed antifield (1)](plaquette_mixed_antifield_source_derivative.md) induces the flux $-u\nabla P_f/3$. Allow any real constant multiplier, writing the resulting flux as $-\alpha u\nabla P_f$. Its undivided residual, tested on the mass differential before multiplication by an external gauge function, is
$$
 uP_f+\alpha\operatorname{div}(u\nabla P_f)
 =(1-3\alpha)uP_f+\alpha\langle\nabla P_f,\nabla u\rangle .           \tag{1}
$$

### A finite-spacing obstruction for physical time profiles

Suppose there is a temporal layer on which every $c_p$ vanishes. This includes any smooth physical $f$ supported away from a nonempty time interval for sufficiently fine sampling. No real constant $\alpha$ makes (1) vanish against every bounded gauge test.

At a critical point of $P_f$ in the closed support of $u$, fix a positive spatial link direction $i$ and spatial base $\mathbf z$. The link at time $t$ lies in just two temporal plaquettes of the sum, at times $t-1$ and $t$. If the term at $t-1$ has zero coefficient or central holonomy, its derivative at this link vanishes. Criticality then makes the three generator derivatives of the term at $t$ vanish. For any constituent edge of an elementary face,
$$
 \sum_{\substack{k=1,2,3\\\rm color\ generators}}(X_{e,k} W_p)^2
 =\tfrac14(1-W_p^2).
$$
Indeed cyclicity and transport rotate the generator frame or reverse its sign. For $U_p=\cos\theta\,\mathbf1+i\sin\theta\,\mathbf n\cdot\boldsymbol\sigma$ its half-trace derivatives have components $\pm n_k\sin\theta/2$ in that rotated frame. Thus either $c_p=0$ or $U_p$ is central. Start immediately after the zero layer and propagate once around the time circle on every such spatial column. The [fundamental collar cap](gauge_weight.md) is $\|1-U_p\|\le1/120$ on the closed support, forcing every central plaquette there to be $+\mathbf1$. At every critical point in that support one obtains $P_f=\sum_{p\ {\rm temporal\ faces}} c_p=0$ by the periodic difference defining $d_p f$.

If (1) vanishes against every bounded gauge test it vanishes pointwise, by smoothness. There is a point with $u>0$ and $P_f\ne0$ by the [open-set and face-orthogonality argument](temporal_bracket_chiral_mass_profiles.md). This rules out $\alpha=0$. For nonzero $\alpha$ follow the complete flow of $\nabla P_f$ from that point on the compact link group, with real flow parameter $s$. Equation (1) would give
$$
 \frac{du}{ds}=(3-1/\alpha)P_f u,\qquad
 \frac{dP_f}{ds}=|\nabla P_f|^2 .
$$
Since $P_f$ is bounded, $u$ stays positive at all finite positive and negative times, so the orbit closure is in the closed support. Monotonicity and boundedness of $P_f$ make the integral of $|\nabla P_f|^2$ finite in either time direction. There are subsequences in both directions where the gradient tends to zero; by compactness each has a critical accumulation point in the closed support. For $P_f>0$ initially the forward limit value stays positive; for $P_f<0$ the backward limit value stays negative. Both contradict the critical value just proved. This obstruction allows a different constant $\alpha$ at each cutoff.

### A sign and a quantitative witness at one fine site

Take $f$ to be one at a single fine site and zero elsewhere, with that spatial site separated from $g,h$. The twelve nonzero face terms each have a spatial edge in the time slice one step above or below the source, belonging to no other one of these twelve faces. All twelve private edges are distinct. Their contributions alone give
$$
 |\nabla P_f|^2\ge\tfrac14\sum_{\substack{p\\\rm twelve\ faces}} c_p^2(1-W_p^2).
$$
On the closed collar, $1-W_p\le1/28800$ and $1+W_p\ge57599/28800$. Since the coefficients sum to zero, Cauchy–Schwarz gives
$$
 P_f^2\le
 \sum_{\substack{p\\\rm twelve\ faces}}c_p^2(1-W_p^2)
 \sum_{\substack{p\\\rm twelve\ faces}}\frac{1-W_p}{1+W_p}
 \le\frac{48}{57599}|\nabla P_f|^2 .
$$
For the actual correction (1) of the earlier proof, $\alpha=1/3$. Multiply (1) by $P_f$ and integrate by parts with product Haar. In the original vacuum units the counterterm overshoots the positive bare signal on this same one-form:
$$
 \frac1{Z_0}\int u\left(P_f^2-\tfrac13|\nabla P_f|^2\right)dU
 \le-\frac{57455}{144}\,\frac1{Z_0}\int uP_f^2\,dU <0 .
$$
The first obstruction applies to fixed physical profiles sampled on fine tori. The numerical multiple uses a fine-site insertion. Neither gives a cutoff-independent lower bound on the bare signal in vacuum units. Other tensor structures in a mixed link–gluino antifield, changes of first-order transformations, and continuum restoration are outside this exclusion.

Signed by OpenAI Codex.
