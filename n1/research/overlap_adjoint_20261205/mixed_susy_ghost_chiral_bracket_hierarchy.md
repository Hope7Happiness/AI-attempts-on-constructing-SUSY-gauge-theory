# The opposite-Weyl SUSY bracket on the chiral source hierarchy

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E13/E15. Input main `4213b81e9e8bc7bd2fbf98516ab76115e48694c3`. On the original massless thermal adjoint-overlap lattice let $\xi,\eta$ be commuting SUSY ghosts of opposite Weyl chiralities, with the antiperiodic spin seam. Write $\mathcal L=Q_\xi Q_\eta+Q_\eta Q_\xi$ for the mixed even bracket of the [regulated odd changes (11)](ward20_current_and_defect.md). For a Wick-subtracted probe with $d$ ordinary rows of chirality $t=\pm1$, any smooth gauge-dependent coefficients, and the actual multi-resolution physical row normalization, the undivided Berezin integral of $\mathcal L O$ vanishes unless $d$ is even and the kernel is purely of chirality $t$ with the following signed fine index:
$$
 \nu=
 \begin{cases}
  t d,&d=0\bmod4,\\
  t(d-2),&d=2\bmod4.
 \end{cases}                                                          \tag{1}
$$
An allowed kernel of dimension zero means the field is invertible. For an allowed nonzero index its nullity must be $|\nu|$. This is a necessary support condition on the physical closure test. It concerns the actual field transformation in the antifield-linear part of the mixed ghost equation. Matching it to translations, gauge variations and the BV equation-of-motion and quantum terms is a further requirement.

### Fields produced by the original mixed variation

Use the positive-exponent Berezin sign, clover $F$, color generators $T_i$, and link coefficients $v_{\xi,e}^i$ from (11). With $e$ a positive link the exact mixed action is
$$
 \begin{aligned}
 (\mathcal L U_e)U_e^{-1}
  &=(Q_\xi v_{\eta,e}^i+Q_\eta v_{\xi,e}^i)T_i
            -v_{\xi,e}^i v_{\eta,e}^j[T_i,T_j],\\
 \mathcal L\lambda
  &=\frac2g\{\gamma(Q_\xi F)\eta+\gamma(Q_\eta F)\xi\}.
 \end{aligned}                                                        \tag{2}
$$
Products with color basis labels in the first line contract coefficients against the specified basis (and its brackets). The minus sign follows from differentiating $v_{\eta,e}^j T_j U_e$ with the odd left derivation, then moving $v_{\eta,e}^j$ past $v_{\xi,e}^i$. Each $v$ is linear in gluinos of chirality opposite its own ghost. In $Q_\xi v_{\eta,e}$, the explicit gluino variation inserts the even curvature shift and leaves a gauge-only coefficient; differentiating the color transport inserts one gluino of each chirality. The bracket term has the same two-fermion content. The first line is thus gauge only plus a sum of terms with exactly one gluino of each chirality. In the second line the spin chirality of the output is that of the ghost multiplying its curvature variation; the input gluino has the same chirality because the two ghosts are opposite. Denote the resulting gauge-dependent even linear map on gluinos by $K$ in $\mathcal L\lambda=K\lambda$. It preserves each chirality. All clover links and both spinor endpoints are varied in (2).

Use the fixed fine Wick map with ordered contraction $-C^{-1}$ after integrating the original block noises, as in [the one-ghost calculation](one_susy_ghost_chiral_index_selection.md). Denote the resulting Wick word of an ordered row list $F=(f_1,\ldots,f_d)$ by $W(F)$ and its undivided Berezin integral by $\mathcal I(F)$; the same list inside matrix products denotes the stack of its rows. On a fixed field $\mathcal I(F)$ vanishes unless $d=q=\dim_{\mathbb C}\ker D$ with all kernel directions in the selected chirality. In that case
$$
 \mathcal I(F)=p_{\rm red}\operatorname{Pf}(-F\Pi_0 C^{-1}F^T)
$$
with the actual reduced Pfaffian and kernel projection. This includes $d=q=0$. An even link derivative $X_{e,i}$ commutes with the fixed Wick map and differentiates the gauge spectator and every gauge-dependent row. The uncontracted chirality of all $d$ ordinary rows is preserved by such differentiation.

### Two extra rows, with every zero stratum retained

Order a mixed link-coefficient monomial with an opposite-chirality row $u$ first and a selected-chirality row $v$ second, taking the minus sign if these two odd factors have been exchanged. Let $D^+$ be the inverse on $\ker D^\perp$ extended by zero on the kernel. Denote the integral of $(v\lambda) W(F)$ by $\mathcal J(v;F)$. By Wick multiplication,
$$
 \mathcal J(v;F)=\mathcal I(v,F)
    +\sum_{\substack{1\le j\le d\\\mathrm{ordered\ rows}}}
      (-1)^{j-1}(-vC^{-1}f_j^T)\mathcal I(F_{\widehat j}).
$$
Here a hat removes the indicated row and every retained row keeps its original order. Exactly, the undivided integral of $(u\lambda)(v\lambda)W(F)$ is
$$
 (-u D^+C^{-1}v^T)\mathcal I(F)
 +\sum_{\substack{1\le j\le d\\\mathrm{ordered\ rows}}}
     (-1)^j(-uD^+C^{-1}f_j^T)\mathcal J(v;F_{\widehat j}).           \tag{3}
$$
To see this evaluate the Gaussian with $D+\epsilon\Pi_0$. Its contraction of $u$ with $v$ or any $f_j$ is independent of $\epsilon$, since the kernel projection has no cross-chiral block. The ordinary Wick counterterms contain no $u$; expanding its unique pairing leaves the remaining Wick polynomial or $(v\lambda)$ times that polynomial. The sign counts the positions between the paired factors. Taking the limit of the undivided coefficients gives (3) even for a mixed accidental kernel. No absolute moment of $D^+$ was used. Formula (3) allows only $q=d$ or $q=d-2$, of the selected chirality. For $d=0$ its sum is empty.

The gauge-only coefficient in (2) multiplies a derivative containing $d$ Wick rows, which requires $q=d$. The two-fermion coefficient times the derivative has exactly the form (3). Finally the gluino variation acts through the odd left derivative multiplied on the left by $K\lambda$. Each removed ordinary row $f_j$ therefore introduces $(-1)^{j-1}(f_j K\lambda)W(F_{\widehat j})$, whose integral has the same two possible kernel dimensions. These arguments apply termwise to a smooth spectator times the word. Pure chiral kernels have $q=|\nu|\in4\mathbb Z$ with $\nu=tq$ in the index convention $\operatorname{Tr}[\mathrm{chir}(1-D)]$. This proves (1). In particular all two-row mixed-bracket insertions have vacuum-index support and the four- and six-row tests both select the original charge-four sector. Additional paired null vectors cannot supply a term.

### When the gauge coefficients are independent of the links

For fixed fine rows and constant spectator the link derivative in (2) drops out. Moving the row $f_j K$ back to its original place in the preceding formula gives the exact fieldwise expression
$$
 \begin{aligned}
 \int d\lambda\,e^{\lambda^TCD\lambda/2}\mathcal L W(F)
 ={}&\sum_{\substack{1\le i\le d\\\mathrm{ordered\ rows}}}
       \mathcal I(f_1,\ldots,f_i K,\ldots,f_d)\\
 &-\sum_{\substack{1\le i<j\le d\\\mathrm{row\ pairs}}}
 (-1)^{j-i-1}
  f_i(K C^{-1}+C^{-1}K^T)f_j^T\,
       \mathcal I(F_{\widehat i\widehat j}).
 \end{aligned}                                                        \tag{4}
$$
The covariance in the second line is the variation of the ordered Gaussian pairing; for two rows its sign is fixed by differentiating the ordinary product with its constant subtraction held fixed. At $d=4h$ only the first line can survive. At $d=4h+2$ only the second line can survive, including exact charge-four six-field tests. Equations (1)–(4) extend by linearity to invariant color contractions. A physical row containing a variable transport uses the full (3), even if its external test covector is constant.

Each original odd change has Haar–Berezin divergence zero by the link endpoint and curvature-shift calculation in (13) of the Ward proof. Their even bracket has zero divergence by the graded divergence identity, directly obtained by applying the two integration-by-parts identities successively. Let $\rho$ be the original unintegrated gauge–Majorana density, including every collar. On each fine index sector,
$$
 \int dU\,d\lambda\ \mathbf1_{\mathrm{index}=\nu}
                \rho\,\mathcal L O
  =-\int dU\,d\lambda\ \mathbf1_{\mathrm{index}=\nu}
                (\mathcal L\rho)\,O .                                \tag{5}
$$
The sector is locally constant on the gapped collar, with smooth weighted zero extension. In the interior where $\rho=e^{-S_{\rm total}}$ the density on the right is $(\mathcal L S_{\rm total})\rho$ after the displayed minus sign. Cross products of the two odd first variations cancel in the anticommutator. Equation (5) transfers (1) to the integrated mixed action variation without differentiating a projector onto an accidental-nullity stratum. It retains the full seam and both original gauge and gluino terms. The allowed-sector residues are explicit; their cancellation with the translation and the remaining BV terms on the unrestricted hierarchy is open.

### Separated ghost profiles at degree $4h+2$

Suppose the fermion support of each ordinary row is contained in a fixed set of sites, uniformly for all gauge fields. Every link derivative of that row has the same support bound. If $d=4h+2$ and both ghost profiles vanish at distance at most one lattice edge from the union of these sites, the undivided Berezin integral of $\mathcal L O$ vanishes at **every admitted gauge field**, even for a spectator depending smoothly on all gauge links.

Indeed a gauge-only term in the first line of (2) multiplies $d$ ordinary Wick rows; $\mathcal I(F)$ is identically zero at this degree by index divisibility, including when a row was differentiated. The two-fermion coefficient at a link has both fermions at endpoints of that very link. This follows directly from (11): only its own adjoint transporter is differentiated in its link coefficient, and the Lie bracket also uses only its own endpoints. If the link touches a row's support, both profiles at both endpoints vanish, so its mixed coefficient is zero. If the link misses the support of all rows, $v C^{-1} f_i^T=0$ for its selected-chirality endpoint row $v$, also for differentiated ordinary rows. At degree $4h+2$ only the contraction terms of $\mathcal J$ in (3) can contribute. They all contain this site-diagonal contact. Finally the output of $K\lambda$ in the second line of (2) is multiplied at each output site by $\xi$ or $\eta$ there. Every $f_i K$ is zero since both profiles vanish on its support. These three facts exhaust the bracket, including all derivatives of the spectator. The same conclusion transfers to the sector-integrated mixed action variation by (5). Pairwise disjoint fine fermion supports in distinct cells at the same physical resolution have no ordinary Gaussian contacts, so the assertion applies to their unmodified physical product as well. The support restriction is on the **ghosts relative to the fermions**; the gauge part of the observable may extend into the support of both ghosts.

Signed by OpenAI Codex.
