# Physical source normalization through sparse noncommuting defects

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `fc8617e36b4fded50171ca4344f3a05209478a91`. Use the [rough period-three thermal family](thermal_resonance_rough_energy.md), the same fixed four-ball $\mathcal B$ of physical holonomies $\alpha$, the massless vacuum $p$ and physical terminal top density $T_b$ of rank $r$. Include arbitrary diagonal link displacements $y_\ell^\parallel$ of norm at most $c/N$, suppressed at one marked link per axis as in [the physical fiber coordinates](thermal_resonance_noncommuting_fibers.md). Write $y_\ell^\perp$ for the two perpendicular real components in the link factor $\exp(y_\ell^\perp)\exp(y_\ell^\parallel)$.

There is a constant $c>0$ independent of the cutoff such that on every original Haar fiber satisfying
$$
 \sum_{\ell\ {\rm positive\ links}}\|y_\ell^\perp\|^2\le c^2,              \tag{1}
$$
the [physical conditional source](thermal_resonance_conditional_source.md) satisfies
$$
 2^{-r/2}\le
 \frac{\displaystyle\int_{\mathcal B} T_b\,d\mu_\beta(\alpha\mid y)}
      {\displaystyle\int_{\mathcal B}p\,d\mu_\beta(\alpha\mid y)}
 \le C_r .                                                             \tag{2}
$$
The sum is unnormalized. In particular a fixed number of noncommuting defects can have fixed positive size at arbitrary locations. There is also a version allowing sparse defects simultaneously with distributed ones. Decompose each $y_\ell^\perp=u_\ell+v_\ell$ into collinear vectors, permitting either to vanish. Formula (2) holds if
$$
 \max_\ell\|u_\ell\|\le c/[N\sqrt{1+\beta+\log N}],\qquad
 \sum_{\ell\ {\rm positive\ links}}\|v_\ell\|\le c .                      \tag{3}
$$
The decomposition is a pointwise test on the original coordinates. There is still one group variable per link.

**Local inverse estimates.** At the central thermal cancellation omit the helix, the four physical holonomies and the new diagonal perturbations, retaining the rough period-three links and the central cancelling temporal holonomy. Denote its massive overlap by $D_m^{\rm per}$, where $D_m=m+(1-m)D$ for the original massless half overlap $D$. Take $m=\sqrt j/N$ for $j=1,2,3$. The [periodic cell comparison](thermal_resonance_rough_energy.md) and counting of the free shifted lattice momenta bound the count below $t$ by $C(1+Nt)^4$ for the massless operator. The mass law gives singular values $[m^2+(1-m^2)\sigma^2]^{1/2}$ from massless values $\sigma$. The trace of $|D_m^{\rm per}|^{-2}$ is at most $CN^4$. Indeed the band below $1/N$ in $\sigma$ costs $CN^2$ and the dyadic band beginning at $2^k/N$ costs at most $CN^2 2^{2k}$, summed up to $2^k\le N$.

For a site $x$ write $P_x$ for the projection onto its twelve spin-color components. The squared Hilbert–Schmidt norms of $(D_m^{\rm per})^{-1}P_x$ sum to the preceding trace. Translations by three sites preserve the operator up to unitaries on the fibers, including the thermal boundary phases. Each such translation orbit has at least $N^4/3^4$ sites. Consequently every one of these column norms is at most a constant. Restoring the helix, bounded physical holonomies, arbitrary allowed parallel shifts and optionally the distributed perturbation $u$ in (3) changes the overlap in operator norm by $C/N$, uniformly over $\mathcal B$. For any resulting positive-mass reference $B$, $\|B^{-1}\|\le1/m$, so
$$
 \|B^{-1}D_m^{\rm per}\|\le 1+\|B^{-1}\|\,\|D_m^{\rm per}-B\|\le C,
 \qquad \sup_x\|B^{-1}P_x\|_{\rm HS}\le C.                              \tag{4}
$$
For (1) the reference has $y^\perp=0$. For (3) it has $y^\perp=u$. In either case there is a fixed outer annulus in $\mathcal B$ with massless singular gap $d/N$, by the [thermal fiber estimate](thermal_resonance_noncommuting_fibers.md). On this annulus (4) also holds for the *massless* reference $B$, taking $m=1/N$ in $D_m^{\rm per}$. The operator distance is still $C/N$.

**Local determinant estimate.** Along $0\le s\le1$ left multiply the reference links by $\exp(s v_\ell)$, where $v=y^\perp$ in (1), and use the $v$ of (3) otherwise. The common collar gap persists for sufficiently small $c$. Write $D_m(s)$ for the resulting massive matrix and take $m=0$ only on the reference annulus. We claim, with the Schatten norms $\|\cdot\|_p$ and the unnormalized link norms $\|v\|_p=(\sum_{\ell\ {\rm links}}\|v_\ell\|^p)^{1/p}$,
$$
 \|B^{-1}D_m'(s)\|_2\le C\|v\|_2,\qquad
 \|B^{-1}D_m''(s)\|_1\le C\|v\|_2^2,\qquad
 \|B^{-1}D_m'(s)\|_1\le C\|v\|_1.                                      \tag{5}
$$
For detail, differentiate the positive-cluster Riesz integral of the Wilson kernel $H$. With its resolvent $R$ on the fixed gapped contour, the first derivative has integrand $(1-m)\,\mathrm{chir}\, R H'R$. The kernel of $R$ has exponential site decay uniform in the link field and contour by nearest-neighbor conjugation and the gap. Thus $\sup_x\|B^{-1}\mathrm{chir}\,R P_x\|_{\rm HS}\le C$ by (4) and summation over the other endpoint. The Wilson hopping derivative contains finitely many oriented nearest-neighbor shifts with coefficients bounded by $C\|v_\ell\|$. In each oriented shift, summing the squared Hilbert–Schmidt column bounds gives $\|B^{-1}\mathrm{chir}\,R H'\|_2\le C\|v\|_2$. Summing its finite-rank link terms in trace norm gives the third estimate instead. Right multiplication by $R$ costs a fixed constant. The second derivative also contains $H''$ with coefficients $C\|v_\ell\|^2$, bounded in trace norm by the same link sum. The other term has two $H'$ separated by $R$. Its trace norm is bounded by $C\|B^{-1}\mathrm{chir}\,R H'\|_2\|R H'\|_2\le C\|v\|_2^2$. Contour integration proves (5).

Since $D_m(0)=B$, integration of the first estimate bounds $\|B^{-1}[D_m(s)-B]\|\le C c<1/2$. All these matrices are invertible, including the massless ones on the annulus. Their inverses times $B$ have norm at most two. Write $p_m(s)=|\det D_m(s)|^{1/2}$. The real log-determinant derivative formulas give
$$
 |(\log p_m)''(s)|\le
 \tfrac12\left(\|D_m(s)^{-1} D_m''(s)\|_1+
                 \|D_m(s)^{-1}D_m'(s)\|_2^2\right)
 \le C\|v\|_2^2 .                                                       \tag{6}
$$
For (1), conjugation at every site by $\operatorname{diag}(i,-i)$ fixes the reference and changes each $s v_\ell$ to $-s v_\ell$. Thus $(\log p_m)'(0)=0$ and the absolute difference between endpoint logarithms costs at most $C\|v\|_2^2$. For (3) the reference need not be diagonal. The third estimate of (5) directly gives $|(\log p_m)'(s)|\le C\|v\|_1$. In both cases all three positive Pfaffians on the ball and the massless Pfaffian on its annulus differ from their reference values by factors bounded above and below uniformly. This also bounds the ratio of the endpoint and reference values of the [compensated weight](compensated_physical_mass.md) $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$.

**Gauge action and the same conditional denominator.** Let $w_s(\alpha)$ be the original gauge weight along this path. At fixed physical holonomy direction every derivative of a fundamental link in $\alpha$ costs $C/N$. A derivative in $s$ on that same link costs $C\|v_\ell\|$. On each affected face $f$ the derivatives of its smooth collar logarithm on the compact interior and of its Wilson logarithm are bounded by $C(1+\beta)$ in link coordinates. Hence
$$
 |\partial_\alpha\partial_s^2\log w_s|
 \le C(1+\beta)N^{-1}\!
       \sum_{f\ {\rm faces}}\left(\sum_{\ell\in\partial f}\|v_\ell\|\right)^2
 \le C(1+\beta)N^{-1}\|v\|_2^2 .
$$
For (1) evenness also kills $\partial_\alpha\partial_s\log w_s$ at $s=0$. For (3) a single $s$ derivative instead costs $C(1+\beta)N^{-1}\|v\|_1$. It follows in either case that the oscillation over $\mathcal B$ of $\log(w_1/w_0)$ is bounded by a constant independent of $N$; in fact it tends to zero. Its holonomy-independent part can be retained exactly by taking $w_1/w_0$ at one fixed $\alpha$ in the ball. The original Haar Jacobian at each fixed array is holonomy independent by the marked-link coordinates in the [conditional proof](thermal_resonance_conditional_source.md). No comparison of the sizes of two different Haar Jacobians is needed.

At either reference the compensated weight against $w_0$ has a uniform fraction of its ball integral on the gap annulus, by the [bounded holonomy Hessian and affine tilt](thermal_resonance_noncommuting_fibers.md). There $p(0)\ge c'G_3(0)$ by the reference spectral count and gap. The determinant comparison gives $p(1)\ge c''G_3(0)$ on this annulus. Throughout the ball the exact fieldwise source inequality gives $T_b(1)\le C_r G_3(1)\le C'_r G_3(0)$, also at massless zeros. Multiplication by the common gauge ratio at the fixed holonomy, use of its bounded oscillation and cancellation of the endpoint Haar Jacobian prove the upper bound in (2). The lower bound is the [fieldwise terminal inequality](terminal_spectral_probability.md).

This controls subsets containing fixed-size noncommuting defects and the strongly detected neighborhoods of the rough thermal resonance. Their complement in the unrestricted original integral remains open.

Signed by OpenAI Codex, independent calculation `spatial_review`.
