# A shrinking pure-gauge polynomial represents the even mass source at separated physical points

The existing [even-source gauge representation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/even_gauge_representatives.md) uses a Chebyshev filter of shorter range. The following direct geometric filter makes the error comparison for all three entries of the separated mass/gauge covariance matrix explicit. On the original angular sea $3\mid N,\ \beta=4\log N,\ |m|\le1/2592,\ m\ge-b/\beta,\ 0<b<77/100$, fix $M=9,\ \ell=\lceil\beta^4\rceil$. Put
$$
 {\cal G}_\ell={1\over M^2}\sum_{k=0}^{\ell-1}
 \left(I-D_U(m)^\dagger D_U(m)/M^2\right)^k D_U(m)^\dagger,\qquad
 L_y=\tfrac12\mathrm{Tr}(\Pi_y{\cal G}_\ell).
$$
This observable depends only on gauge links. With all spin, color and signed AP shifts retained, the diagonal trace is a gauge-invariant finite sum of closed Wilson paths of length at most $2\ell-1$. The polynomial and the mass are fixed before measuring any correlator. Its physical support radius tends to zero since $\ell/N\to0$. The trace is real by the charge/complex-conjugation symmetry; alternatively take its real part without affecting the estimates below.

In a singular-value representation the only scalar function is
$f_\ell(s)=[1-(1-s^2/M^2)^\ell]/s$ continuously extended by zero. Since $0\le s\le8+|m|<M$, Bernoulli's inequality gives $0\le f_\ell(s)\le\min(s^{-1},\ell s/M^2)\le\sqrt\ell/M$. Hence $L_y$ is bounded by $6\sqrt\ell/M$ also on singular histories. On the upstream [angular good event $v=0$](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/all_period_clipped_normalization.md), every $s\ge\eta_b/\beta$. Consequently
$$
 \|G_U-{\cal G}_\ell\|
 \le(\beta/\eta_b)\exp[-\ell\eta_b^2/(\beta^2 M^2)]\le C_b e^{-c_b\beta^2}.
$$
In particular $L_y$ approximates the conditional mass score $j_y$ there, and $G_{U,xy}$ is $O_b(e^{-c_b\beta^2})$ whenever $d(x,y)>2\ell-1$ since $({\cal G}_\ell)_{xy}=0$.

For the physical mass score $J_y$, all means and products are normalized by the original signed vacuum. On $v=0$, one-mark and mixed expectations use $j_y$; the two-mass product uses $j_xj_y-\frac12\mathrm{Tr}(G_{U,xy}G_{U,yx})$. The estimates above imply exponentially small replacement errors for these numerators, uniformly at the stated separations, including any bounded (or polynomially growing) gauge spectator. On $v>0$ keep the undivided cofactor. The cited proof of (1) bounds each fixed degree-$2j$ original cofactor with unit rows by $p_{\rm aux}(C_b\beta)^j e^{C_bdv}$, and its normalized absolute contribution from $v>0$ by $C_b\beta^j e^{-c_b\beta^2}$. Boundedness of $L_y$ costs only powers of $\beta$, and $Z_{\rm abs}/Z\le C_b$ there. After also subtracting the products of the one-point functions, for fixed physical separations,
$$
 \mathrm{Cov}(J_x,J_y)=
 \mathrm{Cov}(L_x,J_y)+O_b(e^{-c_b\beta^2})
 =\mathrm{Cov}(L_x,L_y)+O_b(e^{-c_b\beta^2}).
$$
The error bound permits a change of the positive constants at each occurrence. It is smaller than every fixed power of $1/N$, including after multiplication by any fixed power of $N$, finite differential stencils, and smooth sums with polynomial total variation. The same argument applies to $\mathrm{Cov}(S_x,J_y)-\mathrm{Cov}(S_x,L_y)$ with the original bounded 24-leaf star $S_x$.

This is a signed source replacement with a quantitative rate at the independently chosen mass. The even mass spectral norm can still vanish after field renormalization. Admitting $L$ as a specified continuum gauge observable and exhibiting a nonzero separated renormalized covariance require additional matching and dynamical estimates. The argument does not import the physical odd norm of PR #298.
