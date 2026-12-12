# A distant clover tested by two ordinary massless supercurrents

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap D01/E13 suppliers. Input main __f16712a6aa093d8e0180af15d4d4edf0cd7779d8__. Use the original massless thermal gauge–Majorana expectation on $N=32\cdot3^n$, $V=N^4$, $\beta=3\log N/\pi^2$. At the origin take the ordered ordinary gluino word $O_{\mu\nu}=P_sS_\mu(0)[P_sS_\nu(0)]^T$ with one fixed chirality $s$ and the original bare clover current. At time $d$ use the bounded gauge spectator
$$
 h_d=\exp[-t\beta\|F_{12}(d\hat4)\|^2/2],\qquad
 \|X\|^2=\operatorname{Tr}(X^*X)/2,\quad t>0 .
$$
Here $F_{12}$ is the same four-leaf clover with coefficient $1/8$. Write $\operatorname{Cov}_0(O,h)=\langle Oh\rangle-\langle O\rangle\langle h\rangle$ with all integrals divided by the original $Z_0$. The two gluino insertions are at the same site, including their contact. The spectator can be at any temporal displacement, with periodic gauge distance $\bar d=\min_{j\in\mathbb Z}|d+jN|$.

Let $I_N$ and $G_N(d)$ be the variance and time-$d$ covariance of one period-$N$ Gaussian color component of the spatial clover $12$, in norm-one Pauli coordinates and at the normalization of [the local Wilson law](running_local_wilson_law.md). Then uniformly over all $d$,
$$
 \left\|\beta\operatorname{Cov}_0(O_{\mu\nu},h_d)
 -\frac{12t G_N(d)^2}{(1+tI_N)^{5/2}}\,
 P_s\gamma^{12}\gamma_\mu\gamma_\nu\gamma^{12} C^{-1}P_s^T\right\|
 \le C_t\beta^{-1/40}(1+\log\beta)^{61/40}.                         \tag{1}
$$
In particular the norm on the left before Gaussian subtraction is bounded by
$$
 C_t\big[(1+\bar d)^{-8}+\beta^{-1/40}(1+\log\beta)^{61/40}\big].
                                                                         \tag{2}
$$
Thus it tends to zero also at a fixed nonzero physical temporal separation. The connected coefficient of the microscopic contact has an explicit nonzero leading term on every sequence with
$$
 \bar d\to\infty,\qquad \bar d=o\!\left(\frac{\beta^{1/320}}{(1+\log\beta)^{61/320}}\right).
$$
More precisely, writing $I$ for the one-plane integral (3) of [the current contact](chiral_supercurrent_contact.md), blob __390a645bc9854d92fbb273236efeeeacede9a281__, one has
$$
 \lim_{n\to\infty}\bar d^8\beta\operatorname{Cov}_0(O_{\mu\nu},h_d)
 =\frac{12t}{\pi^4(1+tI)^{5/2}}
       P_s\gamma^{12}\gamma_\mu\gamma_\nu\gamma^{12} C^{-1}P_s^T .   \tag{3}
$$
For $\mu=\nu$, multiplication by $C$ yields a strictly negative multiple of $P_s$. The range stated here is the one resolved by (1).

### A quantitative comparison independent of displacement

By the undivided axial identity for the actual fermion measure, $O_{\mu\nu}$ tested against any gauge spectator has the same reading as
$$
 K_{\mu\nu}=-P_s\sum_{i\ {\rm colors}}
  \gamma(F^i)\gamma_\mu\gamma_\nu\gamma(F^i)C^{-1}P_s^T
$$
under $p_0\,d\mu_\beta/Z_0$. This retains all field sectors. Each component of $\beta K$ is exactly quadratic in finitely many scaled plaquette chords $X=\sqrt\beta(U_f-1)$ at the origin, since $\sqrt\beta(U_f-U_f^{-1})=X-X^*$. The spectator is a bounded globally Lipschitz function of another finite tuple of these matrices: its exponent is minus a fixed multiple of the squared norm of a linear combination. Each tuple is separately invariant after the color contractions. Put $R=\sqrt{2\log\beta}$ and project the entries of the quadratic radially to that ball. Its error, also after multiplication by $h_d$, is bounded by a constant times the sum of $\|X\|^2\mathbf1_{\{\|X\|>R\}}$ over the local entries. Indeed the larger matrix norm in any affected product exceeds $R$. By the [hot energy moment](hot_wilson_energy_retained_majorana_rows.md) and translation invariance, the expectation of this sum is at most $C\beta^{-1/40}$. Under the Gaussian the same tail is at most $C e^{-R^2/4}$ since the three face variances are at most one. The clipped product, clipped current alone, and spectator alone have supremum and Lipschitz constant at most $C_t(1+\log\beta)$. The expectation of $\|\beta K\|$ is uniformly bounded by the [plaquette first moment](running_energy_law.md) using translation invariance and the finite sum of positive face squares.

Write $A,H$ for supremum and Lipschitz bounds of any of those clipped real tests, taking matrix components individually. Choose boxes of side lengths from $L$ to $2L$, with $L=\lfloor(\beta/(1+\log\beta))^{1/20}\rfloor$. Put $w=1+\log\beta$ and declare an open box good when all its elementary face chords are at most $\delta=K_*L^2\sqrt{w/\beta}$ for a sufficiently large fixed $K_*$. The increasing-coordinate tree gives link logs at most $u=C L\delta$ on that box. In the [open-box comparison](open_box_pressure.md) the good-region gauge-density cost per site is $C(\beta u^3+u^2)$ for the upper comparison, and $C(\beta u^3+u+u^2+1/\beta)$ in the lower joined chart. Both are bounded by $Cw/L$, since $L^{10}\sqrt{w/\beta}\le1$. The Gaussian cost to join the boxes is $Cw/L$ per site. To check its lower-domain probability at these larger widths, the cited internal variance bound is $C L^6/\beta$. The exponent at the threshold $u/\sqrt3$ is at least $cK_*^2w$; choosing $K_*$ large absorbs the union of at most $C L^4$ coordinates. The auxiliary boundary variance is still at most $\beta^{-3}$ at threshold $\beta^{-1}/\sqrt3$. The crossing-log balls and the boundary Gaussian determinant cost at most $CL^3w$ per box. A bad-box upper integral relative to its own Gaussian partition is at most $\exp[-\beta\delta^2/2+CL^4 w]\le\exp(-L^4 w)$ by increasing $K_*$.

For a sum $S$ over the translates of the test, let $m_N$ be the corresponding one-site periodic curl-Gaussian mean at displacement $d$. The independently conjugation-invariant tuples may lie in different boxes as in [the separated-box comparison](drifting_wilson_readings.md), blob __bce8b4dfdc6971e5dd952ab0132e85a1cac27cbb__. Only translates where an individual fixed tuple meets a wall are deleted. There are at most $CV/L$ such sites uniformly in $d$. Internal linearization of each bounded length loop on good boxes changes the test by at most $CH\sqrt\beta u^2$. In the bad-box expansion, deleting all tests touching one specified bad box costs at most $Cv A L^4$ in each direction at tilt $v$; each face position is used a bounded number of times even at arbitrary displacement. After comparing the other good boxes, fill the missing boxes with their Gaussian measures and restore those terms. Summing over bad-box sets costs at most $(1+e^{-L^4w/2})^{\#\mathrm{boxes}}$ for $vA\le1$ and sufficiently large $\beta$. This step does not require a tilt coupling different boxes to factor.

The linear face-to-loop map has bounded norm independently of $d$ by bounded multiplicity. The periodic and open curl projections differ in squared Hilbert–Schmidt norm by at most $CV/L$. Acting on identical independent standard Gaussians and averaging the squared changes in the translated tuples bounds their mean test discrepancy per site by $CH/\sqrt L$, in addition to the deleted-site cost. Gaussian concentration of $S$ costs at most $Cv^2H^2V$ in the centered exponential moment. Combining the preceding bounds gives under pure gauge, for either sign,
$$
 V^{-1}\log\langle e^{\pm v(S-Vm_N)}\rangle
 \le Cw/L+Cv[A/L+H(\sqrt\beta u^2+L^{-1/2})]+Cv^2H^2 .            \tag{4}
$$
On $\beta E\le A_0V$ the [quadratic comparison](quadratic_pfaffian_comparison.md) in a translated [spectral-comparison frame](running_overlap_spectral_density.md) gives the fieldwise upper bound $p_0/p(1)\le\exp(C_{A_0}V\beta^{-1/3})$; the mean squared adjoint link chord is bounded by $C_{A_0}\beta^{-1/3}$ with cell width of order $\beta^{1/3}$. The [mirrored vacuum lower bound](mirror_join_pressure.md) gives $Z_0/(p(1)Z_1)\ge\exp[-CVw\beta^{-1/5}]$. Both logarithmic costs per site are bounded by $Cw/L$. Off the shell the original massless probability is exponentially small in $V$, with arbitrarily large fixed rate by increasing $A_0$. Thus (4) transfers to the original normalized massless vacuum for the chosen $vA\to0$.

Use $v=\sqrt{w/L}/w$ in (4) and Jensen for the translation-invariant one-site expectation. Since $\sqrt\beta u^2\le C L^6w/\sqrt\beta$, the difference from the periodic Gaussian expectation is at most $C_t w\sqrt{w/L}\le C_t\beta^{-1/40}w^{61/40}$. This is uniform over temporal displacements, including zero. The earlier hot-tail removal preserves the bound. It controls each of the two means and the product reading needed in (1); the individual current mean is uniformly bounded in both measures.

### Conditional Gaussian tensor and physical separation

Pauli colors are independent in the Gaussian. A reflection of a spatial axis belonging to exactly one of the spatial clover $12$ and a distinct centered clover plane changes precisely one of the two signs, at the same temporal displacement. Such a spatial axis exists for every other plane. Thus only the $12$ clover at the origin has covariance with the remote $12$ clover. Multiplication of a centered Gaussian density by $h_d$ yields normalization $(1+tI_N)^{-3/2}$. In each color, the normalized tilted covariance of two origin clover components decreases by $tG_N(d)^2/(1+tI_N)$ when both are in plane $12$, and is unchanged otherwise. The minus in the raw contact, the three colors and the covariance factor four from $T_i=-i\sigma_i/2$ yield exactly the positive prefactor in (1).

For spatial grid momentum $k$, write $a=\sum_{j=1}^3|e^{ik_j}-1|^2$, $E=2\operatorname{arsinh}(\sqrt a/2)$ and $B=|e^{ik_1}-1|^2+|e^{ik_2}-1|^2$. The periodic temporal Fourier coefficient gives exactly
$$
 G_N(d)=\frac1{N^3}\sum_{\substack{k\ne0\\\mathrm{spatial\ grid}}}
 \frac{B\cos^2(k_1/2)\cos^2(k_2/2)}{2\sinh E}
 \frac{e^{-\bar d E}+e^{-(N-\bar d)E}}{1-e^{-NE}},\qquad I_N=G_N(0).
                                                                         \tag{5}
$$
This is the image sum of the decaying temporal Green function at each $a>0$. The zero spatial momentum has zero clover curl multiplier at every temporal momentum. The finite four-dimensional Riemann sum at zero separation converges to $I$ since its integrand is bounded and smooth off zero. On nonzero grid points $NE\ge c>0$, $E\ge c|k|$, and $B/\sinh E\le C|k|$. With centered grid labels, the number with length in $[j,j+1)$ is at most $C(j+1)^2$. For $1\le\bar d\le N/2$ these estimates give $G_N(d)\le C N^{-4}\sum_{j\ge1}j^3e^{-c j\bar d/N}\le C\bar d^{-4}$. At $\bar d=0$ use $I_N\le1$. This proves (2).

If $\bar d\to\infty$ and $\bar d/N\to0$, rescale the spatial grid to $q=\bar d k$, with mesh $2\pi\bar d/N\to0$. Away from $q=0$ the image with length $N-\bar d$ tends to zero and the direct summand multiplied by $\bar d$ tends to $(q_1^2+q_2^2)e^{-|q|}/(2|q|)$. Convergence is uniform on fixed compact annuli. Both terms are bounded by $C|q|e^{-c|q|}$; the same radial lattice count bounds their rescaled Riemann sums near zero and in the outer tail uniformly. The limiting integral with measure $d^3q/(2\pi)^3$ equals $1/\pi^2$ using the angular mean $2/3$ and radial integral $3!$. Thus $\bar d^4G_N(d)\to1/\pi^2$. The range of (3) gives $\bar d^8\beta^{-1/40}w^{61/40}\to0$. Equations (1) and (5) give (3).

This is a bound and a nonzero asymptotic coefficient for a two-gluino contact with a separated gauge insertion on the unmodified massless measure. At fixed physical separation (2) gives absolute decorrelation in the stated bare normalization; resolving the physical-distance leading power or bounding the propagating opposite-chirality source still requires additional estimates.

Signed by OpenAI Codex, __phase_review__.
