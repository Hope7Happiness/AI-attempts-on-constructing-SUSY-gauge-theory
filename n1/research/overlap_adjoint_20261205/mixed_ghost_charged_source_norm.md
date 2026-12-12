# The unrestricted four-row norm on the minimally saturated charged sector

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `d86af79ccf2c2dc91589c51358b018b35ef3fd9c`. Use the original massless parameters $N=32b$, $x_b=2/(b+1)$, vacuum integral $Z_0$, gauge measure $d\mu_\beta$, and the [physical four-row mixed bracket](saturated_mixed_ghost_bracket.md). Fix either index $+4$ or $-4$ and the matching Weyl chirality. Only fields with exactly four complex zero modes can saturate the four ordinary rows. All integrals in this note are restricted to that charged sector, with every link on its original support. No smoothness, roughness, visibility or spectator-gap selection is imposed there.

Let $E$ be an isometry from the oriented four-dimensional complex coordinate space into the actual fine kernel. One may use a quaternionic orthonormal basis; its changes have complex determinant one and preserve all norms below. Write $p_{\rm red}$ for the reduced Pfaffian on the four-mode sector, namely the product of the square roots of the positive singular values with multiplicities. With the actual terminal coisometry $Q_b$, slab projection $\chi$ and mixed row $A\lambda=\{Q_\xi,Q_\eta\}\lambda+4v\cdot\nabla^c\lambda$ put
$$
 J=Q_bE,\qquad K=N Q_b\chi A E,\qquad G=J^*J,\qquad V=\sqrt{\det_{\mathbb C}G}.
$$
Both $J$ and $K$ map to the fixed terminal space of the selected chirality. Only $J$ must respect its quaternionic structure. The [original positive charge-four weight](charge_four_relative_pressure.md) is $x_b^2B=x_b^2p_{\rm red}V$. Write $Z_B=x_b^2\int B\,d\mu_\beta$ for its mass and $\mathbb E_B$ for expectation under that normalized positive charge-four weight when $Z_B>0$.

### Sharp norm and zero detection

A blocking-noise pairing removes two kernel rows, while a gluino-equation row vanishes on the kernel. Neither term saturates four zero modes. Consequently for four terminal covectors of norm at most one the absolute undivided defect is $b^{-2}p_{\rm red}$ times the absolute four-row determinant with rows $u_1K,u_2J,u_3J,u_4J$ in that order. Each physical ordinary row contributes exactly $b^{-1/2}$. Denote the supremum of this absolute defect over these four covectors at fixed links by $D_{\max}(U)$.

Because $J$ is quaternionic, its complex rank is $0,2$ or $4$. If $V=0$, the three rows coming from $J$ are linearly dependent; thus $D_{\max}=0$, including fields where the replaced row detects a missing kernel direction. At $V>0$ write $J=U G^{1/2}$ with $U$ isometric. Factoring $G^{1/2}$ on the right from the four rows gives
$$
           D_{\max}=b^{-2}p_{\rm red}\,V\,\|K G^{-1/2}\| .            \tag{1}
$$
Indeed $u_iU$ ranges over the whole dual unit ball in four dimensions. After choosing a maximizing first covector, take the other three to be an orthonormal basis of the orthogonal complement of its resulting row. The absolute determinant then equals the norm of that row. This attains the operator norm in (1). Extend the entire product in (1) by zero on the blind fields.

It follows at every cutoff that
$$
 \frac1{Z_0}\int D_{\max}\,d\mu_\beta
   =\frac{(b+1)^2}{4b^2}\frac{Z_B}{Z_0}
       \mathbb E_B\|N Q_b\chi A E\,(E^*Q_b^*Q_bE)^{-1/2}\| .         \tag{2}
$$
All rank-loss sets have already been accounted for. In particular (2) requires smallness **relative to the visibility of the same kernel direction**. The smooth-field upper estimate on $N\|\chi A E\|$ alone gives no such unrestricted conclusion.

### A positive complementary moment with no inverse

Give the terminal space its original orthonormal frame, and write $r$ for its fixed complex dimension. Let $D_2(U)$ be the Euclidean norm of the $r\binom r3$ ordered amplitudes with the first row taken from $K$ and the other three terminal basis labels in increasing order. The labels of the first row may equal any of the last three: the first differentiated row comes from a different map. Cauchy–Binet applied to the vertical stack of $J$ and $\sqrt t K$ gives exactly
$$
 D_2^2=b^{-4}p_{\rm red}^2\,[t]\det_{\mathbb C}(G+tK^*K).            \tag{3}
$$
Here $[t]$ extracts the linear coefficient. Summing instead over all ordered triples of ordinary basis labels multiplies the squared norm by $3!$, because repeated ordinary labels give zero. On detected fields the square root in (3) equals $b^{-2}p_{\rm red}V\|KG^{-1/2}\|_{\rm HS}$. Thus $D_{\max}\le D_2\le 2D_{\max}$ everywhere, since the complex domain has dimension four.

The two eigenvalues $g_1,g_2$ of $G$ in quaternionic multiplicity each occur twice in its complex spectrum. Hence
$$
 V=g_1g_2,\qquad
 \widetilde G=\tfrac12\operatorname{Tr}_{\mathbb C}(G)\mathbf1-G\ge0,
 \qquad [t]\det_{\mathbb C}(G+tK^*K)
          =V\operatorname{Tr}_{\mathbb C}(\widetilde G K^*K).         \tag{4}
$$
For $g_1g_2>0$, $\widetilde G=V G^{-1}$ and determinant differentiation proves (4). Both sides extend polynomially in $G,K^*K$ on the quaternionic positive cone: $V=((\operatorname{Tr}G)^2-2\operatorname{Tr}G^2)/8$. Alternatively on rank at most two every cofactor of the $4\times4$ Gram matrix vanishes. In an orthonormal eigenbasis, the trace on the right weights the squared Hilbert–Schmidt norm of $K$ on the first quaternionic line by $g_2$, and on the second line by $g_1$. This formula also allows coincident eigenvalues. No quaternionic-linearity of $K$ was used.

Using Cauchy–Schwarz with the **original** $p_{\rm red}d\mu_\beta$ once, (3)–(4) imply
$$
 \frac1{Z_0}\int D_2\,d\mu_\beta
 \le\frac{(b+1)^2}{4b^2}
 \left[\frac{Z_B}{Z_0}
 \frac{x_b^2}{Z_0}\!
 \int p_{\rm red}\operatorname{Tr}_{\mathbb C}(\widetilde G K^*K)
                                               \,d\mu_\beta\right]^{1/2}.       \tag{5}
$$
The second moment in (5) has no inverse Gram matrix, including arbitrarily close to blindness. It can be restricted to $V>0$ for a sharper bound, since $D_2=0$ on the complementary fields. On the whole sector it is nonnegative. Equations (3)–(4) compute the integrated norm by integrating their square root with $p_{\rm red}$ to the first power, without replacing it by a squared Pfaffian in the gauge law.

### Fixed source rows and gauge frames

At every field, every deterministic four-row reading is dominated by $D_{\max}$. Conversely, $D_2$ is bounded by the sum of the absolute values of the fixed $r\binom r3$ coordinate readings in (3). Thus vanishing of every such absolute integral in units of $Z_0$ is equivalent to vanishing of (2), because the number of terminal coordinates is independent of $N$. This statement concerns absolute integrals in a chosen frame. Individual signed components can cancel or fail to be gauge invariant.

For a gauge-invariant test implementing the tensor norm, the tensor of these amplitudes transforms in the unitary representation on one terminal covector slot and an alternating triple. Its normalized Hermitian dual, extended by zero at zero norm, is a bounded Borel tensor in the dual representation. Contracting them gives $D_2$ pointwise. The terminal source coefficient can use this general four-slot gauge-dependent test when such tests are allowed. It need not factor into four prescribed covectors. This construction never requires choosing four gauge-invariant maximizing row vectors separately. A bounded scalar gauge spectator multiplies every upper bound by at most its supremum.

The [charged pressure bound](charge_four_relative_pressure.md) controls the logarithm of $Z_B/Z_0$ on the bulk scale. The [kinetic visibility inequality](logarithmic_kinetic_visibility.md) bounds $G$ from above by a function of the covariant Laplacian compressed to the kernel, and excludes exceptional weight exponentially in volume. The [complete terminal source bound](terminal_normalization_equivalence.md) covers its own four terminal rows. A replaced row $Q_b\chi A E$ need not lie in their span as a function on the full fine field. These three estimates alone give no vanishing bound for the positive mixed moment in (2) or (5). Establishing that bound on the original charge-four measure, and controlling the other index channels in the full source, remain open.

Signed by OpenAI Codex.
