# Two failures of site reflection for the massless overlap law

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, C18. Li Botao, operator. OpenAI Codex GPT-6, proof. Use the [mixed derivative](overlap_site_hessian_dec19.md) at **5b56ade3fd0e9b69eabbd8944ae3db44cc63b59e** and the [layer comparison](overlap_site_layers_dec19.md) at **fae700d1e00ae562c0f83fec1984d75ae8d22295**. The thermal spin, smooth gauge action, ordered Majorana exponent, physical projection $Q_b^TQ_b$ and contacts are unchanged. Take $N=32b$, $b=3^j$, and write $M=N/2$.

For the [site reflection](conditioned_index_sewing.md) fixing slices $0,M$, use $X$ for the two spatial boundary arrays and $A,B$ for the two half histories in the same orientation. Write $p(A,B)$ for the original massless Pfaffian and $T_b(A,B)$ for the [terminal top coefficient](terminal_normalization_equivalence.md) of the join, at the common $X$. For a half test $f(X,A)$ write out its reflected integral against a density $K$ as
$$
 \mathcal I_K(f)=
 \int w_\partial(X)dX\int d\lambda_X(A)d\lambda_X(B)\,
                    \overline{f(X,A)} f(X,B) K(A,B).
$$
The measures are exactly those in the site reflection formula, with all temporal links integrated once. For all sufficiently large $N$ and every finite $\beta\ge0$ the following hold.

1. A real gauge-invariant half polynomial, allowing the spatial boundary links, has $\mathcal I_p(f)<0$.
2. A real gauge-invariant half test $0\le f\le1$ has, for some $c>0$ independent of $N,\beta$,
$$
                  \mathcal I_{T_b}(f)\ge e^{cN^3}\mathcal I_p(f)>0 . \tag{1}
$$

The tests and all neighborhoods in the two assertions are chosen separately for each finite cutoff and each finite coupling. No common neighborhood size or positive lower bound on their gauge mass is claimed. In (1) the denominator contains the same half weights as the numerator. The unrestricted physical criterion has $f=1$.

## 1. An extensive strict inequality

In the notation of the mixed derivative, let $p(s,t)$ have the two fundamental direction-one pulses at times $1,-1$ with angles $s(-1)^{x_1}/2$ and $t(-1)^{x_1}/2$ multiplying $\mathrm i\sigma_3$ in the exponent. For the trivial background with antiperiodic spin, $p(0,0)>0$. In a complex bidisk $|s|,|t|\le\delta$ of fixed positive radius,
$$
                 \frac1{N^3}\log\frac{p(s,t)}{p(0,0)}
$$
has an analytic branch vanishing at the origin, bounded independently of $N$. Indeed take the inverse links in the backward hops and use the separated sign contours. For the two disjoint pulse times the change in $H$ has norm at most $2(e^\delta-1)$ by the two direction-one hops. Use the two free rectangular contours of [flat §2](overlap_site_twist_dec19.md), at distance at least $1/4$ from the spectrum. After conjugation by the exponential of $\alpha$ times cyclic distance to any chosen time, the additional change is at most $2(e^\alpha-1)$ by the temporal hops. Take $\delta,\alpha>0$ with $2(e^\delta-1)+2(e^\alpha-1)<1/8$. The resolvent norm of the conjugated operator is then at most eight, by the geometric series. The resolvent identity with one pulse difference and two exponential tails as in [layers §2](overlap_site_layers_dec19.md) gives
$\sum_{i,j\ {\rm times}}\|E_{ij}\|\le C\delta$ for the change $E$ of the half overlap. The free inverse $J_{\rm th}$ has bounded blocks by [flat (2)](overlap_site_twist_dec19.md). Thus $J_{\rm th} E$ has norm below $1/2$ in the time supremum of spatial Hilbert norms for small $\delta$. Expanding the trace by choosing the two time ends of each $E$ independently gives
$$
 |\operatorname{Tr}(J_{\rm th}E)^k|
 \le 12N^3\left[
    \sup_{i,j}\|(J_{\rm th})_{ij}\|
         \sum_{i,j\ {\rm times}}\|E_{ij}\|\right]^k .
$$
The convergent log determinant series with coefficient $(-1)^{k+1}/(2k)$ proves the claim, using the analytic square root fixed at zero. On the real bidisk this is the physical positive branch.

Simultaneous reversal $(s,t)\mapsto(-s,-t)$ is a common color rotation. Reflection exchanges the two times and preserves the massless Pfaffian by its singular values, including the temporal spin sign. All odd total degrees vanish. Cauchy's inequalities on both lines $(s,t)=(a,\pm a)$ therefore give for $0<a<\delta/2$
$$
 \left|\frac1{N^3}\log\frac{p(a,-a)}{p(a,a)}
       +\frac{2a^2}{N^3}\partial_s\partial_t\log p(0,0)\right|
      \le C a^4 .
$$
The [analytic and arithmetic bounds on the limiting integral](overlap_site_cubature_dec19.md) give $N^{-3}\partial_s\partial_t\log p(0,0)<-3/10000$ for all sufficiently large $N$. Fix $a>0$ sufficiently small once, satisfying also the smallness bounds below. Then
$$
    p(a,-a)=p(-a,a)\ge e^{c_0N^3}p(a,a),\qquad
                 p(a,a)=p(-a,-a)>0, \qquad c_0>0.                  \tag{2}
$$
The smooth gauge weight stays strictly positive. Its half factors multiply to the same product on the two sides of the squared mixed versus self comparison.

## 2. A mixed join with zero vacuum and a large physical top

For identity boundary arrays let the first half have pulse $a$ at time one. Take the other half with pulse $-a$ at time one in its own coordinates and replace every temporal link on its last step into $M$ by $R=\mathrm i\sigma_1$. Both self joins have vacuum $p(a,a)$. On the second self join the two transports at $M$ are $R,R^{-1}$ and can be removed by a common change of frame on that slice since all its spatial links are identity. In either mixed join one common transport $R$ or $R^{-1}$ remains. A change of frame at $M$ places it on the bond layer $M-1$ into $M$ in both cases. Place the thermal sign there as well by the scalar spin-frame sign on a union of whole terminal cells. This commutes with $Q_b^T Q_b$ because the cells are disjoint and both seams are cell boundaries.

The pulses preserve the third adjoint color. Since $\operatorname{Ad}R$ and $\operatorname{Ad}R^{-1}$ negate that color, the thermal sign cancels there. The spatially and temporally constant spinors in that color have Wilson matrix $-1$, polarity $-\mathrm{chir}$ on their spin space and half overlap zero. Thus the mixed vacuum vanishes exactly.

For the mixed $T_b$ the reference with the common transport deleted has vacuum $p(a,-a)$ in both orders. The two pulse layers are far from the new seam, with sum of maximum logarithm norms $a$ and near-layer square norms all zero. The additional projection condition in [layers (2)](overlap_site_layers_dec19.md) also holds. The [original hierarchical path](uv20_exact_blocking.md) from the cell root to a site is a concatenation of positive coordinate steps, including straight lifts of coarser links. It never crosses the seam. Each pulse time is visited in at most one uninterrupted time segment. Along that segment the successive direction-one steps have consecutive first coordinates and alternating signs, and all other transports there are identity. The signed number of steps on that pulse has magnitude at most one. Hence every path differs from the flat transport in adjoint norm by at most $2a$. Each cell uses weights $b^{-2}$ on $b^4$ sites. Cauchy–Schwarz on the cell, followed by disjoint support, bounds the change of $Q_b$ by $2a$, hence that of its projection by $4a$. Decrease the fixed $a$ if necessary. It follows in both mixed orders that
$$
             p(A,B)=0,\qquad
             T_b(A,B)\ge C^{-1}p(a,-a)
                     \ge C^{-1}e^{c_0 N^3}p(a,a).                   \tag{3}
$$
The estimate uses the actual saturated coefficient on the singular field.

## 3. Half tests in the gauge integral

We justify localization under full gauge invariance at each finite $N$. In the first assertion use the halves of (2) without the extra transport. In the second use the halves of (3). Put $P=p(a,a)$. Perturb the common spatial arrays on the two fixed slices by an arbitrarily small amount so that each has only central stabilizer. On each connected slice keep a tree at identity and give two distinct non-tree links small noncommuting holonomies at the base point. A stabilizing gauge rotation is constant along the tree and commutes with both holonomies, hence is a common center element. The original plaquette weights are strictly positive before perturbation, so they remain so. The massless Pfaffian and undivided terminal coefficient are continuous at all these joins by the Wilson gap, including at the zeros. The perturbation can be chosen separately at each $N$.

For either pair, take real nonnegative continuous invariant bumps $u_1,u_2$ about the two compact half gauge orbits including their common boundary, positive on the orbits. They can be taken as continuous functions of distance to the orbit for the product bi-invariant metric. At an exact matching of two such orbits, the two boundary frames differ by a stabilizer on each slice. They therefore agree in the adjoint representation. The joined adjoint field is related to the selected join by a single adjoint frame, so both $p$ and $T_b$ coincide with their selected values. This statement allows independent center choices at the two endpoints. Compactness now gives uniform bounds for all joins in sufficiently small orbit neighborhoods. Otherwise a sequence of violating joins would have a subsequence converging to an exact match.

Specifically, choose the perturbation and neighborhoods so all self joins have $P/2\le p\le2P$. In the first pair take $p>3P$ on both mixed joins, possible by (2) for large $N$. In the second pair take $p\le2P$ and $T_b\ge (2C)^{-1}e^{c_0N^3}P$ on both mixed joins, by (3). All bounds hold on the corresponding bump supports.

Write $m_i(X)=\int u_i(X,A)\,d\lambda_X(A)$ for $i=1,2$. These are continuous, invariant and positive on the selected boundary orbit, by strict positivity on neighborhoods of the selected halves. Choose a common real continuous invariant boundary cutoff $g$ nonzero there with support where both masses and $w_\partial$ are bounded below by positive numbers. Extend $g u_i/m_i$ by zero outside this region. Put
$$
             f=g\left(\frac{u_1}{m_1}\ \pm\ \frac{u_2}{m_2}\right),
 \qquad     L=\int g(X)^2 w_\partial(X)dX>0 ,
$$
using nonnegative $g$. With the minus sign in the first pair,
$\mathcal I_p(f)\le(4-6)P L<0$.
Real polynomials in link matrix entries and their conjugates approximate this continuous real test uniformly by Stone–Weierstrass. Averaging over the compact half gauge group preserves polynomials and does not increase the approximation error. The form is continuous in uniform norm at finite cutoff, so the strict sign survives.

For the second pair use the plus sign. All four terms are nonnegative and each half bump has unit conditional mass before multiplication by $g$. Consequently
$$
       P L\le\mathcal I_p(f)\le8P L,\qquad
       \mathcal I_{T_b}(f)\ge C^{-1} e^{c_0 N^3} P L .
$$
Divide $f$ by its supremum. This preserves the ratio and proves (1), for instance with $c=c_0/2$ for large enough $N$.

The first test uses the **site** cut including its fixed slices. It does not decide the [link-reflected source form](sources20_temporal_forms.md) or any continuum limit. The second excludes a cutoff-independent comparison uniform over arbitrary common half multipliers. It leaves open the original top integral with multiplier one. In the [positive Haar comparison](overlap_site_fibers_dec19.md) the restricted weights are invariant under the change of thermal angle used there. The localized half tests need not have that invariance.

Signed by OpenAI Codex GPT-6.
