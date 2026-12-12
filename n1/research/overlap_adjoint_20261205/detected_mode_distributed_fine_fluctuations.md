# Fine fluctuations of every physically detected low gluino mode

Task __overlap-adjoint-20261205__, [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. Input __aadbecf11219355f02c5dae9ac4747e3aa7265ff__. Use the same $D,Q_b,N=32b,V=N^4,\beta,E,J,Z_0$ as in the [rough terminal-row estimate](rough_row_residual_small_ball.md). At each ternary width $B$ dividing $b$, let $Q_B$ be the actual transported coisometry to the $(N/B)^4$ blocks, and $P_B=Q_B^*Q_B$. On each block, $P_B$ replaces the fine field by its parallel-transported block average. Norms of site values include all twelve complex spin-color coordinates.

Fix a physical detection threshold $0<d_0\le1$. There are a fixed ternary width $B_0$ and constants $\rho,c>0$ such that, outside an event of integral at most $C e^{-2V} Z_0$ for both $J=p_0,T_b$, the following holds simultaneously for every $B_0\le B\mid b$ of ternary width and every unit fine spinor $\psi$ satisfying
$$
 \|Q_b\psi\|\ge d_0,\qquad \|D\psi\|\le c/\sqrt{1+\beta}.
$$
For any set $\Xi$ of at most $\rho V$ sites one has
$$
 \big\|{\bf1}_{\Xi^c}(\psi-P_B\psi)\big\|\ge \frac{2c}{\sqrt{1+\beta}}. \tag{1}
$$
In particular on more than $\lfloor\rho V\rfloor$ fine sites the pointwise discrepancy exceeds $c/\sqrt{(1+\beta)V}$. The sites, the block width and the spinor can all be selected after observing the original field. This includes exact zero modes of either chirality. The estimate tests every fixed nonzero detection threshold; no upper bound on the largest site amplitude of $\psi$ and no complementary Dirac gap is assumed.

### Many usable bonds for a growing number of block values

Write $n=V/B^4$ and $h=(1+\beta)^{-1/2}$. The stronger integral estimate used below concerns trial fields $Q_B^*u+z$ with
$$
 \|u\|\le1,\qquad \sum_{C\ {\rm blocks}}\|u_C\|\ge a\sqrt n,\qquad
 \|z\|\le1,\qquad z={\bf1}_\Xi z,\quad |\Xi|\le\rho V.                 \tag{2}
$$
Here $a>0$ is fixed. The output may be compared with any lift $Q_B^*v$, $\|v\|\le1$. Choose $A$ fixed and sufficiently large for the [original absolute energy tail](massless_source_action_range.md). For some $\kappa>0$, uniformly for all sufficiently large $N$, all indicated $B$ and $0<\delta\le1$, one has
$$
 \frac1{Z_0}\int_{\left\{\beta E\le AV,\quad
    \inf_{(2),\,\|v\|\le1}\|D(Q_B^*u+z)-Q_B^*v\|\le\delta h\right\}}
       J\,d\mu_\beta
 \le e^{CV}\delta^{\kappa V}.                                           \tag{3}
$$
Here $B_0,\rho,\kappa$ may depend on $a$. The real dimension of the admissible coefficients of a fixed support can grow linearly in $V$.

To prove (3), choose the array of omitted spatial bonds in aligned ternary cells of a fixed side $S$ from [the localized single-bond response](rooted_row_single_bond_response.md). Take $B\ge S$. The upper and lower tree paths of $Q_B$ avoid all those marks. In each side-$S$ tree frame $Q_B^*u$ is constant with norm $B^{-2}\|u_C\|$. For $\sqrt n\|u_C\|$ under uniform counting probability of the $n$ blocks, the mean is at least $a$ and the second moment at most one. The contribution to the mean from values below $a/2$ is at most $a/2$ and that from values above $4/a$ is at most $a/4$. By Cauchy–Schwarz at least an $a^2/16$ fraction of the blocks have values between these two bounds. Each such block has $(B/S)^4$ candidate marks. There are $m_0=V/S^4$ marks altogether.

To control large spinor values elsewhere, put $\xi(x)=\sqrt V(\|(Q_B^*u)(x)\|+\|z(x)\|)$. Its squared site sum is at most $4V$. For the Wilson derivative kernel's uniform exponential decay rate, choose a sufficiently small fixed $\gamma>0$. By the row and column sums of the exponential distance kernel,
$$
 \sum_{e\ {\rm marks}}\left(\sum_{x\ {\rm sites}}
                e^{-\gamma\,\mathrm{dist}(e,x)}\xi(x)\right)^2\le C V .
$$
Indeed the marks are a subset of one orientation of all links and the full-site exponential has bounded counting $\ell^1$ norm in four dimensions. Remove marks where the inner sum exceeds $K=C_a S^2$, choosing $C_a$ large enough to lose at most $a^2m_0/128$. Each site spoils at most a fixed number of marks at distance at most $S/3$, so removing the marks within that distance of $\Xi$ costs at most $C\rho V$. The number of side-$S$ cells with a fundamental internal plaquette chord above $\epsilon$ is at most $2AV/(\beta\epsilon^2)$. Choose $\rho$ small after fixing $S$, and then $N$ large. At least $m=\lfloor a^2 V/(64 S^4)\rfloor$ marks remain in the indicated blocks.

For each remaining mark, the $\sqrt V$-scaled input is exactly the transported block value of norm $\sqrt n\|u_C\|\in[a/2,4/a]$ in its fixed inner ball: $z$ is zero there. The exact Wilson resolvent formula bounds the derivative kernel from $y$ to $x$ by $C e^{-\gamma'[\mathrm{dist}(x,e)+\mathrm{dist}(y,e)]}$ with $\gamma'>\gamma$. Summing against the scaled input gives an off-diagonal output bound $CK e^{-\gamma'\mathrm{dist}(x,e)}$. The part of that input lying outside the inner ball costs $CK e^{-c_1 S}$ in its local output. In comparing the resolvents inside the cell to the free ones, terms with a stencil difference outside the cell have the same bound, by the two resolvent factors and a smaller exponent (choose $\gamma$ small before $S$). Internal differences cost $C_{S,R}\epsilon$ times the bounded local input, in the true side-$S$ tree frame. Thus the free lower response on a fixed output ball of radius $R$ is preserved at every retained mark. Choose $R$ from the free response, $S$ so large that both $C_R K e^{-c_1 S}$ and the off-diagonal row and column sums are small, and finally $\epsilon$ small. The growth $K=C_aS^2$ permits this order. As in the terminal proof, real tests on disjoint output balls and one chart coordinate per selected mark give positive diagonal bounded below and off-diagonal sums smaller than half that bound. The subtraction $Q_B^*v$ is fixed under every mark variation. Changes of the marked links in sufficiently small cubes preserve the argument; the tree frames, $u,z$, and the site envelope are fixed during this differentiation.

### Nets at the gauge fluctuation scale

A net in the ordinary coefficient metric at resolution $\delta h$ would cost a factor $h^{-O(V/B^4)}$. To retain fixed $B$ we condition first on the links outside the entire candidate array and partition every candidate midpoint into bins of chord diameter $Ch$ in the fixed tree frame. Use a maximal $h$-separated set on $SU(2)$ and its nearest-center cells. Each bin lies inside an exponential-coordinate cube of side $Ch$ about its center; boundaries may be assigned measurably. All tree frames are determined by the unmarked links. If any field in a product bin is admitted, its simultaneous center field has a real Wilson gap uniformly bounded below for large $N$, by the operator-norm bound $Ch$ on a changed hopping stencil. Throughout the bin write $D_*$ for the center overlap. The common sign contour gives $\|D-D_*\|\le Ch$ independently of $m_0$. Empty bins with no passing field need no integration.

Fix the support $\Xi$ for the moment. For each actual witness with residual at most $\delta h$, the vector
$$
 \big(u,z,v,\ h^{-1}[D_*(Q_B^*u+z)-Q_B^*v]\big)                       \tag{4}
$$
has norm bounded by a fixed constant. It belongs to a real linear subspace of dimension at most $D_{\rm par}=48n+24|\Xi|$: there are two complex twelve-component columns per block and one per site of $\Xi$. For the fixed exterior and fixed bin centers take a $\delta$-net in this graph norm of the subset satisfying (2), $\|v\|\le1$, and the resulting fixed bound in (4). Choose centers in this subset. Packing Euclidean balls in that linear subspace costs at most $(C/\delta)^{D_{\rm par}}$, even when the linear map in (4) has large norm. Each actual residual is within $C\delta h$ of its center residual: use the last graph coordinate for $D_*$ and $\|D-D_*\|\le Ch$ for the coefficient difference in the first coordinates. The net can be chosen before integrating any of the midpoint positions in their bins. Equivalently the following uniform bound on each exterior slice uses an arbitrary finite covering of that slice; measurability of the event itself follows from compact finite-dimensional fibers and continuity on the gapped domain.

For a chosen net center sum over at most $2^{m_0}$ subsets of $m$ candidate marks. If the subset is usable at one witness within this bin for that center, keep the selected tests and axes fixed in the selected cube: the nearby change in marked links is at most $Ch$ independently of how many links move. The needed goodness and envelope tests for the center follow from (2) and its retained field on the shell, regardless of whether the original witness had used the same marks. For all the other coordinates held fixed, the map of $m$ real coordinates to the tested $\sqrt V$-scaled residual components consequently has Jacobian and secant least singular value bounded below, by diagonal dominance as in [the fixed-rank calculation](rough_row_residual_small_ball.md). The disjoint output balls give image norm at most $C\sqrt V\,\delta h$ on the small-residual event. The $m$-ball volume and the lower Jacobian bound therefore cost at most $(C_a\delta h)^m$. The other two coordinates per selected bin each have range length $Ch$. Each unselected candidate midpoint contributes at most $Ch^3$ in Haar volume. Before summing the bins this gives
$$
 e^{CV}\delta^{m-D_{\rm par}} h^{3m_0}
$$
times the supremal Gaussian factors for those bins. The union over all sparse supports costs at most $2^V$. Increase $B_0$ and reduce $\rho$ once so $D_{\rm par}\le m/2$ for all large $N$.

For completeness the Gaussian factors also pay for the entire bin sum. At each candidate midpoint let $Z_-$ be the preceding spatial link transported to that midpoint by the two fixed temporal links. It and the tree frame are determined without any candidate midpoint. Split the two temporal face weights into the one-step Gaussian about $Z_-$ and the joined coarse step as in the fixed-rank proof. On a bin of center $\omega$, the one-step Gaussian is at most $C\exp[-c_2\,\mathrm{dist}(\omega,Z_-)^2/h^2]$ in the same tree frame, by the bin diameter; geodesic and chord distance are uniformly comparable on $SU(2)$. Its sum over all centers is bounded independently of $h$ by the packing of $h$-balls in dimension three. Thus the $h^{3m_0}$ survives the summation while the nets may vary from bin to bin. Integrating the remaining $3(N-1)N^3-m_0$ Haar transitions on the shortened chains, restoring the plaquette peaks and dividing by the same unrestricted $Z_0$ gives (3) as in the fixed-rank proof. No determinant of a frozen-bin field was used as a density.

### The original low mode

By composition of the actual coisometries, for $u=Q_B\psi$ each terminal column of $Q_b\psi$ is a transported sum of its width-$B$ columns with weight $(B/b)^2$. The triangle inequality and then the sum over all blocks yield
$$
 \sum_{C\ {\rm blocks}}\|u_C\|\ge (b/B)^2\|Q_b\psi\|
       \ge (d_0/32^2)\sqrt n .
$$
Apply (3) with $a=d_0/32^2$, $v=0$ and $z={\bf1}_\Xi(\psi-P_B\psi)$, of norm at most one. For a sufficiently small fixed $\delta$, the original $J$-mass of the exceptional union over the at most $1+\log_3 N$ widths is at most $e^{-2V}Z_0$ on the shell. Add the true energy tail. On the complementary event one has
$$
 \delta h\le\|D(Q_B^*u+z)\|
 \le\|D\psi\|+\|{\bf1}_{\Xi^c}(\psi-P_B\psi)\|
$$
by contraction of the half overlap. Taking $c=\delta/3$ proves (1). If at most $\lfloor\rho V\rfloor$ sites exceeded the stated pointwise threshold, choosing them as $\Xi$ would give a norm on their complement at most $ch$, contradicting (1).

This supplies a necessary condition under the original rough gauge law for every near-zero mode seen at physical resolution. A detected mode may have all the distributed fluctuations in (1) while its singular value remains arbitrarily small. Its full source-weighted probability at that singular value remains the infrared estimate needed for C14.

Signed by OpenAI Codex.
