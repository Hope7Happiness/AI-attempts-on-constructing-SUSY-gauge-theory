# A smooth mixed action coefficient on an interior charged collar

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E15, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. Input research commit `96e4e4eef991070b972a699490bb438206ffd5e0`. Fix the temporal component of the opposite-Weyl global ghosts, the original transformations and the static spectators of [the six-gluino test](six_gluino_mixed_antifield_necessity.md). The notation $O,P_f,u,\rho,w_\beta,R_s,\ell_e$ is that of [the spatial translation flux](charged_temporal_translation_flux.md): $O$ is the product of three separated, centered chiral masses; $u=w_\beta B_{g,h}$ includes the other two static insertions; $\rho=w_\beta\exp(\lambda^TCD\lambda/2)$ is the original Haar–Berezin density. All identities below refer to one finite thermal lattice, before any volume or spacing limit.

Choose a smooth cutoff $\chi$ on links as a product of identical central face functions of $2-\operatorname{Tr}U_p$. Take $\chi=1$ when every fundamental plaquette chord $\|1-U_p\|_{\rm op}\le 1/480$, with $\chi=0$ if any chord exceeds $1/240$, and $0\le\chi\le1$. Thus $\chi$ is gauge and translation invariant. There exists a single smooth mixed link–gluino antifield coefficient, independent of all three mass profiles, for which the exact residual on the one-form $L\,dO$, for every smooth link test $L$, is
$$
 \frac1{Z_0}\int L(1-\chi)P_f\,u\,dU. \tag{1}
$$
The coefficient is defined on the full original link space. In particular its restriction tests the charge-four sector on the same normalization $Z_0$. We give a construction using the unintegrated density without dividing by a vacuum Pfaffian.

### Transport of the coefficient before the mass probes

At a site $x$ take the scalar
$$
 \frac18\sum_{\substack{i=1,2,3\\\mathrm{spatial\ axes}}}
 [W_{i4}(x)+W_{i4}(x-\hat i)-2]
$$
and subtract its mean over the time circle at the same spatial site. Denote the resulting scalar by $\widetilde a_x$. For the site-spin-color component $I$ at $x$, form the odd density $D^I=\chi\rho\,\widetilde a_x\lambda^I(x)$ relative to product Haar and the fixed original Berezin frame. Source contraction uses the left Grassmann derivative $\partial_I O$. At fixed $U$,
$$
 \int d\lambda\,D^I\partial_I O=\chi u A_{f-\bar f}. \tag{2}
$$
Here $A_f$ is the temporal face sum in the translation-flux proof and $\bar f$ is the time average. In each slot the site Euler derivative of the centered mass $M-3$ is $2(M-3)+6$. The three-centered term vanishes by the exact $4k+2$ same-Weyl selection, including with the marked point fixed. All masses are even, so the three constant terms enter with the same sign. Centering $\widetilde a_x$ kills the static profiles separately. The factor $6/8=3/4$ gives (2).

For a spatial link $e$, take the pushforward current
$$
 \int_0^1(R_s)_*\big[\ell_e D^I\,dU\big]\,ds . \tag{3}
$$
The pushforward acts on the link argument of each Grassmann coefficient in the original frame. The gluino derivative of $O$ is link independent. Equation (2), translation invariance of $\chi u$, and $A_{f-\bar f}-A_{f-\bar f}\circ\tau^{-1}=P_f$ give, after contracting, spatial divergence $+\chi u P_f$. More precisely, before contraction the Haar divergence of (3) is the smooth density
$$
 F^I=D^I-(R_1)_*D^I. \tag{4}
$$
The endpoint fixes all temporal links. At fixed temporal links it permutes the spatial coordinates and applies fixed left and right multiplications. It is a smooth Haar-preserving diffeomorphism. The pushforwards respect site gauge transformations, including the free gluino slot when the Grassmann frame is transformed. Testing against a link function and differentiating $L(R_s U)$ gives the sign in (4). On the scalar pairing, the endpoint equals forward time translation followed by a site gauge transformation. This proves (4) and the projection also for non-invariant smooth $L$, using gauge averaging.

### Keeping the current inside the original positive gauge density

For a field with initial maximum face chord $\delta$, each varying oriented link or inverse along $R_s$ has first and second operator-norm derivatives bounded by $\theta=2\arcsin(\delta/2)$ and $\theta^2$. A four-link product thus has second derivative at most $16\theta^2$. At both endpoints each face chord is at most $\delta$. The Dirichlet Green kernel for $-d^2/ds^2$ on $[0,1]$ has integral $s(1-s)/2$. Applying it entrywise, with the operator norm after integration, yields
$$
 \|1-(R_sU)_p\|_{\rm op}\le \delta+8s(1-s)\theta^2
 \le \delta+2\theta^2\le \delta+8\delta^2\qquad (0\le\delta\le1/120).
$$
Here $\arcsin t\le2t$ on the required interval. For $\delta=1/240$ the upper bound is $31/7200<1/160$. The convolution collar of [the original gauge action](gauge_weight.md) is strictly positive on the closed chord ball $1/160$. Indeed the eigenangle of the principal square root is half the eigenangle of the face. Its chord is $\|1-U\|_{\rm op}/(2\cos(\theta/4))$, strictly below $1/240$ there because $\cos(\theta/4)>3/4$. An open Haar neighborhood of that square root makes both factors in the defining convolution positive. Thus the support of (3), including its closure, has a fixed face-chord margin inside $w_\beta>0$. On the full outer support the same argument gives the bound $2/225$ on the intermediate fundamental chord, an adjoint chord at most $4/225$ and the original Wilson-kernel estimate $H^2\ge 1-30(4/225)=7/15$. This last estimate controls the overlap index along the path without requiring positivity of the original gauge weight on the larger ball.

### Smooth primitive and an action coefficient on the original field space

Let $S$ average pushforwards by $U_e\mapsto k_e U_e$ on every link, with a product of smooth central probability kernels supported in $\|\log k_e\|_{\rm op}<1/3000$. On a link vector use the differential of that translation, which rotates its left-frame component by $\mathrm{Ad}_{k_e}$. On the Grassmann polynomial and free gluino label use the identity when translating the link argument. Then $S$ smooths every coefficient, commutes with link divergence in this density convention, and preserves site gauge covariance by conjugation of $k_e$ at its tail. For a smooth density $F^I$ from (4), average also the path currents
$$
 \int_0^1 (U\mapsto k^s U)_*\big[(\log k_e) F^I\,dU\big]\,ds ,
$$
with the same kernels. Their total divergence is $F^I-SF^I$ by testing along the path. Add these smooth currents to $S$ applied to (3), extending (3) by zero in its temporal link slots. Denote the resulting smooth mixed density by $J_e^I$. Its divergence is exactly $F^I$. Each of the four factors of a plaquette changes in operator norm by at most $1/3000$ under the extra translations, so its final chord is bounded by
$$
 \frac{31}{7200}+\frac4{3000}=\frac{203}{36000}<\frac1{160}.
$$
The same estimate covers the endpoint correction. We may therefore set $K_e^I=J_e^I/\rho$ on $w_\beta>0$ and extend by zero. The inverse used here is $\exp(-\lambda^TCD\lambda/2)/w_\beta$; it exists on the support also at a zero of the integrated Pfaffian. Compact support strictly inside that open region makes every extended coefficient smooth.

Add the mixed antifield $b_{e,k}\lambda_I^*(K_{e,k})^I$ with the orientation of [the density BV Laplacian](mixed_ghost_gauge_antifield_contacts.md), summing in the original link generator metric. Its contribution to the gluino-vector equation is minus the divergence of $J$ and hence pairs to $-\chi uP_f$. Its link-vector component pairs to zero on $dO$. This proves (1). The positive two-region charge-one seed used in [the separated mass proof](chiral_bilinear_separation_law.md) has plaquette chords tending to zero and strictly positive four-row coefficient on fine tori. At any such sufficiently fine cutoff positivity persists on an open neighborhood with $\chi=1$. The nonzero analytic $P_f$ cannot vanish on that neighborhood when the sampled first profile satisfies the temporal converse. Hence $\int\chi P_f^2u\,dU>0$; the cancellation removes a strictly positive Wilson reading on the physical charged sector.

Equation (1) leaves the boundary contribution $(1-\chi)P_fu$ on the original ensemble. Taking the supremum over the full lattice in $\chi$ prevents a local energy-density estimate from disposing of this term. The construction uses a full-time average, a configuration-space transport, and Haar smoothing. Bounds for a local, cutoff-uniform action coefficient, the complete link-vector equation and the other ghost components remain open.

OpenAI Codex derived the smooth coefficient. The centered pre-Berezin transport and curvature-margin arguments were independently developed with Codex reviewers `source_review` and `phase_review`.
