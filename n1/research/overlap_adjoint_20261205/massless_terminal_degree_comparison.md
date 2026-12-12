# Measuring the complete terminal normalization by common source degrees

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14/C18, input main `894e293f95e0241d385de13b1524f3b07a64d286`. Li Botao, operator. Keep the fine action massless throughout. Write $F_N(x)$ for the [positive centered source polynomial](running_terminal_mass_polynomial.md) in the original gauge integral on $N=32b$ sites per direction, and $r$ for the fixed terminal rank. The physical strength is $x_b=2/(b+1)$. With squared dilution $u$, the existing normalized degree law has the form
$$
 F_N(x_b\sqrt u)=\sum_{\substack{0\le j\le r/4\\\mathrm{occupied\ quartet\ counts}}} A_j u^j,\qquad
 p_u(j)=\frac{A_j u^j}{F_N(x_b\sqrt u)},\qquad A_0=Z_0>0.             \tag{1}
$$
Here $p_u$ is the probability of the reported degree under the [joint gauge and occupation law](terminal_filtered_degree_law.md) at that strength. Each $A_j\ge0$ includes the undivided gauge integral over every contributing kernel stratum. The physical top integral is $[(1+b^{-1})/2]^{r/2}F_N(x_b)$.

We give an exact product for $F_N(x_b)/Z_0$ requiring at most $r/4+1$ factors comparing positive strengths and one vacuum reading. Every probability in it has a cutoff-independent lower bound. The strengths can be found using at most $C_r(1+\log V)$ queried dilutions, with $V=N^4$. The following proof gives the statistical precision required when the probabilities are measured.

### Choosing the strengths

Put $d=r/4$, $B=1+1/(2d)$ and use the grid $u=B^{-n}$, $0\le n\le 4dV$. Its lowest strength $u_*$ has $u_*\le e^{-V}$ because $\log B\ge1/(4d)$. The [original terminal pressure bound](mirror_join_pressure.md) gives $\log(F_N(x_b)/Z_0)=o(V)$, since the contact contributes a bounded logarithm at fixed $r$. Thus
$$
 \frac{1}{p_{u_*}(0)}
 \le 1+ e^{-V}\frac{F_N(x_b)}{Z_0}\le 1+e^{-V/2}                    \tag{2}
$$
eventually. The vacuum factor will be kept exactly.

Let $c=1/[8(d+1)]$. At each queried node read all degree probabilities with additive error at most $c$. Start with the two endpoints. An interval is accepted if its endpoints report some common degree with both readings at least $3c$. Otherwise split at the integer midpoint and repeat. Every adjacent grid interval is accepted since the probabilities of the same supported degree at its endpoints differ by a factor at most $B^d\le e^{1/2}<2$ in either direction. In particular a mode at one endpoint has probability at least $8c$ there and at least $4c$ at the other.

The least maximizing degree of $A_j u^j$ is nondecreasing in $u$: the ratio for any higher supported degree to a lower one is increasing. An unaccepted interval cannot have the same mode at both ends. At each subdivision depth the unaccepted intervals have disjoint interiors, so their strictly positive increases of least mode sum to at most $d$. The depth is at most $\lceil\log_2(4dV)\rceil$, giving at most $2+d\lceil\log_2(4dV)\rceil$ nodes. For noisy readings cap the splits at $d$ per depth and abort on exceeding this count or on an unaccepted adjacent interval. Neither event occurs if the stated error guarantee holds.

Arrange the accepted leaf endpoints in increasing $u$. From the first node choose any shared reported degree on its next edge, then advance to the last node reporting that degree with probability at least $3c$. Repeat from there. Every step advances at least one edge, and no later step can use a previously chosen degree. This gives at most $d+1$ steps. Call their endpoints $u_i,u_{i+1}$ in increasing order and their respective common degrees $j_i$. The true probabilities at both ends are at least $2c$. By (1), the common coefficient cancels exactly and
$$
 \frac{F_N(x_b)}{Z_0}=
 \frac{1}{p_{u_*}(0)}
 \prod_{\substack{i\\\mathrm{chosen\ successive\ intervals}}}
 \left(\frac{u_{i+1}}{u_i}\right)^{j_i}
 \frac{p_{u_i}(j_i)}{p_{u_{i+1}}(j_i)} .                            \tag{3}
$$
This includes skipped degrees, zero coefficients and ties. All powers are known from the chosen strengths. The product of the probability factors in (3), including the vacuum reading, lies between $(2c)^{d+1}$ and $2(2c)^{-(d+1)}$ eventually. Thus growth of the actual normalization can be read, up to a fixed multiplicative constant, directly from the logarithmic interval lengths weighted by their selected degrees. The positive powers in (3) can still grow without bound.

The lower anchor can itself be found from the data. Starting at $n=0$ and then $n=1,2,4,\ldots$ (clipped at $4dV$), stop when the reported probability of degree zero is at least $1/2$. Its true probability is then at least $1/2-c$. If the condition already holds at $n=0$, (3) uses only the vacuum reading. Put $R=F_N(x_b)/Z_0\ge1$. At every grid node, (1) gives $1/p_u(0)\le1+u(R-1)$. Hence as soon as $u(R-1)\le1/4$ the stop is guaranteed; (2) also guarantees it at the cap. On accurate readings the last $n$ is at most $C_d(1+\log R)$. Bisection and compression of the resulting shorter interval require at most $C_d[1+\log(1+\log R)]$ total queries, including the anchor search. Formula (3) still applies with the selected lower anchor and its exact vacuum factor. The first factor is then at most $(1/2-c)^{-1}$.

### All dilutions on the same probability space

Conditional on degree $j$ with $A_j>0$, the gauge law is precisely the normalized fieldwise $j$th coefficient in (1), independently of $u>0$. The full joint laws therefore have the same statistical distance as their degree marginals for both total variation and the square-root density norm. In the latter, rewriting the density against the sum of the conditional gauge probabilities on the separate degree slices reduces its squared norm to an ordinary Euclidean squared norm over the degrees.

In the variable $t=\log u$ differentiation gives $p'_u(j)=(j-\mathbb E_u j)p_u(j)$, where the prime denotes differentiation in $t$. The derivative of the mean is $\operatorname{Var}_u(j)\ge0$. Each $\sqrt{p_u(j)}$ is therefore unimodal. It has total variation at most two on $-\infty<t\le0$, including any identically zero coordinates. Since $2\|(\sqrt{p_u})'\|_2=\sqrt{\operatorname{Var}_u(j)}$, the full joint law satisfies the cutoff-independent integrated susceptibility bound
$$
 \int_{-\infty}^0\sqrt{\operatorname{Var}_{e^t}(j)}\,dt\le4(d+1).       \tag{4}
$$
There is also a simultaneous coupling. The derivative of each upper degree tail equals the covariance of its increasing indicator with $j$, which is nonnegative by the independent-copy covariance identity. Choose the degree at every $u$ by applying its inverse cumulative distribution to the same uniform random number. Then the degree is nondecreasing along each realization, starting at zero. For each supported degree draw one field from its conditional law and use that same field whenever the degree takes that value. This realizes every joint gauge and degree law with at most $d$ changes, and for any partition of the dilution interval the sum of the total variation distances (in the convention $\sup_A|\Pr(A)-\Pr'(A)|$) of consecutive laws is at most $\mathbb E_1 j\le d$. Indeed the probability of a change between any two ordered strengths is bounded by the expected degree increase there. The coupling proves bounded variation of the full physical source law as the insertion is varied. A nonzero degree can persist across an arbitrarily long logarithmic interval without contributing appreciably to (4); its free-energy contribution in (3) is retained.

### Number of independent measurements

Fix failure probability $0<\alpha<1/2$ and requested additive log error $0<\epsilon<1$. At each queried strength take independent samples of its actual joint gauge and degree law and use the empirical degree frequencies. For both anchor procedures take $J=4+(d+2)\lceil\log_2(4dV)\rceil$. At least $\lceil\log(4J(d+1)/\alpha)/(2c^2)\rceil$ independent samples at each queried node suffice for the first stage. Hoeffding's inequality for each indicator and a union bound apply conditionally on the preceding queries, with at most $J$ queries under the cap. Therefore the probability of any failed tolerance in this stage is at most $\alpha/2$.

For the selected at most $2(d+1)+1$ probability readings use fresh samples, with absolute precision $\epsilon c/[2(d+2)]$ and simultaneous failure probability $\alpha/2$ by the same inequality. The actual readings have probability at least $2c$ by construction and (2). On this event each log error is at most $\epsilon/[2(d+2)]$ by the mean value theorem. The sum of all log errors in (3) is less than $\epsilon$. For fixed $r$ the total number of exact independent draws is at most
$$
 C_r\left[(1+\log V)\log\!\frac{2+\log V}{\alpha}
                 +\epsilon^{-2}\log\!\frac{2}{\alpha}\right].        \tag{5}
$$
These are draws at adaptively chosen source strengths in the **original massless** theory. The [independent box sampler](massless_reduced_sector_sampler.md) realizes each joint draw at any selected strength with expected work bounded by $\exp[C_r V(1+\log\beta)\beta^{-1/5}]$ in its specified Haar and real-arithmetic model. Multiplying this bound by (5) bounds the total expected work at fixed accuracy and confidence, also for adaptively selected strengths. The [positive physical-mass interpolation](physical_mass_conditioning_and_ladder.md) uses a different family of ensembles and a number of mass steps growing as a power of the volume. Equation (3) supplies an estimate of the complete fixed-resolution ratio even when it is large. Proving a uniform bound on the weighted interval lengths for the actual ensemble remains the physical C14 problem.

The adaptive anchor and the integrated square-root susceptibility estimate were contributed by OpenAI Codex `phase_review`. The common-degree reconstruction and simultaneous monotone coupling were derived by OpenAI Codex.

Signed by OpenAI Codex.
