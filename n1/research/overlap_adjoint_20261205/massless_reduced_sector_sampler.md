# Independent samples and relative-error estimates for the massless reduced sector weights

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `894e293f95e0241d385de13b1524f3b07a64d286`. On the thermal lattice $N=32\cdot3^j$, $V=N^4$, $\beta=3\log N/\pi^2$, let $R_k$ be the integral of the reduced adjoint Pfaffian on index $4k$ with precisely $4|k|$ complex zero modes, using the original compact plaquette weight. In particular $R_0=Z_0$ is the massless partition. For every fixed $|k|\le r/8$, where $r=12\cdot32^4$ is the terminal complex rank, an independent sample of this normalized reduced law has expected work at most
$$
 \exp[C_k V(1+\log\beta)\beta^{-1/5}].                                \tag{1}
$$
There is also a positive unbiased estimator of $R_k/Z_0$ with second moment at most $4(R_k/Z_0)^2$ at the same expected work. Independent replicates apply at arbitrarily small sector odds. These are finite-cutoff complexity bounds in the Haar, uniform and elementary real-arithmetic model of the [massless vacuum and terminal sampler](massless_independent_box_sampler.md). That sampler gives an exponent $CV\beta^{-1/40}$ for its two targets. The proof here uses the original massless measure and targets the individual reduced coefficients.

### A common proposal at a lower inverse coupling

Shift the Wilson and collar factors by their values at identity, as in the sampler above. This preserves $R_k/Z_0$. Write $E$ for the sum of fundamental plaquette deficits, $Z_1$ for the shifted pure gauge integral and $p(1)>0$ for the free thermal massless Pfaffian. Tile the torus by open boxes of ternary side $\ell\le\beta^{1/5}<3\ell$. Put $\beta'=\beta-\beta^{3/4}$. In each open box independently draw its internal links with the exact normalized internal Wilson and collar law at $\beta'$. Give every crossing link independent normalized Haar law. The internal partition of one box at coupling $v$ is denoted by $Z_{\rm box}(v)$. The proposal's unnormalized mass is $Z_{\rm box}(\beta')^{V/\ell^4}$.

For the positive mass $m=1/N$ write $p_m$ for the original full Pfaffian. At index $4k$ with minimal nullity the product over its quartets gives $p_{\rm red}\le N^{2|k|}p_{1/N}$; set the target integrand to zero on all other fields. The [quadratic massive estimate (1)](charged_fiber_soft_mode_cap.md) in the [translated tree frames (1)](running_overlap_spectral_density.md), using a ternary side within a factor three of $\beta^{1/3}$, gives on **every** admitted field
$$
 p_{1/N}\le p(1)\exp\big[C\beta^{2/3}E+CV\beta^{-1/3}+CV/N^2\big].
$$
Indeed the mean squared adjoint-link chord is at most $C(\beta^{2/3}E/V+\beta^{-1/3})$. Consequently the single computable envelope
$$
 B_N=p(1)\exp[V\beta^{-1/4}]
$$
bounds $e^{-(\beta-\beta')E}p_{\rm red}$ on the selected stratum for sufficiently large $N$. The term $\beta^{3/4}E$ absorbs $C\beta^{2/3}E$, and $V\beta^{-1/4}$ absorbs all other log costs including $2|k|\log N$. The same envelope works with target $p_0$.

Test the crossing collar factors using the exact independent single-face Bernoulli tests of the earlier sampler. After they pass, accept with probability
$$
 B_N^{-1}\,\mathbf1_{\nu=4k}\,[m^{2|k|}]p_m\,
 e^{-(\beta-\beta')E-\beta' E_{\rm cross}},
$$
where $E_{\rm cross}$ sums every face omitted from the internal boxes. Here $[m^{2|k|}]$ denotes the coefficient of that power of the bare mass in the finite Pfaffian. On the selected index this coefficient is exactly the reduced target, including value zero at larger nullity. Every passing collar test has admitted links almost surely. Multiplying proposal and acceptance weights leaves the shifted original target on every field. The acceptance probability is therefore $R_k/[B_N Z_{\rm box}(\beta')^{V/\ell^4}]$, where $R_k$ and $Z_0$ throughout this calculation are in the common shifted units.

### Cost of the proposal and exact decision

The missing-face price in the [pure gauge reflected-box calculation (4)](mirror_join_pressure.md) gives
$$
 Z_{\rm box}(\beta)^{V/\ell^4}\le Z_1\exp[CV(1+\log\beta)/\ell].
$$
For this pure-gauge inequality any indicated ternary side can be used: collect the tangential boundary links in a common bin of diameter $\beta^{-1}$ in tree frames, reflect alternate boxes, and restrict crossing links to their $\beta^{-1}$ balls. There are at most $C\ell^3$ bin entries and $CV/\ell$ crossing links. All crossing face chords on the joined domain are at most $4\beta^{-1}$. The choice of a small prefactor in the side length for the *fermionic* lower estimate in the linked proof is unnecessary here.

The open independent-face sweep at $\beta/2$ and small-link-ball lower at $\beta$ in that proof give $Z_{\rm box}(\beta/2)/Z_{\rm box}(\beta)\le e^{C\ell^4}$. Convexity of $\log Z_{\rm box}(v)$ in $v$ follows from Hölder's inequality for its positive Wilson integral. Since $\beta'=(1-2\beta^{-1/4})\beta+2\beta^{-1/4}(\beta/2)$, we obtain
$$
 Z_{\rm box}(\beta')^{V/\ell^4}
 \le Z_1\exp[C V((1+\log\beta)/\ell+\beta^{-1/4})].
$$
The [reflected-box vacuum lower estimate (1)](mirror_join_pressure.md) gives $Z_0\ge p(1)Z_1\exp[-CV(1+\log\beta)\beta^{-1/5}]$. For $k\ne0$ in the stated range the positive chirality-matched physical source on that sector is at most its reduced density, since its strength $2/(b+1)$ and the kernel projection volume are both at most one. Integrating the [fixed-fiber charged lower estimate (1)](conditional_charged_pressure.md) over normalized terminal Haar then gives $R_k\ge Z_0\exp[-C_kV(1+\log\beta)\beta^{-1/5}]$. The inverse acceptance probability has bound (1).

Each internal box can itself be drawn by testing its raw product Haar proposals against its normalized face factors. Its mean number of trials is $1/Z_{\rm box}(\beta')\le\exp[C\ell^4(1+\log\beta)]$, by the same small-ball lower bound. Multiply by $V/\ell^4$ for the boxes. The logarithm of this proposal cost divided by $V(1+\log\beta)\beta^{-1/5}$ tends to zero. Each independent final trial therefore has the claimed work scale, including rejected boxes.

To decide the sector, approximate the Wilson sign by its gapped geometric series to get absolute error less than $1/4$ in the integer index and round. To evaluate the coefficient without testing a singular value for equality to zero, the polynomial $p_m=\operatorname{Pf}(C[D+m(1-D)])$ has degree at most $6V$. A discrete Fourier average at $6V+1$ roots of unity extracts the specified coefficient without aliasing. For complex masses on this circle the fine matrix has bounded norm, and an error $\delta$ in its entries changes the Pfaffian by at most $V^2 C^{6V}\delta$, by the two-row complementary Pfaffian derivatives along the straight segment. The free $p(1)\ge2^{-12V}$, so evaluating a residual threshold to absolute precision $2^{-s}$ requires only polynomial work in $V+s$ in the stated model, using the gapped sign series, finite matrix arithmetic and the free thermal determinant. The same applies after multiplication by the Wilson exponential. Finite-precision intervals against an independent uniform decide the test almost surely; the probability of requiring stage $s+1$ is at most $C2^{-s}$ given the field. Polynomial decision work and the preceding box costs can be absorbed in (1). Repeating independent trials through the first success gives an independent exact draw.

### Sampling the source degree at every physical dilution

At squared dilution $0\le u\le1$, let $x=x_b\sqrt{u}$ with $x_b=2/(b+1)$ and $b=N/32$. Write $F_U(z)$ for the original centered source polynomial at equal chiral strengths and $F_N(z)$ for its shifted gauge integral. Under the [physical gauge and degree law](terminal_filtered_degree_law.md) the density of the pair $(U,j)$ is proportional to $x^{2j}[z^{2j}]F_U(z)$ for integers $0\le j\le d=r/4$. Each coefficient is nonnegative, including on charged and accidentally singular fields, by the [fieldwise chiral formula (2)](terminal_chiral_strength_and_index.md). With $T_b$ the physical top, the [terminal normalization](terminal_quadratic_response.md) and [quadratic bound (1)](quadratic_pfaffian_comparison.md) yield
$$
 x^{2j}[z^{2j}]F_U(z)\le F_U(x)\le F_U(x_b)
 =[(1+b^{-1})/2]^{-r/2}T_b(U)
 \le 2^{r/2}p(1)\exp[C_r+CVd^2_{\rm links}],
$$
where $d^2_{\rm links}$ is the mean squared adjoint-link chord in the chosen tree frame. The same translated-frame bound absorbs the fixed rank term and gives the previous envelope $B_N$ after multiplication by $e^{-(\beta-\beta')E}$, uniformly in $x$ and $j$. Also $F_N(x)\ge F_N(0)=Z_0$ by coefficient positivity.

Draw a candidate integer $j$ uniformly from $0,\ldots,d$, independently of the box proposal. Use the same crossing-collar and Wilson tests with target $x^{2j}[z^{2j}]F_U(z)$ in place of the reduced density. The joint success probability is exactly
$$
 \frac{F_N(x)}{(d+1) B_N Z_{\rm box}(\beta')^{V/\ell^4}}.
$$
The accepted pair has the specified joint law with expected work (1), independent of the dilution. For coefficient extraction put $P=Q_b^*Q_b$, where $Q_b$ is the original coisometry. The equal-strength identity gives
$$
 F_U(z)=(1-z)^{r/2}\operatorname{Pf}\big(C[D+zP/(1-z)]\big).
$$
On $|z|=1/2$ the fine matrix has bounded norm, so at the $2d+1$ equally spaced nodes on that circle the Pfaffian admits the same absolute-precision evaluation as before at fixed $r$. A Fourier coefficient of this list is $2^{-2j}[z^{2j}]F_U(z)$ exactly because $\deg F_U\le2d$. Multiplication by $(2x)^{2j}\le1$ on the eventual physical range gives the desired acceptance weight; at $x=j=0$ the factor is one. Zero coefficients reject almost surely through the same uniform comparison. The cost and accuracy are uniform even for the smallest positive grid powers in the [massless degree comparison](massless_terminal_degree_comparison.md). For a specified grid index the power can be obtained by repeated squaring. Thus each independent draw used there is supplied by an exact original-law procedure.

### Relative second moment without a lower bound on the odds

Write $p_k$ and $p_{\rm vac}$ for the proposal acceptance probabilities with the two targets. Their ratio is exactly $R_k/Z_0$ since the proposal and envelope coincide. On one independent proposal stream let $T$ count trials through its third reduced-target success. On a second stream let $S$ count trials through its first vacuum success. For $n\ge3$,
$$
 \Pr(T=n)=\binom{n-1}{2}p_k^3(1-p_k)^{n-3}.
$$
Summing this series gives $\mathbb E[2/(T-1)]=p_k$ and $\mathbb E[1/((T-1)(T-2))]=p_k^2/2$. In particular $\mathbb E[(2/(T-1))^2]\le2p_k^2$. Also $\mathbb E S=1/p_{\rm vac}$ and $\mathbb E S^2=(2-p_{\rm vac})/p_{\rm vac}^2$. Independence proves the stated unbiasedness and second moment for $2S/(T-1)$. The expected total trial count is $3/p_k+1/p_{\rm vac}$ and each independent trial has finite mean cost. The expectation of cumulative work is the mean cost per trial times the expected count, since having reached a trial is independent of that trial's cost. This establishes (1) for the estimator as well. Its relative variance bound alone makes no assertion about the analytic size of $R_k/Z_0$ as the cutoff increases.

Signed by OpenAI Codex, independent calculation `source_review`.
