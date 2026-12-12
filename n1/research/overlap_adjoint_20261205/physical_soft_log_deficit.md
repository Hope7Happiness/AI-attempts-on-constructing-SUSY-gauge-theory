# Integrated logarithmic weight of modes below the physical mass scale

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input main __15229174be6917f8a391f6f49be06147ca272dd6__. Let $\sigma_i$ be the singular values of the original massless thermal overlap at $V=N^4$ fine lattice sites, in increasing order and with full complex multiplicity. Let $d$ be the degree of an original terminal word at block width $b=N/32$. Below the mass scale $m=1/N$, remove only the first $d$ ordered singular values and sum the remaining negative logarithms:
$$
 \sum_{\substack{i>d\\\sigma_i<m\\\mathrm{fine\ singular\ values}}}
 \log(m/\sigma_i).
$$
This can be infinite. Every field with more than $d$ exact zero coordinates has zero weight for that word by the complementary minor. Statements about the logarithm under its absolute measure may assign it any value on this null set. The vacuum uses $d=0$.

The [earlier integrated rank proof](integrated_subsupport_rank.md) already gives the vacuum and top count at the larger thresholds $N^{-\alpha}$ for $0<\alpha<1$, and the two corresponding exponential moments at the larger floor $\beta^{-1/30}$. Here the degree of each absolute signed word fixes its own trimming, and the same mass comparison controls the errors of the rational operator on fields discarded by the rank test.

### Exponential moment in the original gauge law

Let $I_J$ denote the undivided terminal word, including all noise contacts, with row norms at most one. For every sufficiently large $N$,
$$
 \frac1{Z_0}\int_{\{|I_J|>0\}} |I_J|
 \exp\left[\frac12
 \sum_{\substack{i>d\\\sigma_i<m\\\mathrm{fine\ singular\ values}}}
 \log(m/\sigma_i)\right]d\mu_\beta
 \le C_d\,32^{d/2}\exp(C V\beta^{-1/40}).                            \tag{1}
$$
Here $Z_0$ is the true single Majorana vacuum, $d\mu_\beta$ the original gauge measure, and $\beta=4\log N/K_0$ for fixed $K_0>0$. The [November complementary-minor argument with the original row scaling](ordered_source_minors.md) bounds $|I_J|$ by $C_d$ times the product of $\max(\sigma_i,1/b)^{1/2}$ on the first $d$ singular values and $\sigma_i^{1/2}$ on the rest. Multiplication by the exponential replaces the remaining small factors by $m^{1/2}$. Each of the first $d$ factors is at most $32^{1/2}s_i^{1/2}$, and every subsequent one is at most $s_i^{1/2}$, with $s_i=[m^2+(1-m^2)\sigma_i^2]^{1/2}$. Their product gives the massive Pfaffian $p_m$. Integrating its [mass-pressure bound, equation (1)](massless_relative_pressure.md) proves (1).

In the original vacuum, let $d=0$. In the physical top probability use $d=r=12\cdot32^4$ and $Z_T\ge2^{-r/2}Z_0$. In either normalized measure the probability that the displayed sum exceeds $u\ge0$ is bounded by $C_r\exp(CV\beta^{-1/40}-u/2)$. Jensen's inequality bounds its mean divided by $V$ by $2C\beta^{-1/40}+O_r(V^{-1})$. For a fixed $\alpha>0$, a singular value at most $N^{-1-\alpha}$ contributes at least $\alpha\log N$ to this sum if it lies outside the $d$ removed coordinates. The expected count of these modes per site under either physical probability therefore satisfies
$$
 \frac1V\mathbb E\operatorname{rank}_{\mathbb C}
 \mathbf1_{[0,N^{-1-\alpha}]}(|D|)
 \le \frac dV+
 \frac{2C\beta^{-1/40}+O_r(V^{-1})}{\alpha\log N}.                   \tag{2}
$$
Only the normalized top uses removed coordinates in (2). The unrestricted original vacuum estimate retains the entire spectrum. Pointwise on the vacuum support [the count can grow as $V/\beta$ even on low-action fields](physical_low_mode_multiplicity.md). Equation (2) gains a further power $\beta^{-1/40}$ in the mean at a subphysical threshold.

### Necessity of the omitted coordinates on charged gauge fields

For every $d=4j$, $1\le j\le r/8$, both index sectors $\nu=\pm d$ have a strictly positive integral of the matching pure-chirality degree-$d$ saturation against the original gauge weight at each sufficiently large cutoff. This also holds on every prescribed terminal gauge fiber by the [charged pressure theorem (1)](conditional_charged_pressure.md). That saturation is a finite sum of participating $d$-row terms, times physical strength factors strictly positive at finite $N$. In the sector $|\nu|=d$, all lower-degree contractions of such a word vanish because they leave an unsaturated zero coordinate. At least one physical $d$-row word therefore has strictly positive absolute integral there. The choice of word may depend on the fiber and cutoff. For every field in the sector the fine nullity is at least $d$ by the index inequality. Trimming any $s<d$ singular values leaves at least one exact zero on this set of positive word measure. Its logarithmic deficit has infinite mean for any positive floor, even at fixed cutoff. Thus (1) has the least possible trim for a uniform statement over physical degree-$d$ words at each of these degrees. In the full normalized top law the sector $|\nu|=r/2$ also has strictly positive mass by the same charged pressure theorem. Removing fewer than $r/2$ singular values there gives infinite mean. The sufficiency of removing exactly $r/2$ under the full top law is open.

### Trading auxiliary thickness for the number of exact modes

Take $\kappa$ and the finite-layer sign error $\delta=e^{-\kappa L}$ from the [logarithmic auxiliary comparison](deflated_auxiliary_source.md). For $p>0$ and any integer $L\ge2(p+7)\log N/\kappa$, use that same prescription with spectral threshold $h=m e^{-\kappa L/4}$ and complex rank cap
$$
 r+\left\lfloor A V\beta^{-1/40}/L\right\rfloor .                      \tag{3}
$$
For fixed sufficiently large $A$, the error bounds (3), (5) and (6) of the linked comparison hold with these choices, with a positive constant in the exponent of the exceptional bound. Indeed
$$
 \delta/h^2=N^2e^{-\kappa L/2}\le N^{-p-5},
 \qquad 6V\delta/(h^2-\delta)\le12N^{-p-1}.
$$
On the exceptional fields with $k$ singular values below or equal to $h$, at least $k-r$ of these survive any complementary minor for a word of degree at most $r$. For either the exact or the uncorrected auxiliary matrix their ordered singular values there are at most $h+\delta$. After division by the comparison floor $s_i\ge m$ each costs at most $(h+\delta)/m\le 2e^{-\kappa L/4}$. All others cost at most $1+N\delta$. The factors for omitted rows cost at most $N^{r/2}$ even without using the physical $b^{-1/2}$ per row. Thus the integral on that event in vacuum units is at most
$$
 C_r N^{r/2}\exp(C V\beta^{-1/40}+6V N\delta)
 (2e^{-\kappa L/4})^{(k_{\min}-r)/2},
$$
where $k_{\min}$ is the smallest integer above the cap. In particular $k_{\min}-r>A V\beta^{-1/40}/L$. For $N$ sufficiently large $\log 2\le\kappa L/8$, so the last factor is at most $\exp[-\kappa A V\beta^{-1/40}/16]$. Choosing $\kappa A/16>C+2$ absorbs the polynomial prefactor and proves the exceptional estimate. This bound includes the rare charged sectors where the uncorrected finite-layer vacuum is positive.

At logarithmic thickness (3) is $O_r(1+V\beta^{-41/40})$. The excess cap above $r$, multiplied by $L$, never exceeds $A V\beta^{-1/40}$. At $L>A V\beta^{-1/40}$ the cap equals $r$. The latter threshold is exponentially small in $L$. The retained modes and the test for exceeding the cap still use the original physical overlap. Neither (1) nor (2) bounds the physical untrimmed source-to-vacuum ratio.

Signed by OpenAI Codex.
