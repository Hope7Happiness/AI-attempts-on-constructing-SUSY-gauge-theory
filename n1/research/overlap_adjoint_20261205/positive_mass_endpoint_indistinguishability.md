# Stability limits of positive-mass source data at the massless endpoint

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main `894e293f95e0241d385de13b1524f3b07a64d286`. Use the actual compact link space, original half overlap, Majorana orientation, gauge measure $d\mu_\beta$, fine side $N=32b$, volume $V=N^4$, and fixed terminal complex rank $r=12\cdot32^4$. Write $p_m$ for the original Pfaffian at bare mass $m$, $T_b(m)$ for the full terminal top, and $Z_m=\int p_m\,d\mu_\beta$. Fix a positive physical interval $0<\mu_0\le Nm\le\mu_1<\infty$. The [November massive minors](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) and their [adjoint reconstruction](physical_mass_insertion_reconstruction.md) concern the data at positive mass. Here we quantify limitations of approximate data on the specified interval.

### An absolute-error amplification on the original gauge measure

On the original zero-mass vacuum law the hard quartets with squared singular value $u\ge\beta^{-1/15}$ contribute factors $1+w$, $w=(\mu_0/N)^2(1-u)/u$, to $p_{\mu_0/N}/p_0$. The [interacting hard-quartet theorem (1)](physical_mass_taylor_threshold.md) gives $N^{-2}\sum w\to\alpha(\mu_0)>0$ uniformly on its action shell, whose vacuum probability tends to one, and $\max w\to0$. All omitted factors are at least one in the vacuum-supported integral; other sectors contribute nonnegatively to $Z_m$. The bound $\log(1+w)\ge w-w^2/2$ and pointwise monotonicity of $p_m$ at positive mass therefore give
$$
 \liminf_{N\to\infty}\frac1{N^2}
   \inf_{\mu_0\le Nm\le\mu_1}\log\frac{Z_m}{Z_0}
 \ge \alpha(\mu_0)>0.                                                \tag{1}
$$
Consider any real signed linear evaluation using such masses with weights $w_j'$ summing to one, as required for exact reproduction of constants. Independent relative uncertainties at most $\epsilon$ in the partition inputs allow a worst-case change $\epsilon\sum_j|w_j'|Z_{m_j}$ in the output: choose the signs of the errors to match the weights. By (1), in units of the original $Z_0$ this is at least $\epsilon\exp[(\alpha(\mu_0)-o(1))N^2]$. The estimate holds even if the rule is exact for the unperturbed data. It assumes independent errors and applies to linear evaluation of the undivided vacuum.

### Preserving the original massless vacuum law and pressure accuracy

The next two constructions change only the multiplicative gauge weight on the actual admissible links. The physical Grassmann integral and its blocking contacts are unchanged. For any $0<\lambda<1$ multiply the original gauge density by $\lambda$ at index zero and by one at nonzero index. This is positive and gauge invariant. The spectral gap makes the index locally constant near the closed support, so multiplication preserves its smooth extension by zero. The massless vacuum is supported at index zero. Its normalized gauge law is therefore **exactly the original** law for all $\lambda$, and its unnormalized partition is $\lambda Z_0$.

Put $L=V(1+\log\beta)\beta^{-1/5}$, $\beta=3\log N/\pi^2$. Let $P_m^0,P_m^*$ denote the integrals of $p_m$ at zero and nonzero index on the unmodified measure. Uniformly in the prescribed band there is a constant $C$ with
$$
 \frac{P_m^0}{P_m^*}\le e^{CL},\qquad
 \frac{\int_{\nu=0}T_b(0)\,d\mu_\beta}
      {\int_{\nu\ne0}T_b(0)\,d\mu_\beta}\le e^{CL}.                  \tag{2}
$$
For the massive upper estimate write $D_0=D(1)$ for the free thermal operator in the comparison frame. Then
$$
 (D_m-D_0)D_0^{-1}
 =(1-m)(D-D_0)D_0^{-1}+m(D_0^{-1}-1).
$$
The second matrix in parentheses has adjoint equal to its negative by $D_0+D_0^*=2D_0^*D_0$. Its squared Hilbert–Schmidt norm is $\operatorname{Tr}[(D_0^*D_0)^{-1}-1]\le CV$ by the free inverse-square moment. The real trace of the full right side is therefore bounded by $CVd^2$, where $d^2$ is the mean squared adjoint-link chord in the [quadratic Pfaffian estimate (3)](quadratic_pfaffian_comparison.md). That proof bounds the squared Hilbert–Schmidt norm of the first matrix in parentheses by $CVd^2$. Applying its determinant inequality to the sum and taking a square root gives
$$
 p_m(U)\le p(1)\exp[CV(d^2+m^2)]\qquad (0\le m\le1).
$$
On the Wilson shell $d^2\le C\beta^{-1/3}$ in a translated tree frame. Outside it $p_m\le1$, and the bare gauge probability can be bounded by $e^{-aV}$ with fixed $a>12\log2$ by raising the shell ceiling. Thus $Z_m\le p(1)Z_1\exp[C+CV(\beta^{-1/3}+m^2)]$, since $p(1)\ge2^{-12V}$ and $Z_1$ is the pure-gauge partition. The [reflected-box vacuum lower bound (1)](mirror_join_pressure.md) now gives $\log(Z_m/Z_0)\le CL$ throughout the physical band.

For the first denominator, four selected zero modes on the detected charged component contribute $m^2$ to $p_m$ and all nonzero-mode factors are nondecreasing with $m^2$. Thus $P_m^*\ge (m/x_b)^2 Z_B$, where $Z_B$ is the original positive four-mode source of one selected chirality and $x_b=2/(b+1)$, $m/x_b\ge\mu_0/64$. Integrating the [fixed-fiber lower bound (1)](conditional_charged_pressure.md) over normalized terminal Haar gives $Z_B/Z_0\ge e^{-CL}$. For the second ratio in (2), the same theorem gives the neutral top upper and the index-four top lower bounds in $Z_0$ units. Together with the unrestricted top upper in the reflected-box estimate these also bound the absolute logarithm of the nonzero-index top in $Z_0$ units by $CL$.

Choose a fixed $K>C$ in (2) and compare $\lambda=e^{-KL}$ with $\lambda^2$. On the band the relative partition discrepancy, normalized by the smaller partition, is at most $e^{-(K-C)L}$. Every original terminal word $I_m$ of bounded unit rows obeys $|I_m|\le C_{r,\mu_0}p_m$ there. Indeed the norm of $c_b1+b^{-1}Q_bD_m^{-1}Q_b^*$ is at most $c_b+32/\mu_0$, and the Pfaffian of a compressed skew covariance is bounded by its norm to the half degree times its row Gram volume. Thus the discrepancy of *undivided* word integrals in the same partition units is at most $C_{r,\mu_0}e^{-(K-C)L}$. After normalization by each massive partition the bound is $2C_{r,\mu_0}e^{-(K-C)L}$. All three comparisons are uniform in the continuous band and all gauge spectators $|h|\le1$, including bounded Borel spectators. The finitely many terminal coordinates allow a common bound for the entire finite source polynomial in any fixed coefficient norm.

In contrast let $R_\lambda$ denote the massless top divided by the massless vacuum for the weight with neutral factor $\lambda$. Write $t$ for the second ratio in (2). Exactly,
$$
 \frac{R_{\lambda^2}}{R_\lambda}
      =e^{KL}\frac{1+\lambda^2 t}{1+\lambda t},\qquad
 \left|e^{-KL}\frac{R_{\lambda^2}}{R_\lambda}-1\right|
      \le e^{-(K-C)L}.                                                \tag{3}
$$
Both models retain the $O(L)$ error of the reflected-box pressure bounds, also when their own pure-gauge integral supplies the comparison. Every positive integral involved changes by a factor between $\lambda^2$ and one. The same argument preserves the stated $O(L)$ fixed-fiber charged and neutral pressure bounds uniformly in the prescribed terminal products. A normalized event with original probability at most $e^{-cV}$ under any of these positive densities has new probability at most $e^{-cV+2KL}$. The normalization of (3) consequently cannot be determined from this accuracy of the positive-band data together with those pressure estimates. Exact finite-cutoff mass-polynomial data would distinguish the two weights.

### Fixing the original unnormalized massless vacuum as well

Use the same $L,K$ and $\lambda=e^{-KL}$ as above, increasing $K$ if needed. Compare two positive gauge weights on the original admitted links:
$$
\begin{array}{c|ccc}
 &\nu=0&0<|\nu|\le r&|\nu|>r\\ \hline
 \text{I}&1&1&\lambda^{-2}\\
 \text{II}&1&\lambda^{-1}&\lambda^{-2}
\end{array}
$$
These sector multipliers preserve smoothness on the supported components as above. Both models have exactly the original *unnormalized* massless vacuum measure $p_0\,d\mu_\beta$ field by field, since $p_0=0$ at nonzero index. They therefore also share the original $Z_0$ and its normalized vacuum law. On $|\nu|>r$ every massless terminal word vanishes: its at most $r$ fine Grassmann insertions cannot saturate the kernel of dimension at least $|\nu|$, and blocking contacts decrease the number of fine insertions.

For the positive band choose the single fixed integer $h_*=\lfloor r/4\rfloor+1$. Let $Z_{m,h}$ use the original massive Pfaffian on index $4h$. The [positive-mass neighboring-sector insertion (2)](local_charge_insertion.md) applies to every fixed integer $h$, including those beyond the terminal detection range. Its mass interval $N^{-2}\le m\le\mu_1/N$ contains $\mu_0\le Nm\le\mu_1$ eventually. Iterating over the finite set of integer steps between $h_*$ and each visible charge gives, uniformly on this band,
$$
 \sum_{\substack{h\in\mathbb Z,\ 0<|4h|\le r\\\mathrm{index\ sectors}}}
 Z_{m,h}\ \le\ \exp[C_r(1+\log N)^2]Z_{m,h_*}.
$$
Here $C_r$ may also depend on the fixed physical band; the one-step Wilson cost is bounded by a fixed multiple of $\log N$. The smaller of the two new massive partitions includes $\lambda^{-2}Z_{m,h_*}$. Their partition difference is bounded by $\lambda^{-1}$ times the displayed sum. Thus the relative partition difference is at most $\lambda\exp[C_r(1+\log N)^2]$. The same bound times $C_{r,\mu_0}$ applies to the undivided massive word differences in units of the smaller partition, and times $2C_{r,\mu_0}$ to the separately normalized differences, with every gauge spectator of modulus at most one. These estimates concern calibrations in massive partition units.

Let $A$ and $B$ be the original neutral and nonzero-index massless top integrals, respectively. Equation (2) gives $A/B\le e^{CL}$. Model I has exactly the original massless top measure as well as its vacuum. The ratio of the massless top/vacuum normalizations of II and I satisfies
$$
 \frac{A+\lambda^{-1}B}{A+B}\ge \frac{\lambda^{-1}}{1+A/B}
 \ge \tfrac12\exp[(K-C)L].
$$
Each positive pressure integral, including each prescribed terminal fiber, changes by a factor in $[1,\lambda^{-2}]$, preserving the preceding $O(L)$ log accuracy. In particular the divergence of the ratio occurs even when the entire original massless vacuum is specified in absolute units. The alternatives change the original local plaquette weight by cutoff-dependent sector factors.

### A bounded and an unbounded endpoint at arbitrary prescribed precision

Here the alternative gauge weights share a common massless vacuum with each other. The first construction's preservation of the *original* vacuum law and pressure bounds is a separate assertion. For every sufficiently large $N$, select three nonnegative smooth gauge-invariant bump functions on the original admissible group product as follows.

* $G$ lies near the flat neutral orbit, with nonzero $p_0$ and $\|D^{-1}\|\le C N$ on its support by the thermal free gap and continuity. Normalize $\int Gp_0\,d\mu_\beta=1$. The original covariance formula gives $T_b(0)/p_0\le C_r$ there, uniformly in $N$.
* $J$ lies on a detected charge-four open patch with $p_0=0$ and $T_b(0)>0$ by the [fully integrated detector](fixed_resolution_saturation.md) and [four-mode construction](charge_four_terminal_detection.md). Normalize $\int J T_b(0)\,d\mu_\beta=1$.
* $H$ lies on an open patch with $|\nu|>r$. For its existence replace both unit fluxes in the line bundle of [the smooth-index construction, §3](smooth_index_bridge.md) by one fixed integer $k$ with $8k^2>r$. The complex adjoint bundle has roots $0,2c_1,-2c_1$ and $\int c_1^2=2k^2$, hence absolute index $8k^2$. The same smooth-index theorem holds for this fixed bundle under sufficiently fine refinement and under open link perturbations within the positive collar. Its kernel dimension exceeds the terminal Grassmann rank. For every field on this patch the massless vacuum **and every original massless terminal coefficient** vanish, including all blocking-noise contractions. Normalize $\int H p_{\mu_0/N}\,d\mu_\beta=1$, possible since the positive-mass Pfaffian is strictly positive. All three bumps may be averaged over compact site gauge rotations without changing their support properties in the specified invariant tubes or the normalizing integrals.

For arbitrary $0<\varepsilon_N\le1$ and $M_N\ge1$ put
$$
 q_N=\int J p_{\mu_1/N}\,d\mu_\beta,\qquad
 c_N=(1+Z_0+\int T_b(0)\,d\mu_\beta)^{-1},\qquad
 s_N=\frac{\varepsilon_N}{(1+M_N q_N)(1+2C_{r,\mu_0})}.
$$
Take $C_{r,\mu_0}\ge1$ as in the preceding section. Multiply $d\mu_\beta$ by $H+s_N(G+c_N)$ in model one, and by $H+s_N(G+c_N+M_NJ)$ in model two. These smooth factors are strictly positive everywhere on the original support. All massive words, plaquette variables and the terminal map are evaluated at precisely the same fields in both models.

At zero mass the two unnormalized vacuum measures agree field by field, with common mass $s_N(1+c_N Z_0)\in[s_N,2s_N]$. The first top is at most $s_N(C_r+1)$, while the second top exceeds the first by exactly $s_N M_N$. Thus the first endpoint ratio is uniformly bounded and the second exceeds the first by at least $M_N/2$. On the positive band both vacuum partitions are at least one from $H$ and pointwise mass monotonicity. Their **absolute** difference is at most $s_N M_N q_N$. For every original unit-row word and bounded spectator the absolute undivided data discrepancy is at most $C_{r,\mu_0}s_N M_Nq_N$, and the difference of the normalized readings is at most twice this number. These bounds are all at most $\varepsilon_N$, at every mass in the interval. The degree is bounded by the fixed $r$, so any desired finite coefficient norm is accommodated by decreasing $\varepsilon_N$ by its fixed norm-equivalence constant.

This bounded-versus-unbounded example permits arbitrarily small positive tolerance at each cutoff, and uses nonlocal, cutoff-dependent alternative gauge weights. The unmodified specified plaquette measure supplies extra information which these examples do not test. Exact finite-cutoff reconstruction or access to masses tending to zero in physical units can distinguish the examples. C14 for the original plaquette weight remains open.

Signed by OpenAI Codex.
