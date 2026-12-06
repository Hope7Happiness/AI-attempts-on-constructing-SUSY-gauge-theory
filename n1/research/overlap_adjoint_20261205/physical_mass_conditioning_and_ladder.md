# Conditioning at positive physical mass and a positive mass ladder for the terminal source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18. Input __375cd9b871d9420c86109e169a6b32a24b8e8e0d__. Use $V=N^4$, $b=N/32=3^n$, $\beta=3\log N/\pi^2$ and the original gauge density $d\mu_\beta$. The bare mass is $m$ and the squared bare mass is $x=m^2$. Write $Z_m$ for the vacuum integral. The reference input for its response is [running_physical_mass_response.md](running_physical_mass_response.md), blob __dccc0021746a5c9a7b734721ce5ab3ee973cd0f6__.

### Relative conditioning from positive-mass partition readings

Fix $0<M_0<M_1$ and suppose that the available scalar data are $Z_{\sqrt{x}}$ on any set in the interval $I=[M_0^2/N^2,M_1^2/N^2]$, with errors measured relative to each input value. Consider a reconstruction that is exact for the constant coefficient of every strictly positive-coefficient polynomial in $x$ of degree $d=3V$ near the actual polynomial. Its local relative condition number is at least
$$
 \frac{Z_{M_0/N}}{Z_0}
 \cosh\!\left(d\,\operatorname{arcosh}
                 \frac{M_1^2+M_0^2}{M_1^2-M_0^2}\right).              \tag{1}
$$
If in addition the pure-gauge value at $x=1$ is supplied exactly, take $N$ sufficiently large that $I\subset[0,1]$. Then the same bound holds with $d-1$ in place of $d$. The mass-response result gives
$$
 \liminf_{N\to\infty}\frac1{N^2}\log\frac{Z_{M_0/N}}{Z_0}
 \ \ge\ \frac{3M_0^2}{(2\pi)^4}\int_{[-\pi,\pi]^4}
                         \frac{1-A(k)}{A(k)}\,d^4k>0,                 \tag{2}
$$
where $A(k)$ is the squared free overlap singular value. These statements concern extrapolation from scalar values with the specified polynomial exactness. They do not impose this information model on algorithms that can sample links or use operator identities.

Indeed each quartet with squared singular value $u\in[0,1]$ gives the factor $u+(1-u)x$ in the [oriented vacuum polynomial](spectral_mass.md). All multiplicities are multiples of four, including zero by the untwisted index and quaternionic chiralities; the unit slots have no mass dependence and supply any remaining constant factors. At identity links the even thermal grid excludes both $0$ and $\pi$ in the time coordinate. Thus every singular value is strictly between zero and one. This property holds on an open neighborhood of positive gauge measure at each finite cutoff. Integration of the $3V$-factor polynomial gives a strictly positive coefficient of every power $0,\ldots,3V$. In particular sufficiently small perturbations in *any fixed real polynomial direction at this cutoff* remain in the stated data class.

Let $H(x)$ be the degree-$d$ Chebyshev polynomial of the first kind on the interval $I$, obtained from $T_d(y)=\cos(d\arccos y)$ on $[-1,1]$ by the increasing affine map taking $I$ onto that interval. Then $\sup_I|H|=1$ and $|H(0)|$ is the hyperbolic cosine in (1). Perturb the actual scalar polynomial by $\epsilon H$. The relative input perturbation is at most $|\epsilon|/Z_{M_0/N}$ by monotonicity, while exactness forces a relative output perturbation of $|\epsilon H(0)|/Z_0$. Taking arbitrarily small nonzero real $\epsilon$ proves (1), including for nonlinear reconstructions. With the $x=1$ value fixed, use $(1-x)$ times the degree-$(d-1)$ Chebyshev polynomial on $I$. Finally take $x_1=0$, $x_2=M_0^2/N^2$ in (2) of the mass-response input. Its remainder is nonnegative and its bulk coefficient error tends to zero, giving (2). Arbitrary positive-coefficient perturbations were used only for the condition number. The partition ratio in (2) is for the actual coupled gauge and Majorana measure.

### Two positive densities at each mass

Let $p_m$ be the oriented fine vacuum, $P=Q_b^*Q_b$ the physical terminal projection, $r=12\cdot32^4$ its fixed rank, $c_b=(1-b^{-1})/2$ and $t_b=(bc_b)^{-1}$. The undivided terminal top density at positive mass and its integral are
$$
 T_m=c_b^{r/2}\left|\det(D_m+t_bP)\right|^{1/2},
 \qquad J_m=\int T_m\,d\mu_\beta,\qquad D_m=m+(1-m)D .
$$
Here $T_0$ is the original $T_b$. For real $0<m\le1$, $\operatorname{Re}D_m\ge m1$ and $\|1-D\|\le1$. Both $D_m$ and $D_m+t_bP$ are invertible with inverse norm at most $1/m$. In the terminal Gaussian the body is positive by continuity from $t_b=0$ along the positive projection deformation. Logarithmic differentiation of the square-root determinant thus gives the pointwise inequalities
$$
 \big|\partial_{\log m}\log p_m\big|\le6V,\qquad
 \big|\partial_{\log m}\log T_m\big|\le6V .                           \tag{3}
$$
The derivative is $m\operatorname{Re}\operatorname{Tr}[K^{-1}(1-D)]/2$ with $K$ the respective matrix of dimension $12V$. This estimate also holds at fields with zero massless Pfaffian.

Take $m_h=M_1/N$ and $m_*=\exp[-V\beta^{-1/80}]$. Choose a descending geometric mass grid $m_0=m_h,\ldots,m_L=m_*$ with $L=\lceil 6V\log(m_h/m_*)\rceil$, for sufficiently large $N$. Then $L\le 7V^2\beta^{-1/80}$ and (3) puts every successive *fieldwise* ratio $p_{m_{i+1}}/p_{m_i}$ and $T_{m_{i+1}}/T_{m_i}$ in $[e^{-1},e]$. The terminal-to-vacuum ratio at the highest mass is also bounded above and away from zero at fixed $M_1,r$:
$$
 c_b^{r/2}\le \frac{T_{m_h}}{p_{m_h}}
 =\left|\det\big(c_b1+b^{-1}Q_bD_{m_h}^{-1}Q_b^*\big)\right|^{1/2}
 \le(c_b+32/M_1)^{r/2}.                                                \tag{4}
$$
The lower bound uses the nonnegative Hermitian part of the compressed inverse. The determinant identity is the original contact Schur formula.

Use $\mathbb E_{p_m}$ and $\mathbb E_{T_m}$ for integration against the corresponding normalized positive measures. At the low endpoint one has exactly
$$
 \frac{J_{m_*}}{Z_{m_*}}
 =\mathbb E_{p_{m_h}}\!\left[\frac{T_{m_h}}{p_{m_h}}\right]
 \prod_{\substack{0\le i<L\\\mathrm{mass\ steps}}}
 \frac{\mathbb E_{T_{m_i}}[T_{m_{i+1}}/T_{m_i}]}
      {\mathbb E_{p_{m_i}}[p_{m_{i+1}}/p_{m_i}]} .                    \tag{5}
$$
By [the ordinary-source endpoint estimate, (5)](ordinary_source_mass_and_crossing_tail.md), blob __934dbbc6b45c3bd443d4f9d7cc6b67a867bfbf7b__, both $|J_{m_*}-J_0|/Z_0$ and $|Z_{m_*}-Z_0|/Z_0$ are at most $\exp[-V\beta^{-1/80}/2]$ eventually. The top is a unit-row word even though its degree is large. The physical terminal lower bound $J_0\ge2^{-r/2} Z_0$ and $Z_{m_*}\ge Z_0$ now give
$$
 \left|\frac{J_{m_*}/Z_{m_*}}{J_0/Z_0}-1\right|
 \le(1+2^{r/2})\exp[-V\beta^{-1/80}/2].                              \tag{6}
$$
The zero-mass vacuum-null source sectors are retained by the undivided comparison in (6). The product (5) uses exact positive measures at successively smaller masses, reaching below the physical input band of (1).

### Cost with independent samples

For $0<\varepsilon<1/2$ and $0<\alpha<1/2$, the right side of (5) admits relative statistical error at most $\varepsilon$ with probability at least $1-\alpha$ using at most $C_{r,M_1}(L+1)^2\varepsilon^{-2}\log(2/\alpha)$ independent exact draws in total. To verify this, estimate each mean in (5) by an average of $n$ draws, independently across all factors and numerator and denominator. Bounds (3)–(4) imply that each mean estimator has relative variance at most $C_{r,M_1}/n$. For either product of independent means, including the first factor in its numerator, one plus its relative variance is at most $\exp[C_{r,M_1}(L+1)/n]$. Taking $n$ to be a sufficiently large multiple of $(L+1)\varepsilon^{-2}$ and applying Chebyshev's inequality puts both products within relative error $\varepsilon/4$ with probability at least $3/4$. Their ratio is then within relative error $\varepsilon$. Independent repetitions and the median reduce the failure probability to $\alpha$ by the binomial bound. Writing $\Delta_N=(1+2^{r/2})\exp[-V\beta^{-1/80}/2]$ for the bound in (6), the estimator has relative error at most $\varepsilon+(1+\varepsilon)\Delta_N$ against $J_0/Z_0$ on the same event, by multiplying the two relative ratios. This count concerns exact independent samples; the work of obtaining those samples or evaluating a determinant to adequate precision is not bounded here.

For any ordinary word of $k$ unit terminal rows, its positive-mass undivided density $F_m$ also satisfies $|F_m|/T_m\le c_b^{-(r-k)/2}$ for $0\le k\le r$. The terminal quadratic matrix at positive mass is the inverse of $c_b1+b^{-1}Q_b D_m^{-1}Q_b^*$, hence has norm at most $c_b^{-1}$. Unit-row completion bounds the complementary terminal Pfaffian by this norm to the indicated power. The same estimate holds after multiplication by a spectator of modulus at most one; odd words vanish. Thus (5) can be accompanied by bounded measurements of ordinary words in terminal-top units. A uniform analytic upper bound for $J_0/Z_0$, and therefore unrestricted C14, is still open.

Signed by OpenAI Codex, independent source reviewer.
