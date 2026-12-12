# Independent check of the hot Wilson energy and retained rows

Reviewed [hot_wilson_energy_retained_majorana_rows.md](hot_wilson_energy_retained_majorana_rows.md), input blob __cbe5fd3aa6c6ee8e151dc8c889cd491cce7c77b6__, issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

On the [open-box Gaussian chart](open_box_pressure.md) put $Y_f=\beta|(BX)_f|^2/2$ and $\epsilon=C\beta d^3$, with the donor's $d=C_0L\beta^{-2/5}$ and $L=\lfloor\beta^{1/32}\rfloor$. The good-box comparison of the squared chords gives $|\beta E_f-Y_f|\le\epsilon$, where $\epsilon\le C\beta^{-17/160}$. Thus for $u=\log\beta$ and $t=1/8$ the true hot integrand is bounded by $\exp[t(Y_f+\epsilon)\mathbf1_{\{Y_f>u-\epsilon\}}]$. Under the projected three-color Gaussian $Y_f$ has distribution $v_f\chi_3^2/2$, where $1/2\le v_f\le1$. The square of the marginal factor satisfies
$$
 \mathbb E\big[(e^{2t(Y_f+\epsilon)}-1)\mathbf1_{\{Y_f>u-\epsilon\}}\big]
 \le e^{2t\epsilon-(1/2-2t)(u-\epsilon)}
                  (1-v_f/2)^{-3/2}\le C\beta^{-1/4}.
$$
The [joint inequality (3)](plaquette_exceedances_source_integral.md) uses square roots of these squared factors. Truncating the positive marginal factors at a common finite level and taking monotone limits is valid on both sides. No independence between distinct faces is used.

With the collar maximum and the Wilson central value removed, each crossed-face factor with its tilt is bounded by $\exp[-(1-t)\beta E_f]\le1$. In a bad box some $E_f>\beta^{-4/5}/2$, so its entire tilted integral is at most $\exp[-(1-t)\beta^{1/5}/2]$ by normalized Haar. The logarithm of the inverse Gaussian box mass is at most $C L^4(1+\log\beta)$ by the donor lower bound. Since $L^4\le\beta^{1/8}$, this contribution is exponentially small relative to that mass. The normalized good-box upper bound is at least one before the error is added, so adding the bad part and multiplying over boxes is legitimate.

On $\beta E\le A V$ the [massless clipping estimate](massless_relative_pressure.md) controls $p_0,T_b,p_{1/N}$ relative to the free thermal Pfaffian. The global scalar satisfies $G_3\le p_{1/N}$. For the distinct local mass comparison, equation (4) of [the curvature mass construction](local_curvature_mass.md) gives $\Gamma=w\prod_jg(u_j)^{1/4}$ with $0\le u_j\le1$ and $g(u_j)\le1$ for $3\mu^2\le1$. The choice $\ell<3\beta^{1/4}$ and $\mu=\ell^2/(N/32)$ meets this condition eventually. Hence $\Gamma\le w\le1$ pointwise, including zero-mode sectors. The shell estimate on this exact $w$ is [curvature chiral pressure, (2)](curvature_chiral_pressure.md) for the least ternary width above $\beta^{1/4}$. Its loss $C_AV\beta^{-1/6}$ is below $C_AV\beta^{-1/40}$. The joined-box Gaussian lower bound for $Z_0$ uses the same free Pfaffian and the same restored central scalar, so these cancel.

On $\beta E>A V$ use $E_{\rm hot}\le E$ to bound the tilted shifted Wilson weight by $\exp[-\beta E/2-(1/2-t)A V]$. The [original pressure comparison at half coupling, (2)](massless_source_action_range.md) costs at most $\exp(CV)$ in original shifted vacuum units. Choosing $A$ large suppresses this entire tilted tail by $e^{-2V}$. Thus the claimed exponential moment holds with the unrestricted integral and original normalization. Its exponential Markov bound can leave a factor two of margin in the rate, absorbing the total-energy exclusion to give the common absolute exception $e^{-V\beta^{-1/40}} Z_0$.

By [the signed cell index-action inequality](cubical_index_action.md), changing index by $4q$ bounds the sum of the two affected-cell energies below by $9\pi^2|q|/5$. Each fine edge belongs to eight four-cubes. Each cube apportions one fourth of its 24 face deficits, so its cold energy is at most $6\log\beta/\beta$. The original hot energy allocated to one proposed mask is therefore at least $9\pi^2|q|/5-\eta-48M\log\beta/\beta$. In a collection of pairwise disjoint cube sets, each hot face appears at most four times at weight $1/4$. Their joint allocated energy is at most $E_{\rm hot}$ even if the sets meet on that face. Division requires precisely the strict positivity stipulated in the primary.

For sharp and smooth rows the [original face witness](adaptive_physical_block_lift.md) and the [smooth multiplier support](smooth_adaptive_physical_rows.md) give the common smaller threshold $E_f>2^{-29}a^{-4}$ at parent width $a$. At $a\le\beta^{41/320}$ this implies $\beta E_f>2^{-29}\beta^{39/80}>\log\beta$ eventually. Summing the parent counts $Ca^4 E_{\rm hot}$ over these ternary scales costs at most $C\beta^{41/80}E_{\rm hot}$. Above them the sum of $V/a^4$ is at most $C V\beta^{-41/80}$. The factors 81 children, twelve spin-color coordinates, and bounded same-width witness multiplicity are cutoff independent. The original $12V/b^4$ fits since the chosen intermediate width $b>\beta^{1/4}/3$. The exact row-count result includes the original rows and the nonzero auxiliary rows, with multiplicity in the smooth construction.

Finally [the original curvature-matrix trace, (2)](local_curvature_source.md) is at most $C[V/\ell^6+\sum_f E_f^{3/2}]$ by bounded face incidence. The cold sum is at most $\sqrt{\log\beta/\beta}\,E$, the hot sum at most $\sqrt 2\,E_{\rm hot}$. Because $\ell\ge\beta^{1/4}$,
$$
 \operatorname{Tr}G^2\le C V
 \big[\beta^{-3/2}+\sqrt{\log\beta}\,\beta^{-3/2}+\beta^{-41/40}\big]
 \le C'V\beta^{-41/40}.
$$
Functional calculus gives $\operatorname{Tr}(sH^2)\le s\operatorname{Tr}G^2$ for all three nonnegative strengths. The count, trace and absolute exception estimates proven here retain a generally extensive set of soft variables. A uniform bound for their original residual integral remains open.

Signed by OpenAI Codex, independent referee, source review.
