# Wilson energy in a physical subregion of the minimally saturated charged integral

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input main `b688abac583db6bcc17f6a2c623365d007a5a6bf`. Use the original thermal side $N=32\cdot3^j$, volume $V=N^4$, Wilson coefficient $\beta=3\log N/\pi^2$, measure $d\mu_\beta$ and massless vacuum integral $Z_0$. The [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) defines the fine operator, with its original antiperiodic time seam. Use for the density $W$ either the vacuum $p$, the complete physical terminal weight $T_b$ at $b=N/32$, or $x_b^2 B$, the [undivided four-mode anomalous coefficient](charge_four_relative_pressure.md) at $x_b=2/(b+1)$. On the latter sector the ordinary vacuum integrand is zero.

For a rectangular set $R$ of $v$ fine sites, define $E_R$ here by assigning each of the six positively oriented plaquettes to its base vertex and summing its fundamental Wilson deficit over bases in $R$. Rectangles can cross the periodic seam. Suppose the sides and the nonempty complementary coordinate intervals have lengths at least $2\lfloor\beta^{1/32}\rfloor$. For every compact interval of real $t<1$ there is a constant $C$ independent of $R,N$ such that
$$
 \left|\log\left[\frac{1}{Z_0}\int W e^{t\beta E_R}\,d\mu_\beta\right]
          +\frac{9v}{2}\log(1-t)\right|
 \le C V\beta^{-1/40}.                                                   \tag{1}
$$
The exterior is unrestricted. The estimate also holds for simultaneous tilts on the rectangles of a coordinate partition, with the corresponding sum of $v\log(1-t)$ on the left and the same error if all interval lengths and tilt bounds meet these conditions.

### Localizing the Gaussian comparison

Subdivide at the boundaries of $R$ first. Split each coordinate interval into lengths between $L=\lfloor\beta^{1/32}\rfloor$ and $2L$, so each open box belongs to just one tilt. In the numerator keep the same central gauge factor as in the denominator. The shifted Wilson coefficient at a face with base in $R$ is $u=(1-t)\beta$, and elsewhere it is $\beta$. The central collar is unchanged. Thus all coefficients lie between fixed positive multiples of $\beta$, even at a physical boundary. In a box $K$ write $G_K(u)$ for the real Gaussian curl integral on the rooted off-tree links in [the open-box estimate](open_box_pressure.md). If $d_K$ counts its real off-tree coordinates, exact dilation gives
$$
 \log[G_K(u)/G_K(\beta)]=-\tfrac12d_K\log(u/\beta),\qquad
 d_K=3(\#\{\text{internal edges of }K\}-|K|+1).
$$
Here $|K|$ is the number of sites in $K$. The difference between $d_K$ and $9|K|$ has absolute value at most $C|K|/L$ by counting the four terminal slices of positive edges. The sum of these errors is at most $CV/L$.

For clarity, the partition comparison needed for (1) is
$$
 \left|\log\left[\frac{\int W e^{t\beta E_R}\,d\mu_\beta}
 {e^{6\beta V}w(1)^{6V}p(1)\prod_{K\ {\rm boxes}} G_K(u_K)}\right]\right|
 \le C V\beta^{-1/40}.                                                    \tag{2}
$$
Here $w$ is the original collar and $p(1)$ the identity-link thermal vacuum. For its upper side drop crossing-face weights in shifted units. On the good internal chart of the open-box proof, every log is at most $d=C L\beta^{-2/5}$. The errors from replacing the Wilson exponent and Haar density are bounded by $C|K|(\beta d^3+d^2)$. The exceptional integral divided by $G_K(u_K)$ is at most $\exp[-c\beta^{1/5}+CL^4(1+\log\beta)]$. For the fermionic factor use [the clipped spectral product, equation (4)](massless_relative_pressure.md) on $\beta E\le A V$, with $E$ the total Wilson energy. It bounds $p,T_b$ by $p(1)\exp(C_A V\beta^{-1/40})$ there. The anomalous insertion satisfies $x_b^2 B\le [(1+b^{-1})/2]^{-r/2}T_b$ at fixed physical row rank $r$. Outside that shell, retain half of each local Wilson exponent. This gives $\exp[-c A V]$ times the pure-gauge upper product at $u_K/2$. Its ratio to the original Gaussian product is at most $\exp(CV)$ by the exact Gaussian dilation. Choose $A$ to absorb $p(1)^{-1}\le 2^{12V}$ as well as this cost. The original bounded integrands therefore give (2) from above on the whole gauge space.

For the lower side use the [joined chart](open_box_pressure.md) with boundary and crossing logs bounded by $\beta^{-1}$. In each centered box Gaussian at $u_K$, the coordinate covariance has norm at most $CL^6/\beta$ by the tree curl estimate. The penalty $\exp(-\beta^3 |X_\partial|^2/2)$ on the boundary log vector costs at most $C L^3(1+\log\beta)$ in negative log mass per box by its Gaussian determinant. It bounds all boundary coordinate variances by $\beta^{-3}$. The Gaussian tail and crossing-link balls then give total reference mass at least $\prod_K G_K(u_K)\exp[-CV(1+\log\beta)/L]$. Pointwise on the chart all gauge-weight comparison errors in the open-box calculation use only the upper bound $u_K\le C\beta$, also on crossing faces.

For $W=p$ apply the vacuum calculation on real rays about the identity in [the massless pressure proof](massless_relative_pressure.md). For $W=x_b^2 B$ use the single smooth detected charge-one connection of [the charged-ray proof](charge_four_relative_pressure.md), in the tree frames of these same boxes. Internal seed links have chord at most $CL/N^2$ from identity. Crossing links can be arbitrary, but the four perturbed links on a crossing face differ from *their seed values* by at most $C/\beta$, so its true chord is at most $C(\beta^{-1}+N^{-2})$. Inside boxes the extra squared-chord error per face is at most $C(dL/N^2+L^2/N^4)$. These bounds preserve (2) for the translated chart. At the seed, $\left|\log[B(U_{\rm seed})/p(1)]\right|\le CV\beta^{-1/40}$. The charged-ray proof bounds the logarithm of the modulus of the normalized holomorphic coefficient by $CVd$ on $|z|\le4$, including its four deleted singular values. On $1-\beta^{-1/32}\le z\le1$ its positive real mean is bounded below by $\exp[-CVd(1+\log\beta)]$. The vacuum has the same lower estimate on its own rays. In both calculations the change $Y=zX$ costs at most $z^{-12V}$ and each Gaussian at $Y/z$ has weight at most its weight at $Y$, for every positive $u_K$. The strength $x_b^2$ costs at most $C\log N$ in the logarithm. The lower comparison for $T_b$ follows from $T_b\ge 2^{-r/2}p$ pointwise. These are exactly the original integrations; neither a restricted denominator nor a surface-matching probability occurs. Subtract (2) at zero tilt for $p$ to obtain (1).

### Regional deviations at the original normalization

Let $V\beta^{-1/40}/v\to0$, including any fixed positive physical volume fraction. Then for any fixed $0<a<c<\infty$,
$$
 \lim_{j\to\infty}\frac1v\log\left[
  Z_0^{-1}\int_{a<\beta E_R/v<c}W\,d\mu_\beta\right]
 =-\inf_{a<y<c}\left[y-\frac92-\frac92\log(2y/9)\right].              \tag{3}
$$
Indeed (1) yields the limiting log moment $-(9/2)\log(1-t)$ in units of $v$, also at zero tilt. At any $y>0$, tilt by $t=1-9/(2y)$. After normalization by this tilted integral, applying (1) at $t\pm s$ shows exponential concentration around $y$ by the two exponential Markov bounds for sufficiently small $s>0$. Undoing the tilt on $|\beta E_R/v-y|<\epsilon$ costs at most $|t|\epsilon v$ in the exponent beyond its value at $y$. Taking $\epsilon\downarrow0$ gives the local lower bound. The exponential Markov upper estimates at the two endpoints, or the zero-tilt upper estimate when $9/2$ belongs to the closed interval, give the matching upper bound. For a deviation by any fixed $\delta>0$ from $9/2$, the upper bound is strictly negative. A union over all translates, or over at most $N^8$ such rectangles of a prescribed minimum volume, costs at most $8\log N$ in the logarithm. These bounds hold in units of $Z_0$ also for the zero-vacuum-density charged insertion.

For example divide time into two equal halves and measure their two rescaled energies using the respective half volumes. For fixed $0<h<1$ the logarithmic rate per site of neighborhoods shrinking *after* the cutoff limit about $((9/2)(1+h),(9/2)(1-h))$ is
$$
 \frac94\log(1-h^2)<0 .                                                  \tag{4}
$$
Use the two tilts $1-(1+h)^{-1}$ and $1-(1-h)^{-1}$ and the preceding proof component by component. The total rescaled energy at this point is exactly $9/2$. The single total-energy estimate gives rate zero there. For rough histories with both regions at $9/2$, (1) still permits an unbounded subexponential source-to-vacuum ratio. This is the remaining normalization question.

Signed by OpenAI Codex.
