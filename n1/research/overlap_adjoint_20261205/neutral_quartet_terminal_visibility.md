# Uniform physical source moments from neutral quartet visibility

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Li Botao, operator. OpenAI Codex, calculation on main __09adaa8444b7288438968e8df0dbdfe5625c39de__. On the original gauge law consider the same single neutral quartet, hard physical compression $Q_b D_h^{-1}Q_b^*$, hard mean-square and spatial profile assumptions as in [the small-pole theorem (1)](neutral_ultrasmall_quartet_source.md), allowing every value of its smallest singular value $\sigma$. As in that theorem impose $E\le C_E V/\beta$ on the total plaquette deficit. Here $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$. For the two chiral quaternionic lines of the quartet, let $d_+,d_-$ be the norms of $Q_b$ on their unit vectors in the two chiralities. These are measured with the true transported physical averaging rows. Fix $L<\infty$ and restrict to the following gauge-invariant set $\mathcal E$:
$$
 d_+d_-\ \le\ L N\max\{\sigma,1/(\beta V)\}.                           \tag{1}
$$
Then, with $p_0$ the single Majorana vacuum density, $T_b$ the full terminal top and $Z_0=\int p_0\,d\mu_\beta$ its vacuum normalization, for every $R\ge1$ and all sufficiently large cutoffs,
$$
 \frac1{Z_0}\int_{\mathcal E\cap\{T_b>R p_0\}}p_0\,d\mu_\beta
 \le C R^{-3},\qquad
 \frac1{Z_0}\int_{\mathcal E\cap\{T_b>R p_0\}}T_b\,d\mu_\beta
 \le C R^{-2}.                                                         \tag{2}
$$
In particular for $1\le p<3$,
$$
 \frac1{Z_0}\int_{\mathcal E\cap\{p_0>0\}}
       p_0\left(\frac{T_b}{p_0}\right)^p d\mu_\beta
 \le 1+\frac{C p}{3-p},\qquad
 \int_{\mathcal E\cap\{p_0=0\}}T_b\,d\mu_\beta=0 .                    \tag{3}
$$
This covers the full fixed terminal algebra on $\mathcal E$ at every pole size. In particular a product of visibilities at most $LN/(\beta V)$ suffices even at an exact stationary zero. The hypothesis only concerns that product, so either chirality can supply the smallness.

### Exact pole strength in the physical rows

First take $\sigma>0$. The scalar factor $[(1+b^{-1})/2]^{r/2}$ at fixed terminal rank $r$ is bounded above and below by fixed positive constants. After removing it, the [original contact identity](terminal_normalization_equivalence.md) gives
$$
 \frac{T_b}{[(1+b^{-1})/2]^{r/2} p_0}
 =|\det[1+x_b Q_b(D^{-1}-1)Q_b^*]|^{1/2},\qquad x_b=2/(b+1).
$$
The hard contribution $x_b Q_b[D_h^{-1}-(1-P)]Q_b^*$ is skew-adjoint of bounded norm, by the half-overlap circle and the physical hard compression hypothesis. The low part of $D^{-1}-1$ anticommutes with chirality and is skew-adjoint. Its squared norm on each unit vector of the quartet is exactly $\sigma^{-2}-1$ by $D^{-1}+D^{-*}=2$. In paired frames it thus has off-diagonal block equal to $\sqrt{\sigma^{-2}-1}$ times a unit quaternion when this scalar is positive. The source coisometry preserves chirality and quaternionic reality. It sends each chiral line to a scaled isometric copy with scale $d_\pm$, or to zero. Consequently the compressed low contribution, including $x_b$, either vanishes or has four equal nonzero complex singular values
$$
 x_b\,d_+ d_- \sqrt{\sigma^{-2}-1}.
$$
The two chiral blocks retain opposite-adjoint signs. If either chiral reading vanishes, the centered pole disappears from all physical rows.

For a skew-adjoint matrix $K$, $|\det(1+K)|^{1/2}=\prod_{j\ {\rm singular\ slots}}(1+s_j(K)^2)^{1/4}$. Adding the bounded hard part changes every ordered singular value by at most its norm. Only four slots of the low part can be nonzero. For a nonnegative scalar $t$ perturbed by at most a fixed $H$, the quantities $1+t^2$ and $1+\max(0,t-H)^2$ are comparable with constants depending only on $H$, as are $1+t^2$ and $1+(t+H)^2$. Applying these inequalities to the four possible low slots and bounding the remaining finitely many hard slots gives the pointwise two-sided estimate
$$
 c\big[1+x_b^2 d_+^2d_-^2(\sigma^{-2}-1)\big]
 \ \le\ \frac{T_b}{p_0}\
 \le C\big[1+x_b^2 d_+^2d_-^2(\sigma^{-2}-1)\big].                   \tag{4}
$$
This argument uses the norm of the hard matrix only after compression by the true physical rows.

### From the pole distribution to the complete source

On $\mathcal E$ at $\sigma>0$, (1), (4) and $Nx_b\le64$ give $T_b/p_0\le C[1+(\beta V\sigma)^{-2}]$. For sufficiently large fixed $R$ the tail therefore requires $\sigma\le C/(\beta V\sqrt R)$, which is below $1/(2V)$ for large cutoff. The [vacuum estimate (2)](neutral_ultrasmall_quartet_source.md) bounds its normalized vacuum mass by
$$
 C\beta^6\left(\frac{C}{\beta\sqrt R}\right)^6\le C'R^{-3}.
$$
The vacuum is a probability after division by $Z_0$, so the same estimate with a larger constant covers the remaining $R\ge1$. The exact-zero part of $\mathcal E$ carries zero terminal integral by the source part of the same small-pole theorem, at each sufficiently large finite cutoff. On the invertible part integrate the vacuum tail in $R$: the truncated first moment equals $R$ times the tail probability plus its integral from $R$ to infinity. This gives the source tail in (2). Integrating against $p R^{p-1}$ gives (3). For a bounded physical word and bounded gauge spectator, the [terminal word inequality](terminal_normalization_equivalence.md) transfers the $p=1$ bound to its original absolute coefficient.

On the full class satisfying the hard compression bound and having a single positive quartet, (4) identifies the remaining neutral contribution with the vacuum moment of $x_b^2d_+^2d_-^2(\sigma^{-2}-1)$ up to fixed constants and the normalized vacuum mass. Controlling the fields where the physical rows detect both chiralities more strongly than (1), as well as the other spectral and charged sectors, remains necessary for the unrestricted source theorem.

Signed by OpenAI Codex.
