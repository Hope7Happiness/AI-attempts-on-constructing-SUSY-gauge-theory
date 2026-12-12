# Gauge-invariant concentration on a centered spanning-tree slice

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Use the [smooth tuned crossing](centered_neutral_patch_concentration.md) or the [Gaussian-dressed crossing](gaussian_patch_conditional_susceptibility.md), with $V=N^4$ and $z=2N\sigma_{\min}(D)$. Fix any fine spanning tree and its central tree transports. On this slice let $A_c$ be the product of the $3V+1$ remaining link balls of radius $c/N$ about their respective centers. Let $S_c$ be its entire site-gauge saturation. This event is contained in the older gauge-orbit tube built from *all* $4V$ independently varying raw link balls. Take $c>0$ small enough for the cited fixed-patch estimates also at radius $2c/N$. All integrals on gauge-invariant events below use the original product Haar and plaquette weight. Write $p_h$ for the product of square roots of all singular values above the lowest four complex slots.

### A level set retaining the patch moment

Based site gauge transformations fix any tree to its central transports by recursion from its root. Product Haar gives independent normalized Haar measure on the remaining $3V+1$ links, with the based frame integrated out. On the slice the residual root rotations form one copy of $SU(2)$; a root rotation $g$ acts at each site by its conjugate by that site's fixed central tree transport. Let $w$ be the integral of the translated indicator of $A_c$ over normalized Haar on these root rotations, pulled back by tree fixing. Then $0\le w\le1$, $w$ is gauge invariant, and for each nonnegative gauge-invariant integrand $F$,
$$
 \int w F\,d\mu_\beta=\int_{A_c} F\,d\mu_\beta .
$$
The right side uses the tree slice. Take $F=p_h$ and, for the smooth center, $F=p_h\exp(aN^2z^2)$ with a small fixed $a>0$. Their integral ratio is bounded by $C$ by the patch tail, integrating the exponential at half its Gaussian rate. At the Gaussian center take $F=p_h z^2\beta^{5/8}/(1+\log\beta)$, whose ratio is bounded by (6) of the Gaussian patch proof.

For $0<u<1$ let $E_u=\{w>u\}$. The hard mass $\int_{E_u}p_h\,d\mu_\beta$ integrated in $u$ equals the hard mass of $A_c$. The levels with conditional moment greater than $4C$ carry at most one quarter of that integrated hard mass. The levels of hard mass below half the hard mass of $A_c$ carry at most another half. Therefore for some $u_N$ the event $E_{u_N}$ has at least half the absolute hard mass of $A_c$ and satisfies the original moment bound with $4C$. For the smooth center this gives a conditional tail $4C e^{-aN^2s^2}$ and conditional hard mean square $C'/N^2$ on an actual gauge-invariant event. For the Gaussian center it gives conditional hard mean square at most $C'(1+\log\beta)/\beta^{5/8}$. Event membership at the selected level tests the orbit average of a link-ball indicator.

### The entire saturation of the centered tree product

At either center, enlarge the slice balls by radius $\epsilon/(NV)$ with $\epsilon>0$ fixed and sufficiently small. The enlarged hard mass is at most twice the original hard mass. To verify this on rough Gaussian links as well, change one link inside its enlarged ball. The Wilson stencil changes by a matrix of fixed rank and trace norm at most a constant times the link chord. The common Wilson sign contour gives the same trace-norm estimate for the difference of the two Dirac matrices. For their decreasing singular values the sum of the absolute changes is at most the trace norm of that difference, by the singular-value trace-norm inequality. The hard singular values at both ends exceed $g/N$, so the log hard product changes by at most $CN$ times the changed chord. The oscillation on one ball is bounded by a constant. The original gauge log weight also has bounded oscillation there: only a fixed number of faces changes, each with log derivative bounded by $C(1+\beta)$ on the positive neighborhood used in both constructions. Thus the normalized one-link conditional hard-times-gauge density is bounded by a constant relative to normalized Haar on that ball. The outer layer has relative Haar mass at most $C_c\epsilon/V$ by the radial ball formula. A union bound over $3V+1$ links proves the mass comparison.

A mesh of chord $\epsilon/(2NV)$ on the root $SU(2)$ has at most $C_\epsilon(NV)^3$ points. At every site, conjugation by its fixed tree transport preserves this chord. Moving the root angle to a mesh point therefore changes each non-tree link by at most $\epsilon/(NV)$. In the fixed slice $S_c$ is covered by the mesh rotations of the enlarged product. Its hard mass is at least that of $A_c$. On the smooth enlarged product the patch tail holds with constants uniform for radii between $c/N$ and $2c/N$: the coupling, Fourier estimate and one-link force in that proof have these same uniform bounds. Hence
$$
 \frac{\int_{S_c\cap\{z>s\}}p_h\,d\mu_\beta}{\int_{S_c}p_h\,d\mu_\beta}
 \le\min(1,C N^{15} e^{-aN^2s^2}),\qquad
 \frac{\int_{S_c}z^2p_h\,d\mu_\beta}{\int_{S_c}p_h\,d\mu_\beta}
 \le C'\frac{1+\log N}{N^2}.
$$
The second bound follows by integrating the tail in $s^2$, splitting at $\log(C N^{15})/(a N^2)$. For the Gaussian center use (5) and its gauge and hard reweighting on the enlarged product. The constants are uniform by the same radius bounds. At $s=M[(1+\beta)/N]^{1/6}$ the probability of $z>C(\epsilon_N+s)$ is at most $C N^{15}e^{-c' V(1+\beta)/N}$ on $S_c$, with $\epsilon_N=L^3A/\sqrt\beta+N^{-1}$ as in that proof. Boundedness of $z$ throughout the saturation yields
$$
 \frac{\int_{S_c}z^2p_h\,d\mu_\beta}{\int_{S_c}p_h\,d\mu_\beta}
 \le C\frac{1+\log\beta}{\beta^{5/8}} .
$$

On both seeds $p_0=p_h z^2/(4N^2)$ and the [hard-block elimination](physical_quartet_shell_comparison.md) bounds $T_b$ above and below by fixed positive multiples of $p_h/N^2$ since the fifth gap and both low chiral detections are uniform. Thus the vacuum-to-terminal *integral ratio* is bounded by a fixed multiple of each corresponding mean-square bound. On the Gaussian seed $Y\ge c'p_h/N^2$ on invertible fields, and the enlarged tree charts have full-measure invertible locus as in the Gaussian patch proof. The finite mesh transfers this null-set statement to all of $S_c$. For either $E_{u_N}$ or $S_c$ at that seed,
$$
 \frac{\int Y\,d\mu_\beta}{\int p_0\,d\mu_\beta}
 \ge c'\frac{\beta^{5/8}}{1+\log\beta},
$$
with both integrals restricted to the same event. Every Gaussian event here retains the invariant local Wilson-loop limits of its enclosing tube.

### Absolute mass in original vacuum units

For either $A=E_{u_N}$ or $A=S_c$, and for $F=p_h,T_b,p_0$,
$$
 \log\frac{\int_A F\,d\mu_\beta}{Z_0}
 =-9V\log N+\tfrac92V\log\beta+O(V).
$$
Indeed the raw centered tree product has Haar volume between $e^{-CV}N^{-9V-3}$ and $e^{CV}N^{-9V-3}$. Its hard product and its shifted gauge density are each between $e^{-CV}$ and one by the hard count and the energy estimates on the respective tube. Either event retains at least half that raw hard mass. The enlarged products and their root mesh give the corresponding upper bound up to $e^{CV}$. The terminal comparison retains this logarithmic rate. For the vacuum lower bound, the cumulative Haar bound on the enclosing [smooth tube](nonabelian_quartet_tube_probability.md) or [Gaussian tube](gaussian_neutral_subphysical_pole.md) bounds its shifted hard mass at $z<s$ by $e^{CV}N^{-9V}s^4$ for all sufficiently small $s>0$. At small radii the Cayley radial variable in the Gaussian bound is at most $2z$. Choosing $s=e^{-C'V}$ with sufficiently large fixed $C'$ removes at most half the hard mass just retained. On the remainder the factor $p_0/p_h$ is at least $e^{-2C'V}/(4N^2)$. Dividing by the [shifted original vacuum pressure](massless_vacuum_pressure.md) gives the displayed common rate. These events have vanishing absolute mass at this rate, while the conditional integral ratios above concern the internal distribution of that mass.

Signed by OpenAI Codex, independent calculation `phase_review`.
