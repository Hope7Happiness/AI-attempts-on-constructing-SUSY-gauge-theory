# Fine-index support of the full bare one-SUSY-ghost breaking

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E07/E15. Input main `245d5cc73d3298447a1b54c5d444532614e69335`. Use the [actual regulated supersymmetry change, (11), and breaking, (17)–(19)](ward20_current_and_defect.md) on the original thermal lattice at bare mass zero and zero external center background. Choose one component $\xi=P_s\xi$ of the commuting supersymmetry ghost with $P_s=(1+s\,\mathrm{chir})/2$, $s=1$ or $-1$. Its local profile has the specified antiperiodic time continuation. This result concerns the physical one-ghost Ward coefficient with either chosen chirality. The quantum master equation also requires the mixed-ghost terms and limiting control of every allowed coefficient.

Take a smooth gauge spectator and $d$ ordered ordinary gluino rows of chirality $-s$, with the ordinary contacts Wick subtracted as in [the multi-resolution identity (1)](surplus_chiral_equation_hierarchy.md). The rows can be gauge dependent. For odd $d$, the Ward identity expresses the gauge integral of the **full** one-ghost breaking against this probe as an integral supported on fields whose kernel consists entirely of chirality $-s$ and has complex dimension
$$
 q=
 \begin{cases}
 d-1,&d=1\pmod4,\\
 d+1,&d=3\pmod4 .
 \end{cases}                                                         \tag{1}
$$
For $q=0$ these are invertible fields. For $q>0$ the fine index has magnitude $q$. Even $d$ gives zero by fermion parity. In particular the index-zero contribution vanishes for every odd $d\ge3$. Both $d=3$ and $d=5$ isolate the four-mode sector, with different contact terms. The ordinary uncentered source is reconstructed by reinstating its specified contractions. No condition on the probability of small nonzero eigenvalues is imposed.

### Ordered product of a linear insertion and a Wick word

At the fine level use the Gaussian Wick map with ordered covariance $-C^{-1}$ in the fixed site, color and spin frame. It is the map subtracting all pairs with this covariance. Write $:(f_1\lambda)\cdots(f_d\lambda):$ for its value on the ordered word; each $f_i=f_i P_{-s}$. A physical row pulled back from width $b_i$ contains its actual factor $b_i^{-1/2}Q_{b_i}$. Integrating all Gaussian blocking noises first gives exactly the fine Wick word of these pullbacks. Indeed noise integration provides its positive quadratic source factor, which is cancelled by the noise part of (1) in the cited contact formula. The remaining source factor subtracts the fine covariance. This reduction includes unequal grids and all gauge-dependent transports.

At fixed admitted links, the original massless Berezin integral of an ordered pure-chirality fine Wick word with $m$ rows is zero unless all kernel directions have that chirality and $m=q$. For the latter case stack its rows into $F$. The integral is
$$
 p_{\rm red}\operatorname{Pf}(-F\Pi_0 C^{-1}F^T)
                    \qquad(m=q).                                     \tag{2}
$$
The empty Pfaffian is one. To verify the sign, insert $D+\epsilon\Pi_0$ only in the ordinary integral. Its Pfaffian contributes $\epsilon^{q/2}p_{\rm red}$, and the regularized **ordered** contraction after Wick subtraction is $-(\epsilon^{-1}-1)F\Pi_0 C^{-1}F^T$. Rank at most $q$ kills higher orders. Sending $\epsilon$ to zero in the undivided polynomial leaves (2). Any opposite-chirality kernel lowers the accessible rank below $q$.

For an additional row $u$ of the same chirality inserted on the left, Wick's product formula gives
$$
 \begin{aligned}
 (u\lambda):(f_1\lambda)\cdots(f_d\lambda):
  ={}&:(u\lambda)(f_1\lambda)\cdots(f_d\lambda):\\
   &+\sum_{\substack{1\le j\le d\\\mathrm{ordered\ rows}}}
       (-1)^{j-1}(-u C^{-1}f_j^T)
         :\prod_{i\ne j}^{\rm original\ order}(f_i\lambda): .
 \end{aligned}                                                        \tag{3}
$$
The sign counts the $j-1$ exchanges before contraction. Hence (2) evaluates this whole insertion by testing only $q=d+1$ and $q=d-1$. The original [untwisted adjoint index divisibility](nonabelian_center_index.md) makes only one of those values possible for odd $d$. For $d=3$ only the first line survives; for $d=5$ only the second line survives, with four remaining rows. Equation (2) keeps the exact visibility of the zero-mode rows and every nonzero singular-value factor.

### Apply the undivided one-ghost identity

Write $O$ for the smooth spectator times the Wick word pulled back to the fine fields. In the supersymmetry variation $Q_\xi\lambda=2\gamma(F)\xi/g$ has chirality $s$ because Clifford multiplication by the curvature two-form preserves chirality. Thus $f_i Q_\xi\lambda=0$. On the positive link $e=(x,\mu)$ the odd coefficient $v_{e,i}$ multiplying its left Lie derivative $X_{e,i}$ in (11) of the Ward proof is linear in gluinos of chirality $-s$: both terms pair a gluino with $C\gamma_\mu\xi$ and differ only by a color transport and the site of the spinor. On the pulled-back polynomial one therefore has exactly
$$
 Q_\xi O=\sum_{\substack{e,i\\\mathrm{positive\ links,\ color\ generators}}}
                       v_{e,i}\,X_{e,i}O .
$$
The even derivative $X_{e,i}$ commutes with the fixed fine Wick map, by differentiating its finite pairing expansion. It differentiates the spectator, every row containing the link, and the row contractions in that expansion. Each summand is a linear combination of products (3), with one row derivative or one spectator derivative. The other term in the regulated Ward identity has the same form: $(\partial_\mu^c\xi_x)^T C S_\mu(x)$ is a linear row of chirality $-s$ because the clover preserves chirality and $\gamma_\mu$ reverses it. The central difference includes the thermal seam.

For every fixed fine index $\nu$ multiply the Ward test by $\mathbf1_{\mathrm{index}=\nu}$. This is locally constant on the gapped collar support. The original weighted polynomial extends smoothly by zero, so no boundary derivative is introduced. With source expectation normalized by the original massless $Z_0$, (19) now reads
$$
 \begin{aligned}
 \sum_{\substack{x\\\mathrm{fine\ sites}}}\xi_x^TC
     \langle \mathbf1_{\mathrm{index}=\nu} B(x)O\rangle
 ={}&g\langle\mathbf1_{\mathrm{index}=\nu} Q_\xi O\rangle\\
 &+\sum_{\substack{x,\mu\\\mathrm{fine\ sites,\ directions}}}
       (\partial_\mu^c\xi_x)^TC
       \langle\mathbf1_{\mathrm{index}=\nu} S_\mu(x)O\rangle .
 \end{aligned}                                                        \tag{4}
$$
Equations (2)–(3) evaluate **each term on the right**, including all spectator derivatives. They restrict the integral to the minimal pure-chirality kernel strata in (1). For an allowed nonzero-index sector with additional opposite-chirality null vectors, its contribution to the right side is zero by the rank bound. This is an integrated identity for the full breaking on the left. No derivative of a sharp projector onto accidental-nullity strata is used. The collar force and the nonlocal cubic overlap variation remain in the bare $B$. At $d=1$ the two-row contraction agrees with the [one-current contact calculation](chiral_supercurrent_first_ghost.md). For $d\ge3$ the missing physical estimate is the size of the specified integrated cofactor in vacuum units; the selection rule supplies no smallness for that allowed sector.

### Exact separated Ward coefficient for four times an integer plus one ordinary rows

Let $d=4h+1$ with $h\ge0$. For any row component $u\lambda$ of the projected clover current $P_s S_\mu(x)$, the only allowed term of (3) contracts $u$ with one ordinary row. At fixed links with the required kernel, its undivided coefficient is therefore
$$
 p_{\rm red}\sum_{\substack{1\le j\le d\\\mathrm{ordered\ rows}}}
  (-1)^{j-1}(-uC^{-1}f_j^T)
   \operatorname{Pf}(-F_{\widehat j}\Pi_0 C^{-1}F_{\widehat j}^T),
$$
where $F_{\widehat j}$ stacks all rows except $j$. Other kernel types give zero. The current spinor row is supported at $x$, independent of the clover's neighboring gauge links. Since $C^{-1}$ is site diagonal, every summand vanishes if $x$ lies outside the fine fermion supports of all the $f_j$. Thus the unnormalized current insertion itself vanishes there on **every admitted field**, before division by the true vacuum. The central divergence vanishes if the nearest neighbors on which it is evaluated also avoid the fermion supports.

If $\xi$ and its central derivative are supported away from those row supports and $\xi$ vanishes at the endpoints of every link on which a row or the spectator depends, the right side of (4) vanishes. Its first term vanishes since each contributing $v_{e,i}$ then has both endpoints zero. The second vanishes by the preceding current calculation. This proves the exact separated identity for the full bare breaking against this family in the unrestricted massless ensemble at each cutoff. When the $d$ physical rows have pairwise disjoint fine fermion supports in disjoint terminal cells on one grid, their Gaussian contacts are zero, including the blocking noise. The same assertion therefore applies to their original ordered product. Gauge-invariant gluino rows can, for example, be contracted separately with local adjoint gauge coefficients supported in the respective regions. For disjoint regions separated from the ghost tests by a positive physical distance, these fine support conditions persist along every refinement whose rows and paths stay inside those regions. The statement is an exact vanishing in the specified chiral channel. It supplies neither a renormalized supercurrent nor a separated identity in the charge-allowed $d=4h+3$ channel.

### The other Weyl component of the same supersymmetry ghost

Fix the chirality of the ordinary probe rows to $t=\pm1$ in this section. The preceding calculation used $\xi=P_{-t}\xi$. For $\xi=P_t\xi$, both the link coefficient $v_{e,i}$ and the current contracted with $\partial_\mu^c\xi$ are instead single rows of chirality $-t$. Write $D^+$ for the inverse of $D$ on $\ker D^\perp$, extended by zero on its kernel. If $u=uP_{-t}$ is any of these rows, then the only possible Wick pairing of its one opposite-chirality coordinate is with one of the ordinary rows. On an admitted field the following identity holds before gauge integration. Writing $\mathcal I(F_{\widehat j})$ for the integral of the ordinary fine Wick word in (2), with its stated zero values at other ranks and chiralities,
$$
 \int d\lambda\,e^{\lambda^TCD\lambda/2}\,
    (u\lambda):(f_1\lambda)\cdots(f_d\lambda):
 =
 \sum_{\substack{1\le j\le d\\\mathrm{ordered\ rows}}}
    (-1)^{j-1}(-uD^+C^{-1}f_j^T)\mathcal I(F_{\widehat j}).          \tag{5}
$$
Indeed regularize with $D+\epsilon\Pi_0$. The source Wick counterterm between the $f_i$ does not use the external row. Its contraction with any $f_j$ is independent of $\epsilon$ because $u\Pi_0 C^{-1} f_j^T=0$ by chirality. Wick expansion along this first row leaves the regularized ordinary Wick word on the remaining $d-1$ rows. Taking its coefficientwise undivided limit proves (5), also when zero modes of both chiralities occur. The product in (5) is interpreted on each field via this identity; it gives no bound on an absolute inverse moment near a change of nullity.

Here $Q_\xi\lambda=2\gamma(F)\xi/g$ has chirality $t$ and must also be retained. Applying the odd derivation to the Wick word gives in addition to its link variation the sum of $(f_j Q_\xi\lambda)$ times the remaining Wick word, with sign $(-1)^{j-1}$ and with the original scalar spectator. This follows by differentiating each monomial of the fixed fine Wick map with the fermionic derivative; the removed row is contracted with the even curvature shift. Every such term is supported by (2) on a pure $t$ kernel of dimension $d-1$, as are all link and current terms by (5).

Consequently for $d=3\bmod4$ the **entire matching-chirality one-ghost reading vanishes**, with no separation requirement, since $d-1$ cannot be the absolute index. Only the opposite component can contribute, through the signed index $\nu=t(d+1)$. For $d=1\bmod4$ both ghost components are determined on the right of (4) by $\nu=t(d-1)$ with minimal nullity, including the vacuum when $d=1$. Thus (1) selects a single signed index even for an arbitrary superposition of the two Weyl components, by linearity in the commuting ghost. The contact support proved for the opposite component at $d=4h+1$ uses the site-diagonal $C^{-1}$. Formula (5) retains the generally nonlocal complementary inverse for the matching component. This accounts for both Weyl parameters at ghost degree one while leaving the mixed term at degree two and the unrestricted magnitude of the selected moments open.

Signed by OpenAI Codex.
