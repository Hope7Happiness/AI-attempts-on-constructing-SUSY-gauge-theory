# Removing the auxiliary gluino cutoff under the compact gauge integral

**Theorem.** On the fundamental-admissible periodic $SU(2)$ lattice with $V$ sites, interpolate adjoint links by Craig's connection and integrate one massless adjoint Majorana gluino by Witten's determinant prescription. At zero theta angle the normalized compact gauge measure exists. After the local heat subtractions below, omitting proper times below $h^2$ in the gapped fermion factor changes this probability measure in total variation by at most $\tanh(CVh^2/2)$. The constant is independent of the gauge field, the periods in lattice units, and $0<h\le1$. In particular one may remove this auxiliary cutoff simultaneously with physical lattice refinement whenever $Vh^2\to0$.

## 1. The two source results

Craig's Theorem 4.1 constructs a smooth gauge-covariant measure current for the overlap operator in $\mathbf{10}\oplus\overline{\mathbf5}$ of $SU(5)$. It satisfies the divergence equation and the return-phase identity for every admissible loop. Proposition 7.1 controls the successive current corrections by $C_\ell h_n^4$ for $h_n=3^{-n}$ in exponentially weighted local norms. In Appendix F.4 his finite-current phase error accumulates with the number of original sites and the length of the integration path. We use his finite-range smooth interpolation and its local derivative bounds in Appendix A. The determinant estimate below concerns its magnitude in the real adjoint representation. Craig credits GPT-6 Astra in the acknowledgements. [Craig, Theorem 4.1](https://arxiv.org/html/2610.09093v1#S4.SS5) · [Proposition 7.1](https://arxiv.org/html/2610.09093v1#S7.SS4) · [Appendix F.4](https://arxiv.org/html/2610.09093v1#A6.SS4)

Witten couples continuum chiral fermions to an interpolation of admissible link variables. Equations (20)–(23) combine the Weyl determinant modulus with the exponentiated five-dimensional eta-invariant. Section 2.3 treats obligatory zero modes by amplitudes with fermion insertions, and §4 uses squared operators for spectral evaluation. For the real adjoint, quaternionic pairing yields unit gauge-anomaly phase on every closed spin five-manifold. Choose the common positive Majorana orientation and zero component theta angles. Invertible backgrounds then carry the modulus $(\det(\not D^\dagger\not D))^{1/4}$ in full four-component spin notation. The continuum massless covariant Dirac operator is $\not D$. Witten credits Claude Opus 5.5. [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Witten, §4](https://arxiv.org/html/2611.05051v1#S4) · [Adjoint phase calculation](gauge_measure.md)

## 2. An extensive short-time bound

Use unit gauge-lattice cells, integer periods $L_\mu\ge1$ and $V=\prod_\mu L_\mu$. Choose the fundamental plaquette threshold strictly inside Craig's reconstruction domain and small enough for the adjoint curvature bound $F_0\le10^{-6}$ of the [covariant block](flat_background_block.md). Apply the real adjoint embedding described in the [gluino construction](blocked_gluino.md). On every fixed-radius coordinate ball there are unitary frames in which the reconstructed connection has uniform bounds on any fixed number of spatial derivatives. Craig obtains them from smooth weights, a uniform spectral contour, bounded path lengths and a fixed number of input links. Decreasing the threshold leaves uniform room at its boundary. These are **gauge-lattice-unit** bounds. [Craig, Appendix A.2](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Appendix A.5](https://arxiv.org/html/2610.09093v1#A1.SS5)

Write $K=\not D^\dagger\not D$, $H(t)=\operatorname{Tr}e^{-tK}$ for heat time $t>0$, and $\Omega_{\mu\nu}$ for the adjoint curvature in an orthonormal coordinate frame. The first integrated heat coefficients are

$$
a_0=\frac{12V}{(4\pi)^2},\qquad a_2=0,\qquad
a_4=-\frac{2}{3(4\pi)^2}\int\operatorname{tr}_{\rm ad}
                (\Omega_{\mu\nu}\Omega^{\mu\nu})\,\mathrm d^4y .
$$

The spin trace of the Clifford curvature endomorphism is zero. Its squared trace gives the displayed $a_4$ by the [Clifford calculation](joint_one_loop.md). The following remainder estimate is uniform over the full admissible configuration space:

$$
\big|H(t)-a_0t^{-2}-a_4\big|\le CVt,\qquad 0<t\le1 .
$$

**Proof.** Use the flat heat parametrix through order two on balls of radius less than $1/4$. Its kernel is the Euclidean Gaussian times $u_0+t u_1+t^2u_2$ and a smooth cutoff equal to one on a smaller diagonal neighborhood. Here $u_0$ is parallel transport and $u_j$ for $j=1,2$ is obtained by transporting $-Ku_{j-1}$ along the radial segment and integrating with weight $s^{j-1}\mathrm ds$ for $0\le s\le1$. Thus all coefficients through $Ku_2$ have uniform bounds from the local frame estimates. Applying $\partial_t+K$ leaves $t^2$ times the Gaussian times $Ku_2$ in the inner ball. On the cutoff annulus each derivative of the Gaussian or cutoff is bounded by a constant times $t^2$ times a Gaussian with a larger fixed time multiplier. Periodizing gives a kernel bound $Ct^2p_{ct}$ for the residual, where $p_t$ is the scalar torus heat kernel and $c>1$ is fixed.

The exact kernel has pointwise norm bounded by $e^{Mt}p_t$ by unitary parallel transport and the uniform bound $M$ on the curvature endomorphism. This follows from the covariant heat semigroup domination inequality, or the Brownian bridge formula with bounded potential. Duhamel's identity bounds the diagonal error by

$$
C\int_0^t s^2 e^{M(t-s)}p_{t-s+cs}(y,y)\,\mathrm ds
\le C' t .
$$

Indeed $p_v(y,y)$ is the sum of covering Gaussians over period vectors, so $p_v(y,y)\le C_c v^{-2}$ for $0<v\le c$ and every period at least one. Taking the fiber trace and integrating the diagonal gives the claim. [Heat coefficients, Vassilevich, Eq. (4.28)](https://arxiv.org/abs/hep-th/0306138)

## 3. Exact factorization with the coarse gluino

Let $B$ average with Craig's smooth weights and radial adjoint parallel transport for this reconstructed connection. Use the smooth block of the background construction. Write $P=B^\dagger B$ and

$$
L=\not D+2P,\qquad D=2\mathbf1-4B L^{-1} B^\dagger .
$$

$D$ acts on the finite site spinors. The small-curvature Dirac estimate gives $\|L^{-1}\|\le C$ independent of the periods. Its adjoint obeys the same estimate. The squared fine fluctuation matrix $K_L=L^\dagger L$ differs from $K$ by the smooth finite-rank operator $2\not D^\dagger P+2P\not D+4P^2$. Its trace norm is bounded by $CV$ because $\|B^\dagger\|_{\rm HS}$ and $\|\not D^\dagger B^\dagger\|_{\rm HS}$ are each bounded by $C\sqrt V$. Indeed each of the $12V$ site basis columns has bounded support and uniformly bounded covariant first derivative in local frames. Also $\|B\|\le1$. Here the Hilbert–Schmidt norm is the square root of the sum of squared column norms. Duhamel's formula and positivity of $K_L,K$ bound the heat trace difference by $CVt$. Hence $K_L$ has the same $a_0,a_2,a_4$ and the same uniform remainder bound. The gap gives

$$
\operatorname{Tr} e^{-tK_L}\le CV e^{-\kappa(t-1)},\qquad
t\ge1,\quad \kappa=\|L^{-1}\|^{-2}>0
$$

with a volume-independent positive lower bound for $\kappa$. [Curvature gap and radial average](flat_background_block.md)

For a Dirac operator $M$ equal to $\not D$ or $L$, define its positive Majorana weight $\mathcal W(M)$ by the proper-time scheme

$$
\log\mathcal W(M)=-\frac14\int_0^1
 \left(\operatorname{Tr}e^{-t M^\dagger M}-a_0 t^{-2}-a_4\right)\frac{\mathrm dt}{t}
-\frac14\int_1^\infty\operatorname{Tr}e^{-tM^\dagger M}\frac{\mathrm dt}{t}.
$$

Set the weight to zero if $M$ has a kernel. The subtraction point is one in gauge units. Common finite local counterterms at each physical spacing may equivalently be placed in the gauge action. The estimates give $|\log\mathcal W(L)|\le CV$.

With $C$ now denoting the project's charge-conjugation matrix on site spinors, the exact massless identity is

$$
\boxed{\displaystyle
\mathcal W(\not D)=\mathcal W(L)\,
    \frac{\operatorname{Pf}(CD)}{\operatorname{Pf}(2C)} .}
$$

To prove it add a positive scalar mass $m$ to $\not D,L$. Anti-Hermiticity gives $(\not D+m)^\dagger(\not D+m)=K+m^2$. Multiplication of $H(t)$ by $e^{-m^2t}$ gives the three common heat subtractions $a_0t^{-2}$, $-m^2a_0t^{-1}$ and $a_4+m^4a_0/2$. Along $M_s=\not D+m+2sP$, $0\le s\le1$, all operators and their adjoints are bounded below by $m$ by accretivity. Their squared differences are smoothing, so their short-time subtractions agree. Differentiation gives $\partial_s\log\mathcal W(M_s)=\tfrac12\operatorname{Re}\operatorname{Tr}(M_s^{-1}2P)$. This identity follows by differentiating the heat integral under the trace and integrating the heat semigroup in $t$. Every differentiated perturbation of the squared operator is trace class. Integration gives half the log modulus of the finite-rank Fredholm determinant of $1+2P(\not D+m)^{-1}$. By the finite-rank determinant identity it equals half the log modulus of the site determinant of $1+2B(\not D+m)^{-1}B^\dagger$. The site matrix is $2D_m^{-1}$, with $D_m=2-4B(L+m)^{-1}B^\dagger$. The Majorana transpose and the positive orientation give the Pfaffian ratio. In particular $D_m^{-1}$ has positive Hermitian part and the square root is continuous from large positive mass.

For the mass limit, $(L+m)^\dagger(L+m)=K_L+4mP+m^2\mathbf1\ge K_L$ for $m\ge0$. The short-time remainder is uniform for $0\le m\le1$ by the same trace-class estimate, and the long-time gapped bound is uniform there. Thus $\mathcal W(L+m)\to\mathcal W(L)>0$. For $\not D$ with $k$ complex zero modes the long-time trace includes exactly $k e^{-m^2t}$. Splitting the integral at $t=m^{-2}$ gives

$$
\int_1^\infty e^{-m^2t}\frac{\mathrm dt}{t}+2\log m
=\int_{m^2}^1\frac{e^{-u}-1}{u}\,\mathrm du
 +\int_1^\infty\frac{e^{-u}}{u}\,\mathrm du .
$$

Both terms have finite limits. At each fixed background the rest of the spectrum has a positive gap above the kernel. Consequently $m^{-k/2}\mathcal W(\not D+m)$ has a finite strictly positive limit, and the Pfaffian identity extends to every background. The gap above the kernel here may depend on the background.

For an odd site source $\eta$ coupled on the left to $B\lambda$, the continuum generating polynomial equals the finite site Berezin integral

$$
\frac{\mathcal W(L)}{\operatorname{Pf}(2C)}
\,e^{\,\eta^TC^{-1}\eta/4}
\int\mathrm d\chi\,
\exp\!\left(-\tfrac12\chi^T CD\chi+\eta^T\chi\right).
$$

Indeed at positive mass the continuum smeared covariance is $D_m^{-1}C^{-1}-C^{-1}/2$. With left sources the Gaussian source exponent is minus half the contraction with this covariance. The formula then extends coefficientwise to zero mass by the finite Pfaffian minors. It gives the mass-lift definition of zero-mode-saturated amplitudes for these smeared insertions, with the fixed adjoint orientation. The kernel map is $B$ on continuum zero modes with inverse $2L^{-1}B^\dagger$ on site zero modes, obtained directly from the two displayed operator definitions. Thus smearing still detects every zero mode. [Witten, §2.3, Eqs. (28)–(32)](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Finite-matrix calculation](fermion_refinement.py)

## 4. Uniform comparison of dynamical gauge measures

Define $\mathcal W_h(L)$ by starting the first heat integral at $h^2$. Use it in the factorization above and keep the finite site Pfaffian exactly. At every admissible background, including its zero-Pfaffian locus, each coefficient of the resulting source polynomial is multiplied by the same strictly positive correction $R_h(U)$ on passing from $h$ to zero. The bounds in §§2–3 give

$$
|\log R_h(U)|\le CVh^2 .
$$

The gapped heat factor can itself be evaluated with a finite spectral sum up to a controlled error. For $R>0$ truncate its heat trace at eigenvalue $R$ of $K_L$, only for $t\ge h^2$. The extra absolute error in its log weight is bounded by

$$
\tfrac14 e^{-Rh^2/2}\int_{h^2}^\infty
 \operatorname{Tr}e^{-tK_L/2}\frac{\mathrm dt}{t}
 \le CV h^{-4}e^{-Rh^2/2}.
$$

The eigenvalue count below $R$ is at most $CV(1+R)^2$ by the heat bound at time $1/(1+R)$. This concerns the gapped determinant factor.

Use Haar measure on the fundamental-admissible links and the nonnegative matched compact gauge action $S_g$ with the chosen coupling. Denote by $\mu_h$ the probability obtained with density $e^{-S_g}\mathcal W_h(L)\operatorname{Pf}(CD)/\operatorname{Pf}(2C)$. The finite site Pfaffian is bounded at fixed volume and has a common nonnegative orientation. For positivity of normalization, the three small noncommuting constant links in the previous construction have invertible reconstructed $\not D$ on an open set. The same continuum operator occurs here, and the zero-mode isomorphism works for both averages. Thus $0<Z_h<\infty$ also at $h=0$. [Invertible background and phase](constant_quartic.md)

With $d=CVh^2$, the ratio of unnormalized densities is represented by $R_h\in[e^{-d},e^d]$ everywhere. For any variable $R\in[l,b]$ of mean $m$, convexity gives $\mathbb E(R-m)_+\le(m-l)(b-m)/(b-l)$. Dividing by $m$ and maximizing at $m=\sqrt{lb}$ yields

$$
\|\mu_0-\mu_h\|_{\rm TV}
\le\frac{\sqrt b-\sqrt l}{\sqrt b+\sqrt l}=\tanh(d/2),\qquad
|\langle O\rangle_0-\langle O\rangle_h|\le2\|O\|_\infty\tanh(d/2).
$$

Here total variation is the supremum of probability differences over events and $O$ is any bounded gauge observable. For $h=3^{-n}$ and four equal periods $L$, the choice $3^n\ge L^3$ gives $Vh^2\le L^{-2}$. This proves auxiliary-cutoff removal for a fluctuating gauge field, even along a sequence of physical lattice spacings. It compares the two measures **at the same gauge spacing**. The existence of a limit of the gauge measures themselves requires estimates between different gauge spacings. For fermionic insertions the pointwise correction applies to each source coefficient. A normalized uniform estimate also requires control of its integrated absolute value.

## 5. Connected source derivatives of the gapped factor

Let $B_i$ denote the site row of $B$. For the periodic distance $d(i,j)$ the gap and finite support give $\|B_i L^{-1}B_j^\dagger\|\le C e^{-\lambda d(i,j)}$ with $\lambda>0$ independent of the volume. In fact conjugating by $e^{\lambda f}$ for a real one-Lipschitz distance function changes $L$ in operator norm by at most $\lambda+2(e^{13\lambda/2}-1)$. The $P$ kernel has range $13/2$ and is dominated by a scalar kernel with row and column integrals one. Choose $\lambda$ so the change times $\|L^{-1}\|$ is below $1/2$, and restrict the conjugated inverse to the two row supports.

Vary $L$ by $B^\dagger J B$ with a site-diagonal even source $J$ of sufficiently small supremum norm. The finite-rank determinant formula gives exactly

$$
\log\frac{\mathcal W(L+B^\dagger J B)}{\mathcal W(L)}
=\tfrac12\operatorname{Re}\sum_{\substack{r\ge1\\\text{logarithm series}}}
 \frac{(-1)^{r+1}}r\,\operatorname{Tr}\!\left[(J B L^{-1}B^\dagger)^r\right] .
$$

The convergence radius in $\|J\|$ is volume-independent. At $r$ specified site insertions of norm at most one the derivative is a sum of $(r-1)!$ cyclic traces with the factor $1/2$. Each trace is bounded by $12 C^r$ times the exponential of minus $\lambda$ times its cycle length. Half of this exponent bounds the shortest tree length joining the sites. Summing all but one site in the other half uses the finite sum of $e^{-\lambda d/2}$ per edge, uniformly in the periods. This gives exponentially weighted, volume-independent derivative bounds at every fixed order for these nonconstant fermion bilinear sources in the gapped factor. [Craig's norm for local responses, Eq. (85)](https://arxiv.org/html/2610.09093v1#S7.SS4) · [Curved spectral check](self_dual_spectrum.md)

For two sufficiently separated changes of the original gauge links the renormalized gapped modulus also has an exponentially small connected response, including the variation of the connection in the covariant average. Under a change of physical gauge spacing the projected integral can give positive weight even at coarse configurations with unsaturated gluino zero modes. [Gauge-link derivative proof](gluino_gauge_response.md) · [Physical spacing comparison](gauge_spacing.md)
