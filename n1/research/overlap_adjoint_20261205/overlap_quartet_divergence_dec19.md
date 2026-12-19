# A simultaneous link estimate for the neutral quartet in vacuum units

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

## 1. The integrated estimate

Use [the November half overlap, spin structure and complete gauge law](overlap_link_fisher_dec19.md)
with $N=32b$, $b=3^j$, $V=N^4$ and $\beta/\log N$ in a compact
positive interval. Write $G=2N\,\mathrm{chir}\,D$ so $G^2=4N^2D^*D$.
Use the neutral sector and the singular values of $D$ in increasing
order with complex multiplicity. Fix $0<s_0<g$ and restrict to
$$
                  2N\sigma_1\le s_0,\qquad 2N\sigma_5\ge g .          \tag{1}
$$
The four slots are one **exact quartet**,
$\sigma_1=\sigma_2=\sigma_3=\sigma_4$, with one quaternionic
line of each chirality. Indeed below one the nonzero singular
spaces split into antiunitary pairs in each chirality matched by
the off-diagonal Cayley block, as in
[paired visibility](terminal_paired_visibility.md). At zero
neutrality gives equal dimensions and the antiunitary pairs are
still present. Thus (1) forces one such quartet for large $N$.
The projection $P$ onto these four low slots commutes with chirality
and reduces $G$. Let $p_{\rm hard}$ be the product of the square
roots of the remaining singular values of $D$. With $d\mu_\beta$
the original Haar and plaquette weight and $Z_0$ the original
unsquared massless partition integral, use the measure
$$
 d\nu=\frac{p_{\rm hard}}{4N^2 Z_0}\,d\mu_\beta,\qquad
 \int_{(1)}\tfrac14\|PGP\|_{\rm HS}^2\,d\nu
 =\frac1{Z_0}\int_{(1)}p_0\,d\mu_\beta\le1 .                          \tag{2}
$$
Indeed $\|PGP\|_{\rm HS}^2=4(2N\sigma_1)^2$ and
$p_0=p_{\rm hard}\sigma_1^2$, including accidental zeros.
The same bound holds on any relaxed separated window. By
[ordered minors (1)–(2)](ordered_source_minors.md), on (1) the
absolute value of every fixed terminal reading in vacuum units
is bounded as a measure by $C\,d\nu$, including the top word.

For a positive link $e$ let $w_e$ multiply each site's twelve
coordinates by the exponential of $-\mu$ times its graph distance
to the nearer endpoint. Take $\mu>0$ fixed sufficiently small.
Write
$$
 h_e=\operatorname{Tr}(w_e P),\qquad
 d_e=\frac{\beta}{N^2}+\operatorname{Tr}\big(w_e(1+G^2)^{-1}\big).
                                                                         \tag{3}
$$
Use a single label $i$ for a positive link with one of its three
orthonormal axes in the unit sphere metric of the link calculation.
The corresponding derivative acts by left multiplication by
$\exp(t\,\mathrm i\sigma_k/N)$, with $\sigma_k$ a Pauli matrix.
Write $h_i,d_i$ for (3) on that link, $G_i$ for this derivative
of $G$ and $A_i=PG_iP$. Fix any compact subcollar in the open
positive plaquette support. A link is eligible if every incident
face belongs to it. For **every** $\alpha>0$,
$$
 \boxed{\displaystyle
 \int_{(1)}
 \sum_{\substack{i\ \mathrm{eligible\ link\ axes}\\h_i\le\alpha d_i}}
       \frac{\|A_i\|_{\rm HS}^4}{\alpha^2d_i^3}\,d\nu\le C .}             \tag{4}
$$
The constant is uniform in $\alpha$ and the cutoff. It may depend
on the fixed windows, subcollar, coupling interval and $\mu$.

In particular let $\mathcal E$ be the event that **some** subset
of eligible links has total $d_e$ at most $D_*$ and total
$(\sum_{i\ {\rm axes\ of}\ e}\|A_i\|_{\rm HS}^2)^{1/2}$ at least
$r_*>0$. These square roots are invariant under gauge frame changes.
Then
$$
                  \nu\big((1)\cap\mathcal E\big)
                       \le C D_* r_*^{-5}.                            \tag{5}
$$
For example require at least $\theta V$ eligible links with
$d_e\le C_0\beta/N^2$ and individual link response at least
$\kappa/V$. There are $4V$ positive links. Use their qualifying
subset in (5) with
$$
 r_*=\theta V\kappa/V=\theta\kappa,\qquad
 D_*=4V C_0\beta/N^2=4 C_0N^2\beta .
$$
The $\nu$ mass of this event within (1) is at most
$4C C_0(\theta\kappa)^{-5}N^2\beta$. No hard-column condition
on other links is used.

## 2. Local estimates for the moving plane

Put $B_i=w_i^{1/2}$ and $J=(1+G^2)^{-1/2}$, using the underlying
link for $w_i$. We have $h_i\le C d_i$, $d_i\le C$ and
$\sum_{i\ {\rm link\ axes}}h_i\le C$, since the sum of all $w_i$
at any site is bounded. Enlarge the window with strict margins
to $s_1=s_0+(g-s_0)/3$, $g_1=g-(g-s_0)/3$ in (1). Thus the
circle of radius $(s_0+g)/2$ stays at distance at least
$(g-s_0)/6$ from the real spectrum on the enlarged window,
independently of $N$. All estimates here hold on this window. There are symmetric nonnegative numbers $k_{ij}$
with
$$
 \begin{aligned}
 \sum_{\substack{j\\\mathrm{link\ axes}}}k_{ij}^2&\le C d_i,\\
 \|A_i\|_{\rm HS}&\le C h_i,\qquad
 \|\partial_j P\|_{\rm HS}\le C\sqrt{d_j h_j},\\
 |\partial_j h_i|+\|P(\partial_j A_i)P\|_{\rm HS}
       &\le C\sqrt{h_i h_j}\,k_{ij},\\
 |\partial_j d_i|&\le C\sqrt{d_i d_j}\,k_{ij}.
 \end{aligned}                                                        \tag{6}
$$
Quantities here are calculated in a fixed ambient fine basis.
We give the details to keep the dependence on $d_i$ local.

Use the original [nearest-neighbor Wilson stencil and sign gap](plaquette_low_mode_count.md).
In the positive and reverse hops the link-dependent factors are
$\operatorname{Ad}U_e$ and $\operatorname{Ad}U_e^{-1}$,
respectively, with fixed spin factors and the seam signs. Their
scaled derivatives act by left and negative right multiplication
by $\operatorname{ad}_{\mathrm i\sigma_k}/N$ respectively.
A second differentiation contributes one more such factor on
the same link. The bound $H^2\ge1/2$ and the uniform stencil
norm allow one fixed contour around the positive spectrum of $H$.
Its resolvent has site blocks bounded by
$C e^{-c\,\mathrm{dist}(x,y)}$ on its fixed contour. Indeed
conjugation by an exponential distance weight changes its stencil
by at most $C(e^c-1)$ in operator norm, and Neumann inversion
applies for small $c$. The differentiated Wilson stencil on link
$i$ is supported on its two endpoints with norm $C/N$ at first
order and $C/N^2$ at second order. Its mixed second derivative
vanishes for distinct links. The two resolvents around one
insertion, or three around two ordered insertions, with the
prefactor $2N$, give
$$
 G_i=B_i L_i B_i,\qquad
 \partial_jG_i=B_i L_{ij} B_j+B_j\widetilde L_{ij} B_i,
 \quad
 \|L_i\|\le C,\quad
 \|L_{ij}\|+\|\widetilde L_{ij}\|
       \le C e^{-c'\,\mathrm{dist}(i,j)}/N .                          \tag{7}
$$
Distance here is the minimum between the two pairs of endpoints.
For example the two outer kernels decay exponentially from their
respective endpoints, so multiplication by $B_i^{-1},B_j^{-1}$
at the two ends leaves square-summable kernels for $\mu<c$.
The middle Wilson resolvent supplies the displayed separation.
On one link the stencil second derivative is included in (7).

For $\zeta$ on a fixed circle of radius between $s_1$ and $g_1$
let $R_\zeta=(\zeta-G)^{-1}$. Also use $\zeta=\mathrm i,-\mathrm i$
separately, moving the radius if necessary. Take $k_{ij}$ to be
the sum of $N^{-1}e^{-c'\,\mathrm{dist}(i,j)}$ and the norms
$\|B_iR_\zeta B_j\|_{\rm HS}$ at the two isolated arguments and
in $L^2$ of arc length on the circle. Conjugation symmetry makes
this symmetric. Since $|R_\zeta|\le C J$ and $\sum_{j\ {\rm link\ axes}} B_j^2\le C1$,
summing squares gives the first bound of (6). The Riesz formula
for $(1-P)(\partial_jP)P$ inserts $G_j$ between two resolvents.
For the full derivative use $\|R_\zeta B_j\|_{\rm HS}\le C\sqrt{d_j}$
and $\|B_jR_\zeta P\|_{\rm HS}\le C\sqrt{h_j}$ on the two sides.
For $\|B_i(\partial_jP)P\|_{\rm HS}$ integrate
$B_i R_\zeta G_j R_\zeta P$ directly, with bound
$C k_{ij}\sqrt{h_j}$. Differentiating $h_i=\|B_iP\|_{\rm HS}^2$
uses only this off-diagonal block in the trace. For the two
outer derivatives in $P(\partial_j A_i)P$ use this same bound
alongside $\|B_iP\|_{\rm HS}=\sqrt{h_i}$. The middle derivative
uses (7). Finally differentiate
$d_i-\beta/N^2=\|R_{\mathrm i} B_i\|_{\rm HS}^2$.
The inserted product has norm bounded by
$C\sqrt{d_j}\|B_jR_{\mathrm i}B_i\|_{\rm HS}$, proving (6).

## 3. Curvature of the integration weight

Use the product Riemannian metric in which the scaled axes are
orthonormal. Its volume is a constant times Haar. Write $\Phi$
for minus the logarithm of the density of (2) relative to that
volume on its positive open set. For each real tangent array $v$
supported on links whose incident plaquettes belong to a slightly
larger compact subcollar,
$$
 \left|(\operatorname{Ric}+\operatorname{Hess}\Phi)(v,v)\right|
              \le C\sum_{\substack{i\\\mathrm{link\ axes}}}d_i |v_i|^2.
                                                                         \tag{8}
$$
The sphere Ricci term is $2/N^2$ per axis. The six incident
plaquettes and the scaled derivatives give
$C(1+\beta)/N^2$ per axis for the gauge Hessian by bounded overlap.

For the hard part follow the [trace Hessian calculation](gaussian_hard_hessian_poincare.md)
on the two spectral intervals. We spell out the replacement of the
uniform hard column estimate. Along the product geodesic with
initial velocity $v$, the first derivative $G'$ satisfies
$$
                   \|JG'\|_{\rm HS}^2\le C\sum_{i\ {\rm link\ axes}} d_i|v_i|^2 .          \tag{9}
$$
Indeed the row operator of blocks $B_i$ has bounded norm since
$\sum_{i\ {\rm link\ axes}} B_i^2\le C1$. Factor $JG'$ as the block row with entries
$v_i J B_i L_i$ times the column with entries $B_i$ in (7).
The squared Hilbert–Schmidt norm of the first row is bounded by
the right side. Use the smooth trace function $f$ equal to zero
near the low spectrum and to $\tfrac12\log|\lambda|$ near the
hard spectrum. Then
$\log p_{\rm hard}=\operatorname{Tr} f(G)-(12V-4)\log(2N)/2$.
The first divided difference of $f'$ is bounded in modulus by
$C(1+\lambda^2)^{-1/2}(1+\lambda'^2)^{-1/2}$ on the two clusters.
On two hard arguments this follows from $-1/(2\lambda\lambda')$,
on a mixed pair from the uniform gap, and on two low arguments
it vanishes. Thus the part of the trace Hessian quadratic in $G'$
is bounded by (9), using the arithmetic mean of the squares of
these two weights. The remaining term is
$\operatorname{Tr}(f'(G)G'')$. Since $|f'(G)|\le C J$, the trace
of each term in (7) against $f'(G)$ is bounded by
$C N^{-1}e^{-c'\mathrm{dist}(i,j)}\min(\sqrt{d_i},\sqrt{d_j})$,
by Hilbert–Schmidt on the two endpoint factors and
$\operatorname{Tr}w_i\le C$. This is at most
$C e^{-c'\mathrm{dist}(i,j)}\sqrt{d_i d_j}$ since
$d_i,d_j\ge N^{-2}$ eventually. Summing the geodesic second
derivative uses the summable exponential and proves (8).

Choose a Lipschitz cutoff $\chi$ equal to one on (1), supported
strictly within the enlarged separated window, depending on the
two scaled ordered singular values and restricted to index zero.
It satisfies almost everywhere
$$
                   \sum_{i\ {\rm link\ axes}} |\partial_i\chi|^2/d_i\le C.                \tag{10}
$$
For either ordered absolute eigenvalue at bounded height its
directional variation is bounded by the norm of $G'$ compressed
to the relevant signed eigenspaces, also at a tie by finite
Hermitian perturbation theory. Each such compression is bounded
by $C\|JG'\|_{\rm HS}$ because the height is bounded. Choose the
one-variable cutoffs with derivative only at bounded heights.
This proves (10) by (9) and duality. More explicitly, at a fixed field let $\Pi$
be the eigenprojection of $G$ at a signed value $\lambda$. At
that fixed cutoff, solution of the complementary eigenvector
equation for $G+tG'+O(t^2)$ gives an orthogonal component of
norm $O(|t|)$ and the projected equation on $\Pi$ has matrix
$\lambda\Pi+t\Pi G'\Pi+O(t^2)$. The remainder may depend on the
next spacing. Taking the directional limit first leaves slopes
bounded by $\|\Pi G'\Pi\|\le\sqrt{1+\lambda^2}\|JG'\|_{\rm HS}$,
independently of that spacing. Absolute values and ordering at
ties preserve the largest slope bound. At differentiability
points of the composite Lipschitz cutoff apply this to every
velocity and use the weighted Euclidean dual norm. The index is locally constant
throughout the closed gauge support by the Wilson gap.

## 4. Weighted divergence

Use the real Hilbert product of ambient Hermitian matrices given by
the real part of the trace product. For a vector field $F$ with
values in this fixed matrix space write
$\operatorname{div}_\nu F=\operatorname{div}F-d\Phi(F)$ componentwise.
Integration by parts gives
$$
 \int\|\operatorname{div}_\nu F\|_{\rm HS}^2\,d\nu
 =\int\left[
 \sum_{\substack{i,j\\\mathrm{link\ axes}}}
       \langle\nabla_j F_i,\nabla_i F_j\rangle
 +(\operatorname{Ric}+\operatorname{Hess}\Phi)(F,F)\right]d\nu .       \tag{11}
$$
The last term sums the scalar bilinear form over an orthonormal
real matrix basis. To verify (11) in normal coordinates, integrate
one divergence onto the other, commute the two covariant
derivatives in the differentiated divergence to get the Ricci
term, and differentiate $-d\Phi(F)$ to get the Hessian and the
drift. The drift combines with the reversed divergence in the
remaining derivative to give the first term by a second integration
by parts. Equivalently, for a scalar vector field the contracted
commutator is
$\nabla_j\nabla_i F^i=\nabla_i\nabla_j F^i-\operatorname{Ric}_{jk}F^k$.

Use a smooth cutoff $\xi_i$ in the incident plaquettes, one on
eligible links and supported on the larger compact subcollar in
(8). It is common to all three axes of each link. Its derivative
vanishes away from a bounded neighborhood and has size $C/N$.
Use a smooth $\theta$ between zero and one, equal to one up to one
and zero from two on. Put
$$
 \phi_i=\chi\,\xi_i\,\theta(h_i/(\alpha d_i)),\qquad
 u_i=\|A_i\|_{\rm HS}/(\alpha d_i),\qquad
 F_i=\phi_i^2\,u_i^2 A_i/d_i,\qquad
 S=\sum_{\substack{i\\\mathrm{link\ axes}}}\phi_i^2\alpha^2d_i u_i^4 .
                                                                         \tag{12}
$$
Where $\phi_i$ or its derivative is active, $u_i\le C$ by (6).
All fields vanish outside the separated window. The formula (11)
applies here even if some other plaquettes approach the boundary.
One justification is to add $\epsilon>0$ to each individual collar
factor, using a smooth global cutoff equal to one near the original
closed gauge support and supported inside a neighborhood with
uniform Wilson gap. Such a neighborhood exists at each finite
cutoff. Use the cutoff on $F$ and extend the hard potential smoothly
from its support inside the enlarged window. The resulting volume
density is smooth and positive everywhere. On the active link
components all incident factors have a fixed positive margin,
including in the drift and the Hessian. Here are bounds for this
limit. Fix $N,\alpha$ first. On the compact extended window the
positive spectral distances just used bound $G,P$ and their first
derivatives. The floor $d_i\ge\beta/N^2$ bounds the denominators
and their first derivatives in (12) by finite constants at this
cutoff. The cutoff Lipschitz norms and the first two derivatives
of the extended hard potential are bounded there, independently
of $\epsilon$. For $0<\epsilon\le1$ all volume densities are
bounded by a finite constant at this cutoff. Wherever $F_i$ is
nonzero each incident $w$ is at least some fixed $c>0$. The
absolute first and second derivatives of $\log(w+\epsilon)$
there cost at most
$\|\partial w\|_\infty/c$ and
$\|\partial^2w\|_\infty/c+\|\partial w\|_\infty^2/c^2$ in a fixed
smooth frame, with the bounded frame connection added. Other
plaquettes have zero derivative along that component. Thus the
drift contracted with $F$ and the Hessian contracted with $F,F$
are bounded independently of $\epsilon$ everywhere. No collar
logarithm multiplies a differentiated $F$ in the right side of
(11). The whole integrands against Haar admit a constant
majorant depending on $N,\alpha$ only, with the fixed window and
collar understood. Wherever an original collar vanishes the
volume factor tends to zero. Elsewhere the auxiliary cutoff is
identically one in a neighborhood. Dominated convergence on the
compact manifold therefore gives (11) exactly, without boundary
flux. Uniform estimates in $N,\alpha$ are used only after this
limit. Lipschitz cutoffs follow by local smooth approximation
in first Sobolev norm before the limit, or by (11) for the
approximants at fixed $\epsilon$. Use the same extension in the
first-order integration by parts below.

We claim pointwise, almost everywhere,
$$
 \sum_{i\ {\rm link\ axes}} d_i\|F_i\|_{\rm HS}^2+
 \sum_{\substack{i,j\ \mathrm{link\ axes}\\\phi_i\phi_j\ne0}}
       \frac{d_i}{d_j}\|\nabla_j F_i\|_{\rm HS}^2\le C S .            \tag{13}
$$
For the first term use $\|F_i\|_{\rm HS}=\phi_i^2\alpha u_i^3$.
For the second term the connection on link axes costs $C/N$
and mixes only the three axes of the same link, where the weights
agree. It is covered by the first term. In the ambient matrix
derivative only the off-plane blocks are missing from
$P(\partial_j F_i)P$. Their norms are at most
$C\sqrt{d_j h_j}\|F_i\|_{\rm HS}$ by (6) and $F_i=PF_iP$.
The weighted sum is again bounded by the first term times
$C\sum_{j\ {\rm link\ axes}} h_j\le C'$.

It remains to estimate the compressed derivative. For $i,j$ with
$\phi_i\phi_j\ne0$, (6) gives
$$
 \begin{aligned}
 \|P(\partial_j A_i)P\|_{\rm HS} &\le C\alpha\sqrt{d_i d_j}\,k_{ij},\\
 |\partial_j\log d_i|+|\partial_j(h_i/(\alpha d_i))|
                  &\le C\sqrt{d_j/d_i}\,k_{ij}.
 \end{aligned}                                                        \tag{14}
$$
In (11) the mixed product vanishes if either cutoff is zero,
apart from the connection already bounded above. The cutoff for
$h_i$ is common to all axes of the link. Thus in the mixed product
we can restrict both indices to these active axes. With this
restriction the internal derivatives of $A_i,d_i$ and $\theta$
in (12) cost at most
$C \phi_i\alpha u_i^2\sqrt{d_j/d_i}\,k_{ij}$ by (14), using the
derivative of $A\mapsto\|A\|_{\rm HS}^2 A$ bounded by
$3\|A\|_{\rm HS}^2$. Squaring and summing with $d_i/d_j$
costs $C S$ by (6). The derivatives of $\chi$ and $\xi_i$
cost $C\phi_i\alpha u_i^3(|\partial_j\chi|+|\partial_j\xi_i|)$,
whose weighted square sum costs $C S$ by (10) and
$d_j\ge N^{-2}$. This proves the restricted estimate used in (11).

Apply Cauchy–Schwarz with reciprocal weights $d_i/d_j,d_j/d_i$
in the mixed product. By (8), (11) and (13),
$$
                  \int\|\operatorname{div}_\nu F\|_{\rm HS}^2\,d\nu
                         \le C\int S\,d\nu .
$$
The compression of $\partial_i(PGP)$ to $P$ is exactly $A_i$.
Therefore
$$
 \int S\,d\nu
   =-\int\langle PGP,\operatorname{div}_\nu F\rangle\,d\nu
   \le 2\left(C\int S\,d\nu\right)^{1/2}                              \tag{15}
$$
by (2) on the enlarged window. The integral is finite at every
fixed cutoff before dividing, since $d_i\ge\beta/N^2$.
On (1) and the indicated links (12) includes (4). This proves (4).

## 5. Recovering a sum of responses

Use all three axes on the links witnessing $\mathcal E$. Their
$\|A_i\|_{\rm HS}$ sum is at least $r_*$ and their $d_i$ sum at
most $3D_*$. By (6) the axes with
$h_i/d_i\le t=r_*/(6C D_*)$ contribute at most $r_*/2$, using
the constant in $\|A_i\|_{\rm HS}\le C h_i$. For $\alpha=2^m t$,
$m=1,2,\ldots$, split the others into
$\alpha/2<h_i/d_i\le\alpha$. Define $W_\alpha$ to be the integrand
sum in (4) over **all** eligible axes up to $\alpha$. On the band,
$\alpha^2d_i^3<(2h_i)^3/\alpha=8 h_i^3/\alpha$. Hölder over all the remaining
axes gives
$$
 (r_*/2)^4
   \le 8\left(\sum_{\substack{i\\\mathrm{link\ axes}}}h_i\right)^3
         \sum_{\substack{m\ge1\\\mathrm{dyadic\ bands}}}
             \frac{W_{2^mt}}{2^m t}.
$$
By (4) the integral of the right side is at most $C/t$, which
proves (5). The subset never enters the differentiation.

For comparison, the [two-sided single-link estimate](two_sided_local_quartet_response.md)
uses the intrinsic low Cayley derivative $a_e$. Its Wilson contour
weight is bounded by $C h_e$ here by exponential decay. The two
restricted Cayley inverse factors have singular values
$(1-\sigma_1^2)^{-1/2}$, so $a_e$ and the link response in (5)
are comparable on (1) with the original fixed metric conversion.
With $a_e$ and the low density bounded above and below by fixed
multiples of $1/V$ on a positive fraction of the links and bounded
above by $C/V$ throughout, the old weight with the spatial
denominator has size $V^{-2}$ if the response is controlled by
that density. The new mass price $C N^2\beta$ on the stated
regular columns still grows. The next question is whether the
actual transported visibility can pay it.

Signed by OpenAI Codex GPT-6 /root.
