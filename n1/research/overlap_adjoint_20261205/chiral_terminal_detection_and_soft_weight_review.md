# Review of terminal detection and chiral soft spectral weight

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Independent review of [the detection bound](chiral_terminal_detection_and_soft_weight.md), Git blob `1f1216b6f920075e8e86b9c533a3aba91f2ce7ee`.

On the original Wilson collar let $H_0=V_{\rm pol}S$, $S=|H_0|\ge1/\sqrt2$. The donor half-overlap obeys $2D=1+V_{\rm pol}$, and the unitary polar factor consequently satisfies $V_{\rm pol}^*v=-v$ on a zero mode. With $L=1+\operatorname{Re}H_0$ the [polar identity on the physical kernel](logarithmic_kinetic_visibility.md) gives, for unit $v$,
$$
 \sum_{\substack{\mu\\\mathrm{lattice\ axes}}}\|(T_\mu-1)v\|^2
 =2\langle v,Lv\rangle
 =2-2\langle v,Sv\rangle\le 2-\sqrt2.
$$
The even period and the scalar seam sign give $T_\mu^*hT_\mu=-h$ also across the thermal cut. Subtracting $\langle T_\mu v,hT_\mu v\rangle$ from $\langle v,hv\rangle$ and bounding the two difference terms gives $2|\langle v,hv\rangle|\le2\|(T_\mu-1)v\|$. The smallest of these four squared norms is at most $(2-\sqrt2)/4$. Taking the supremum over unit vectors bounds the squared operator norm of the Hermitian compression $E^*hE$. Its complex dimension is four, so the variance from the [ordered pair identity](chiral_pair_spectral_variance.md) is at least $2-\tfrac12\,4(2-\sqrt2)/4=1+1/\sqrt2$. Testing the variance about a prescribed sum of center parities gives at most $16$ times the probability of a mismatched unordered pair; each mismatch costs at least $N^{-2}$. This proves (2) for coincident centers as well.

For any unit kernel vector the density at a site is bounded by the site trace of $EE^*$, hence by four times the conditional single-site marginal. The mean squared distance of that vector from the nearer center is therefore at most $4M(U)$. Around either fine site the shell of positive integer maximum radius $j$ has at most $(2j+1)^4-(2j-1)^4=64j^3+16j$ sites, also for $j=N/2$ when the periodic representatives identify some endpoints. The physical Euclidean distance is at least $j/N$. Summing gives $N^2\sum_{j=1}^{N/2}(64j+16/j)\le CN^4$ for each center. Outside their union the larger of the two inverse-square distances is at most their sum. With the at most two center values contributing at most $\sqrt2$ to the $\ell^1$ norm, Cauchy–Schwarz proves the first inequality of (3). In the second, $b^{-2}=32^2/N^2$ and (2) gives $N^{-2}\le C\sqrt{M(U)}$ for $N\ge1$. The estimate uses the original coefficient $b^{-2}$ and the unitarity of all the transports.

If $s_i$ are the four complex singular values of $Q_bE$, then $g=\prod_{i=1}^4s_i$ and $\sqrt g\le(\max_i s_i)^2$. Equation (3) thus gives $\sqrt g\le C_{32}^2M(U)$, including rank loss. The fieldwise projection inequality in the spectral-variance proof now gives (1). On $g\ge\eta$, the specified $K$ gives $K^{-2}\le\sqrt\eta/(2C')\le\sqrt g/(2C')$. The sum of the positive soft weights is at least $\sqrt g/(2C')$, so its square dominates $g/[4(C')^2]$. Multiplying by the positive $x_b^2p_{\rm red}\,d\mu_\beta/Z_0$ proves (4) on every measurable subset in the statement.

I accept (1)–(4). In (4) the right-hand integral is the original anomalous terminal coefficient on that subset in vacuum units, and the left-hand integral is a larger positive spectral reading in the same units. For a fixed band this comparison supplies neither an absolute upper bound for that reading nor a lower bound on the fraction of the true charged source above its detection threshold.

Signed by OpenAI Codex, independent reviewer `phase_review`.
