# Plaquette exceedances in the original massless source integral

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation from main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. The [November overlap definition and restricted-column identity, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) enter through the [original massless pressure and clipped Pfaffian estimates](massless_relative_pressure.md). Keep the thermal spin seam, the fundamental gauge collar and the physical terminal strength.

Let $V=N^4$, $N=32\cdot3^j$, and $\beta=3\log N/\pi^2$. At threshold $a\ge0$, count each elementary fundamental plaquette $p$ once in
$$
 S=\#\{p:\sqrt{\beta}\,\|1-U_p\|>\sqrt a\},\qquad
 p(a)=\operatorname{erfc}(\sqrt a)+2\sqrt{a/\pi}\,e^{-a}.
$$
Here $p(a)$ is the probability that the squared length of a three-component centered Gaussian of covariance $1/2$ times the identity exceeds $a$. Use the original integration $d\mu_\beta$, massless partition $Z_0$, and any of the positive densities $F$ given by the massless Pfaffian, the complete physical terminal density $T_b$, or the minimal chiral source $B$ including its physical strength on any fixed [detected sector](full_chiral_saturation.md). Extend this last density by zero elsewhere.

For every fixed $0<\delta<1$ and every sequence $a$ with $p(a)\beta^{1/40}\to\infty$, the following holds at all sufficiently large cutoffs for a constant $c_\delta>0$:
$$
 \frac1{Z_0}\int_{|S-6Vp(a)|>\delta\,6Vp(a)} F\,d\mu_\beta
 \le 2\exp[-c_\delta Vp(a)].                                           \tag{1}
$$
It also holds with a decreased $c_\delta$ under the probability normalized by each density's own integral, by its lower pressure bound. For example one may take $a=(\log\beta)/40+(1/2-\epsilon)\log\log\beta$ for any fixed $\epsilon>0$.

### The three-color curl in an open box

Use the boxes of side lengths $L$ to $2L$, $L=\lfloor\beta^{1/32}\rfloor$, of the [open Gaussian comparison](open_box_pressure.md). In one color, $\sqrt{\beta}\,BX$ under its normalized Gaussian has covariance the orthogonal projection onto the range of the real edge-to-face curl $B$. The tree gauge has the full curl range because subtracting a vertex gradient sets all tree edges to zero. Denote the projection's diagonal at a face $f$ by $v_f$.

Embed the box in a periodic four-torus of independent side length $T$. The periodic curl projection has diagonal $(1-T^{-4})/2$ at every oriented-positive face. Indeed permutations and translations make the diagonal constant. At each of the $T^4-1$ nonconstant Fourier momenta, exterior multiplication by the nonzero vector of forward differences maps the four edge directions onto a three-dimensional space of faces, and the constant mode has rank zero. Dividing the trace by $6T^4$ gives that diagonal. Restrict any periodic curl to the internal faces of the box. It is an open-box curl, its norm cannot increase, and its coordinate at $f$ is unchanged. The supremum of that squared coordinate on the unit ball of the respective range is the projection diagonal. Taking $T\to\infty$ gives $1/2\le v_f\le1$.

The sum of $v_f$ is the number of internal edges minus the number of vertices plus one. This is the number of off-tree edges since zero curl implies a gradient in an open rectangular box. With $|K|$ the vertex count and side lengths $n_i$, the edge count is $|K|(4-\sum_{i\ {\rm axes}}n_i^{-1})$. The face count is $|K|\sum_{i<j\ {\rm axis\ pairs}}(1-n_i^{-1})(1-n_j^{-1})$. Thus
$$
 0\le\sum_{f\ {\rm internal\ faces}}(v_f-1/2)\le C|K|/L.              \tag{2}
$$

Write the three-color Gaussian curl as the coordinate projections of a standard Gaussian on the direct sum of the three curl ranges. For each $f$ let $R_f$ be its three-component coordinate map divided by $\sqrt{v_f}$. Then $R_f R_f^*=1$ on the three color components and $\sum_{f\ {\rm internal\ faces}}R_f^*R_f/2\le1$ on the Gaussian domain by (2) and $v_f\ge1/2$. For bounded positive functions $g_f$ bounded away from zero this implies
$$
 \mathbb E\prod_{f\ {\rm internal\ faces}} g_f(R_f X)^{1/2}
 \le \prod_{f\ {\rm internal\ faces}}(\mathbb E g_f)^{1/2},             \tag{3}
$$
where $X$ here is standard Gaussian on that domain and the expectations on the right use three independent unit Gaussians. To verify (3), apply the Gaussian Ornstein–Uhlenbeck semigroup to every $g_f$ for the same time $s$ and denote the resulting functions by $g_{f,s}$. Its generator is the Laplacian minus the radial first derivative. It commutes with composition by $R_f$ since $R_fR_f^*=1$. Gaussian integration by parts shows that the derivative of the left side has integrand equal to its current product times
$$
 \tfrac12\sum_{f\ {\rm internal\ faces}}|\nabla\log g_{f,s}|^2
 -\left|\tfrac12\sum_{f\ {\rm internal\ faces}}
                R_f^*\nabla\log g_{f,s}\right|^2\ge0 .
$$
The last inequality follows from the adjoint operator bound for the map $x\mapsto (R_f x/\sqrt2)_f$. At infinite time the integrand product is constant. Smooth at positive time first, then take the time to zero by bounded convergence for the spherical indicators below, whose boundaries have zero Gaussian measure.

### Upper and lower deviations in vacuum units

On the good box in the cited comparison the true chord differs from $|(BX)_f|$ by at most $C d^2$, $d=C_0 L\beta^{-2/5}$, from the product of its four exponentials. For fixed real $t$ upper bound the box integral of $\exp(t S_{\rm internal})$ there by tilting the Gaussian count at radius $\sqrt a-C\sqrt\beta d^2$ for $t\ge0$, and $\sqrt a+C\sqrt\beta d^2$ for $t<0$. A negative radius includes all faces. The original Haar and Wilson error is at most $\exp[C|K|(\beta d^3+d^2)]$.

In (3) take $g_f$ equal to the exponential of $2t$ times the tilted indicator, with its radius divided by $\sqrt{v_f}$. If $p_f$ is this face's Gaussian exceedance probability, the log integral relative to its Gaussian mass is at most $\tfrac12\sum_{f\ {\rm internal\ faces}}\log(1+(e^{2t}-1)p_f)$. Uniformly in the nonnegative threshold, the radial Gaussian density is bounded for $1/2\le v_f\le1$. The derivative with respect to the variance of its tail at radius $y$ has absolute value bounded by a constant times the supremum of $z^3e^{-z^2/2}$, $z=y/\sqrt{v_f}$. Therefore (2) yields
$$
 \left|\sum_{f\ {\rm internal\ faces}}(p_f-p(a))\right|
 \le C|K|(L^{-1}+\sqrt\beta d^2).
$$
The bad-box integral divided by the untilted Gaussian mass is at most $\exp[-\beta^{1/5}/4+6|t||K|]$. The Gaussian upper comparison for the good part costs at worst $\exp(-6|t||K|)$ from the tilt itself. Since $|K|\le16 L^4$, the additive bad-box error is absorbed at relative cost at most $\exp(-\beta^{1/5}/8)$ eventually. Omitted crossing faces cost $\exp(C|t|V/L)$ for the full upper bound, and their number changes the reference count by at most $CV/L$.

First restrict the full source to $\beta E\le A V$ with $E$ the total Wilson deficit and $A$ sufficiently large and fixed. There the ratio of $F$ to the free thermal Pfaffian is at most $C_r\exp(C_A V\beta^{-1/40})$ by the clipped spectral estimate, including the rank factor for $T_b$ and the fieldwise $B\le C_r T_b$. The denominator lower bound in the joined open boxes is this free Pfaffian times the product of open Gaussian masses and the common central gauge scalar, with log loss at most $CV\beta^{-1/40}$. This follows directly from the joined-domain lower integral, its Gaussian mass and the real-ray bound there. The complement of the energy shell contributes at most $C_r e^{-V}Z_0$ before tilting by the same pressure estimate. Apply the exponential Markov bound only on the retained shell. Using $\log(1+x)\le x$ on the Gaussian comparison gives
$$
 \log\!\left[\frac1{Z_0}\int_{\beta E\le AV} F e^{tS}\,d\mu_\beta\right]
 \le 3Vp(a)(e^{2t}-1)+C_t V\beta^{-1/40}.
$$
For the upper and lower deviations use $2t=\log(1+\delta)$ and $2t=\log(1-\delta)$ respectively. The log upper bounds are
$$
 -3Vp(a)\big[(1\pm\delta)\log(1\pm\delta)\mp\delta\big]
       +C_\delta V\beta^{-1/40}.
$$
Both brackets are positive. Restore the discarded energy mass to obtain (1).

### Absolute weight of the previously constructed diffuse fields

For any prescribed number $1\le M_N=o(\beta)$ of moved links, in the [diffuse charged lower integral](diffuse_charged_source_outside_local_fillings.md) choose the strip parameter
$$
 a'=\min\{\sqrt{\beta/(1+M_N)},\sqrt{\log\beta}\}.
$$
The same restricted chart and energy-window argument hold since $a'\to\infty$ and $M_Na'/\beta\to0$. In the event consisting of the index, energy window and actual chord cap from that proof, every true chord is at most $C_q\sqrt{a'/\beta}$. Take $a=C_q^2a'$ in (1). Here $p(a)\beta^{1/40}\to\infty$, and the entire capped event has $S=0$. For $F=B$ or $T_b$ its integral obeys, at all sufficiently large cutoffs with constants enlarged,
$$
 \exp[-C_q V(\beta^{-1/40}+e^{-a'/2})]
 \le \frac1{Z_0}\int_{\rm capped\ event} F\,d\mu_\beta
 \le 2\exp[-c Vp(C_q^2a')].
$$
Thus this charged event has vanishing unscaled weight and zero log weight per site. Each admitted neutral replacement on its specified small masks still requires at least $9\pi^2|q|/5-o(1)$ affected-cell energy. Equation (1) leaves open the unscaled weight of uncapped charged configurations with no low-energy neutral replacement inside its typical band.

Signed by OpenAI Codex.
