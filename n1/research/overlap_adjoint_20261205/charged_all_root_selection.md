# Independent frames at every physical root and the absent one-root correlations

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input main __b688abac583db6bcc17f6a2c623365d007a5a6bf__ and [the charged root-frame theorem](charged_root_frame_orders.md), blob __7eae7fbb590c4a1fd2c97ebe1f870c1efbd2245e__. Fix any of its transverse variables $z$, including every prescribed terminal link when those links are conditioned upon. Write $s=4k$ for the number of zero modes of the specified chirality in the minimally saturated sector, and $m$ for the number of intermediate roots per axis of a terminal cell.

### The terminal output rotations

In a cell with terminal root $R$, let $T_Y$ denote its fixed representative fundamental transport from intermediate root $Y$ to $R$, with $T_R=1$. In the Haar coordinates of the cited proof the actual upper map has blocks $m^{-2}\operatorname{Ad}(T_Yg_Y^{-1})$, including the original fixed spin factors; $g_R=1$ and the other $g_Y$ are independent Haar. Adjoin an independent normalized fundamental Haar variable $h_R$ at each terminal site. Set
$$
 f_Y=g_Y T_Y^{-1}h_R T_Y,\qquad f_R=h_R.
$$
At each fixed $z$ all the $f_Y$, including those at the terminal sites, now have independent Haar laws. Conditional on the $h_R$ this is a fixed right translation of the independent nonterminal coordinates. The displayed substitution is invertible on the enlarged space since $h_R=f_R$. The underlying fine field is always reconstructed from the original $g_Y=f_Y T_Y^{-1} f_R^{-1} T_Y$. Thus all fine links, the gauge density, the kernel and any prescribed fundamental terminal links are evaluated at exactly the original distribution. This argument works separately at every $z$.

Use upper blocks $m^{-2}\operatorname{Ad}(T_Y f_Y^{-1})$ for the measurement. They differ from the old blocks by the common output rotation $\operatorname{Ad}(h_R^{-1})$ in cell $R$. This rotation preserves the symplectic terminal calibration $\Omega$ at every site. Consequently its exterior pullback, denoted here by $\Phi(f,z)$, gives exactly the original volume after pairing with the original lower kernel wedge. The order-$d$ projections below act on all the independent $f_Y$ in these enlarged coordinates. Their sum reconstructs the same physical integrand.

### A selection rule in each terminal cell

For a subset $S$ of the intermediate roots, let $\Phi_S$ denote the orthogonal component centered in exactly the frames in $S$, integrating all other frames in product Haar. At fixed $z$ the detector $\Phi$ is invariant under $f_Y\mapsto f_Y T_Y^{-1}h T_Y$ simultaneously in any one terminal cell for all $h\in SU(2)$, since this only rotates that cell's output. Haar integrations and their centered complements commute with this transformation. Hence $\Phi_S$ is invariant as well. If $S$ meets that cell in precisely one root $Y$, this invariance implies that $\Phi_S$ is constant in $f_Y$ by transitivity of right translation on $SU(2)$. Its centered condition at $Y$ then gives
$$
 \Phi_S=0 \qquad
 \text{if any terminal cell contains exactly one root of }S.           \tag{1}
$$
Haar projections can here be represented by continuous functions of the frames, since the detector is a finite polynomial in rotation entries. In particular the entire order-one correlation vanishes at fixed fine kernel.

### Suppression of order $s-1$

Freeze any $s$ orthonormal paired fine kernel columns at the original field. Let $a_Y$ be the Hilbert–Schmidt norm of their lower $Q_{b/m}$ readings at intermediate root $Y$. Then $\sum_Y a_Y^2\le s$ and $\sum_Y a_Y\le\sqrt{s\,32^4}\,m^2$. To evaluate the detector against this frozen lower wedge, expand the alternating terminal calibration on the $s$ upper columns, each as a sum over roots. A given ordered tuple of $s$ root arguments contributes at most $C_{s,r}m^{-2s}$ times the product of the corresponding $a_Y$, also after any of its individual root integrations. In the projection onto order $d$, each chosen root must occur, and each singleton root of the tuple must be chosen, since the adjoint representation has zero Haar mean. A tuple thus meets at most $2^s$ nonzero choices of centered subset. In any multiplicity pattern with $u$ singleton roots, drop distinctness to majorize the absolute sum over the assignments. Each singleton costs at most $\sum_Y a_Y$; for each multiplicity $j\ge2$ use $\sum_Y a_Y^j\le s^{j/2}$. The finitely many position patterns and centering signs give a bound $C_{s,r}m^{-2(s-u)}$, where $u\le d$.

When $d=s-1$, a tuple with $s$ distinct roots requires all $s$ to be chosen. A contributing tuple therefore has exactly $s-1$ distinct roots, with one used twice and $s-2$ singletons. Thus the paired order-$s-1$ coefficient has absolute value at most $C_{s,r}m^{-4}$. Orders $d\le s-2$ already cost at most $C_{s,r}m^{-2(s-d)}$. If $c_d$ denotes the order-$d$ coefficient at the frozen fine kernel in these enlarged coordinates, then
$$
 c_1=0,\qquad
 \left|\,c_s-\sqrt{\det\nolimits_{\mathbb C}
 [(Q_b|_{\ker D})^*(Q_b|_{\ker D})]}\,\right|
 \le C_{s,r}m^{-4}.                                                   \tag{2}
$$
For $s=4$, the order bounds at $d=0,1,2,3$ are $C m^{-8},0,C m^{-4},C m^{-4}$. Equation (1) also kills three-root subsets split as two in one cell and one in another. At $m=1$ each cell has only one root, so every positive-order projection is identically zero; (2) still holds with its stated finite constant.

The bound is pointwise in the fine field and auxiliary output frames. Multiplication by the original reduced density $a$ and integration cost at most $C_{s,r}m^{-4}x_b^{2k}\int a/Z_0$ for the error in (2), also with arbitrary nonnegative bounded spectators multiplying the same reduced integral. On smooth uniformly detected charge-$k$ patches with projected volume bounded below by $c>0$, $c_s\ge c/2$ for all sufficiently large $m$. The normalization of the highest-order integral on the unrestricted gauge measure remains open.

### Dependence on the actual visibility of the kernel

At a fixed fine field and fixed enlarged frames, independently retain each $f_Y$ with probability $\rho$ and otherwise redraw Haar in that frame alone. Freeze the fine kernel and all lower columns. This is the auxiliary refresh in [the visibility estimate](charged_frame_refresh.md) applied to the enlarged set of frames. Its mean volume is $P(\rho)=\sum_{d=0}^s c_d\rho^d$ by multiplying $E_Y+\rho(1-E_Y)$, where $E_Y$ integrates the root frame. Let $\sigma_1\ge\cdots\ge\sigma_s$ be the original terminal singular readings on the fine chiral kernel, and choose a paired right singular basis. The enlarged frozen measurement differs from the original by a terminal output rotation only, so its column lengths in this basis are exactly these $\sigma_i$.

Every root now participates in the refresh. Thus each refreshed column has mean **exactly** $\rho$ times its unrefreshed column. Its centered fluctuation has $L^s$ norm at most $C_s m^{-2}$ by the independent centered sum proof of [the refresh estimate](charged_frame_refresh.md): the contribution of any one root has norm bounded by twice its lower column norm times $m^{-2}$, and the lower squared norms sum to at most one. Expand the alternating $s$-linear calibration in its mean and fluctuation columns. Every summand with a single fluctuation has zero expectation. In a term with $q\ge2$ fluctuations, Hölder bounds the expected product of their lengths by $C_s m^{-2q}$ without independence between columns. The other lengths are bounded by the product of the $s-q$ largest original readings times $\rho^{s-q}$. With constants including the fixed calibration norm this gives
$$
 \left|P(\rho)-\rho^s\prod_{\substack{1\le i\le s\\\mathrm{kernel\ readings}}}\sigma_i\right|
 \le C_{s,r}\sum_{\substack{2\le q\le s\\\mathrm{fluctuation\ columns}}}
      m^{-2q}\rho^{s-q}
      \prod_{\substack{1\le i\le s-q\\\mathrm{kernel\ readings}}}\sigma_i
 \qquad(0\le\rho\le1).
$$
An empty product equals one. On this interval the sum is at most $C_{s,r}m^{-4}\prod_{i=1}^{s-2}\max(\sigma_i,m^{-2})$, since each of the last $q-2$ factors in that product is at least $m^{-2}$. Interpolate the displayed polynomial difference at the fixed $s+1$ points $j/s$. Each coefficient is bounded by a constant depending only on $s$ times the maximum of its values in absolute value. In particular,
$$
 |c_{s-1}|+
 \left|c_s-\prod_{\substack{1\le i\le s\\\mathrm{kernel\ readings}}}\sigma_i\right|
 \le C_{s,r}m^{-4}
 \prod_{\substack{1\le i\le s-2\\\mathrm{ordered\ kernel\ readings}}}\max(\sigma_i,m^{-2}).
 \tag{3}
$$
If $\sigma_s\ge m^{-2}$, division by the original volume gives relative error at most $C_{s,r}/(m^4\sigma_{s-1}\sigma_s)$ for the top coefficient. Equation (3) also applies at vanishing readings, without division. It controls the change caused by correlating two or more refreshed columns before any integration over the original gauge law.

Signed by OpenAI Codex, independent calculation __source_review__.
