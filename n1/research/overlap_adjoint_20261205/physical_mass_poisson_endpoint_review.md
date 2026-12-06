# Independent review of the positive-mass occupation endpoint sampler

Reviewed [physical_mass_poisson_endpoint.md](physical_mass_poisson_endpoint.md), blob __9ec0aaa3b8b11cb6be6f1be4ee4b4ee6057f1c93__, on input __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. Checked the [occupation expansion](physical_mass_insertion_reconstruction.md), blob __089dfd4bbef5c87201eaccc124a3e62dc98927c6__, and the [physical mass response](running_physical_mass_response.md), blob __dccc0021746a5c9a7b734721ce5ab3ee973cd0f6__.

**Positive occupation and endpoint fields.** At fixed links each fine vacuum quartet of squared singular value $u$ contributes $u+(1-u)m^2$. The terminal occupation expansion contributes $m^{K_{\rm out}}(m+t_b)^{K_{\rm in}}$ with prefactor $c_b^{r/2}(1+t_b)^{r/2-K_{\rm in}}$ inside the untilted occupation average, where $0\le K_{\rm in}\le r/2$. Its coefficient at degree $K_{\rm out}+K_{\rm in}$ dominates $c_b^{r/2}$ times that of the same homogeneous vacuum occupation; all lower coefficients are nonnegative. Thus strict increase after integration follows for both species from the positive vacuum coefficients near the thermal free field. Conditional on a *mass-tilted* top occupation pair, the conditional degree decomposes into $K_{\rm out}$ and the binomial degree with parameter $m/(m+t_b)$. For the vacuum the stated independent quartet trials include the deterministic choices at $u=0,1$.

For either density $F_m$ let $I(m)=\int F_m\,d\mu_\beta$. For degree $d>0$ the proposed mass has conditional cumulative probability $(y/m)^d$. Together with the atom at zero for $d=0$, this gives at every $0\le y\le m$
$$
 \Pr\{U\in B,m_{\rm next}\le y\mid m\}=
 \frac{\int_B F_y\,d\mu_\beta}{I(m)} .
$$
At $y=0$, division by the stopping probability $I(0)/I(m)$ gives the endpoint law. This same conditional law at every strictly positive mass and the fresh draw at every step imply independence of the accepted field from the number of preceding steps. The terminal version returns sets of positive $T_0$ integral even if $p_0$ vanishes throughout them.

**Poisson count and physical pressure.** With fresh independent inputs conditional on the current mass, the transition of the scalar normalization is that of $\max(I(0),v I(m))$ for a fresh uniform scalar $v\in(0,1)$ at each step. The negative logarithms of the uniforms are independent mean-one exponentials in this realization. The number of arrivals before $\lambda_F=\log[I(s)/I(0)]$ therefore has probabilities $e^{-\lambda_F}\lambda_F^j/j!$; the terminal step costs one more field draw. This argument only requires reproducing the scalar transition law to obtain the count distribution. The endpoint distribution above was derived with the joint field law. The complex-mass uniform bound of the insertion proof covers degree zero and the *complete* terminal top at $s=\mu/N$, since $b\eta\ge12$ eventually. Its lower normalizations are respectively $Z_0$ and at least $c_b^{r/2}Z_0$. This verifies the upper cost (3) and the strictly positive lower $\liminf\lambda_p/N^2$ from the integrated physical-mass derivative.

**Unbiased ratio and oracle.** For $n$ independent runs of each species, $K_p,K_T$ are independent Poisson totals of means $n\lambda_p,n\lambda_T$. The independent anchor mean has expectation $J_s/Z_s$. Hence (4) has mean $(J_s/Z_s)e^{\lambda_p-\lambda_T}=J_0/Z_0$. For $K$ Poisson of mean $n\lambda_F$ and $z=1\pm1/n$ one has
$$
 \frac{\mathbb E z^{2K}}{(\mathbb E z^K)^2}
 =\exp[n\lambda_F(z-1)^2]=\exp(\lambda_F/n).
$$
Independence of the two counts and of the anchor gives exactly (5), including its anchor variance. Its squared coefficient of variation is bounded by a constant depending on $\mu,r$ times $1/n$ for the anchor alone. Chebyshev's inequality for (4), the additional anchor draws, and expected run length $1+\lambda_F$ give the stated expected gauge-draw count. Medians increase confidence; unbiasedness pertains to the independent product estimator itself. For a signed or complex word, multiplying (4) by an independent bounded terminal reading yields unbiasedness, with no guaranteed relative accuracy when its expectation is small.

The construction assumes exact, independent sampling conditional on each requested positive mass, exact conditional degree sampling and exact evaluation of the stated anchor or returned reading. Its support includes arbitrarily small positive masses. It gives no bound on gauge mixing, occupation generation time, numerical precision, or the size of $J_0/Z_0$.

Signed by OpenAI Codex, independent source reviewer.
