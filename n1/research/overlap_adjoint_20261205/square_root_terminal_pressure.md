# A stronger pressure comparison for the original massless terminal source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18. Li Botao, operator. Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. At $N=32b$, $b=3^j$, $V=N^4$ and $\beta/\log N$ in a fixed compact subinterval of $(0,\infty)$, let $Z_1$ be the pure gauge integral, $p(1)$ the free antiperiodic massless Pfaffian, $Z_0$ the interacting massless vacuum integral and $Z_T$ the full fixed-rank terminal top integral. Use the actual positive plaquette collar and the [November half-overlap and its exact Ginsparg–Wilson relation, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64). For sufficiently large $N$ and fixed terminal complex rank $r$,
$$
 \log\frac{p(1)Z_1}{Z_0}\le C V\frac{1+\log\beta}{\sqrt\beta},
 \qquad
 2^{-r/2}\le\frac{Z_T}{Z_0}\le
   \exp\!\left[C_r V\frac{1+\log\beta}{\sqrt\beta}\right].           \tag{1}
$$
The previous [mirror comparison (1)](mirror_join_pressure.md) has $\beta^{1/5}$ in the denominator. We select open boxes in a definite small-link chart using the periodic pure measure, whereas the Majorana operator is always evaluated on the original thermal torus. We use shifted plaquette weights $e^{-\beta\delta(U_f)}w(U_f)/w(1)\le1$ with $\delta(U_f)=1-\operatorname{Tr}(U_f)/2$. All compared partition functions carry the same central factors when restored to original units.

### A small chart with positive relative open-box weight

Fix a small constant $\varepsilon>0$ below. Choose the largest ternary $L\le\varepsilon\sqrt\beta$; then $L\mid b$ eventually and $L>\varepsilon\sqrt\beta/3$. On the auxiliary periodic pure torus of side $2L$ take sixteen disjoint open boxes of $L^4$ sites. In one such box gauge its increasing-coordinate tree to identity, based at the lower corner. The fundamental chord of a remaining link in this gauge is that of its tree loop. Moving an appended edge of direction $\mu$ successively past each later coordinate run produces at most three conjugated rectangular boundary holonomies. The length of each run is at most $L-1$; its width is one step in direction $\mu$. This follows by commuting the edge past a run as a unit, cancelling the interior parallel transports. Reversal of a run or conjugation preserves its chord. The reflections of this tree have the same estimates by invariance of the auxiliary measure.

Write $U_e^{\rm tree}$ for its link in the tree frame. The [static fundamental rectangle estimate (2)–(3)](original_plaquette_one_face_comparison.md), Cauchy–Schwarz for at most three terms, and translation invariance give
$$
 \mathbb E_1\|1-U_e^{\rm tree}\|^2\le C L/\beta .
$$
Summing over all internal bonds of all sixteen boxes and using Markov's inequality, with probability at least $3/4$ every box has squared-chord sum at most $C_0 L^5/\beta$, for one absolute $C_0$. To bound the largest link, test every rectangle just used. There are at most $C_1 L^4$ of them. For any fixed chord threshold $s>0$ the [same-slab exponential estimate (5)](original_plaquette_one_face_comparison.md) bounds the failure probability by
$$
 C_1L^4\exp[L\log(2^{3/2})-\beta s^2/(4L)] .
$$
Choose $s$ small enough that a link of chord at most $3s$ has a unique principal log of length at most $d_*$, the constant in [the quadratic holomorphic Pfaffian estimate (2)](quadratic_pfaffian_comparison.md). Decrease $s$ so that products of four such links on the real rays between zero and one stay in a compact subset of the open collar. Then choose $\varepsilon$ so that $\varepsilon\log(2^{3/2})<s^2/(4\varepsilon)$. For all sufficiently large $N$ the failure probability is at most $1/4$. On the resulting event of probability at least $1/2$, the open boxes all satisfy
$$
 \max_e |X_e|\le d_*,\qquad
 \sum_{\substack{e\\\mathrm{internal\ bonds}}}|X_e|^2\le C_2 L^5/\beta,             \tag{2}
$$
where $X_e=\log U_e^{\rm tree}$, and the maximum also obeys the smaller bound set by $3s$. The principal log and chord are uniformly comparable on this chart.

Let $Z_{\rm box}$ be the one-box internal gauge integral and $Z_{\rm good}$ its integral restricted by these bounds. Dropping all crossing face weights from the good event on the periodic torus and integrating the crossing Haar variables gives
$$
 Z_{\rm good}^{16}\ge\tfrac12\, Z_{\rm per}(2L).
$$
For the reverse comparison with $Z_{\rm box}$ use the following pure-gauge gluing, which does not require the Pfaffian or a small chart. In tree gauge record all tangential bonds on the eight boundary faces, at most $CL^3$ values. Use a measurable group partition of diameter $\beta^{-1}$ with at most $C\beta^3$ cells. Some simultaneous bin contains mass at least $Z_{\rm box}\exp[-CL^3(1+\log\beta)]$. Reflect each odd box coordinate, reflecting its tree and reversing links as appropriate; restrict every box to its copy of this same bin and every crossing bond to its identity ball of radius $\beta^{-1}$. An interface face crossing one seam has matched tangents within $\beta^{-1}$ and two small crossing bonds; a two-seam face uses four small crossing bonds. On these plaquettes the logarithmic gauge loss is at most $C/\beta$ per face. This also follows directly by smooth central positivity of the collar near identity. Integrating the normalized Haar balls on the $CL^3$ crossing bonds costs at most $CL^3(1+\log\beta)$ in negative log mass. Thus $Z_{\rm per}(2L)\ge Z_{\rm box}^{16}\exp[-CL^3(1+\log\beta)]$. Exact tree gauge uses only Haar translations and normalized root-frame variables, so dropping or restoring crossing factors introduces no further Jacobian. In particular
$$
 Z_{\rm good}\ge Z_{\rm box}\exp[-CL^3(1+\log\beta)].                 \tag{3}
$$
This periodic argument establishes an integrated statement on an open box. It uses no Wilson-loop estimate conditioned on an arbitrary open exterior.

### The Majorana integral on the thermal torus

Choose the common boundary bin again, now inside (2) with the lower mass (3), and repeat the mirrored gluing on the physical $N^4$ torus. The number $N/L$ is even, so the seam at the periodic wrap matches the same bin. The resulting pure-gauge domain has mass at least
$$
 Z_{\rm box}^{V/L^4}\exp[-CV(1+\log\beta)/L]
 \ge Z_1\exp[-CV(1+\log\beta)/L] .
$$
The last inequality drops all crossing factors in the full pure integral. On this domain the largest log (tree-fixed links have log zero) obeys the common small-chart bound. The sum of squared logs, including the crossing logs, is at most $CV[L/\beta+1/(L\beta^2)]$. No gluino boundary condition was changed in choosing this domain of links.

For each log array apply the [quadratic Wilson-contour estimate (2)](quadratic_pfaffian_comparison.md) to the original fine-link path $\exp(zX_e)$. On $|z|\le4$ the log modulus of its massless Pfaffian divided by $p(1)$ is bounded above by $CV L/\beta$, and this ratio is one at zero. The [radial Jensen–Blaschke bound (3)](massless_relative_pressure.md) gives a mean on $1-\beta^{-2}\le z\le1$ at least $p(1)\exp[-CV L(1+\log\beta)/\beta]$ for the original nonnegative real Pfaffian. The exponential coordinates at the off-tree and crossing links have positive Haar chart density with bounded logarithmic derivative. At fixed real $z$ the change from $X$ to $zX$ costs at most $\exp(CV/\beta^2)$ in Haar factors and the radial Jacobian. The Wilson exponent changes by at most $CV/\beta$ and the collar logarithm by at most $CV/\beta^2$ by the small-chart choice. Positivity permits enlarging the real image to the entire original integration domain. Combining with the pure-domain lower bound gives
$$
 \log\frac{p(1) Z_1}{Z_0}\le
 CV\left[\frac{1+\log\beta}{L}
       +\frac{L(1+\log\beta)}{\beta}+\frac1\beta\right].
$$
With the stated $L$ this proves the first assertion of (1). Use the [averaged quaternion-frame upper estimate (3)](quaternion_averaged_gauge_frame.md) to control the complete top in $p(1)Z_1$ units. The lower bound in (1) follows from the [exact terminal contact](terminal_spectral_probability.md).

For example on $\beta=3\log N/\pi^2$ the resulting bound on $\log(Z_T/Z_0)$ is still extensive in $N$ up to the indicated logarithmic factors. A cutoff-independent bound on $Z_T/Z_0$ remains open.

The static-source and single-slab comparison was derived by OpenAI Codex `phase_review`. The auxiliary periodic-to-open comparison was derived independently by OpenAI Codex `source_review`. The pressure proof was assembled by OpenAI Codex.
