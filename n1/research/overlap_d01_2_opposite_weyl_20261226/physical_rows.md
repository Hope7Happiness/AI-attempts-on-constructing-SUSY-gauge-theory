# Opposite-Weyl propagation with Borel profiles on a growing observed graph

Issue [908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908). All relative source pins use **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**. The symbols $a,d,n,y,\mu,\mathcal Z,\mathbb E_0$ have the meanings in [README](README.md). Use the actual four-sign fit throughout. The result extends [paths §§1–3](../overlap_adjoint_20261205/overlap_spectrum_paths_dec25.md), which uses deterministic row data and allows a spectator after the estimate. The new dependence **inside** the sums can select distinct spin-color data at every site after observing a growing graph.

## 1. Rows, phases and the bound

Fix a largest auxiliary observing level $s$. Include its actual gauge history $A_s$ through level zero, as in [sewing §1](../overlap_adjoint_20261205/overlap_mixed_sewing_dec25.md). Let $W$ consist of the fundamental link products on the grid of ternary width $H$ and a fixed finite polygon list of [angles §1](../overlap_adjoint_20261205/overlap_spectrum_angles_dec25.md), using the prescribed lifts and rounding. It is enough for the latter list to consist of a bounded number of monotone lifted pieces of bounded physical length, with only their endpoint products observed. Assume
$$
             a^{-1/2}\le H,\qquad H\mid L^{N-s}.
$$
In particular take the **actual** first ternary width with $aH\ge y^{-3}$ of [AP graphs §1](../overlap_adjoint_20261205/overlap_ap_graphs_dec25.md). All fixed measured grids are covered eventually. The estimate does not require Haar replacement on a grid of width $H$. Let $\mathscr O=(W,A_s)$.

For each $h=3^k\le n/32$ and cell $X$ with its original root, write
$$
 f_h(v)=h^{-2} w_{h,X}\,p_{h,X,v}(\mathscr O)\,R_{h,X}(v)
                  \qquad (v\in X),\qquad f=\sum_h f_h.             \tag{10}
$$
The nonnegative **deterministic envelopes** have $\sum_{h,X}w_{h,X}^2\le1$. Each $p$ is a chiral row of norm at most one, bounded Borel on the whole observed graph and history. The paths $R$ are the actual signed descending adjoint transports, or fixed coordinate-monotone paths inside the cell, chosen before observation. The same choices of signs, site bases, orientation and charge matrix $C$ apply on all widths. A bounded number of such path rules may be superposed at a fixed cost. For a noisy tag the within-cell profile is constant in the root frame and the additional noise budget of [AP measured §1](../overlap_adjoint_20261205/overlap_ap_measured_dec25.md) stays in force. In particular the physical tests with $u_h=ah$ have
$$
        f_h=u_h^2 F_h Q_h,\qquad
        \sqrt{a}\, f_h=u_h^{5/2}h^{-1/2} F_h Q_h.
$$
In this case one can use $w_{h,X}=u_h^2\sup_{\mathscr O}\|F_h(X)\|$. This includes the physical quadrature of bounded pointwise Borel profiles at any one width with a fixed $d$ factor. A pointwise bound on the sum of the squares **after** a graph draw need not imply this envelope condition.

Let the second physical row be $\sqrt a\,g$ of the opposite chirality, initially in the same class. For distinct heights $c$ of $|D|$ let $T_c$ denote the original fine quadratic source coefficient, with its first row filtered by $E_c$. For $u\ge0$ define
$$
  \mathcal V_u(f,g)=\mathcal Z^{-1}\int
                  \sum_{0\le c\le u}|T_c|\,d\mu .
$$
Then after the fixed-period delay,
$$
 \boxed{\quad \mathcal V_1(f,g)\le C_{s,d} a^{1/8},\qquad
              \mathcal V_{a\delta}(f,g)\le C_{s,d}\delta a^{1/4}
                               \quad(\delta\ge0).\quad}             \tag{11}
$$
The bounds allow an additional separate spectator of modulus at most one at **each height**, depending on all links and draws, or any measurable coarsening or phases. In particular they bound the expected absolute variation before gauge cancellations. Fixing or refining the physical window needs no reselection. At the physical separation of two supports the same bounds apply, and they hold at coincidence. With any second row satisfying $\mathbb E_0\|g\|^2\le1$, regardless of its dependence on links and draws, the full bound still holds. The special low-window improvement needs both resolvent estimates.

To see the algebra, the donor half normalization gives $D+D^\dagger=2D^\dagger D$, $D^\dagger=\Gamma D\Gamma$ and normality. Thus on the invertible set $D^{-1}=1+K$ with $K^\dagger=-K$, $\Gamma K\Gamma=-K$, and $K^\dagger K=|D|^{-2}-1$. The $E_c$ preserve chirality and $E_c^TC=CE_c$. The identity term gives [the same-Weyl formula](../overlap_adjoint_20261205/chiral_two_point_spectral_variation.md) there, while the opposite pair keeps exactly
$$
                  T_c=a p_0 f E_c K C^{-1}g^T .
$$
On a singular field use the filtered row in the undivided polynomial. The result is zero since two rows cannot saturate four coordinates. Denote by $\mathcal M(f)=\|H(f)\|_\mu^2$ the full positive evaluation in [local trace (2)](local_trace.md), with $H(f)$ there distinct from the width $H$. By orthogonality and Cauchy–Schwarz on heights and histories,
$$
 \mathcal V_1(f,g)\le a \sqrt{\mathcal M(f)\mathbb E_0\|g\|^2},
 \qquad
 \mathcal V_u(f,g)\le a u\sqrt{\mathcal M(f)\mathcal M(g)}.          \tag{12}
$$
Use $\sqrt{1-c^2}/c\le 1/c$ or $\le u/c^2$ on the selected heights, charging $1/c$ to each leg in the second case. These arguments apply to degenerate heights without choosing a preferred eigenbasis. The distinction between the full two-row source and the four-row norm is needed on rank-deficient fields.

## 2. An estimate uniform in the observed profiles

We prove
$$
             \mathcal M(f)\le C_{s,d}a^{-7/4},\qquad
             \|f\|^2\le C_d(1+\log n).                             \tag{13}
$$
Only the second bound uses coisometry or the direct cell count followed by Cauchy–Schwarz in widths. Prove the first at one width, with $\sum_Xw_{h,X}^2=1$ by homogeneity. Write $F(v)=h^{-2}w_{h,X}$, so $\sum_vF(v)^2=1$ and $\sum_vF(v)\le n^2$. We use $\alpha=2-4\varepsilon$ and $A=C_d y^{2\varepsilon}(1+b)^{2\theta}$ of local trace (3)–(5).

**Small widths, $h\le a^{-1/3}$.** A rotation at one cell root outside the observed vertices leaves $W$ fixed, including when the root is internal to a polygon. It also fixes $A_s$ since the embedded auxiliary sites lie in $\Lambda_{L^{N-s}}\subset\Lambda_H$, by [sewing (1) and §2](../overlap_adjoint_20261205/overlap_mixed_sewing_dec25.md). Here one rotates the sampled history covariantly as well, using [AP transfer §1](../overlap_adjoint_20261205/overlap_ap_transfer_dec25.md). All interior rotations of an open transport cancel. The quadratic form defining $\mathcal M$ is gauge covariant since $D$ and $\Pi$ are, and the mixed term between this cell and any other has one adjoint matrix at that root. Its Haar integral is zero. This argument is on the whole unfiltered square. Even a site on a second path introduces no unpaired rotation at its interior.

The sum of the separate squares on unobserved roots costs at most $C A h^{4-\alpha}$ by local trace (5) on each cell, followed by the sum of $w_{h,X}^2$. The observed roots number at most $C[(n/H)^4+1]$. On their union use the same estimate **once**, with support size at most $C h^4[(n/H)^4+1]$. Since $n=d/a$, this size is at most $C_d a^{-10/3}$. The total bound is at most
$$
                    C_d A\,a^{-(10/3)(1-\alpha/4)} .               \tag{14}
$$
This is why an arbitrary Borel function of the observed links is allowed but conditioning on every microscopic link at the outset would fail.

**Larger widths.** Put $D_*=\lceil a^{-1/20}\rceil$. Exclude temporarily the sites within $20D_*$ of a cell face, of the root of their own cell or of the fine bonds making up $W$. Include all choices of lifts at their actual discretization. In each cell the fraction removed is at most
$$
 C\left[D_*/h+(D_*/h)^3+(D_*/H)^3\right]\le C a^{17/60}.          \tag{15}
$$
The faces give the first term. For the grid, the tubes parallel to one axis constrain the other three coordinates to within $O(D_*)$ of $H\mathbb Z$. In an enlarged cell this gives at most $C(1+h/H)^3$ tubes, each of volume $C h D_*^3$. A monotone polygon piece in a lifted enlarged cell has length at most $C h$ there. Cover it by $O(h/D_*)$ balls of radius $C D_*$. The fixed physical length gives only a bounded number of lifts. The root costs $O((D_*/h)^4)$. This proves (15). The squared $\ell^2$ envelope on the excluded sites is at most $C a^{17/60}$ by the per-cell count. Local trace (5) with all $n^4$ sites bounds their part of $\mathcal M$ by
$$
                        C_d A a^{-2-4\varepsilon+17/60}.           \tag{16}
$$

On the other sites separate the $p_0$ identity term in (2), of cost at most one. Expand the full-pair form in the two sites $v,z$ of the first line and sum the second coordinate line at $x$. For $\rho(v,z)\le100D_*$ local trace (4), applied to the absolute polarized integrals as in its proof, gives $C A D_*^{4-\alpha}$ by the row sum. For $\rho(v,z)>100D_*$ we claim that for each $x$ and each second line, the **signed** integral of the polarized summand after removal of $F(v)F(z)$ is bounded in vacuum units by $C_{s,d}a^{32}$.

For this last claim use the construction of [paths §1](../overlap_adjoint_20261205/overlap_spectrum_paths_dec25.md) with [conditional (3)](../overlap_adjoint_20261205/overlap_division_conditional_dec25.md) and [AP measured §2](../overlap_adjoint_20261205/overlap_ap_measured_dec25.md). Here are the geometric and conditioning details.

1. In a common cell use the longer of the two monotone paths. If a point on the other path is within $10D_*$ of the longer endpoint in maximum distance, then the remaining length on the other path is at most $40D_*$ by comparing their taxicab distances to the same root. This contradicts the separation of endpoints. The longer path has length at least $50D_*$. In different cells either endpoint has distance greater than $20D_*$ from the other cell, and the path has length greater than $20D_*$ by the root exclusion.
2. On that path take the two stretches from $D_*$ to $2D_*$ and from $5D_*$ to $6D_*$ steps back. Each misses the other path and all bonds observed by $W$. Monotonicity gives distance at least $D_*/4$ from the endpoint and at least $3D_*/4$ between stretches. One is at distance at least $D_*/4$ from $x$, including when $x$ coincides with an endpoint. The second coordinate line only uses the site $x$.
3. In the selected stretch use $b'=\lceil1600\log(1/a)/\log y\rceil$ successive segments each with $\lceil C_1\beta_{\rm bare}\log\beta_{\rm bare}\rceil$ selected links, spaced by a sufficiently large fixed multiple of the conditional window diameter. Use gaps of $\lceil 300a^{-1/100}\rceil$ steps. Since $\beta_{\rm bare}\asymp y\asymp\log(1/a)$ the whole length is $o(D_*)$, and $4+b'\le a^{-1/2000}$ eventually. The maximum-distance separation $30a^{-1/100}$ required between segments and from the four sites holds after losing one bond endpoint. Within a segment choose the fixed spacing to give distance greater than $C_L$ in the conditional lemma, using the factor four between path length and maximum distance.
4. Expand into a bounded number of spin and color entries of the four-slot centered word, with signs from the two chiralities. A path or its conjugate crosses the selected bonds once. Its partner path, the $W$ data and all Borel coefficients are fixed under those bond variations with the conditioned history held fixed. $A_s$ uses only the later arguments. Apply conditional (3) at the fixed level $s\le N/4$, testing the **empty output coordinate** of the retained ket. By [retained §1](../overlap_adjoint_20261205/overlap_division_retained_dec24.md) that coordinate is exactly the original four-slot coefficient. The bound is $K'_s[C 5^{13/100}y^{\varepsilon/2}]^4y^{-b'/32}\le C_{s,d}a^{32}$. This controls either choice of the second chirality, also on the four-slot saturation terms as part of the undivided word. No derivative acts on a spectral projection or on a Borel coefficient.

There are $6n^4$ second lines, and the sum over the first two sites costs at most $n^4$. Hence the far part is bounded by $C_{s,d}a^{32}n^8$. The absolute value on a polarized integral was taken **after** that integration. The positivity in (2) then pays (12), whose absolute values are **inside** the integral. No such passage is asserted for arbitrary signed inverse observables.

Use the triangle inequality in the $H$ norm to restore the excluded sites. The largest growth exponent from (14), (16) and the near row sum is at most $2+4\varepsilon-17/60<7/4$. Sum widths by Cauchy–Schwarz with the deterministic square budget. The logarithm, $A$ and also the logarithm in the second bound of (13) fit in this strict slack. More explicitly $\mathcal M(f)(1+\log n)\le C_{s,d}a^{-7/4}$. This proves (11)–(13).

The same growing graph can be used for a fixed number of rays from prescribed anchors on the common half-period lift, with site envelope $C a^2$ and independently chosen Borel data at each site. The bad tubes around $W$ have fraction $O((D_*/H)^3+(D_*/n)^3)$ on the torus and the anchor ball costs $O((D_*/n)^4)$. With one anchor the common-root argument above applies to the remaining endpoints. Sum anchors by the triangle inequality. Within-cell four- and six-run paths obey the same monotonicity condition with their actual lengths. For the sixteen fixed local columns with their **original deterministic profiles**, the invertible part of (13) holds by [local (4)](../overlap_adjoint_20261205/overlap_spectrum_local_dec25.md) and its AP transfer. For these columns the $r=4$ same-chirality term in $\mathcal M$ need not be estimated, since (12) only needs the invertible part of the norm. For clarity the claim in this last application is (11) with that restricted norm. General link-dependent local stencil functions are not assumed fixed on the selected passages.

**One auxiliary end.** Take $L_{\rm out}$ to be a unit output test applied to the actual column $B_s$, including its wave and gauge history, in the other chirality. At fixed $s$ use [variation §2–3](../overlap_adjoint_20261205/overlap_division_variation_dec24.md) and the signed bound in [AP raw (3)](../overlap_adjoint_20261205/overlap_ap_raw_dec25.md). The same Schur product starting at fixed $s$ gives
$$
    \|B_s\|\le L^{-(N-s)/2}
             \exp(C S_y(1+\log y))\le C_{s,d}\sqrt a\,a^{-1/72}
$$
where $S_y=\exp((\log\log y)^2)$. Indeed $S_y(1+\log y)=o(\log(1/a))$. The first inequality in (12) with $g=L_{\rm out}/\sqrt a$ therefore gives
$$
           \mathcal V_1(f,L_{\rm out}/\sqrt a)\le C_{s,d} a^{1/9}.
$$
This includes every sharp subwindow and the shared-history dependence of the second test. There is no extra physical dilation on $B_s$. Only the first row uses (10).

## 3. Restoring the physical source

In the original ordered source exponent the ordinary fine identity on two widths is $a f_h C^{-1}g_{h'}^T$. The shared births contribute
$a(\min(h,h')-1) f_h C^{-1}g_{h'}^T/2$,
with the true common transports. Both vanish here by opposite chirality. No independent noise is added to a noiseless row. With equations first retain the mixed contact $f_h C^{-1}g_{h'}^T$ and the full equation self subtraction of [AP measured (1)](../overlap_adjoint_20261205/overlap_ap_measured_dec25.md), without marking them. The field-order two-point value has the negative of the source sign. In a larger word one must restore the **whole** contact exponential and the full kernel top, including all assignments to the remaining rows, as in [saturation (1)](../overlap_adjoint_20261205/overlap_mixed_saturation_dec25.md). No higher coefficient bound follows merely by multiplying (11).

On the stated two-row class both the physical low window and any complement are controlled at the same parameters by (11). In particular the high summation can also use the smooth bounded filter of [separation §2](../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md). Specifically, put $\ell_\beta=1+\log\beta_{\rm bare}$, $\lambda=a\sqrt{\beta_{\rm bare}}\,\ell_\beta^{3/2}$ and $\Lambda=2a\beta_{\rm bare}\ell_\beta^2$ in that filter. The part $b_\lambda(|D|)K$ on (10) costs at most $C_{s,d}\beta_{\rm bare}\ell_\beta^2a^{1/4}$ by (11) with $\delta=\Lambda/a$. It still vanishes with the summation loss of (20) below. The complementary $(1-b_\lambda(|D|))K C^{-1}$ is defined by zero on the kernel. Between site supports at fixed positive physical distance its operator norm is $O_{\Delta,P}(a^P)$ for any $P$ by separation (3) since the Wilson gap, lifted range bound and $\beta_{\rm bare}/\log(1/a)$ hypotheses hold here. Multiplying by the source norms and taking the vacuum average keeps arbitrary polynomial decay. This last assertion concerns the **summed** high filter. Its separate high cross use on renormalized insertions retains the support and contact restrictions in separation §2. A sum of factorized tests with summable products of the envelope norms is allowed by linearity. This includes smooth joint position kernels multiplying such row types with bounded graph-dependent coefficients, by an absolutely convergent Fourier expansion on the fixed torus after stripping the four spin signs on each lift. For example ten joint bounded derivatives give summable Fourier suprema in eight variables. For general two-site gauge kernels on unrestricted finer widths the projective argument needs this uniform decomposition. Section 5 gives a separate conclusion on the observed grids.

For two rows before the $\sqrt a$ factors with deterministic site envelopes of counting norm one on at most $m_f,m_g$ sites, local trace (1),(5) also give
$$
 \mathcal V_{a\delta}(f,g)
 \le C_d\,\delta a^2
       \prod_{j=f,g}
         \min\{\sqrt{m_j M(a\delta)},\,\sqrt{A m_j^{1-\alpha/4}}\}.
                                                                    \tag{17}
$$
Use projected norms in the second bound of (12). The first choice in the minimum uses the coordinate triangle inequality and $\|F_j\|_1\le\sqrt{m_j}$. This permits completely arbitrary link dependence, with the stated envelopes.

## 4. What is left at larger source powers

For true physical rows $L_1,L_2$ **including** their powers, put $J_i(u)=\mathbb E_0\|L_i D^{-1}E_u\|^2$. The per-pair sufficient test from (12) is $u\sqrt{J_1(u)J_2(u)}$. A uniform bound on $aJ_i(a\delta)$ for each end would suffice for a linear $\delta$ estimate. It is not a necessary condition. Equations (11)–(13) give even a positive spacing power for the measured ordinary rows. The following two losses must be kept separate.

* For the raw odd renormalized rows at microscopic birth the envelope in [bottom §2](../overlap_adjoint_20261205/overlap_spectrum_bottom_dec25.md) is $Q(y)a^{-3/2-1/100}$ times the **undilated** local row. The integrated estimate there gives cost $C_d Q'(y)u a^{-3-2/100}$. At $u=a\delta$ the unfunded power is $a^{-2-2/100}$. The local trace (1) on individual coordinates cannot be applied as an operator norm to a coherent sum over $O(a^{-4})$ coordinates.
* The auxiliary rows $B_s$ include all the moving wave, smoothing and conditional factors. They are not (10). [Sharp (2)–(4)](../overlap_adjoint_20261205/overlap_window_sharp_dec25.md) and [height §§1–2](../overlap_adjoint_20261205/overlap_window_height_dec25.md) use a separate mass-response unit $q_N$ with $a/q_N\asymp 1+N$ on their stated fit. Even granting the same estimates here would cost $C_{s,d}\delta(1+N)$ at $u=a\delta$. The bound at $u=q_N\delta$ does not remove this loss. This paper uses neither an identification of the spin laws nor the mass-height conversion as an input.

A further estimate must see the physical row overlap with the low eigenspaces, or prove cancellation in the required observable topology. For example a direct next test on the odd row $f$ of bottom §2 is an integrated bound on $\|fD^{-1} E_{a\delta}\|^2$ of order $a^{2+2/100}/Q(y)^2$ for the worst orientation cost. The positive full-row estimate includes short-distance contributions which would need to be removed before trying this test. No claim of full D01.2 follows.


## 5. Simultaneous matrix estimate and arbitrary bounded two-site tables

Stack rows (10) into $F$ on one chirality and $G$ on the other. For this paragraph $F,G$ exclude the $\sqrt a$ factors. Let $W_F^2$ be the sum of the squared deterministic budgets of all rows, and likewise for $G$. Let $\mathbb T_c$ be the full rectangular matrix of undivided two-source coefficients between them. Its entries are $T_c$ of §1. With trace norm on that matrix,
$$
 \begin{aligned}
 \mathcal Z^{-1}\int\sum_c\|\mathbb T_c\|_1\,d\mu
                                  &\le C_{s,d} W_FW_G a^{1/8},\\
 \mathcal Z^{-1}\int\sum_{c\le a\delta}\|\mathbb T_c\|_1\,d\mu
                                  &\le C_{s,d} W_FW_G \delta a^{1/4}.
 \end{aligned}                                                       \tag{19}
$$
For each positive height factor the matrix on the invertible set through $F E_c$ and $(G E_c)^T$. The middle operator has norm $s_c/c$, as in [sharp (1)](../overlap_adjoint_20261205/overlap_window_sharp_dec25.md), a pointwise identity. The trace norm product bound uses the two Hilbert–Schmidt norms, hence summing their **squares** in (12) just adds the separate row estimates of (13). The logarithm in the first estimate is already accounted for there. Singular fields contribute zero to this two-source matrix. This proves (19) without a dimension constant. Each height can now be tested with any matrix of operator norm one depending on all original data. Put differently, phases are not required to be common to the different output directions.

In the actual physical cell table, take every elementary chiral component in each measured cell $X$ with its full $\sqrt a\,u_h^2$ factor. Allow a bounded number of profiles and path prescriptions from (10) per component. At **one** width the budget squared is at most $C u_h^4(n/h)^4=C d^4$. For **all** widths together it is at most $C d^4(1+\log n)$, also when the intra-cell Borel profiles are chosen separately. Thus even the whole trace norm in (19) tends to zero. The actual noisy tags still have their shared births, whose opposite-chirality part is zero.

There is a consequence for joint kernels that need not factor. On the actual observing grid $aH\in[y^{-3},3y^{-3})$ take the entire physical table on widths $h\ge H$. Its number of components is bounded by $C\sum_{h\ge H}(n/h)^4\le C_d y^{12}$ by ternary summation. A rectangular table $J_c$ of entries bounded by one has operator norm at most the square root of the product of its two dimensions. Hence on these widths even
$$
 \mathcal Z^{-1}\int \sum_{c\le a\delta}\sum_{i,j}
               |(\mathbb T_c)_{ij}|\,d\mu
   \le C_{s,d} y^{12}(1+\log n)\,\delta a^{1/4}.                   \tag{20}
$$
Indeed dualize entry by entry at each field and height, then use (19). The corresponding full bound has $a^{1/8}$ instead of $\delta a^{1/4}$. Thus a bounded Borel connector or arbitrary table depending on the two cells and the links is allowed there, including at fixed separated physical supports. The table can vary with the cutoff. The restriction on general joint tests in §3 concerns unrestricted finer widths. This argument supplies no such entrywise bound on the entire microscopic table.

## 6. Order of limits

For this class the normalized fine two-row contributions converge to zero first at each fixed $d$, hence also in the subsequent period limit. The low-window estimates are linear in $\delta$ and apply at the same cutoffs as the complementary bounds. At fixed $s$ and fixed profile and geometric bounds one can keep even the entrywise estimates of (20) at $\delta a^{1/5}$ and $a^{1/10}$, respectively, with constant one **after a period-dependent delay**. For each selected $d$ increase the existing onset until $C_{s,d}y^{12}(1+\log n)\le a^{-1/40}$ for every later selected cutoff. This exists since $y\asymp\log(1/a)$, and $1/4-1/40>1/5$. The same observation applies to (19) with the above physical budgets. The one-auxiliary-end bound of §2 can be weakened to $a^{1/10}$ by a further such delay. For local trace (1a) the leading $u^2$ constant of §5 there is absolute. Absorb the remaining $d$ dependence into $y^{-48/100}$ in place of $y^{-49/100}$ after delay. These are statements on the existing ordered family with larger onsets. They give no estimate for arbitrary simultaneous growth before those onsets, and make no new fit or choice of targets.
