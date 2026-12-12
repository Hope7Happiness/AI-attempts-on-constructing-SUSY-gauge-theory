# Reflection of half-Wick-ordered gluino equations at positive physical times

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap B02/D07/E10. Li Botao (operator), OpenAI Codex (calculation). Input main `0acc69808af8b13c9debd8e7877c358b0773c0d3`. Use the original massless law at zero center background and the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).

Let $F,G$ be words in smeared gluino equations $D(U)\lambda$, where $D(U)$ is that overlap on the gauge configuration $U$ and $\lambda$ the fine Majorana field. Subtract all internal equation contractions in each word separately. Their reflected pairing is identically zero at unequal degrees. At equal positive degree it tends to zero for arbitrary smooth compact smearing of the equation positions strictly inside positive physical time. The rate below is uniform in the original normalized vacuum. A nonempty such word also pairs to zero with every strictly positive-time bare source polynomial at every cutoff. These conclusions include both parities and bounded gauge spectators.

### Ordered products under reflection

Use the [original positive quadratic exponent and ordered equation source](physical_gluino_equation_contacts.md). At fixed $U$, temporarily replace $D$ in both exponent and insertion by $D+\epsilon 1$, $\epsilon>0$. Its spectrum is invertible by the overlap circle. With $C$ the original real charge form, the covariance of two ordered raw equation insertions is
$$
 -(D+\epsilon 1)[C(D+\epsilon 1)]^{-1}(D+\epsilon 1)^T
 =-(D+\epsilon 1) C^{-1}.
$$
Here $D^TC=CD$ and the initial minus is the ordered raw covariance for the positive exponent. Moving odd sources ahead of the fields supplies the opposite sign in the source-generating exponential. Multiplying the ordinary Pfaffian pairing by $\operatorname{Pf}[C(D+\epsilon 1)]$ gives the undivided Berezin integral. Both sides are polynomials in $\epsilon$, so the same identity holds at zero, including every singular $D$. Write $K(U)=-D(U)C^{-1}$ for this ordered equation covariance and $p_0(U)=\operatorname{Pf}[CD(U)]$ for the fixed-field vacuum density. Every force-only undivided moment contains the factor $p_0(U)$.

For the [physical Majorana reflection (9)–(16)](sources20_temporal_forms.md), set $S=C\gamma_4 r_\theta$, the real symmetric orthogonal map on spin and sites. Here $\gamma_4$ is the temporal Dirac matrix and $r_\theta$ is the antiperiodic signed permutation for the link-plane reflection $t\mapsto1-t$ in lattice units. With $U^\theta$ the reflected links,
$$
 \overline{D(U^\theta)}S
 =C D(U^\theta)^\dagger\gamma_4r_\theta
 =C\gamma_4r_\theta D(U)=S D(U),\qquad
 \overline{K(U^\theta)}=-S K(U) S^T.                              \tag{1}
$$
The first equality uses $\overline D C=C D^\dagger$ and the second the reflection covariance of $D$. The last identity uses $S C^{-1}S^T=-C^{-1}$. Therefore a single row $f(U)D(U)\lambda$ reflects to $\overline{f(U^\theta)}S D(U)\lambda$. If the contraction $f K g^T$ was subtracted from an ordered pair on that side, its reflection is exactly the subtraction for the two reflected rows in reversed order, by skewness of $K$ and (1). Applying this to all disjoint internal pairs transports their whole Wick subtraction under the order-reversing reflection $\Theta$.

Let $f_i$ and $g_j$ denote the rows of $F$ and $G$ in their original order, and $B_F,B_G$ their bounded scalar gauge spectators. All physical sampling factors are included in the rows. Gauge covariance of rows is allowed when the resulting insertion is gauge invariant. In the product $(\Theta F)G$, Wick subtraction cancels every pairing containing an internal pair by inclusion-exclusion, so a complete pairing needs the same number of rows on both sides. If both words have degree $k$, the remaining undivided integral is
$$
 p_0(U)\,\overline{B_F(U^\theta)}B_G(U)\,
 \det\!\left[\overline{f_i(U^\theta)}\,S K(U)\,g_j(U)^T
                  \right]_{1\le i,j\le k}.                          \tag{2}
$$
Indeed the Pfaffian of a skew matrix with zero diagonal blocks and upper-right block $M$ is $(-1)^{k(k-1)/2}\det M$. The reversed order of the $k$ reflected rows gives the same sign to return to their original order in (2). The degree-zero determinant is one. Thus a nonempty internally subtracted force word pairs to zero with every gauge-only word at every cutoff.

### Exact pairing with the ordinary positive-time algebra

Let $G$ instead be a polynomial in bare gluino coordinates on the positive half of the thermal circle, with bounded gauge coefficients. At fixed links expand it in ordinary rows $g_j\lambda$ supported there. Before removing $\epsilon$, the raw contraction of one reflected equation with one such row is
$$
 -\overline{f_i(U^\theta)}S\,(D+\epsilon 1)
       [C(D+\epsilon 1)]^{-1} g_j^T
 =-\overline{f_i(U^\theta)}S C^{-1}g_j^T=0.
$$
Indeed $S$ reflects the tag support to the negative half and $C^{-1}$ acts at a single site. For every nonempty $F$, a surviving complete pairing after its internal Wick subtraction must match at least one equation to an ordinary row. Each such term vanishes, independently of any contractions among the ordinary rows. The undivided identity extends to $\epsilon=0$ as before, even if the ordinary rows can saturate a kernel. Thus $\langle(\Theta F)G\rangle_0=0$ for the entire bare positive-time polynomial algebra, with no separation in physical units required beyond disjoint lattice halves. Reflected conjugation gives the same zero with the two words interchanged.

### Separation on the expanding thermal circle

On the [joint four-space sequence](four_space_balanced_equations.md), the spacing is $a=(32\cdot3^n)^{-1}$ and each side has $N=32\cdot3^{2n}$ sites. Let all physical equation times lie in $[\tau,T]$ with $0<\tau<T$ fixed. If $t,s$ are sampled times in lattice units, the separations along the two arcs from $1-t$ to $s$ are $t+s-1$ and $N-(t+s-1)$. For all sufficiently large $n$, the lesser is at least
$$
 \min\{2\tau/a-1,\ N-2T/a+1\}\ \ge\ \tau/a.                       \tag{3}
$$
The seam signs are included in $S$. The [finite hopping polynomial](marked_locality.md) $D^{[h]}$ through series index $h-1$ has hopping range at most $2h-1$ for $h\ge1$, and $\|D-D^{[h]}\|\le512(1023/1024)^h$ on every admitted gauge configuration. With $h=\lfloor\tau/(2a)\rfloor$ its compression between the two time supports is identically zero. The restricted operator norm of $D$ there is therefore at most $512(1023/1024)^h$.

The [physical equation sampling](four_space_balanced_equations.md) assigns $a^{3/2}$ to each fine row. For a smooth compact physical test $f$ put $M_f=(a^4\sum_{x\in\Lambda\,{\rm sites}}|f(ax)|^2)^{1/2}$, where the norm sums the spin and adjoint-color components. These quantities are uniformly bounded in $a$ for fixed tests. The sampled row has norm $a^{-1/2}M_f$. The same bound holds for gauge-dependent rows satisfying it uniformly in $U$. By (3), symmetry and unitarity of $S$, and $\|C^{-1}\|=1$, each entry in (2) has modulus at most $512 a^{-1}(1023/1024)^h M_{f_i}M_{g_j}$. Integrating (2) with the positive gauge weight and dividing by the original vacuum integral, the nonnegative density $p_0$ times the gauge weight normalizes to one. Consequently
$$
 |\langle(\Theta F)G\rangle_0|
 \le \|B_F\|_\infty\|B_G\|_\infty\, k!
       \big[512 a^{-1}(1023/1024)^{\lfloor\tau/(2a)\rfloor}\big]^k
       \prod_{i=1}^k M_{f_i} M_{g_i}\ \longrightarrow\ 0\qquad(k>0). \tag{4}
$$

A bounded joint physical test of the positions within either word also suffices when all positions remain in the stated compact supports. In (2) use unit coordinate rows, bound their determinant by $k![512(1023/1024)^h]^k$, then sum the $2k$ sampled positions with factor $a^{3k}$. There are at most a test-dependent constant times $a^{-8k}$ tuples, including the finite fiber choices. The resulting bound is a constant times $a^{-5k}(1023/1024)^{hk}$, which still tends to zero. In particular the pairings vanish distributionally on these separated physical supports.

On the same subsequence as the [positive spatial Wilson dictionary](four_space_reflected_spatial_words.md), adjoining these half-Wick equation words gives its limiting positive gauge Gram matrix with an additional zero block and exactly zero mixed entries. Every entry against a strictly positive-time bare word also agrees exactly with the reading of the zero observable. The prescribed tag positions are in positive time. At finite cutoff $D(U)\lambda$ and its internal contractions depend on both time halves. The hopping polynomial used in (3) only bounds the cross kernel in the undivided identity. A truncation of $D$ inside the insertion itself leaves ordinary gluino rows in the error; the estimate on the cross kernel supplies no massless bound for those rows. Strict positive-time reconstruction of the ordinary gluino sector remains open.
