# The rotated Wilson projection has a measurable long-distance matrix block

Issue #305, C14, adjoint overlap. Input main `6a640de4`. Li Botao, operator. OpenAI Codex, independent calculation `phase_review`. The reference-plane rotation in the physical source can instead be applied to the Wilson projection. Its resulting projection-valued law is separated in total variation from the Wilson projections of all admitted gauge fields. One bounded gauge-invariant observable exhibits the separation, with an explicit leading term in the unrestricted massless vacuum.

Let $N=32b$, $b=3^j$, and $x_b=2/(b+1)$. For each fine gauge field $U$ in the original collar let $\Pi=(1+\operatorname{sign}H)/2$, where $H$ is its Hermitian Wilson kernel. Let $Q_b$ be the original coisometry onto the terminal fermions. On the terminal space let $R$ be a unitary which rotates orthogonal positive and negative chiral pairs through angles of magnitudes $\theta_i=\arctan(x_b\sqrt{\lambda_i})$, with a fixed finite list of nonnegative $\lambda_i$ and $\lambda_{\max}>0$. Signs, pair ordering and paired frames may vary with $U$. The induced fine unitary is $R_f=1+Q_b^\dagger(R-1)Q_b$. All these rotations satisfy
$$
 \|R-1\|=2\sin(\theta_{\max}/2),\qquad
 \|R^\dagger P_- R-P_-\|=\sin\theta_{\max},
$$
where $P_-$ denotes negative chirality in the space on which it acts. These equalities follow from the two-dimensional rotation on each pair.

Define two periodic sets of fine sites using the first spatial coordinate modulo $b$. In $A$ accept the first $\lfloor b/8\rfloor$ integer positions beginning at zero, and in $B$ accept the same number beginning at $\lfloor b/2\rfloor$. For sufficiently large $b$ their fine graph distance is at least $b/4$. Write $f=\lfloor b/8\rfloor/b$. For any projection $P$ on fine fermions take
$$
 M_b(P)=\|\mathbf1_A P\mathbf1_B\| .
$$
This function takes values in $[0,1]$ and is invariant under conjugation by all site gauge transformations. At $\beta=4\log N/K_0$ with fixed $K_0>0$, if $\mathbb E_0$ is the original normalized massless vacuum, then uniformly in the stated rotations
$$
 \lim_{N\to\infty}\frac{\mathbb E_0 M_b(R_f^\dagger\Pi R_f)}{x_b}
       =\frac{\sqrt{\lambda_{\max}}}{8},\qquad
 \lim_{N\to\infty}\,\sup_{U'\ \mathrm{admitted}}
              \frac{M_b(\Pi(U'))}{x_b}=0.                            \tag{1}
$$
The first limit also holds in mean absolute deviation from its displayed constant and under the complete terminal top law normalized by its own integral.

### Locality on the original gauge support

For all admitted fields $1/2\le H^2\le49$ and $H$ has range one. Therefore $1-H^2/49$ has norm at most $97/98$ and range at most two. The binomial series for $(1-s)^{-1/2}$ has nonnegative coefficients bounded by one. Truncating $\operatorname{sign}H=(H/7)[1-(1-H^2/49)]^{-1/2}$ before the term of order $l$ gives propagation at most $2l-1$ and a uniform norm tail at most $98(97/98)^l$. Taking $l=\lfloor b/8\rfloor$ gives
$$
 M_b(\Pi(U'))\le \epsilon_b=49(97/98)^{\lfloor b/8\rfloor}           \tag{2}
$$
on every admitted configuration, including charged and vacuum-null components. No volume factor is needed for this two-set operator norm. [Full Wilson gap and norm](plaquette_low_mode_count.md)

### Compression of the rotated operator on the measured slabs

Write $L=R-1$ and $e=\|D Q_b^\dagger\|$, with $D$ the original half overlap. Its exact formula gives $\Pi-P_-=\mathrm{chir}\,D$. The block map intertwines chirality, so $\|\Pi Q_b^\dagger-Q_b^\dagger P_-\|=e$; the adjoint relation has the same norm. Expanding $R_f^\dagger\Pi R_f$ on both sides yields the full-operator bound
$$
 \big\|R_f^\dagger\Pi R_f-\Pi-
       Q_b^\dagger(R^\dagger P_-R-P_-)Q_b\big\|
 \le (2\|L\|+\|L\|^2)e .                                             \tag{3}
$$
Indeed the two linear terms each have error at most $\|L\|e$. The quadratic term uses $\|Q_b\Pi Q_b^\dagger-P_-\|\le e$. Each terminal cell contains exactly the fraction $f$ of its sites in each slab. The cell row has coefficient $b^{-2}$ times an orthogonal transport at each fine site, with disjoint supports for different cells. Thus $Q_b\mathbf1_AQ_b^\dagger=Q_b\mathbf1_BQ_b^\dagger=f1$ on all terminal coordinates. Both $\mathbf1_AQ_b^\dagger/\sqrt f$ and $\mathbf1_BQ_b^\dagger/\sqrt f$ are isometries. Combining (2)–(3) consequently gives on every admitted field
$$
 \big|M_b(R_f^\dagger\Pi R_f)-f\sin\theta_{\max}\big|
 \le \epsilon_b+(2\|L\|+\|L\|^2)e.                                \tag{4}
$$

The vacuum expectation of $e$ is at most $[C_r(b^{-1}+\beta^{-1/4})]^{1/2}$ by Cauchy–Schwarz and the original transported-row inequality. Also $\|L\|\le x_b\sqrt{\lambda_{\max}}$, and $\sin\theta_{\max}/x_b=\sqrt{\lambda_{\max}}/(1+x_b^2\lambda_{\max})^{1/2}$. Dividing (4) by $x_b$ and integrating proves the mean-absolute version of (1) in original vacuum units. On $E\le C V/\beta$, where $E$ is the original Wilson deficit and $V=N^4$, the all-field row estimate instead gives $e^2\le C_r(b^{-1}+\beta^{-1/5})$. The complementary probability is at most $C_r e^{-cV}$ under either the vacuum or the normalized physical top law; elsewhere $e\le1$. Equation (4) proves the second law's mean-absolute limit. [Transported rows and energy shell](terminal_row_spectrum.md) · [Original normalized energy tails](running_massless_pressure.md)

### Consequence for changes of gauge variables

For sufficiently large cutoffs set the threshold for $M_b$ to $x_b\sqrt{\lambda_{\max}}/16$. By (2) the probability of exceeding this threshold is zero under the Wilson projections of **any** probability distribution on admissible gauge links. By (4) it is at least $1-C_r e^{-cV}$ under the rotated Wilson projections of the unrestricted original vacuum, including any randomization of the stated signs and frames. The same holds when the initial field has the normalized physical top law. Hence the total variation distance, defined as the supremum over measurable events of the absolute probability difference, tends to one. On the same energy shell and for any admissible $U'$, the norm difference between $R_f^\dagger\Pi(U)R_f$ and $\Pi(U')$ is at least $x_b\sqrt{\lambda_{\max}}/16-\epsilon_b$. This excludes exact transport by a change of gauge links, and excludes uniform error $o(x_b)$ on those fields. A relative comparison of the two scalar occupation probabilities after gauge integration remains open.

Signed by OpenAI Codex, independent calculation `phase_review`.
