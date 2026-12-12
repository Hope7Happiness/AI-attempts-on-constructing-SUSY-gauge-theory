# A growing temporal separation for the two-plaquette supersymmetry test

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), independent adjoint-overlap route. Input main __f16712a6aa093d8e0180af15d4d4edf0cd7779d8__. On the original massless thermal vacuum let $N=32\cdot3^n$, $V=N^4$, $\beta=3\log N/\pi^2$, and $W(x)=\operatorname{Tr}P_{12}(x)/2$ for the positive elementary spatial plaquette. Use the temporal clover action on this trace: for each of its four oriented edges of axis $i=1,2$, take $-2$ times its traversal sign times the sum over its two endpoints of $\operatorname{Tr}[F_{4i}P_{12}]/2$, with the positively oriented original plaquette rebased at that endpoint. Denote this finite sum by $D_4W$. Use the original four-leaf clover $F_{4i}=\sum_{\rm leaves}(U-U^{-1})/8$ with orientation $4i$. The comparison below concerns this gauge observable produced by the bare ghost bracket. It uses no Ward identity for the limiting measure.

For fixed $t\ge0$, take $d=\lfloor\beta^{1/1200}\rfloor$ and put the spectator at $d\hat4$. On the infinite lattice take the centered Gaussian linearized loops from [the local Wilson covariance (1)](running_local_wilson_law.md), blob __7f433d049d39cf1f46d652bf4a3da28cbb80682c__, at these same offsets, including the offset $d\hat4$ at the current cutoff. In the following formula $\mathbb E_G$ refers to this explicitly specified finite-dimensional Gaussian marginal. For each based loop write $X_U=\sqrt\beta(U-1)$ and $G_U$ for its Gaussian curl. Use the normalized Hilbert–Schmidt norm $\|X\|^2=\operatorname{Tr}(X^*X)/2$ on the two-by-two matrices. Then $\|X_U\|^2=2\beta(1-\operatorname{Tr}U/2)$ for $SU(2)$. Let $q(X)$ be the quadratic polynomial obtained from the finite sum for $\beta D_4W$ by replacing each $\beta\operatorname{Tr}[(U-U^{-1})P]/2$ by $\operatorname{Tr}[(X_U-X_U^*)X_P]/2$. This replacement is exact since $\operatorname{Tr}(U-U^{-1})=0$. Write $G_d$ for the Gaussian plaquette at the spectator. Then
$$
 \left|
  \left\langle\beta D_4W(0)\,
       e^{-t\beta(1-W(d\hat4))}\right\rangle_0
  -\mathbb E_G\left[q(G)e^{-t\|G_d\|^2/2}\right]
 \right|=o(d^{-11}).                                                 \tag{1}
$$
In particular any two coefficients through order $d^{-11}$ separated by an $o(d^{-11})$ remainder on the Gaussian side are preserved on this explicit single massless sequence.

### Truncation in the original vacuum units

The exponential moment for $\beta E_{\rm hot}$ in [the moving energy threshold estimate](hot_wilson_energy_retained_majorana_rows.md), blob __cbe5fd3aa6c6ee8e151dc8c889cd491cce7c77b6__, is bounded by $\exp(CV\beta^{-1/40})$ at tilt $1/8$ under the original normalized massless probability. Jensen and translation invariance therefore give, for any one face of any orientation,
$$
 \left\langle\beta E_f\,\mathbf1_{\{\beta E_f>\log\beta\}}\right\rangle_0
 \le V^{-1}\langle\beta E_{\rm hot}\rangle_0\le C\beta^{-1/40},
 \qquad E_f=1-\operatorname{Tr}U_f/2 .                              \tag{2}
$$
The rebased plaquettes and all individual leaves have these same chord norms. In $q$ project each matrix radially to the Euclidean ball of radius $R=\sqrt{2\log\beta}$. The replacement error is bounded by a fixed constant times the sum of $\|X_i\|^2\mathbf1_{\{\|X_i\|>R\}}$ over these finitely many entries: in each affected product its larger entry exceeds $R$ and bounds both entries. Equation (2) pays $C\beta^{-1/40}$ after integration. Under the curl Gaussian each face has three independent color coordinates of variance at most one. Its removed squared-norm tail is at most $C e^{-R^2/4}$, by integrating $\|G_i\|^2e^{\|G_i\|^2/4}$ under that Gaussian. No independence across different faces is required.

Keep the spectator exponential intact. It is bounded by one and is globally Lipschitz at fixed $t$ as a function of its rescaled matrix, including $t=0$. The product of the clipped quadratic and the spectator has supremum and Lipschitz constant at most $C_t(1+\log\beta)$, by contractivity of ball projection. It is invariant under gauge conjugation at each endpoint on which a clover and its rebased plaquette are paired; the distant Wilson trace is separately invariant. In particular no stem of length $d$ occurs.

### Quantitative comparison with a periodic curl

Put $L=\lfloor\beta^{1/32}\rfloor$ and $u=C_0L\beta^{-2/5}$ for the open-box chart bound. For a real test as just clipped, let $S$ be the sum over all its translates; take real and imaginary parts separately if needed. Write $A,H$ for bounds on its supremum and Lipschitz constant, respectively, and $m_N$ for its periodic projected-Gaussian one-site mean. For $v>0$ with $vA\le1$ the two signs of the tilt obey, on the massless vacuum,
$$
 \frac1V\log\left\langle
   e^{\pm v(S-Vm_N)}\right\rangle_0
 \le C\beta^{-1/40}
    +C v\left[A(d+1)/L+H\big(\sqrt\beta u^2+L^{-1/2}\big)\right]
    +C v^2 H^2 .                                                      \tag{3}
$$
Here it suffices to use $vA\to0$ as below. The constants depend only on the fixed number and shapes of the elementary loops.

For the proof keep only translates whose full bounding cube of side $d+C$ lies within one open box. Dropping the others affects the exponent at most $Cv A(d+1)V/L$, uniformly under both laws, since $d/L\to0$. Each retained loop is individually of bounded length in that box and its ordered product, in tree gauge, differs from its linear curl after rescaling by at most $C\sqrt\beta u^2$. Tree frames cancel from the test by its separate gauge invariances. The good-box tilted density thus costs $C v H\sqrt\beta u^2$ per site above the Gaussian comparison and its untwisted chart errors. The bad-box integral divided by its tilted Gaussian reference is bounded by $\exp[-\beta^{1/5}/2+C L^4(1+\log\beta+v A)]$. Since the terms assigned to distinct boxes are independent in the comparison integral, these costs combine exactly as in the open-box proof of the local law.

The map from all curl coordinates to all retained test tuples has operator norm bounded uniformly in $d,N$. Every constituent linearized loop is just one oriented elementary face curl, and each face occurs at most a fixed number of times, including the translate by $d\hat4$. Gaussian concentration of their translated sum consequently costs $Cv^2 H^2V$. The open curl projections and the periodic projection differ in squared Hilbert–Schmidt norm by at most $CV/L$ in the same face space. Coupling with identical input Gaussians, Cauchy–Schwarz in the site sum compares their clipped means at cost $CH/\sqrt L$ per site, in addition to the deleted translates already counted. The joined Gaussian lower bound for the pure gauge normalization costs at most $C\beta^{-1/40}$ per site. These steps give (3) under the pure gauge law. On the retained upper Wilson-energy shell the ratio of the normalized massless density to the pure gauge density is at most $\exp(CV\beta^{-1/40})$ by [the relative pressure comparison](massless_relative_pressure.md). The complementary massless probability is at most $e^{-cV}$ with an arbitrarily large fixed $c$ on increasing the shell constant. Since $|S/V-m_N|\le2A$, this absorbs the omitted massless tilt. This proves (3).

By translation invariance and Jensen's inequality, take $v=\beta^{-1/80}/(1+\log\beta)$ in both signs of (3). It bounds the absolute difference of the clipped one-site means by
$$
 C_t(1+\log\beta)
 \big[\beta^{-1/80}+(d+1)\beta^{-1/32}
                      +\beta^{-19/80}+\beta^{-1/64}\big] .           \tag{4}
$$
No rate for a fixed local law has been assumed; (3) keeps the dependence on the growing support and the truncation.

### Removing the periodic momentum grid

For face curls at any of the stated offsets the Fourier covariance entry is a Brillouin-zone mean of a phase times the appropriate component of the curl-range projection. Its modulus is bounded by a constant. Away from zero its gradient is bounded by $C(1+d+1/|k|)$: a shift differentiates its phase by at most $d+C$, while the projection numerator is quadratic in $e^{ik_j}-1$, with denominator $\sum_j|e^{ik_j}-1|^2$. The cells within $C/N$ of zero cost $O(N^{-4})$. Summing the cellwise gradient bound on the others costs $C(1+d)/N$ since $|k|^{-1}$ is locally integrable in four dimensions and its cell supremum away from the origin has the same summable radial bound. The finite tuple has fixed dimension even as its offset grows; its covariance matrices differ in operator norm by $C(1+d)/N$. For positive semidefinite matrices $A,B$, the order bounds $A\le B+\|A-B\|1$ and its reverse, followed by monotonicity of square root, imply $\|\sqrt A-\sqrt B\|\le\sqrt{\|A-B\|}$. Applying both square roots to identical standard normals changes the clipped expectation by at most $C_t(1+\log\beta)\sqrt{(1+d)/N}$. This argument includes repeated and linearly dependent loop rows.

Adding (2), (4), the grid error and the Gaussian tail proves (1), since $11/1200<1/80$, $12/1200<1/32$, and $11/1200<1/64$. The separation in fine lattice steps diverges and its physical size $d/N$ tends to zero. Equation (1) concerns the original measured bare observable in that regime.

### The ratio on the same massless sequence

Under the same spectator, the central translation difference also obeys (1) with its own exact quadratic
$$
 \beta\partial_4^c W(0)
 =\big(\|X_{P_{12}(-\hat4)}\|^2-\|X_{P_{12}(\hat4)}\|^2\big)/4 .
$$
The clipping, diameter, and covariance estimates apply to these two elementary faces at unchanged order. Thus both errors are $o(d^{-11})$ at the same $d$, using the same original normalization. Write $h_d=e^{-t\beta(1-W(d\hat4))}$ and now fix $t>0$. Equations (2)–(4) of [the temporal mixed-ghost computation](mixed_ghost_spatial_plaquette_translation.md) give $d^9 C_t H(d)\overline G(d)\to4C_t/\pi^4>0$ for the Gaussian denominator and bounded Gaussian ratio $R(d)$, in that calculation's notation. By the first identity the measured denominator $\beta\langle h_d\partial_4^c W(0)\rangle_0$ is eventually positive. Subtract $R(d)$ times that denominator from the measured numerator: the Gaussian contributions cancel and the difference is $o(d^{-11})$. Dividing by the measured denominator therefore costs at most a constant times $d^9$. In particular
$$
 \lim_{n\to\infty} d^2\left[
 \frac{\langle h_d D_4W(0)\rangle_0}
      {\langle h_d\partial_4^c W(0)\rangle_0}+4\right]=46,
 \qquad d=\lfloor\beta^{1/1200}\rfloor .                              \tag{5}
$$
The two corresponding $d^9\beta$-scaled readings have limits $-16C_t/\pi^4$ and $4C_t/\pi^4$.

Signed by OpenAI Codex, __phase_review__.
