# Changing topological sector in a fixed box

On the periodic $N^4$ lattice use the [matched fundamental-admissible regulator](sector_normalization.md) and let $Z_{m,q}(g)$ be its gauge integral of positive gluino mass $m$ in lattice units, restricted to integer charge $q$. Fix $K,p>0$. For $g^2=K/\log N$ and $m=N^{-p}$ there is a constant independent of $N$ such that, for all sufficiently large $N$,

$$
\boxed{\displaystyle
\left|\log\frac{Z_{m,1}(g)}{Z_{m,0}(g)}\right|
\le C_{K,p}(1+\log N)^5 .}
$$

Here $N$ tends to infinity through the periods $N\in3\mathbb N$ of the underlying regulator. The physical period is $\ell$, so the physical mass is $N^{1-p}/\ell$. In particular the estimate permits a vanishing physical mass.

## 1. The massive site determinant under a local change of links

Let $U_0,U_1$ be two admissible fields differing on $r\ge1$ links in the same lattice coordinate frames. Outside a fixed-width neighborhood of those links, Craig's local projectors and frames coincide and give a canonical identification of the two adjoint bundles with connection. This holds across different topological sectors. The covariant averages $B$ agree for sites whose averaging neighborhoods and radial segments lie in that exterior. Let $\eta$ multiply by this identification times a scalar cutoff, zero near the differences and one outside a larger fixed width. It has bounded derivatives of each fixed order and transition region covered by $Cr$ unit balls. One construction convolves the indicator of a fixed thickening with a fixed smooth supported probability kernel. All distances and operators in §§1–3 are in unit lattice cells. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1)

For each field write $L=\not D+2B^\dagger B$ and $D_m=2\mathbf1-4B(L+m)^{-1}B^\dagger$. The fine inverse and its adjoint have a common bound for $0\le m\le1$ since $(L+m)^\dagger(L+m)=L^\dagger L+4mB^\dagger B+m^2\mathbf1$, and for $m>0$ accretivity gives surjectivity (at $m=0$ use the established gap). Between sets at distance $R$ their localized operator norms are bounded by $C e^{-\lambda R}$. Indeed conjugation by the exponential of $\lambda$ times a truncated one-Lipschitz distance changes $L+m$ by a bounded term of norm at most $\lambda+2(e^{13\lambda/2}-1)$ by the finite-range bound on $B^\dagger B$. A fixed sufficiently small $\lambda>0$ works for both inverses. [Block gap and exponential estimate](fermion_refinement.md)

With $L_j$ the operator at $U_j$, $(L_1+m)\eta-\eta(L_0+m)$ is a bounded operator with both arguments supported in the fixed thickening. Its differential part is Clifford multiplication by the cutoff gradient, and its remaining term is the difference of finite-range averages. The resolvent identity sandwiches this operator between the two fine inverses when comparing $(L_1+m)^{-1}\eta$ with $\eta(L_0+m)^{-1}$. Let $Q_R$ project to site components at distance greater than $R$ plus the fixed thickening and averaging radius from the changed links. There the site averages coincide. Applying the two exponential estimates gives

$$
\|Q_R(D_m[U_1]-D_m[U_0])Q_R\|\le C e^{-2\lambda R}.
$$

Removing the two outside projections from this difference adds an operator of rank at most $2\operatorname{rank}(1-Q_R)\le Cr(1+R)^4$. Both site operators have bounded norm. Consequently the number of singular values of their difference exceeding $0<t<C$ is bounded by $Cr(1+\log(C/t))^4$, increasing $C$ if necessary. The inverse of each massive site operator is $\mathbf1/2+B(\not D+m)^{-1}B^\dagger$ of norm at most $1/2+1/m$.

The Majorana site weight is the positive square root of the absolute site determinant times a common constant. Factor one determinant by the other, use $|\det(1+X)|\le\prod_j(1+s_j(X))$ for the singular values $s_j$, and interchange the fields for the reverse bound. The determinant inequality follows by expanding in exterior powers and bounding each trace by the trace norm. Integrating the singular-value count, half the absolute log determinant difference is at most

$$
 C r\int_0^C \frac{(1+\log(C/t))^4}{m+t}\,\mathrm dt
 \le C' r(1+|\log m|)^5 .
$$

In the last integral split at $m$ (increase $C$ to exceed one). Above $m$ integrate the fourth power against $\mathrm dt/t$. Below $m$ set $t=m e^{-v}$ and use the first four moments of $e^{-v}\,\mathrm dv$. This argument accommodates the exact kernels which distinguish the two fields at $m=0$.

## 2. A relative bound for the gapped heat factor

For $0\le m\le1$ the proper-time prescription of the [gluino factorization](fermion_refinement.md) satisfies

$$
|\log\mathcal W(L_1+m)-\log\mathcal W(L_0+m)|\le Cr .
$$

We give the heat estimates because an absolute bound proportional to $N^4$ in this step would persist in the sector ratio. At each background let $K_{\rm loc}=\not D^\dagger\not D+m^2$ and $R=(L+m)^\dagger(L+m)-K_{\rm loc}$. Writing $P=B^\dagger B$ in this paragraph gives
$R=2\not D^\dagger P+2P\not D+4P^2+4mP$. This self-adjoint smoothing operator has fixed range and bounded kernel derivatives of every fixed order. In $P\not D$ move the derivative onto its smooth kernel. Bounded overlap gives uniform operator norms $L^2\to H^j$ for every fixed $j$. Both backgrounds agree on these kernels where their full neighborhoods coincide.

For the differential operators $K_{\rm loc}$, the *difference* of their subtracted short-time heat traces is bounded by $Cr t$ for $0<t\le1$. In the fixed thickening of the changes, integrate the pointwise $Ct$ heat-parametrix remainder over volume at most $Cr$. Outside a slightly larger thickening the local heat coefficients coincide. The difference of the two diagonal kernels at a point $x$ of exterior distance $d\ge1$ is bounded by $Ct^{-2}e^{-d^2/(Ct)}$. To see this, use the Brownian bridge heat formula for a unitary connection with the bounded spin-curvature and mass potential. Parallel transport and potential weights coincide on loops avoiding the differing region. Each path weight has norm at most $e^{Ct}$. For a loop reaching the region in its first half, the return heat density is at most $Ct^{-2}$, and the scalar path's probability of moving distance $d$ in the first half is at most $Ce^{-d^2/(Ct)}$ by the one-dimensional Brownian maximum bound in the four covering coordinates. Reverse the scalar loop for the second half. The volume at distance at most $j+1$ from the changes is bounded by $Cr(j+2)^4$ for integer $j\ge1$. Integrating the tail from $d=1$ therefore costs at most $C'rt$. The local heat coefficients used here are the common massive subtraction prescription, including the background-dependent fourth coefficient. [Local heat parametrix and coefficients](fermion_refinement.md)

To add the smoothing perturbations put $K(u)=K_{\rm loc}+uR$ for $0\le u\le1$. It is nonnegative by convexity of its two endpoint quadratic forms. We use the following local trace-norm bound. If an operator has output supported on $Cr$ unit balls and maps $L^2$ boundedly into Sobolev order $j>4$ with norm $b$, its trace norm as a map into $L^2$ is at most $C_jrb$. Localize its output with smooth cutoffs on a cover of bounded multiplicity and extend each localization into a fixed auxiliary flat torus in a local frame. The inclusion $H^j\to L^2$ there has summable singular values, by the four-dimensional Fourier sum. Sum the trace norms over the balls. This bound applies to maps between the two spinor spaces as well.

The graph norms of $(1+K(u))^k$ control $H^{2k}$ uniformly for each fixed integer $k$. Apply the interior elliptic estimate for the Laplacian in the bounded local frames on overlapping unit balls, use a bounded multiplicity partition and absorb the bounded smoothing term by its $L^2\to H^j$ estimates. Iterating the order-two estimate yields the assertion, since spectral nonnegativity controls all lower powers by the highest power. Hence $e^{-vK(u)}R$ maps into every fixed Sobolev order with a uniform bound for $0\le v\le1$, by commuting the graph powers through the semigroup onto $R$. For the gapped endpoint $K(1)\ge\kappa>0$, the map $e^{-vK(1)}$ itself has these bounds times $C_j e^{-\kappa v/2}$ for $v\ge1/2$ by spectral calculus.

Write $K_j(u)$ and $R_j$ for the two fields. The operator $K_1(u)\eta-\eta K_0(u)$ and its adjoint consist of a uniformly bounded-coefficient local differential operator of order at most one and a smoothing term of fixed range, all localized in $Cr$ balls. For $0<t\le1$ we claim

$$
\left|\operatorname{Tr}(R_1e^{-tK_1(u)})-
       \operatorname{Tr}(R_0e^{-tK_0(u)})\right|\le Cr.
$$

Subtract and add $\eta^\dagger R_1\eta$ in the second trace. The difference $R_0-\eta^\dagger R_1\eta$ has localized smooth output and trace norm at most $Cr$. Move $\eta$ through the heat factor by Duhamel's identity, whose integrand, up to sign, is
$e^{-(t-s)K_1(u)}(K_1(u)\eta-\eta K_0(u))e^{-sK_0(u)}$ for $0<s<t$. In the trace its product on the left with $R_1$ has trace norm at most $Cr$ because the adjoint of the first two factors with $R_1$ is the localized adjoint commutator applied to $e^{-(t-s)K_1(u)}R_1$, which has uniform Sobolev bounds of arbitrarily high fixed order. The remaining semigroup and cutoff are contractions. The last cutoff term uses $(1-\eta\eta^\dagger)R_1$, again of trace norm $Cr$. This proves the claim. Differentiating the finite-volume heat traces in $u$ gives $-t\operatorname{Tr}(R_j e^{-tK_j(u)})$ by trace cyclicity. Integration from zero to one preserves the required relative $Crt$ remainder and the local subtractions.

For $t\ge1$ compare the full gapped traces at $u=1$ with the same cutoff. The localized terms containing $1-\eta^\dagger\eta$ or $1-\eta\eta^\dagger$ have trace norm at most $Cr e^{-\kappa t/2}$. In the Duhamel integrand at least one semigroup time is at least $t/2$. Put the localized commutator or its adjoint on that long factor. The graph-norm and local trace-norm bounds above, and the spectral gap on the shorter factor, give $Cr e^{-\kappa t/2}$ for the integrand. Integration in $s$ gives a relative trace bound $Cr(1+t)e^{-\kappa t/2}$. Integrating both time regimes against $\mathrm dt/(4t)$ proves the assertion.

## 3. Pointwise comparison of massive gauge weights

In the local gauge action all unshifted reconstructed tensors coincide outside a fixed thickening. In the covariant shift $K_{\nabla^0}\mathrm d_{\nabla^0}^*F$ and its derivative a change at exterior distance $d$ requires a displacement of length at least $d$ up to the fixed reconstruction radius. The transport derivative inserts at most one further curvature and one displacement. The exponential moment of $K$, the bounded unshifted curvature derivatives, and unitarity bound the change of the shifted curvature by $C\varepsilon e^{-\lambda d}$ in the common exterior. For $L_{s,U}P$ use the same estimate with the exponentially summable lattice kernel and coordinate-order paths. Within the thickening each curvature expression has supremum at most $C\varepsilon$. Summing or integrating the differences of squared norms in distance shells gives $|S_g[U_1]-S_g[U_0]|\le Cr\varepsilon^2$. [Gauge-action kernels](gauge_block.md) · [Transport derivative](charge_one_background.md)

Let $w_{m,g}=e^{-S_g/g^2}\mathcal W(\not D+m)$. Its exact factorization into the gapped and site factors, together with §§1–2, yields for every pair under comparison and $0<m\le1$,

$$
\left|\log\frac{w_{m,g}(U_1)}{w_{m,g}(U_0)}\right|
\le Cr\big[\varepsilon^2/g^2+(1+|\log m|)^5\big].
$$

The comparison does not require an admissible path between the fields.

## 4. A fixed box changes the charge while retaining its exterior

Choose once a smooth continuum charge-one bundle and connection in a large coordinate box, flat in an exterior frame on a collar and outside. Cut the singular-gauge BPST potential to zero outside a ball and use its regular interior frame. The clutching degree gives charge one. Sample its parallel transports on a sufficiently fine *fixed* mesh, using the exterior frame to set every collar link to one. Rescale to unit lattice cells. This gives a finite link template with a strict admissibility margin and charge one after Craig reconstruction by the smooth sampling lemma. Choose an identity collar wider than twice the reconstruction radius. The same template embedded in any larger torus has charge one by integrating the local Chern form, which vanishes in the flat exterior. Sample the orientation-reversed smooth connection separately to obtain a fixed template of charge minus one. [Smooth sampling and clutching](charge_one_background.md)

Enclose the template in an inner cube with this flat collar and surround the cube by a larger box with at least two spare layers. Start a rooted tree in the collar, span all its vertices by collar edges, then extend it to span the whole larger box. Fix only this tree in the full Haar integral. Transformations at its vertices rotate incident exterior edges, and Haar translation leaves every non-tree edge, including exterior edges, independently integrated. The template in this gauge still has unit collar links. If all plaquettes in the larger box have distance less than $\delta$ from one, every gauge-fixed edge of that box has distance at most $C_{\rm box}\delta$ from one. Its tree loop has a fixed finite plaquette filling in the contractible larger box, and conjugation in each transported plaquette preserves its norm. Choose $\delta$ after this finite tree and the two templates are fixed.

Fix the exterior values in these product Haar coordinates. Suppose a completion of charge $q$ has all larger-box plaquettes within $\delta$ of one. Replace the free edges with both endpoints in the inner cube by identity along their principal logarithms, keeping the exterior fixed. Every changed plaquette lies in the larger box. The distance of its product from one along this path is at most $4C_{\rm box}\delta$ by unitarity. Choose this bound strictly below the admissibility threshold. Continuity of the integer charge preserves $q$. Insert the gauge-fixed template with all collar edges still one. A surface through the middle of the collar has a full reconstruction neighborhood of identity links. On its exterior the two reconstructed charge densities agree, and on its interior their difference integrates to the template charge. All inner free links in a fixed product neighborhood of the template give the same charge by continuity. The size of this neighborhood can be chosen uniformly over the good exteriors using the interface margin just obtained and the fixed interior plaquette margins. Its Haar volume is a fixed $h>0$ (take the smaller of the two template volumes). The two constructions give respectively $q+1$ and $q-1$.

Any two such completions with common exterior differ on at most a fixed number of links. Integrate the pointwise comparison of §3 over the neighborhood of the new template and over the original good inner completions. The Haar volume of the latter is at most one. Integration over the exterior gives, with $C$ depending on the fixed box,

$$
Z_{m,q\pm1}(g)\ge h\,e^{-C[g^{-2}+(1+|\log m|)^5]} Z_{m,q}(g)\,
 \mathbb P_{m,q,g}\{\text{all plaquettes in the larger box are within }\delta\text{ of one}\}.
$$

Here the probability is the massive gauge integral conditional on charge $q$. This compares the full exterior integration on the two sides.

## 5. Probability of the specified box in both sectors

For charge zero use the [tree gauge and independent plaquettes](sector_normalization.md). In the integration cube about the identity all free link logarithms have coordinate magnitudes at most $g$. The perturbation of the dimensionless Dirac operator from its flat value is bounded by $Cg$. Counting flat momenta below $Cg$ and integrating the remaining Gaussian heat tail gives the existing [massive trial-domain estimate](gluino_mass_bound.md). In these $9V+3$ real variables it gives, with $V=N^4$,

$$
 Z_{m,0}(g)\ge(bg)^{9V+3}e^{-C(1+Vg^4)(1+|\log m|)},\qquad
 Z_{m,q}(\sqrt2g)\le(Bg)^{9V-9}.
$$

For the upper bound in any sector use the global $e^{CV}$ upper bound on the massive gluino weight and the $3(V-1)$ independent Haar plaquettes. Taking the charge-zero partition ratio at $\sqrt2g$ and $g$ controls $\langle S_g\rangle_{m,0,g}/(2g^2)$ by Jensen. With $g^2=K/\log N$ and $m=N^{-p}$ this upper bound is $C_{K,p}V$. Global plaquette coercivity and translation invariance of fixed charge bound the mean squared deviation of every specified plaquette by $C_{K,p} g^2$. Markov's inequality and the finite number of plaquettes in the box give a good-box probability at least $1-C_{K,p,\delta}g^2$, hence at least $1/2$ for large $N$.

Apply §4 with $q=0$ and the positive template. It gives the lower bound in the theorem. It also lowers the available charge-one log partition lower bound relative to the charge-zero lower bound by at most $C_{K,p}(1+\log N)^5$. This quantity divided by $V$ tends to zero. Thus applying Jensen now in charge one, with the charge-one upper bound just proved at $\sqrt2g$, gives $\langle S_g\rangle_{m,1,g}\le C'_{K,p} V g^2$. Its good-box probability is also at least $1/2$ for large $N$. Apply §4 with $q=1$ and the reflected template to get the reverse inequality. Both estimates concern the same physical spacing and the actual fluctuating massive gauge field. [Matching to the strictly massless sector coefficient](sector_mass_matching.md)
