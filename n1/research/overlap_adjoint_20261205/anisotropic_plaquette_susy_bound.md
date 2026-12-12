# Cancellation of the leading plaquette energy in the six-gluino Ward response

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E13/E15, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. Input main `569616e2e8ea068660a78af1a216ebce55d594b7`. Use the original massless thermal torus with $N=32\cdot3^j$, $V=N^4$, $\beta=3\log N/\pi^2$ and the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63). Use the hypotheses and normalizations of the [separated single-slot Ward bound (1)](separated_six_gluino_ward_bound.md). Its right side improves to
$$
 C_{g,h}\|v\|_\infty\operatorname{Lip}(f)\,\beta^{-81/80} Z(g,h).       \tag{1}
$$
Here $Z(g,h)$ is the physical four-gluino coefficient divided by the original vacuum integral $Z_0$. Both spectator profiles $g,h$ are fixed, nonnegative, and positive on open sets. The supremum over external gauge spectators of modulus at most one is allowed.

### A uniform estimate for deterministic face weights

Write $W_p=\operatorname{Tr}U_p/2$ for each positively oriented elementary face. Take arbitrary real deterministic weights $a_p$ with $|a_p|\le1$ and with zero sum over the sites separately for each of the six orientations. Write $Y=(\beta/V)\sum_{p\ {\rm faces}} a_p(1-W_p)$. Let the undivided positive four-row polynomial for $g,h$ be denoted by $B_{g,h}$, so that $Z_0^{-1}\int B_{g,h}\,d\mu_\beta=Z(g,h)$. On the minimal selected charge-four stratum it is $p_{\rm red}$ times the [polarized kernel determinant (1)](chiral_bilinear_separation_law.md), bounded there by $2\|g\|_\infty\|h\|_\infty p_{\rm red}$; it vanishes elsewhere. Uniformly in all these weights and $|t|\le1/4$, for large $N$,
$$
\log\frac{\int B_{g,h}e^{t VY}\,d\mu_\beta}{Z_0}
\le C_{g,h}V\big(t^2+\beta^{-1/40}\big).
                                                                         \tag{2}
$$
The same inequality holds with the original four-row integral in the denominator. Indeed [the two-region pressure (3)](chiral_bilinear_separation_law.md) bounds $|\log Z(g,h)|$ by $C_{g,h}V\beta^{-1/40}$. In particular (2) bounds the *absolute gauge integral in vacuum units* on the atypical configurations $|Y|\ge s$ by $2\exp[-cVs^2]$ whenever $C'_{g,h}\beta^{-1/80}\le s\le1$, with $c>0$. This last bound concerns the integral of $B_{g,h}$ on that set.

**Removal of the spectral factor.** Put $E=\sum_{p\ {\rm faces}}(1-W_p)$ and first keep $\beta E\le A_0V$ for a fixed large $A_0$. For the positive singular values $\sigma_i$ of $D$, together with its four zeros, clip the logarithm at $\eta=\beta^{-1/30}$. The four missing factors cost $\eta^{-2}$. Thus [the fieldwise clipped-spectrum estimate (4)](massless_relative_pressure.md) bounds $B_{g,h}$ on this shell by
$$
 2\|g\|_\infty\|h\|_\infty\,\eta^{-2}p(1)
 \exp[C_{A_0} V (\eta^4+\eta^{-1}\beta^{-1/6})]
 \le p(1)\exp[C_{A_0,g,h}V\beta^{-1/40}].
$$
Here $p(1)$ is the free thermal vacuum Pfaffian. Off the shell the shifted tilted gauge weight is bounded by $e^{-A_0 V/4}e^{-\beta E/2}$ times the original collar. Indeed $|VY|\le\beta E$. The [half-coupling Haar upper and vacuum lower bounds (1)](running_massless_pressure.md) make the ratio of this shifted half-coupling gauge integral to the shifted vacuum integral at $\beta$ at most $e^{CV}(1+\beta)^6$. Since $B_{g,h}$ is uniformly bounded there, choose $A_0$ so the discarded term in vacuum units is at most $e^{-V}$ for large $N$. On the shell use $Z_0\ge p(1)Z_1 e^{-CV\beta^{-1/40}}$ from the [massless relative pressure](massless_relative_pressure.md), where $Z_1$ is the pure gauge integral with the original collar. It remains to bound the pure gauge tilted ratio on the full field space.

**The anisotropic Gaussian upper bound.** Use the [open boxes and tree coordinates](open_box_pressure.md) of edge length between $L=\lfloor\beta^{1/32}\rfloor$ and $2L$. In shifted units each Wilson face coefficient is $\beta(1-ta_p)$, between $3\beta/4$ and $5\beta/4$. Drop crossing face factors in the upper bound after extracting the common collar maximum $w(1)$ per face. A bad internal box with a plaquette chord exceeding $\beta^{-2/5}$ costs at most $\exp[-3\beta^{1/5}/8]$ in shifted units. Its exact tilted Gaussian reference costs at most $C L^4(1+\log\beta)$ in negative log, by restricting the tree coordinates to balls of radius $\beta^{-1/2}$. On a good box their log norms are at most $d=C L\beta^{-2/5}$; expanding each face and the Haar density as in the open-box proof has absolute logarithmic error at most $C L^4(\beta d^3+d^2)$. All these constants are uniform in the individual face coefficients. The unperturbed lower comparison for the original pure gauge integral costs $CV\beta^{-1/40}$, including crossing faces and the boundary logs. Consequently
$$
 V^{-1}\log\frac{\int e^{tVY}d\mu_\beta}{Z_1}
 \le V^{-1}\log\frac{\prod_{K\ {\rm boxes}}G_K(\{\beta(1-ta_p)\})}
                              {\prod_{K\ {\rm boxes}}G_K(\beta)}
       +C\beta^{-1/40}.
$$
The numerator uses the same open curls as the denominator, with the indicated positive weights in their quadratic form. No position-independent dilation of the tilted integral is assumed.

Let $P_{\rm box}$ be the orthogonal projection onto the open curl range, extended by zeros on crossing faces, and let $P$ be the periodic curl-range projection. In each of three colors the original Gaussian rescaled curl has covariance $P_{\rm box}$. With $A$ the diagonal matrix of the face weights, the exact logarithm of the Gaussian ratio above is
$$
 -\tfrac32\operatorname{Tr}_{\operatorname{ran}P_{\rm box}}
          \log(1-tP_{\rm box} A P_{\rm box})
 \le \tfrac32 t\operatorname{Tr}(P_{\rm box} A)+CVt^2 .
$$
All eigenvalues of the compression lie in $[-1,1]$, and the scalar Taylor remainder for $-\log(1-y)-y$ is bounded by $y^2$ for $|y|\le1/4$. The periodic diagonal of $P$ is constant on each orientation by space translations, hence $\operatorname{Tr}(PA)=0$. By [the open and periodic range comparison](running_local_wilson_law.md), $P-P_{\rm box}$ has rank at most twice the number of deleted faces and norm at most one. This bounds $|\operatorname{Tr}[(P_{\rm box}-P)A]|$ by $CV/L$, uniformly even for weights oscillating on the fine scale. Since $L^{-1}\le C\beta^{-1/40}$, the last two displays and the shell bounds prove (2). Applying the two signs of $t$ with magnitude a sufficiently small constant times $s$ proves the stated tail.

### The physical derivative

In the [clover divergence (1)](charged_clover_trace_and_mass_bracket.md) move every finite difference onto $f(x/N)$. The resulting face coefficients, multiplied by $N$, sum to zero per orientation and have absolute value bounded by $3\|v\|_\infty\operatorname{Lip}(f)$. Thus $\beta$ times $N/V$ times the smeared on-site trace is a bounded multiple of $Y$. For complex coefficients apply (2) to the real and imaginary parts. Locality and contact subtraction give this trace times $B_{g,h}$ as the exact undivided single-slot answer, as in the separated Ward proof. Under the positive four-row probability, the two signs of (2) and Jensen's inequality give, for $0<t\le1/4$,
$$
 \mathbb E |Y|\le \frac{\log 2}{tV}+C_{g,h}\big(t+\beta^{-1/40}/t\big).
$$
Set $t=\beta^{-1/80}$ for sufficiently large $N$. Then $\mathbb E|Y|\le C_{g,h}\beta^{-1/80}$. Restoring the factor $Z(g,h)/\beta$ gives (1). The atypical-set estimate in vacuum units controls fixed nonzero values of the rescaled response even if $Z(g,h)$ grows. The total mass of the remaining four-row coefficient still needs a cutoff-uniform estimate for absolute control.

Signed by OpenAI Codex.
