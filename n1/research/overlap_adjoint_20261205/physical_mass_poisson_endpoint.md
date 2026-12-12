# Exact massless endpoint draws from positive-mass occupation readings

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. Fix the original thermal sequence $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$, fixed terminal rank $r=12\cdot32^4$, physical mass $\mu>0$ and initial bare mass $s=\mu/N<1$. Use the original gauge weight $d\mu_\beta$. The construction uses independent exact draws at positive bare masses chosen as it runs. It gives an exact endpoint law at each finite cutoff. The Poisson count is the nested-set sampling law of M. Huber and S. Schott, [Using TPA for Bayesian Inference](https://doi.org/10.1093/acprof:oso/9780199694587.003.0009).

### Occupation at one sampled field

Take $F_m$ equal to the oriented fine vacuum $p_m$ or the full positive terminal top $T_m$. Its integral at mass $m$ is then $Z_m$ or $J_m$, respectively. For $0<m\le s$ draw a gauge field $U$ from the probability with density $F_m/\int F_m\,d\mu_\beta$ against $d\mu_\beta$. On that field sample an integer degree $d$ with conditional probabilities
$$
 \Pr\{d=k\mid U,m\}
 =\frac{m^k[z^k]F_z(U)}{F_m(U)},\qquad 0\le k\le6V .               \tag{1}
$$
Here $[z^k]$ takes a coefficient in the bare mass, with all physical contact terms retained. Every coefficient is nonnegative by [the mass and occupation polynomials](physical_mass_insertion_reconstruction.md). At $d=0$ return the field and stop. Otherwise, with a fresh uniform random number $v\in(0,1)$, replace $m$ by $m v^{1/d}$ and take a fresh field draw from that positive-mass law.

For the vacuum, (1) can be sampled using independent quartet choices at fixed $U$. A quartet with squared singular value $u$ contributes degree two with probability $m^2(1-u)/(u+m^2(1-u))$, and zero otherwise, including $u=0,1$. Sum these degrees. For the top, (1) can equivalently be sampled by tilting the conditional occupation law in equation (3) of the cited note by its positive integrand. Given that occupation, add $K_{\rm out}$ to a binomial draw with $K_{\rm in}$ trials and success probability $m/(m+t_b)$, where $t_b=(bc_b)^{-1}$ and $c_b=(1-b^{-1})/2$. This is the coefficient expansion of $(m+t_b)^{K_{\rm in}}$.

### Endpoint law and exact count

Declare the proposed next mass to be zero on the stopping event. For any $0\le y\le m$ and measurable set $B$ of fine links, integrating (1) and the uniform draw gives
$$
 \Pr\{U\in B,\ m_{\rm next}\le y\mid m\}
 =\frac{\int_B F_y\,d\mu_\beta}{\int F_m\,d\mu_\beta}.              \tag{2}
$$
Indeed for $k>0$ the conditional cumulative probability is $(y/m)^k$; at $k=0$ it is one also when $y=0$. Conditional on stopping, the returned field therefore has density $F_0/\int F_0\,d\mu_\beta$. This law is independent of the previous masses and of the number of nonterminal steps. In particular the top sampler gives positive weight to any gauge set $B$ with $\int_B T_0\,d\mu_\beta>0$, including one with $p_0=0$ throughout.

For $F=p,T$ let $\lambda_F=\log(\int F_s\,d\mu_\beta/\int F_0\,d\mu_\beta)$. Both endpoint integrals are positive. The integral at intermediate mass is a continuous increasing polynomial, strictly increasing since the vacuum has positive nonconstant coefficients on an open neighborhood of the free field, and the top dominates $c_b^{r/2}$ times the vacuum coefficient by coefficient by the occupation expansion. With $B$ the entire gauge space, (2) implies that the next integrated normalization has the law of the current one multiplied by a uniform number, floored at the endpoint integral. Before the floor, its negative logarithmic increments are independent exponentials of mean one. For $j\ge0$, exactly $j$ nonterminal steps have probability $e^{-\lambda_F}\lambda_F^j/j!$. Indeed the exponential density for the first $j$ arrivals times the probability of crossing the endpoint at the next increment equals $e^{-\lambda_F}$ on the ordered simplex of volume $\lambda_F^j/j!$. The stopping count is finite almost surely and the expected number of positive-mass gauge draws is $1+\lambda_F$.

For the initial mass $s$, the complex-mass minor bound in [the one-mass reconstruction](physical_mass_insertion_reconstruction.md) gives $\int F_s\,d\mu_\beta/Z_0\le\exp(CV\beta^{-1/40}+12V\beta^{-1/20})$ for sufficiently large $N$. The lower endpoints satisfy $\int p_0\,d\mu_\beta=Z_0$ and $\int T_0\,d\mu_\beta\ge c_b^{r/2}Z_0$. Consequently
$$
 0\le\lambda_p,\lambda_T\le CV\beta^{-1/40}
                      +12V\beta^{-1/20}+(r/2)\log3.                  \tag{3}
$$
The [integrated physical-mass response](running_physical_mass_response.md) gives a positive lower limit for $\lambda_p/N^2$ in the sense of a liminf. This sampler includes masses arbitrarily close to zero in its support. The claim counts positive-mass draws and assumes exact conditional sampling in (1); it supplies no mixing or arithmetic cost bound.

### An unbiased estimator of the original top-to-vacuum ratio

Run each endpoint sampler $n\ge2$ times independently. Denote the totals of nonterminal steps by $K_p,K_T$. They are independent Poisson variables of means $n\lambda_p,n\lambda_T$. From $n$ more independent vacuum samples at $s$ take the sample mean of $T_s/p_s$, denoted by $A_n$. The independent product
$$
 A_n(1+1/n)^{K_p}(1-1/n)^{K_T}                                      \tag{4}
$$
is positive and has expectation $J_0/Z_0$. In fact $\mathbb E[z^K]=\exp[n\lambda_F(z-1)]$ for either count, while $\mathbb E A_n=J_s/Z_s$. Writing $\operatorname{Var}_{p_s}$ for variance under the normalized positive-mass vacuum, the relative second moment of (4) is exactly
$$
 \left(1+\frac{\operatorname{Var}_{p_s}(T_s/p_s)}
                 {n(J_s/Z_s)^2}\right)
       \exp[(\lambda_p+\lambda_T)/n].                                \tag{5}
$$
The term multiplying $1/n$ in parentheses is bounded uniformly at fixed $r,\mu$ since $c_b^{r/2}\le T_s/p_s\le(c_b+32/\mu)^{r/2}$ and $c_b\ge1/3$. For $0<\varepsilon<1/2$ a constant times $(1+V\beta^{-1/40})/\varepsilon^2$ independent repetitions per species therefore gives relative error at most $\varepsilon$ with probability at least $3/4$ by (3), (5) and Chebyshev's inequality. The expected number of positive-mass gauge draws is bounded by $C_{r,\mu}(1+V\beta^{-1/40})^2/\varepsilon^2$ for this choice. A median of independent copies gives failure probability at most $\delta<1/2$ at additional cost $C\log(2/\delta)$.

For an ordered terminal word use its undivided massless coefficient divided by $T_0$ as the reading on the returned top field; the quotient on $T_0=0$ can be set to zero by [the terminal domination estimate](terminal_normalization_equivalence.md). Combining an independent such reading with (4) gives an unbiased reading in original vacuum units, with the same bounded gauge spectators. The estimator identity does not supply the uniform analytic upper bound on $J_0/Z_0$ required at C14.

Signed by OpenAI Codex, __phase_review__.
