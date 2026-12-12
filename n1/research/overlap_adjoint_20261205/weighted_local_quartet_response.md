# A sixth-power bound for the total single-link response of one soft quartet

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex `thermal_scope`, derivation. Input main `711338ace6871c9688902a2d48390da301a02b10`. Use the original gauge law at $N=32b$, $V=N^4$, $\beta=4\log N/K_0$, and fixed terminal rank $r$. Let $0<s_0<g$ be fixed and consider the neutral fields with one quartet satisfying $2N\sigma_1\le s_0$, $2N\sigma_5\ge g$. Write $P$ for its four-complex-dimensional singular projection. At a link $e$, require all touching plaquettes to belong to a fixed compact subset of the positive collar. Let $a_e$ be the operator norm of the intrinsic chiral response below, maximized over real unit directions of the link Lie algebra. Then, uniformly for sufficiently large $N$,
$$
\frac1{Z_0}\int_{\substack{\nu=0,\ 2N\sigma_1\le s_0\\2N\sigma_5\ge g}}
 T_b(U)\!
 \sum_{\substack{e\ \mathrm{positive\ fine\ links}\\\mathrm{touching\ plaquettes\ in\ the\ compact\ collar}}}
 a_e(U)^6\,d\mu_\beta(U)\le C_{r,s_0,g}.
$$
The constant also depends on the fixed collar and Lie algebra metric. The physical top density is $T_b$, the original single Majorana vacuum integral is $Z_0$, and $d\mu_\beta$ includes the original Haar, Wilson and collar factors. The inequality covers arbitrarily weak local responses with their displayed weights.

**Intrinsic derivative and its stability.** At an eligible field vary a single link by $U_e(t)=\exp(tX/N)U_e$ for a fixed Lie algebra unit vector $X$. Set $M=2ND$. Along a uniformly small interval about zero the four low modes remain separated. Choose paired orthonormal chiral columns $W_0$ for the initial low plane. Project these columns into the moving plane and orthonormalize by the positive inverse square root of their Gram matrix. The resulting isometry $W(t)$ has $W'(0)=P'(0)W_0$ orthogonal to the original low plane, since $PP'P=0$. In these frames set $M_P=W^\dagger M W$ and take the negative-from-positive quaternionic entry of $M_P(1-M_P/(2N))^{-1}$, denoting it by $y(t)$. The singular value in this quartet obeys $\sigma_1=|y|/\sqrt{4N^2+|y|^2}$. [Low Cayley coordinates](quartet_gauge_variation.md)

The negative-from-positive entry of
$$
(1-M_P/(2N))^{-1}
 W^\dagger (\partial_t M)W
(1-M_P/(2N))^{-1}
$$
at the base is its intrinsic derivative. Indeed the differentiated frames at the base have zero low component. Each orthonormal chiral frame conjugates the two sides by isometries, preserving the norm. Write $a_{e,X}=|y'(0)|$. This construction is linear in $X$ before taking the norm, so $a_e\le\sqrt3\max_X a_{e,X}$ when the maximum on the right is over a fixed orthonormal Lie basis of three axes. The full $a_e$ maximized over the unit sphere is invariant under changes of gauge frame.

All first two derivatives of $M(t)-M(0)$ along this path are bounded uniformly. Each differentiated Wilson stencil is supported on the two endpoints with norm at most $C/N$, and the Wilson sign contour has uniformly bounded resolvents. For the Hermitian matrix $\mathrm{chir}\,M$ the projection onto the isolated cluster follows by a fixed contour between $s_0$ and $g$. The projection, its product with $M$, and their first two derivatives are uniformly bounded on a smaller interval; the resolvent formula for the restricted Hermitian product uses the contour variable in its numerator. Multiplying by chirality gives $MP$. This proves uniform first two derivative bounds for the projected frames, $M_P$, and $y$. It also proves
$$
\big|a_{e,X}(U(t))-a_{e,X}(U(0))\big|\le C|t| .
$$
To see the last assertion, evaluate the displayed intrinsic derivative at the two fields using the same moving isometry. The one-axis left translations compose, so $\partial_t M$ is the required tangent at either field. Its difference, the frame difference and the two restricted inverse differences are bounded by $C|t|$. In particular the estimate compares intrinsic norms even when a chosen moving frame has a nonzero connection term at a later parameter.

At any endpoint with this separated cluster there is also the uniform bound
$$
\sum_{\substack{e,X\\\mathrm{fine\ links\ and\ three\ Lie\ axes}}}
       a_{e,X}^2\le C .
$$
Indeed $\partial_t M=2\partial_{e,X}D$ for unit *unscaled* link angle in the derivative on the right. The bounded low inverses in the intrinsic formula reduce the estimate to the squared Hilbert–Schmidt norms of $(\partial_{e,X}D)P$. Write the Wilson sign derivative as the contour integral of $R(\partial_{e,X}H)R$ times the bounded Clifford factor, with $R$ the Wilson resolvent. Each support of $\partial_{e,X}H$ meets two sites, its norm is bounded, and each site meets a bounded number of these supports. Cauchy–Schwarz along the finite contour and summation bound the result by a constant times $\sup\|RP\|_{\rm HS}^2\le C\operatorname{rank}P$. A single $P$ is used for all endpoint links.

**Opening one component and summing the scales.** For a fixed axis split $a_{e,X}>0$ into disjoint dyadic intervals $(\eta,2\eta]$ below its uniform upper bound. Put $t=\eta u$, with $u$ uniform in a fixed interval $[-c,c]$. Take $c>0$ sufficiently small for the preceding estimates and for the perturbed plaquettes to remain in a larger compact subcollar. The real component of $y$ in the unit direction $y'(0)/|y'(0)|$ has derivative at least $\eta/2$ throughout this interval in $t$. The set where the absolute value of that real component is below $c\eta^2/4$ has $t$-length at most $c\eta$. Thus on at least half the interval $|y(t)|\ge c\eta^2/4$. At every endpoint $a_{e,X}(U(t))$ is between $\eta/2$ and $3\eta$, after reducing $c$.

Let $p_{\rm hard}$ be the product of the square roots of the singular values numbered five and higher. The [ordered physical-word bound](ordered_source_minors.md) gives $T_b\le C_r p_{\rm hard}/N^2$ in the stated starting class. Indeed the quartet factors have floor $32/N$ and the remaining terminal replacements cost bounded ratios by the hard gap $g/(2N)$. The trace norm change of $D$ is at most $C|t|/N$ by the Wilson contour and the bounded rank of the changed stencil. The sum of ordered absolute singular displacements obeys this same trace-norm bound. Consequently the two hard products have bounded ratio: all their singular values stay above a fixed constant divided by $N$. Only finitely many plaquette factors change, with absolute logarithmic cost at most $C(1+\beta)|t|/N$. At the indicated half of the endpoints $p_0=p_{\rm hard}\sigma_1^2\ge c'\eta^4 p_{\rm hard}/N^2$, with a constant uniform across the dyadic scales.

Write $w$ for the gauge density relative to product Haar. These facts bound $a_{e,X}^6T_b(U)w(U)$ on the given dyadic event by $C\eta^2$ times the uniform $u$-average of $p_0(U(\eta u))w(U(\eta u))$. In the integral for each fixed $u,e,X,\eta$, the change $U\mapsto U(\eta u)$ is a left Haar translation independent of $U$. Keep the original event indicator after this change. At any resulting field it requires the endpoint value of $a_{e,X}$ to lie between $\eta/2$ and $3\eta$. Each $e,X$ therefore occurs in only a bounded number of dyadic intervals and their $\eta^2$ sum is at most $C a_{e,X}^2$ there. All eligible preimages give the same four lowest singular coordinates as the endpoint cluster. Tonelli's theorem and the endpoint squared-norm sum bound all translated integrals together by $C Z_0$. Finally $a_e^6\le27\sum_X a_{e,X}^6$, proving the claim. In particular the original top mass over fields with any eligible $a_e\ge\eta_0>0$ costs at most $C\eta_0^{-6}Z_0$. Removing the derivative weights for arbitrarily small responses remains open.

Signed by OpenAI Codex, investigator `thermal_scope`.
