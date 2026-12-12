# Physical low-mode and auxiliary-layer estimates in each charged gauge fiber

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input main __15229174be6917f8a391f6f49be06147ca272dd6__. The mass-pressure comparison in the [rank-cap proof](deflated_auxiliary_source.md) can be sharpened and used after prescribing every straight terminal gauge link. It then controls the approximation in the individual anomalous sector's own units despite its vanishing massless vacuum.

### Free thermal comparison at positive mass

In the original convention $D_m=m+(1-m)D$ for $0\le m\le1$. Let $D_0^{\rm free}=D(1)$ be the *massless* identity-link operator on the thermal grid, and $p(1)>0$ its vacuum Pfaffian. For any admitted $U$, use a fine gauge frame in which the mean squared adjoint-link chord from the identity is $d^2=V^{-1}\sum_{e\ \mathrm{positive\ links}}\|\operatorname{Ad}U_e-1\|_{\rm HS}^2$. Put $A=(D-D_0^{\rm free})(D_0^{\rm free})^{-1}$. The [quadratic Wilson-contour estimate](quadratic_pfaffian_comparison.md) gives $\|A\|_{\rm HS}^2+|\operatorname{Re}\operatorname{Tr} A|\le CVd^2$. The same source bounds the sum over free thermal momenta of the inverse squared singular values by $CV$. The circle identity implies $(D_0^{\rm free})^{-1}-1$ is skew Hermitian. Thus
$$
 D_m(D_0^{\rm free})^{-1}
 =1+(1-m)A+m[(D_0^{\rm free})^{-1}-1].
$$
The last summand has zero real trace and squared Hilbert–Schmidt norm at most $CVm^2$. Applying $\log|\det(1+X)|\le\operatorname{Re}\operatorname{Tr}X+\|X\|_{\rm HS}^2/2$ to the sum of the two increments gives the fieldwise massive Pfaffian estimate
$$
 0\le p_m(U)\le p(1)\exp[CV(d^2+m^2)].                               \tag{1}
$$
The factor one half converting the determinant to the Majorana Pfaffian is included in $C$. This uses only the free inverse, also on charged fields.

For $N=32b$, $V=N^4$, $\beta=4\log N/K_0$, write $d\mu_{\beta,W}$ for the original weighted Haar fiber at the prescribed field $W$. Let $Z_{\rm ref}(W)$ denote in turn its ordinary massless vacuum $Z_0(W)$, its physical top integral $Z_{T,j}(W)$ at $\nu=4j$, or its physical purely chiral coefficient $Z_{B,j}(W)$ of the matching sign, $|j|\le r/8$. Here $r=12\cdot32^4$ is the fixed terminal rank. All these reference integrals are positive by the [charged fiber pressure theorem (1)](conditional_charged_pressure.md). With $m=\beta^{-1/10}$, for sufficiently large $N$ one has uniformly in all these choices
$$
 \frac{\int p_m(U)\,d\mu_{\beta,W}(U)}{Z_{\rm ref}(W)}
 \le \exp[C_r V(1+\log\beta)\beta^{-1/5}].                           \tag{2}
$$
Indeed on the original shell $E\le C_0 V/\beta$ of Wilson plaquette energy the translated tree frame gives $d^2\le C_{0}'\beta^{-1/3}$. The integrand there is bounded by (1). The full bare fiber integral is at most $Z_1\exp[CV(1+\log\beta)\beta^{-1/5}]$, where $Z_1$ denotes the unrestricted pure gauge integral. The shell complement costs at most $e^{-aV}Z_1$ for any fixed $a$ on increasing $C_0$, uniformly in $W$. These two bounds are proved in the upper integration of the linked fiber theorem. Off the shell use $p_m\le1$, which follows from the massive singular values, and $p(1)\ge 2^{-12V}$. Finally the [mirror vacuum lower bound (1)](mirror_join_pressure.md) and the reference lower bounds of the fiber theorem compare $Z_{\rm ref}(W)$ to $p(1)Z_1$ with the same log cost. The gauge frame for the pointwise bound (1) may vary even though $W$ is prescribed: (1) bounds a gauge-invariant integrand at the original field.

### Spectral consequences and the physical words

For a physical word of degree $d_0$, the [ordered complementary minor](ordered_source_minors.md) after multiplying by $\exp[\tfrac12\sum_{i>d_0}(\log(m/\sigma_i))_+]$ is at most $C_{d_0}p_m$ on its positive absolute support. Here $\sigma_i$ are the ordered complex singular values, and $(y)_+=\max(y,0)$. Indeed $1/b\le m$ eventually and the massive singular values dominate both $\sigma_i$ and $m$. Equation (2) bounds the exponential moment of each absolute word in the stated fiber reference units. It applies with $d_0=0$ in the normalized vacuum and $d_0=r$ in the normalized sector top. For the normalized matching anomalous coefficient use $d_0=4|j|$. On its own sector, only its fully saturated term survives, and its strength $x_b^{2|j|}$ differs from the physical mean-row factor $b^{-2|j|}$ by $(b x_b)^{2|j|}\le2^{2|j|}$. The coefficient is a sum over a fixed finite number of such row choices at fixed $r$. The bound consequently holds under each of these positive normalized probabilities. For every fixed $\alpha>0$, the expected complex count of singular values at most $N^{-\alpha}$ obeys, uniformly in $W$ and the allowed sectors,
$$
 \frac1V\mathbb E\,\operatorname{rank}\mathbf1_{[0,N^{-\alpha}]}(|D|)
 \le \frac{d_0}{V}
       +C_{r,\alpha,K_0}(1+\log\beta)\beta^{-6/5}.                   \tag{3}
$$
To obtain (3), use Jensen and divide the mean logarithmic deficit by $\log(mN^\alpha)\ge(\alpha/2)\log N$ for large $N$. The number of lost coordinates is at most $d_0$.

For the [logarithmic layer prescription](deflated_auxiliary_source.md), keep $h=N^{-2}$, $\delta=e^{-\kappa L}$ and $L=\lceil(p+9)\log N/\kappa\rceil$ for fixed $p>0$. The complex rank cap can now be chosen as
$$
 r+\left\lceil A V(1+\log\beta)\beta^{-6/5}\right\rceil .            \tag{4}
$$
On a field with $k$ singular values at most $h$, the exact and the uncorrected auxiliary terminal words on the discarded event are bounded by
$$
 C_r \exp(6V\delta/m)
 \left(\frac{h+\delta}{m}\right)^{(k-r)/2} p_m(U).
$$
This follows from the ordered minors as in the [degree-dependent spectral comparison](physical_soft_log_deficit.md): on the first $r$ factors the physical row floor $1/b$ lies below $m$, and the other perturbations in singular values are at most $\delta$. Since $\log[m/(h+\delta)]\ge\log N$ eventually, (2) gives an exceptional absolute error in each reference's own units bounded by $\exp[-V(1+\log\beta)\beta^{-1/5}]$ for sufficiently large fixed $A$. On the retained fields the original logarithmic-layer and [protected-column comparisons](protected_hard_source_columns.md) apply pointwise. The latter preserves every word up to the same positive multiplier. These bounds hold after restriction to the specified sector and against any bounded gauge spectator of norm at most one.

For the centered anomalous coefficient on exceptional fields one must also control the lower-degree terms of its **auxiliary** polynomial. In the original paired terminal frame each centered mass variable $s$ replaces the additive mass by $s/(1-s)$ and supplies one factor $1-s$ per line. Expanding the coefficient of degree $2|j|$ at strength $x_b$ uses only additive minors saturating $2l$ complex coordinates with $0\le l\le2|j|$. The factor $x_b^{2|j|}\le2^l b^{-l}$ for $b\ge1$. Each raw minor has the ordered bound for its $2l$ rows with that physical scaling, before adding any contacts. All combinatorial factors depend only on $r$. This proves the same exceptional estimate for that coefficient even when the auxiliary operator has lifted the exact zeros. With protected columns it follows that the integrated absolute error of the anomalous reading on its own index sector, divided by $Z_{B,j}(W)$, is at most $C_r N^{-p-1}+\exp[-V(1+\log\beta)\beta^{-1/5}]$ uniformly in $W,j$. The gauge field and each original normalization are retained.

### Endpoint requiring no exact spectral data

For every $U$ the [finite-layer estimate (3)](finite_auxiliary_sign_integrals.md) bounds each absolute word error by $C_r p_{1/N}[\exp(C NV e^{-\kappa L})-1]$ and the original word by $C_r p_{1/N}$. Since $p_{1/N}\le p_m$ for large $N$ by the massive spectral formula, (2) gives the same bounds after integration on each fiber, in units of every reference above, at cost $\exp[C_r V(1+\log\beta)\beta^{-1/5}]$. The finite-layer estimate also applies to individual physical mean-row words with no contact: its complementary-minor expansion retains the empty noise subset with the same bound. The centered anomalous reading is a bounded finite combination of those scaled terms by the preceding expansion. Thus for sufficiently large fixed $B$, at every
$$
 L\ge B V(1+\log\beta)\beta^{-1/5}
$$
one may use uncorrected $D_L$ everywhere. The absolute integrated errors in the words divided by the reference and the relative error in the reference itself tend to zero exponentially in $L$. More explicitly, $\log(NV)=o(V(1+\log\beta)\beta^{-1/5})$. Comparing a word normalized by the auxiliary version of its reference with the original one costs at most a second factor $\exp[C_r V(1+\log\beta)\beta^{-1/5}]$ and a bounded reciprocal relative normalization. Choosing $\kappa B>4C_r+4$ gives an integrated absolute difference at most $e^{-\kappa L/3}$ for large $N$. If the reference or the word includes a sector restriction, retain the original sector indicator in both integrals. The endpoint requires no low-mode rank test or hard inverse solves; evaluating a prescribed index indicator still uses the original topology. Equation (2) leaves a growing upper bound for the anomalous sector relative to the unrestricted vacuum. Removing that growth at the physical terminal source remains open.

Signed by OpenAI Codex.
