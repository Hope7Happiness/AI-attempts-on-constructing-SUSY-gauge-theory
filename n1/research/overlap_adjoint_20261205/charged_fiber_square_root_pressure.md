# Square-root pressure bound on every prescribed terminal gauge fiber

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Use the exact Haar disintegration of the [conditional charged pressure theorem](conditional_charged_pressure.md) at any specified array $W$ of straight fundamental terminal products, including center-valued arrays. Keep $N=32b$, $b=3^j$, $V=N^4$ and $\beta/\log N$ in a fixed compact subinterval of $(0,\infty)$. Write $Z_{T,k}(W)$ for the full massless terminal top on fine index $4k$, $Z_{B,k}(W)$ for the physical purely chiral source of strength $x_b^{2|k|}$ with $x_b=2/(b+1)$ on this index, and $Z_{B,0}(W)=Z_0(W)$ for the massless vacuum density on the fiber. In the common shifted Wilson and collar units, $Z_1$ is the unrestricted pure gauge integral and $p(1)$ is the free thermal Pfaffian. For every integer $|k|\le r/8$ at the fixed terminal complex rank $r=12\cdot32^4$, uniformly over $W$ at sufficiently large cutoff,
$$
 \left|\log\frac{Z_{B,k}(W)}{p(1)Z_1}\right|
 +\left|\log\frac{Z_{T,k}(W)}{p(1)Z_1}\right|
 \le C_r V\frac{1+\log\beta}{\sqrt\beta}.                              \tag{1}
$$
The same estimate holds with the exact vacuum $Z_0(W)$ on that fiber, or the unrestricted original massless $Z_0$, in both denominators after adjusting $C_r$. At $|k|=1$ the qualifying specific pair of terminal quaternionic lines in the [prescribed-fiber detector](prescribed_terminal_fibers.md) retains its lower estimate at the physical strength, including the original $b^{-2}$ for the corresponding ordered connected quartic.

### Positive upper bound at fixed products

Let $L$ be the largest ternary power at most $\varepsilon\sqrt\beta$, with the fixed small $\varepsilon$ of the [open-box estimate](square_root_terminal_pressure.md). Eventually $L\mid b$. Partition aligned with the terminal roots. Fix forest links by site changes trivial at every forest root, placing terminal sites at such roots. On each terminal line trade its last fine bond for its given product. This uses separate crossing bonds and normalized Haar translations as in the exact conditional theorem, giving product Haar over the unsolved independent links for *each* $W$. All faces containing a solved last bond are crossing faces. Removing every crossing weight bounds the fiber pure gauge mass by $Z_{\rm box}(\beta)^{V/L^4}$, where $Z_{\rm box}(v)$ integrates the unrestricted open box at coupling $v$. The pure reflected-box inequality gives
$$
 Z_1\le Z_{\rm box}(\beta)^{V/L^4}
 \le Z_1 \exp[CV(1+\log\beta)/L].
$$
For $E>A_0V/\beta$, with $E$ the sum of fundamental face deficits, halve the Wilson coupling and drop crossing weights. The absolute fiber tail is at most $e^{-A_0V/2}Z_{\rm box}(\beta/2)^{V/L^4}$. The open-face sweep and off-tree small balls give $Z_{\rm box}(\beta/2)/Z_{\rm box}(\beta)\le e^{C L^4}$. Consequently the bare fiber tail is at most $e^{-aV}Z_1$, for any fixed $a$ upon increasing $A_0$, uniformly over $W$.

On the retained shell the [global quaternion frame (1)](quaternion_averaged_gauge_frame.md) bounds the total squared adjoint-link chord by $C_{A_0}V(\beta^{-1/2}+N^{-2})$ in a gauge frame that may depend on the field. The [fieldwise quadratic top estimate (1)](quadratic_pfaffian_comparison.md) is gauge invariant and gives
$$
 T_b\le p(1)\exp[C_r+C_{A_0}V(\beta^{-1/2}+N^{-2})].
$$
Choosing a frame to establish this pointwise inequality does not change the prescribed Haar disintegration. Outside the shell $T_b\le1$ and $p(1)\ge2^{-12V}$. Use $a>12\log2+1$. The [centered polynomial](terminal_chiral_strength_and_index.md) bounds each displayed chiral source, including the vacuum, by $2^{r/2}T_b$ on its sector. Combining with the box mass bound proves the upper side of (1).

### Charged lower bound and the costs of prescribed links

The input from the [square-root vacuum calculation](square_root_terminal_pressure.md) is the following open-box statement. In the increasing-coordinate tree frame, for any sufficiently small fixed log cap $d_*>0$ choose the fixed $\varepsilon$ above. There is a subset of the open measure on which all internal logarithms satisfy $|X_e|\le d_*$ and
$$
 \sum_{e\ {\rm internal\ links}}|X_e|^2\le C L^5/\beta .
$$
Its open integral is at least $Z_{\rm box}(\beta)\exp[-C L^3(1+\log\beta)]$. Selecting a single common array of bins of diameter $\beta^{-1}$ for all tangential boundary links costs at most another $C L^3(1+\log\beta)$ in negative log mass.

Fix the [smooth seed with the specified products](prescribed_terminal_fibers.md) in sector $4k$, with the detected minimal kernel, or the invertible neutral seed if $k=0$. At the fixed charge the seed family over $W$ has uniform curvature, complementary rescaled gap and detection margin. The cut-open frame makes the seed links $O_r(N^{-1})$ away from identity except at $O_r(N^3)$ bonds. All seed face chords are at most $C_r/N^2$. The [conditional seed lower bound](conditional_charged_pressure.md) places its chosen chiral coefficient within $C_r(VN^{-4/5}+\log N)$ in logarithm of $p(1)$. That proof compares the fine singular values, uses the original kernel projection and pays the exact physical mass power at its $4|k|$ zero coordinates. None of those seed estimates depends on $L$.

Use $U_e^*\exp X_e$ in forest frames fixed to the seed $U_e^*$. Retain the selected bin and good set for the reference logs on every unreserved box, with alternate boxes reflected as in the conditional proof. Reserve the $O_r(1+N/L)$ boxes meeting a terminal line. On their unsolved internal links and incident free crossing links impose $|X_e|\le N^{-4}$; the total number of affected independent links is at most $C_rNL^3$. Elsewhere the independent crossing links have $|X_e|\le C/\beta$. The reference open product mass and its total squared free logs therefore satisfy
$$
 \begin{aligned}
 \log\frac{Z_{\rm box}(\beta)^{V/L^4}}{\text{reference mass}}
 &\le C_r[V(1+\log\beta)/L+N L^3(1+\log N)],\\
 \sum_{e\ {\rm unsolved\ links}}|X_e|^2
 &\le C_r[VL/\beta+V/(L\beta^2)+NL^3 N^{-8}].
 \end{aligned}                                                       \tag{2}
$$
The first term in the second line counts the open-box log sums over $V/L^4$ boxes. Each reserved box partition is at most one and the small-ball volume costs at most $C(1+\log N)$ per reserved free link. All bounds are uniform in the prescribed products.

For $|z|\le4$ traverse $U_e^*\exp(zX_e)$, reconstructing each solved bond as the prescribed product times the inverse prefix in the order fixed by its line. At $z=0$ it equals the seed bond. Each prefix has at most $b$ factors with free logs of size at most $N^{-4}$, giving solved-bond displacement $C_rN^{-3}$ even for complex $z$. The small global supremum cap, chosen first to fit the strictly positive collar and Wilson resolvent neighborhood, gives the same holomorphic sign as in the conditional proof. The real path remains admitted at fixed index and fixed $W$.

For the chosen chiral residue use the finite-rank complex source and its ordinary transposed transported rows in the [conditional disk proof](conditional_charged_pressure.md). The two estimates there for the free-inverse Wilson perturbation, squared Hilbert–Schmidt norm and absolute linear trace, are controlled by the sum of squared seed chords plus squared free-link logs and a constant per solved bond. By (2) that sum is $O_r(N^3+VL/\beta)$, including wrapping bonds. The complex source has rank at most $r$ and grows at most $e^{C_rN}$ in norm. Deleting its $r$ singular slots costs $O_r(N)$ in the log upper bound, already absorbed by $N^3$. Dividing by the positive seed value and applying the radial Jensen–Blaschke bound on $1-\beta^{-2}\le z\le1$ loses at most
$$
 C_r(1+\log\beta)[N^3+VN^{-4/5}+VL/\beta]
$$
in the logarithm of the mean. The real chiral coefficient includes the same contact and $x_b^{2|k|}$ as at the seed; its pointwise nonnegativity on this entire index sector permits integration of the mean, including points losing kernel visibility. For $k=0$ the same disk argument uses no inserted rows.

In restoring the true gauge weight and changing variables to $Y=zX$, the [conditional real comparison](conditional_charged_pressure.md) costs at most
$$
 C_r\big[V/\beta^2+ V(1+\beta)(N^{-1}+\beta^{-2})
              +(1+\beta)(N^3+NL^3)\big].
$$
Indeed ordinary internal links change from reference by at most $C_r/N+C\beta^{-2}$, ordinary crossing faces use the matched bins, and the exceptional faces touch the seed seam, a reserved box or a special terminal frame. Their true positive collars have a uniform lower bound by the seed face estimate and the small sup cap. There is no Haar Jacobian for the solved last bonds. As $L$ lies between $\varepsilon\sqrt\beta/3$ and $\varepsilon\sqrt\beta$, the extensive terms $V(1+\log\beta)/L$ and $(1+\log\beta)VL/\beta$ are both bounded by $C V(1+\log\beta)/\sqrt\beta$. The exceptional terms $NL^3(1+\log N+\beta)$, $N^3(1+\beta+\log\beta)$, $VN^{-4/5}(1+\log\beta)$, $V\beta/N$ and $V/\beta$ are each of smaller order on the specified trajectory. With $Z_{\rm box}(\beta)^{V/L^4}\ge Z_1$, this proves the lower bound in (1) in $p(1)Z_1$ units. The full top on this sector dominates $[(1+b^{-1})/2]^{r/2}$ times the chosen physical chiral source. Restricting to the detector's two specified lines at $|k|=1$ changes only fixed-rank constants.

Finally, $k=0$ in (1) gives a positive $Z_0(W)$ uniformly within that logarithmic error of $p(1)Z_1$. Integrating against normalized product terminal Haar gives the same two bounds for $Z_0$. Dividing by either of these positive denominators proves the remaining comparisons. The bound still allows growth of an unscaled charged or full terminal normalization with cutoff.

Signed by OpenAI Codex, independent calculation `source_review`.
