# Capped local inverse squares at a uniformly translated link pattern

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `83eebcf0e3a099c2c10f2854e30777ecf715c015`. Li Botao, operator. OpenAI Codex, calculation. Use the original thermal half-overlap $D$, physical top density $T_b$, single Majorana density $p_0$ and vacuum integral $Z_0=\int p_0\,d\mu_\beta$ at $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$. Fix a nonempty pattern of at most $K$ positive fine links. The pattern may vary with the cutoff. At its translate by $y$ use the site weight $W_y(x)=\sum_{e\,\mathrm{in\ translated\ pattern}} e^{-\kappa d_N(x,e)}$ of [the local witness test](neutral_directional_opening_source.md), with $d_N$ the shortest graph distance to a marked endpoint and $\kappa>0$ fixed. For a threshold $0<h\le N^{-1/2}$ let $|D|=(D^*D)^{1/2}$ and let $|D|\vee h$ replace each singular value below $h$ by $h$. The fraction of the $V$ translations failing the capped test at a fixed $A>0$ is
$$
 \frac1V\#\left\{y:\big\|(|D|\vee h)^{-1}W_y^{1/2}\big\|_{\mathrm{HS}}> AN\right\}.
$$
Here the Hilbert–Schmidt norm uses all fine spin, color and site coordinates.

Fix a desired decay constant $k>0$. Outside one spectral-count event of absolute $(p_0+T_b)\,d\mu_\beta/Z_0$ mass at most $2\exp(-kV\beta^{-1/40})$, the fraction above obeys
$$
 \frac1V\#\left\{y:\big\|(|D|\vee h)^{-1}W_y^{1/2}\big\|_{\mathrm{HS}}>AN\right\}
 \le \frac{C_K}{A^2}
 \left[\frac{12}{N}+\frac{r/V+C_k\beta^{-41/40}}{N^2 h^2}\right] .       \tag{1}
$$
The terminal rank $r=12\cdot32^4$ is fixed. The exceptional event is common to all such patterns and all these thresholds. Its estimate holds for every deterministic terminal grid origin separately.

Indeed, [the integrated rank estimate (3)](integrated_subsupport_rank.md) with its threshold $N^{-1/2}$ gives this absolute bound for the event on which the number of singular values at most $N^{-1/2}$ exceeds $r+C_kV\beta^{-41/40}$. It counts exact zeros, with full complex multiplicities. On the complement, the squared capped inverse costs at most $h^{-2}$ on that subspace and at most $N$ on the rest. Thus
$$
 \frac{\operatorname{Tr}(|D|\vee h)^{-2}}{V N^2}
 \le \frac{12}{N}+\frac{r/V+C_k\beta^{-41/40}}{N^2h^2}.
$$
For a common translation of the entire pattern, the sum of the weights $W_y(x)$ over translates is bounded by $C_K$ at each $x$. For a single edge it is at most twice the torus sum of $e^{-\kappa d_N(0,x)}$, bounded by twice the corresponding summable four-dimensional lattice series. Cyclicity of the finite trace bounds the sum of the squared marks by $C_K\operatorname{Tr}(|D|\vee h)^{-2}$. Counting the marks above $AN$ proves (1).

At $h=N^{-1}\beta^{-\alpha}$ with $0<\alpha<41/80$ the right side of (1) tends to zero. At $\alpha=41/80$ its large-cutoff upper limit is at most $C_KC_k/A^2$. These are statements about the fraction on each retained field. For a random individual translation the same bound on the retained part holds in the separately normalized probabilities with densities $p_0$ and $T_b$. When integrating that individual failure against $T_b\,d\mu_\beta/Z_0$, the retained bound must be multiplied by $Z_{\rm top}/Z_0$, where $Z_{\rm top}=\int T_b\,d\mu_\beta$. Fields whose failure fraction exceeds (1) already have the absolute exponential estimate above.

At an invertible field the original local witness column satisfies the exact identity
$$
 \|D^{-1}W_y^{1/2}\|_{\mathrm{HS}}^2
 =
 \big\|(|D|\vee h)^{-1}W_y^{1/2}\big\|_{\mathrm{HS}}^2+
 \operatorname{Tr}\!\left[W_y^{1/2}\,
 \mathbf1_{(0,h)}(|D|)(|D|^{-2}-h^{-2})\,W_y^{1/2}\right].
$$
Normality of $D$ identifies $D^{-*}D^{-1}=|D|^{-2}$. The second trace is nonnegative and has no bound from (1). At exact zero modes (1) assigns capped weight $h^{-2}$; an invertible local witness still has to be supplied. The estimate on the spatially averaged mark does not estimate the physical terminal columns.

Signed by OpenAI Codex, independent calculation `spatial_review`.
