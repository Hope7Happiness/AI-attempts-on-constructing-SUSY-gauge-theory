# A massless relative determinant on a temporal slab

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task __overlap-adjoint-20261205__, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation on __fc8617e36b4fded50171ca4344f3a05209478a91__. The Wilson sign and half-overlap $D$ are those of the [November full-operator audit, §§2–4](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md). Use $N=32b$, $b=3^j\ge3$, $\beta=3\log N/\pi^2$, periodic spatial directions and the original thermal spin structure. Let $w$ denote the product of the [fundamental plaquette densities](gauge_weight.md), $p_0=|\det D|^{1/2}$ the oriented nonnegative vacuum and $T_b$ the absolute physical terminal top coefficient. All constants below are uniform in $N$.

### Haar fibers and hypotheses

Mark all positive temporal links in $L$ consecutive layers, $cN\le L\le CN$. Left multiply each by $\exp(i\alpha T_1/L)$ for the original fundamental generator $T_1=\sigma_1/2$. This is a subgroup of the product link group of period $4\pi L$. In a fixed spatially periodic site frame take the product Haar quotient by this left action. Each orbit has uniform measure $d\alpha/(4\pi L)$. Equivalently the pivot link and its left subgroup coset supply the angle, with relative links carried along this action. The frame is fixed before disintegration. If a frame is chosen using unmarked links, condition on those links first.

Use an interval $I$ of bounded physical length and an interior reference angle $\alpha_*$ whose distance from its boundary is at least a fixed $\eta>0$. On the convex hull of $I$ and the five angles $\alpha_j=\alpha_*+4\pi j$, $j=0,\ldots,4$, assume:

1. The Wilson kernel has the original uniform gap. All affected fundamental plaquettes lie in a fixed compact subset of the positive collar. The unchanged exterior weight is positive.
2. At $\alpha_*$ the adjoint transports in a time slab padding the marked layers by $\epsilon N$ at each end differ from identity by at most $C/N$ in the chosen frame. The thermal seam may be placed outside this padding. No linkwise closeness is assumed further away.
3. At the five angles the smallest massless singular value is at least $d/N$. The five products $w(\alpha_j)p_0(\alpha_j)$ are between fixed positive multiples of $w(\alpha_*)p_0(\alpha_*)$.

With the [terminal physical coisometry and contact](terminal_normalization_equivalence.md), one has
$$
 w(\alpha)T_b(\alpha)\le Cw(\alpha_*)p_0(\alpha_*)\quad(\alpha\in I),
 \qquad
 \frac{\int_I w(\alpha)T_b(\alpha)\,d\alpha}
      {\int_I w(\alpha)p_0(\alpha)\,d\alpha}\le C.                      \tag{1}
$$
This allows a fully detected quartet of exact zero modes inside $I$. The proof uses a massless inverse only at the five angles. With measurable disjoint intervals and uniform hypotheses, integration over the quotient gives an upper bound $C Z_0$ for the original source on their union, where $Z_0$ is the unrestricted vacuum integral.

### Local inverse estimate at one angle

Write $D_*=D(\alpha_*)$, $G=D_*^{-1}$. Then $\|G\|\le N/d$. Choose a real time cutoff $\chi$ equal to one on the marked region plus an inner padding, and zero outside a larger padding with a remaining buffer, each of thickness a fixed positive multiple of $N$. Choose its one-step increment at most $C/N$. With $D_f$ the free thermal half overlap in the same frame, we claim
$$
 \|\chi(D_f-D_*)\|+\|[D_f,\chi]\|\le C/N.
$$
For the first term, extend the reference links on the padded slab by identity outside, with the free thermal sign. The Wilson stencil of this auxiliary field differs from the free stencil by $C/N$ on the full lattice in operator norm. The fixed sign contours then give the same estimate on their overlap difference. The auxiliary and original stencils agree throughout the buffer. The degree $1+2k$ [Wilson polynomial truncation](marked_locality.md) gives identical rows after multiplication by $\chi$ for $1+2k$ smaller than the buffer thickness. Its norm remainder is exponentially small in $N$ for both operators. For the second term use the exponential free row bound, the Lipschitz increment and the finite first absolute displacement moment, summing over rows and columns. Hence
$$
 (D_f+N^{-1})\chi G
 =\chi+\chi(D_f-D_*)G+[D_f,\chi]G+N^{-1}\chi G,\qquad
 \|(D_f+N^{-1})\chi G\|\le C.
$$
For a matrix $A$, $\|A\|_5=(\operatorname{Tr}|A|^5)^{1/5}$, counting all complex singular values. The [free Fourier symbol](free_anchor.md) is normal, accretive, has its sole zero at the momentum origin and its singular value there is bounded below by a positive constant times torus distance to zero. The singular values of $D_f+N^{-1}$ are therefore bounded below by $c(1+h)/N$ in the shell of thermal grid points at distance between $h/N$ and $(h+1)/N$ from zero. Its multiplicity is at most $C(1+h)^3$. Summing $(1+h)^{-2}$ gives
$$
 \|(D_f+N^{-1})^{-1}\|_5\le CN,\qquad \|\chi G\|_5\le CN.             \tag{2}
$$

### Relative traces at five angles

Put $E(\alpha)=(D(\alpha)-D_*)G$. A real derivative of order $l=1,\ldots,5$ costs $C_l N^{-l}$ in $\|\partial_\alpha^l D\|$. Indeed on the complex disk of radius $c_0 L$ about each real angle the changed Wilson hops and inverses vary by at most the fixed small threshold of [marked locality](marked_locality.md). Cauchy's formula gives the same derivative bound times $C e^{-c'N}$ on the remainder of a polynomial truncated inside the inner padding. Every differentiated polynomial path visits a marked hop, so its right endpoint has $\chi=1$. Using (2), the ambient dimension $12N^4$ and $\|G\|_5\le (12N^4)^{1/5}N/d$ gives
$$
 \|E^{(l)}\|_5\le C_l N^{1-l}\quad(1\le l\le5),\qquad \|E\|_5\le C.    \tag{3}
$$
The last inequality integrates the first derivative from $\alpha_*$. Constants can depend on the fixed hull length.

For finite matrices use the fifth regularized determinant with its explicit trace subtraction,
$$
 Q(E)=\operatorname{Re}\sum_{\substack{1\le k\le4\\\mathrm{trace\ powers}}}
       \frac{(-1)^{k-1}}{k}\operatorname{Tr}E^k,\qquad
 |\det{}_5(1+E)|=|\det(1+E)|e^{-Q(E)}.
$$
For $\|E\|_5\le C$, this modulus is at most a constant. If $\|(1+E)^{-1}\|\le C'$ it is also bounded below by a positive constant. Indeed for eigenvalues $|z|\le1/2$, subtracting four Taylor terms from $\log|1+z|$ leaves at most $C|z|^5$ in absolute value. On $1/2\le |z|\le C$ the same upper bound holds including the zero of the determinant by continuity of its modulus. A lower bound holds when $|1+z|\ge 1/C'$. Sum using $\sum_{z\ {\rm eigenvalues}}|z|^5\le\operatorname{Tr}|E|^5$, with algebraic multiplicities (Schur triangularization and contractive diagonal projection in Schatten norm).

In the fifth derivative of $\operatorname{Tr}E^k$, let $\nu$ count the factors hit at least once. Their orders total five. Hölder with $k$ factors in Schatten class five and the identity in the remaining slot bounds the magnitude of each resulting word by
$$
 C(12N^4)^{1-k/5}N^{\nu-5}
 \le C'N^{-1+k/5},\qquad 1\le \nu\le k\le4.                            \tag{4}
$$
The fifth derivative of $\log[w(\alpha)/w(\alpha_*)]$ costs $C(1+\beta)N^4/L^5$. This follows face by face by differentiating the smooth collar logarithm and Wilson action on the stipulated compact set. At the five angles,
$$
 (1+E(\alpha_j))^{-1}=D_*D(\alpha_j)^{-1}
 =1+(D_*-D(\alpha_j))D(\alpha_j)^{-1}
$$
is uniformly bounded by the hop derivative and the stipulated gaps. The actual weighted determinant ratio at each node consequently bounds both signs of
$$
 F(\alpha)=\tfrac12Q(E(\alpha))+\log[w(\alpha)/w(\alpha_*)].
$$
Equation (4) gives $\sup|F^{(5)}|\le C$. Its quartic interpolant at the five distinct nodes has bounded coefficients in the shifted coordinate $\alpha-\alpha_*$. The interpolation error is bounded by $\sup|F^{(5)}|\prod_{j=0}^4|\alpha-\alpha_j|/5!$ throughout the hull. This proves $|F|\le C$ even where the massless determinant vanishes.

### Physical terminal determinant and denominator

In the original top, $c_b=(1-b^{-1})/2$, $t_b=(bc_b)^{-1}\le96/N$ and $T_b=c_b^{r/2}|\det(D+t_b Q_b^*Q_b)|^{1/2}$, with fixed terminal rank $r$. The relative perturbation of $E$ is $H=t_b Q_b^*Q_bG$, of rank at most $r$ and norm at most $96/d$. Expand $Q(E+H)-Q(E)$ into words of length at most four. In each word at least one $H$ has trace norm at most $96r/d$, and the other factors have bounded operator norms. Thus the difference is bounded. Also $\|E+H\|_5\le C$. It follows that
$$
 \frac{wT_b}{w(\alpha_*)p_0(\alpha_*)}
 =c_b^{r/2}\exp\!\left(F+\tfrac12[Q(E+H)-Q(E)]\right)
            |\det{}_5(1+E+H)|^{1/2}\le C .
$$
Near $\alpha_*$, (3) gives $\|E\|\le1/2$ on an interval of fixed positive length inside $I$. There $wp_0/[w(\alpha_*)p_0(\alpha_*)]=e^F|\det{}_5(1+E)|^{1/2}\ge c$. Integrating gives (1).

### Gauge-related nodes and positive Haar neighborhoods

If the marked temporal links and all spatial links on the intervening slices including both ends commute with $T_1$, all five configurations are gauge-equivalent. For the convention $U_{xy}\mapsto g_x U_{xy}g_y^{-1}$ take $g(t)=\exp[-4\pi i j\, n(t) T_1/L]$, where $n$ increases by one on every marked layer from zero to $L$. The endpoint is identity. This restores exactly the positive shift $4\pi j/L$ on each marked temporal link. Outside the slab $g=1$. Every affected plaquette trace along the orbit is constant by cancellation of the common temporal phase. Hence a gap at $\alpha_*$ gives hypothesis 3 for any such exterior. If a compact positive collar and the single gap persist while changing exterior links, this argument still applies.

For positive transverse Haar volume, keep a commuting comparison inside the slab just specified and allow a total fundamental link displacement there at most $c/N$ in the unnormalized sum of link geodesic lengths. Outside these links compare to exactly the same exterior. At every node the induced Wilson perturbation on the interpolation path to the comparison costs $C c/N$ in operator norm. The corresponding overlap derivative costs at most $C\sum_\ell e_\ell$ in trace norm, where $e_\ell$ are these geodesic lengths: each derivative of the Wilson stencil has fixed rank per link, and bounded Wilson contour resolvents preserve trace norm. Starting from a gap $d/N$, choose $c$ small enough to retain $d/(2N)$ along the path. Integration of $\tfrac12\operatorname{Re}\operatorname{Tr}(D^{-1}\partial D)$ costs $CN\sum_\ell e_\ell\le C$. Only a bounded number of fundamental faces per displaced link contribute to the gauge log change, costing $C(1+\beta)\sum_\ell e_\ell$ on an interior collar. Thus hypothesis 3 holds for all these actual noncommuting links. In a transverse quotient chart the conditions can be made strict, so their interior about any strictly passing configuration has positive product Haar measure at each cutoff. This statement gives no cutoff-independent lower bound on that volume.

For example take the [two-pulse stationary quartet](stationary_seam_physical_pole.md) with a closed padded slab strictly inside its pulse-free, seam-free interval. At the commuting reference, spreading the seam displacement uniformly on these layers is a site gauge change of the displaced-seam configuration: advance the frame through the pulse-free interval and then carry its constant value to the seam, choosing the interval after the last pulse. At $\alpha=0$ the original stationary quartet is exactly zero and fully detected. Choose a fixed sufficiently small nonzero $\alpha_*$; equation (1) of that calculation gives a gap $d/N$. Exterior links may now move by $c'/N$ each from this seed in the given frame: the uniform full-operator norm perturbation is at most $Cc'/N$ regardless of their number. For sufficiently small $c'$ the anchor gap and padded weak-field condition persist, and the gauge collar is interior throughout. Combined with the preceding slab perturbations, (1) controls actual transverse neighborhoods of the detected pole. Controlling the union of the remaining exteriors and the charged sectors in the original normalized measure is open.

Signed by OpenAI Codex.
