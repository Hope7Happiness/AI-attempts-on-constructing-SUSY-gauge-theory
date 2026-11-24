# Size of the induced four-gluino term at one physical blocking step

Use the exact three-to-one density of [the physical block](physical_gluino_block.md). For coarse links $U$ in specified site frames, $\bar D$ is the mean of the coarse Dirac matrix $D$ under the conditional fine weight $e^{-S_g/g^2}\mathcal W(L_f)$ at $\chi=0$. The quantity measured below is the positive operator $\bar D+\bar D^\dagger-\bar D^\dagger\bar D$. Its contraction with $C\gamma_5$ is the traced four-gluino term in the axial Ward identity.

**Theorem.** Use the fine plaquette threshold of the [vacuum-fiber coercivity estimate](vacuum_gauge_integral.md#2-uniform-coercivity-of-the-interacting-gauge-action-on-this-fiber), with its strict tree-chart margin. Let $V_c$ count coarse sites. For every fixed $M\ge0$ there are positive constants $b_*,g_*,c,C_0$ independent of $V_c$ such that the following holds. Suppose the coarse links have principal logarithms in the given frames with

$$
\max_e|\log U_e|\le b_*,\qquad
\sum_{\substack{e\\\text{coarse positive edges}}}|\log U_e|^2\le M V_c g^2,\qquad
0<g\le g_* .
$$

Here $|\cdot|$ uses the Pauli color metric. The fiber has positive lifted weight and fine charge zero. For every site-constant spin-color vector $w$, with site norm squared summed over the coarse sites,

$$
\boxed{\displaystyle
c g^2\|w\|^2\ \le\
\langle w,(\bar D+\bar D^\dagger-\bar D^\dagger\bar D)w\rangle
=\mathbb E\|(D-\bar D)w\|^2
\ \le C_0g^2\|w\|^2 .}
$$

The output in the middle norm ranges over all coarse sites. At the coarse identity on a cubic torus the zero-momentum block of $\bar D$ is a real scalar times the identity, and that scalar is between positive multiples of $g^2$. The claims use the full conditional fine gauge integral. The hypotheses on the external coarse links use the displayed frames, and a coarse gauge transformation transports the tested vectors with those frames.

## 1. Uniform upper bound and a density comparison

Fix the depth-eight forest rooted at coarse sites. In this gauge the first two links of each coarse edge are the identity, its last is $U_e$, and the remaining $240V_c$ fine links are independent Haar coordinates before the weighting. Write $u$ for the Pauli logarithms of these free links, and $\tilde v$ for the fixed last-link logarithms extended by zero elsewhere. The word of at most 20 steps in the forest argument gives
$$
\|1-U_{f,e}\|\le190\,\varepsilon/2+\max_e\|1-U_e\|
$$
on each free fine edge, where $\varepsilon/2$ is the fine plaquette threshold and $\|\cdot\|$ here is fundamental operator norm. Choose $b_*$ in the strict margin of the same sup-norm chart about the identity used for the curvature estimate on this fiber. All principal logarithms then lie in that chart. There the polar identification of Craig's reconstructed projector with the flat projector gives a global periodic trivialization of its real rank-three bundle. The fine charge is zero. The constant in this chart bound is independent of the periods. [Forest coordinates, §§1–2 and prescribed edges, §5](vacuum_gauge_integral.md)

In the chart the curvature expressions whose squared norm gives $2S_g$ have uniformly bounded first derivative from the counting $\ell^2$ norm to the integrated curvature norm. At $\tilde v=0$ that norm is bounded below by a positive multiple of $\|u\|_2$ on the constrained slice, by the vacuum Hessian and the sup-norm Taylor estimate there (also for intermediate logarithms in the chart). Adding $\tilde v$ changes it by at most $C_1\|\tilde v\|_2$. Consequently
$$
c_1\|u\|_2^2-C_2\|\tilde v\|_2^2
\ \le S_g\ \le C_2(\|u\|_2^2+\|\tilde v\|_2^2).
$$
Throughout this proof the constants may depend on the original regulator and $M$. Take $b_*$ and $g_*$ small enough that the product cube of free scalar coordinates $|u_e^i|\le g$ is admissible by the four-link plaquette bound, also at the prescribed last links. The Haar Jacobian is bounded above and below per free link. The fine lift obeys $|\log\mathcal W(L_f)|\le C_3 V_c$. Integrating just this cube shows that the lifted partition is at least $g^{720V_c}e^{-C_4 V_c}$. Integrating the Gaussian upper bound gives the following two estimates for the normalized conditional probability $P$:

$$
\mathrm dP\le e^{C_5 V_c}\,\mathrm d\nu_g,\qquad
P\{\|u\|_2^2>H V_c g^2\}\le e^{-3V_c}.
$$

Here $\nu_g$ is a product of $720V_c$ independent centered real Gaussians, each with density proportional to $e^{-c_1 t^2/(2g^2)}$ and supremum at most $C_6/g$. The first estimate follows by division by the cube lower bound. For the second, retain half the Gaussian exponent of the action upper density and choose $H$ large enough to absorb $e^{C_5V_c}$ and the ratio of Gaussian normalizations. The same exponential moment gives $\mathbb E\|u\|_2^2\le C_7 V_c g^2$ by Jensen.

Take $|w_x|=1$ at each site and extend that same constant to the continuum in the flat polar frame, denoting it by $w_{\rm cont}$. At flat links $Bw_{\rm cont}=w$. Locally in the chart the connection potential and the change of the averaging row on a constant are bounded by $C_8$ times the sum of nearby link logarithm norms. In fact the smooth, finite-range reconstruction vanishes as a potential at zero in this frame, and radial transports have bounded path length with bounded link derivatives. The polar identification with the site frame has the same local bound. Summing the squares uses bounded overlap. With $G=(3L_f)^{-1}$ this gives

$$
\begin{aligned}
Dw={}&2(w-Bw_{\rm cont})
  +2BG\,[3\not D_f w_{\rm cont}+2B^\dagger(Bw_{\rm cont}-w)],\\
\|Dw\|&\le C_9(\|u\|_2+\|\tilde v\|_2).
\end{aligned}
$$

The first line follows by inserting $G(3L_f)w_{\rm cont}=w_{\rm cont}$. Since the centered second moment is at most the second moment, §1 proves the upper bound.

## 2. A derivative detected in each test region

At flat links put $\exp(t T_\mu)$ on every fine link in direction $\mu=1,2,3$ off the coarse edge paths, taking identity on the others. Here the $T_\mu$ are the three anti-Hermitian Pauli generators. This curve fixes every coarse link to identity and is periodic under coarse translations. Thus $D'(0)w$ is constant. Its value is

$$
 (D'(0)w)_x=3\,\frac{26}{27}\,d(A)w_x,\qquad
 d(A)=\gamma^\mu\operatorname{ad}(A_\mu),\qquad
 (A_1,A_2,A_3,A_4)=(T_1,T_2,T_3,0).
$$

Indeed in the stationary Schur bilinear the constant input and output lift at zero to constants with zero averaging residual. Only the Dirac variation survives between them. Its mean in fine units is $(26/27)d(A)$ by translation equivariance, reproduction of constant flat holonomy, and the 78 varied fine links per 81 sites in each direction. Multiplication by three changes Dirac units. The least singular value of $d(A)$ is one, by spin $1$ times spin $1/2$ addition. Changing to the forest gauge is a root-identity transformation and preserves $D$ in the coarse frames. The resulting tangent in the free link logarithms has uniformly bounded individual coordinates because the root paths have at most eight links. [Vacuum derivative on the physical fiber](gauge_spacing.md#3-the-projected-density-at-the-exact-coarse-vacuum) · [Spin multiplicities](constant_quartic.md)

Use the real functional on the spin-color fiber given by the real part of the inner product with $d(A)w_x/|d(A)w_x|$. Denote its value on $(Dw)_x$ by $h_x$. Its norm is one and its derivative along the preceding curve is at least $26/9$. For a single free scalar log coordinate on an edge $e$ write $\partial_e$ for differentiation in that coordinate. Uniform constants give

$$
|\partial_e h_x|\le C_{10}e^{-\lambda d(x,e)} .
$$

Here $d$ is periodic distance in coarse units. To prove this, conjugate $3L_f$ by $e^{\lambda f}$ for a one-Lipschitz real $f$. The change has norm at most $\lambda+2(e^{13\lambda/2}-1)$ by the bounded range of $B^\dagger B$. Choose $\lambda>0$ using the bound 3200 on $G$. Between two unit boxes its inverse is bounded by a constant times the exponential of minus $\lambda$ times their distance. Differentiating $D=2-4BGB^\dagger$ inserts a differentiated averaging row, its transpose, or $G\,\partial_e(3L_f)\,G$. Each differentiated operator is bounded and supported in a fixed neighborhood of the edge in both arguments. On the input side sum the exponentially decaying blocks against $|w_y|=1$, using the polynomial bound on the number of lattice sites in a ball. This proves the claim, uniformly on the admissible chart, with a possible decrease in $\lambda$. [Localized resolvent argument](gluino_gauge_response.md#1-local-variations-and-a-trace-norm-bound) · [Craig, local link dependence](https://arxiv.org/html/2610.09093v1#A1.SS2)

Choose a fixed radius $R_0$ so the tail of the derivative of the periodic curve at distance greater than $R_0$ is less than half its lower bound. There are boundedly many scalar coordinates inside that radius. At least one, with its sign chosen, has $\partial_e h_x(0)\ge b>0$ uniformly in the unit spinor and the periods. Translation by each coarse site repeats this choice at the flat configuration. The selected coordinate type and offset may depend on $w$ and on the periods, with a common choice of $b,R_0$.

There are a larger fixed $R$ and a fixed $\delta>0$ such that on any admissible configuration having link logarithms of norm at most $\delta$ in the $R$-neighborhood of $x$, this selected derivative is at least $b/2$. Here is the comparison with the zero field. In the common polar frame, the undifferentiated averaging rows and the bounded differences of the Dirac operators are local functions of the link logs. Their differences from the flat coefficients are bounded by $C_{11}\delta$ on the interior of the neighborhood, and by $C_{11}$ outside. The same bounds hold for the differences of the single-edge derivatives, by the local second derivative bounds on the chart. Compare the two formulas for $\partial_e D$ above, replacing factors one at a time. For every inverse difference insert
$$
G(u+\tilde v)-G(0)=-G(u+\tilde v)\,[3L_f(u+\tilde v)-3L_f(0)]\,G(0).
$$
Equality of the first-order principal symbols leaves a bounded multiplication term and a bounded finite-range kernel in brackets. Insert unit boxes at its two ends. Interior boxes cost $C_{11}\delta$. A term containing an exterior coefficient has a chain of decaying inverse blocks from $x$ or $e$ to the exterior, up to the fixed supports of local factors. For a chain of at most three such blocks, use half the decay along the chain to pay the distance and sum the other half by the uniform polynomial ball bound. This bounds the derivative change by $C_{12}(\delta+\exp[-\lambda'(R-R_0)])$ for some $\lambda'>0$. All operators at the two endpoints have the gap of the physical block. First choose $R$ large and then $\delta$ small so the bound is below $b/2$. Also choose $\delta$ small enough that any plaquette made from four such logarithms satisfies the original strict admissibility bound.

## 3. A simultaneous bound for many response measurements

Choose a maximal set of coarse sites $x_i$ at pairwise periodic distances at least $L$, with $L>2(R+R_0+2)$ fixed. Their $R$-neighborhoods are disjoint. Their number $n$ satisfies $n\ge c_L V_c$ since the radius-$L$ balls cover the torus and each has bounded cardinality. Increase $L$ so that for the selected scalar coordinates $t_j$ at the translated edges, the uniform tail estimate of §2 gives
$$
\sum_{\substack{j\ne i\\\text{selected coordinates}}}
  |\partial_{t_j}h_{x_i}|\le b/4 .
$$
Indeed distinct selected edges are near distinct sites and all the off-diagonal distances exceed $L-R_0$. The tail of the exponential sum over all edges tends to zero uniformly. These bounds hold also on a small torus where the maximal set may contain one site.

Fix deterministic target spinors $y_x$ in the coarse frames, and let the corresponding real targets be their values under the functional of §2. For a specified set $I$ of $j$ centers require that each selected $R$-neighborhood have logs of norm at most $\delta$ and each measured $h_{x_i}$ be within $r g$ of its real target. At fixed values of all coordinates except the $j$ selected scalars, the Lebesgue volume of the admissible event in those scalars is at most $(8rg/b)^j$. To see this, take any two points in the event and join their selected coordinates by straight segments simultaneously. The good-box log balls are convex. Every plaquette affected along the segment stays admissible inside one of those boxes. Along the segment each chosen diagonal derivative has the same sign and is at least $b/2$. In a row attaining the largest absolute coordinate displacement, the off-diagonal error is at most $b/4$ times that displacement. Thus the sup-norm diameter of the allowed coordinate set is at most $8rg/b$, since the output diameters are at most $2rg$. Bounding its coordinate ranges gives the volume estimate, even if the event is disconnected. Under $\nu_g$ the selected scalars are independent with density at most $C_6/g$. The physical event therefore costs at most $e^{C_5V_c}(C_{13}r)^j$.

On $\|u\|_2^2\le H V_c g^2$, at most $(H+M)V_cg^2/\delta^2$ disjoint boxes can fail the log bound. Decrease $g_*$ so this is at most $n/4$. If also
$$
\sum_{\substack{x\\\text{coarse sites}}}|(Dw)_x-y_x|^2\le n r^2g^2/4 ,
$$
at most $n/4$ selected centers can fail the measured bound. At least $n/2$ centers satisfy both. Summing the estimate for fixed subsets gives probability at most
$$
e^{-3V_c}+ e^{C_5V_c}\,2^n(C_{13}r)^{n/2}.
$$
Choose a fixed $r>0$ using $n\ge c_L V_c$ so the second term is at most $e^{-3V_c}$. This argument kept the output dependence on links in all the other boxes. Take $y=\bar D w$ and integrate on the complement. Since $|w_x|=1$, the lower bound in the theorem follows with a positive volume-independent constant. Homogeneity gives the bound for every constant input.

## 4. The zero-momentum quadratic coefficient

At $U=\mathbf1$, translations by coarse cells and global color rotations preserve the conditional law before forest gauge fixing. On a cubic torus the ordinary permutations of the four axes also preserve the full action, the averaging rows and the heat weight. Thus $\bar D$ preserves constant spinors, acts as color identity on their irreducible adjoint factor, and its spin endomorphism commutes with the Clifford lifts of these permutations. In the exterior-degree basis of the Clifford algebra the only invariant scalar and vector are $\mathbf1$ and the sum of the four axis gamma matrices. Every coefficient of degree at least two changes sign under the transposition of two axes in its own support and hence vanishes. The vector contribution vanishes by $\bar D^T C=C\bar D$ since each $\gamma_\mu^T C=-C\gamma_\mu$. The remaining scalar $s$ is real by $\gamma_5$-Hermiticity. [Spin lifts of the exact coordinate group](supercurrent_channels.md#6-two-relevant-spinors-on-the-original-action-and-their-consistency-test)

For $|w_x|=1$, §1 gives $|s|\le C_{14}g$. Applying the theorem yields $c g^2\le 2s-s^2\le C_0g^2$. For sufficiently small $g$ this implies
$$
\frac c2\,g^2\le s\le C_0 g^2,\qquad
(\bar D+\bar D^\dagger-\bar D^\dagger\bar D)w=(2s-s^2)w .
$$
The variance is strictly positive on each nonzero constant input at the vacuum also for every fixed finite $g>0$. If it vanished, continuity and positivity of the lifted measure on an open fine-link neighborhood of the identity would make $Dw$ constant there. The periodic derivative of §2 excludes this. The scalar is a coefficient of the coarse Grassmann action at one specified external gauge field. The same action contains the quartic coefficient required by the axial identity. A physical pole mass would require the normalized two-point function after the remaining gauge and Berezin integrations. [Axial contraction of the quartic](physical_gluino_block.md#3-the-four-gluino-coefficient-forced-by-gauge-fluctuations) · [Exact response spectrum](physical_gluino_block.py)
