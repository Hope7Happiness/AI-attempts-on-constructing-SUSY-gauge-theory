# A common hard-quartet factor in the original charged and neutral normalizations

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `894e293f95e0241d385de13b1524f3b07a64d286`. Use the thermal family $N=32\cdot3^j$, $V=N^4$, $\beta=3\log N/\pi^2$. Choose the original positive bare mass $m=w/N^2$, with $1\le w\le\beta^{1/36}$. At a field drawn from the original massive gauge law $\mathbb P_m$, mark each [spectral quartet](spectral_mass.md) independently with probability
$$
 \frac{m^2(1-u)}{u+m^2(1-u)},
$$
where $u$ is its squared massless singular value. Thus every exact zero quartet is marked. Use $q=\operatorname{index}(D)/4$. For fixed $k$ in the range of the [sector lower bound](full_chiral_saturation.md), let $\mathcal E_k$ require $q=k$ and exactly $|k|$ marked quartets with $\sqrt u<\beta^{-4/9}$. For $k=0$ this requires zero such marks. Marks above the threshold remain unrestricted.

Let $R_k$ be the original reduced Pfaffian integral on $q=k$ with exactly $4|k|$ complex zero modes, so $R_0=Z_0$. With a common positive-mass sea for both probabilities, at every sufficiently large cutoff
$$
 \left|\log\left(\frac{\mathbb P_m(\mathcal E_k)}
 {m^{2|k|}\mathbb P_m(\mathcal E_0)}\frac{Z_0}{R_k}\right)\right|
 \le C_k w^2\beta^{-1/9}.                                             \tag{1}
$$
In particular $m=\beta^{1/36}/N^2$ gives log error at most $C_k\beta^{-1/18}$. On $\mathcal E_k$ the conditional gauge law differs in total variation by at most $C_k w^2\beta^{-1/9}$ from the full reduced law normalized by $R_k$. Thus a bounded local two-bilinear profile divided by its unit-profile value at the *same field* may be measured conditionally for $|k|=1$. Multiplying by $2R_k/Z_0$ restores the [undivided mixed derivative](chiral_bilinear_separation_law.md). Equation (1) controls its scale by positive-mass measurements; a cutoff-uniform upper bound for the odds themselves remains open.

### Hard spectrum on the original Wilson shell

The positive-mass product on a quartet is $u+m^2(1-u)$. Write $H_m$ for the product of $1+m^2(u^{-1}-1)$ over $\sqrt u\ge h=\beta^{-4/9}$. Define the positive free-grid mean
$$
 \alpha_N=\frac{1}{4V}\sum_{\substack{i\\\mathrm{free\ thermal\ singular\ slots}}}
             (\sigma_i(1)^{-2}-1).
$$
It tends to $3\int (A(p)^{-1}-1)d^4p/(2\pi)^4>0$ for the free squared symbol $A$ on the Brillouin zone, by the [free four-dimensional count](running_physical_mass_response.md). On $E=S_W/4\le C_0V/\beta$ the following bound holds simultaneously for all fields and masses in the stated range:
$$
                   |\log H_m-w^2\alpha_N|\le C w^2\beta^{-1/9}.      \tag{2}
$$

Indeed the [squared sorted distance](running_overlap_spectral_density.md) of the interacting and free lists, averaged over the $12V$ complex slots, is at most $C\beta^{-1/3}$. Their normalized counts below $t$ are at most $C(t^4+\beta^{-1}+N^{-4})$ by the [plaquette count](plaquette_low_mode_count.md). For $\eta=\beta^{-1/18}$ the slot mean of $\max(\sigma,\eta)^{-6}$ is at most $C\eta^{-2}$ in both lists: integrate the normalized count against $6t^{-7}$ from $\eta$ to one. The difference of $\max(\sigma,\eta)^{-2}$ on two slots $s,t$ is at most $2|s-t|(\max(s,\eta)^{-3}+\max(t,\eta)^{-3})$. The difference in the two capped means is therefore at most $C\beta^{-1/6}\eta^{-1}$. Replacing the interacting cap by $(s^{-2}-1)\mathbf1_{s\ge h}$, with the same subtraction of one in the cap, costs at most
$$
 C\left(\eta^2+(\beta^{-1}+N^{-4})h^{-2}\right).
$$
For slots below $\eta$ this follows by integrating $2t^{-3}$ times the count between $h$ and $\eta$ and retaining the endpoint term $\eta^{-2}\Pr(s\le\eta)$. On the free grid the uncapped mean below $\eta$ costs at most $C\eta^2$ by the free $Ct^4$ count above the gap $c/N$. These bounds are all at most $C\beta^{-1/9}$. Multiplying the normalized trace by $3V m^2=3w^2$ gives the hard linear term in (2). Its largest summand is at most $m^2 h^{-2}$; $0\le y-\log(1+y)\le y^2/2$ bounds its total logarithmic error by $C w^2 m^2 h^{-2}$.

### Positive sector integrals and their error

For $q=k$, the event $\mathcal E_k$ requires minimal nullity and the absence of every positive soft mark. Its conditional probability multiplies $p_m$ to give exactly $m^{2|k|}p_{\rm red}H_m$ on minimal nullity there, and zero elsewhere. This uses no hard mark and no fermion inverse. At $k=0$ the same identity uses $p_0$. Globally $1\le H_m\le\exp(3w^2h^{-2})$ and $p_{\rm red}\le1$. Choose $C_0$ so that the discarded bare gauge integral is at most $e^{-2V} Z_0$, as in the [absolute action bound](massless_source_action_range.md). The [charged lower bound](small_mass_index_law.md) gives $R_k/Z_0\ge\exp(-C_k V\beta^{-1/40})$. Consequently the discarded integral of either $p_{\rm red}$ or $p_{\rm red}H_m$ on this stratum, in units of $R_k$, is at most $e^{-V}$ eventually. Applying (2) on the shell and integrating gives
$$
 \left|\log\frac{Z_m\mathbb P_m(\mathcal E_k)}
 {m^{2|k|}R_k}-w^2\alpha_N\right|\le C_k w^2\beta^{-1/9}.
$$
Subtract the formula for $k=0$ to obtain (1). On the shell the conditional likelihood ratio to the reduced law lies between $e^{-2C_k w^2\beta^{-1/9}}$ and $e^{2C_k w^2\beta^{-1/9}}$; both normalized tails are exponentially small. This proves the claimed total variation bound.

Conditionally on the field, the hard count is a sum of independent Bernoulli variables. On the same shell its law is within $Cw^2\beta^{-1/9}$ in total variation of a Poisson variable of mean $w^2\alpha_N$. Indeed the sum of the squared probabilities is at most $Cw^2 m^2h^{-2}$, and replacing their sum by $w^2\alpha_N$ costs at most $Cw^2\beta^{-1/9}$ by the linear estimate above. Couple each Bernoulli to a Poisson of its own mean at cost at most its squared probability, and couple Poisson laws at different means by adding an independent Poisson variable of the difference. Hard and soft marks are conditionally independent. Given $\mathcal E_k$, the joint law of the gauge field and hard count is thus within $C_k w^2\beta^{-1/9}$ of the product of the reduced sector law and this common Poisson law. More precisely the conditional chance of zero hard marks is $\exp[-w^2\alpha_N+\delta_N]$ with $|\delta_N|\le C_k w^2\beta^{-1/9}$, directly from the integrated identity. Leaving the hard marks unrestricted raises the measured event probability by its reciprocal, while preserving (1). At $w=\beta^{1/36}$ this gain diverges in both sectors.

Signed by OpenAI Codex, independent calculation `phase_review`.
