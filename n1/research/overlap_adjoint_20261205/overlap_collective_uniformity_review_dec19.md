# Addendum: uniformity in word length and arbitrarily small face margins

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited commit: `84e6309a52b9ce89bab7563304943c0e86a13125`\
Related site repair: `01006c5ee83848c53abb17d7079fec4ba2a63360`\
Addendum to: `work/collective_metric_review.md`

## Corrected verdict

After tracking the weighted sums in the site proof and the metric proof, I find no actual residual dependence on the number $L$ of distinct word links, up to $L=4V$, and no required common positive lower bound on the face margins $s_f$. The earlier scope wording restricting growing word length and shrinking margins should be corrected.

The valid uniformity is: arbitrary distinct-link words with $L\le4V$, arbitrarily small positive $s_f$, fixed low ranks, fixed derivative order, fixed spectral separations and spatial-test relaxations, and the open positive gauge-support domain. Constants may still depend on the fixed derivative order, ranks, contour and separated spectral thresholds.

## All-link weighted site estimate

For a collective raw direction $z$ with

$$
 \sum_e d_e|z_e|^2\le1,
 \qquad D_e\le d_e,
$$

one has

$$
 \sum_eD_e|z_e|^2\le1.
$$

At a differentiated Wilson term with $l$ link insertions, the endpoint factors are bounded by $\sqrt{D_{e_j}}|z_{e_j}|$. Summing over all ordered tuples, including repetitions, gives

$$
 \sum_{e_1,\ldots,e_l}\prod_{j=1}^lD_{e_j}|z_{e_j}|^2
 =\left(\sum_eD_e|z_e|^2\right)^l\le1.
$$

Thus the $L^l$ Cauchy--Schwarz factor appearing when each link is bounded separately is replaced by the weighted square sum and disappears. This remains true for $L=4V$. The same replacement applies to every path length $l\le k$ at fixed derivative order $k$; no hidden $L$ factor remains in (7)--(9), in the Neumann differentiation, or in the common site cutoff.

The cutoff statistic still satisfies $\sum_i u_i\le CV$: $v$ has total mass $V\operatorname{rank}P$, the rank is fixed, and the column contraction of the completed square matrix $K$ is uniform. The Fourier truncation in the angular strip has no word-length dependence because it concerns one resolvent parameter and the endpoint statistic $r_{ie}$.

## Arbitrarily small positive face margins

If $s_f>0$ is arbitrarily small, the metric contains $s_f^{-4}$ on every incident link. Therefore

$$
 |z_e|\le s_f^2
 \quad(e\in\partial f),
 \qquad
 a_f=\sum_{e\in\partial f}|z_e|\le4s_f^2.
$$

Consequently the derivatives of the inverse collar factor satisfy

$$
 |(s_f^{-4})^{(k)}|\le C_k s_f^{-4}
$$

for fixed $k$, and the factor remains controlled without imposing $s_f\ge s_*>0$. For the gauge logarithm, the boundary estimate gives terms of the form

$$
 \beta a_f^k+(a_f/s_f^2)^k.
$$

The first is absorbed by the $\beta$ term of $d_e$, and the second by the $s_f^{-4}$ term after using $a_f/s_f^2\le4$ and bounded face incidence. Hence the higher logarithmic derivatives remain uniformly bounded for all positive margins.

The short-motion continuation also remains valid: the factor-two estimate for $d_e(U(t))/d_e(U)$ is proved before any lower-margin limit and prevents a positive $s_f$ from reaching zero along the weighted short path. The construction is not a boundary statement at $s_f=0$; it only uses the open positive-support domain, where the gauge logarithm is defined.

## Word Jacobian, injectivity, and coverage

For the word velocity

$$
 v_e=d_e^{-1}(1+\omega)^{-1/2},
 \qquad \omega=\sum_e d_e^{-1},
$$

the weighted derivative estimate gives row bounds for $E_f\log d_e$ in the $d_f^{-1}$ norm. The Hilbert--Schmidt sum for $T_{ef}=E_fv_e$ is bounded by a constant times

$$
 \sum_e d_ev_e^2=\frac{\omega}{1+\omega}\le1,
$$

independently of the number of word links and of the size of individual $d_e$. Thus the exact Jacobian $\det(1+tT)$, the small-time injectivity argument, and the fixed-point coverage argument all retain a common time interval for $L\le4V$ and $s_f>0$ arbitrarily small.

The fixed-point map is

$$
 z\longmapsto -t\,v(U(z)),
$$

with the scalar $t$ multiplying the velocity vector; this is the corrected notation. Metric comparability on the short ball gives the self-map and contraction bounds.

## Remaining fixed parameters

Uniformity in $L$ and positive face margins does not imply uniformity in derivative order or low rank. The constants $C_k$ grow with fixed $k$, the finite-rank trace estimates depend on fixed $q,h$, and the spectral circles and spatial-test relaxations must retain fixed positive slack. No claim is made at a zero gauge-weight boundary or for a closing spectral gap.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
