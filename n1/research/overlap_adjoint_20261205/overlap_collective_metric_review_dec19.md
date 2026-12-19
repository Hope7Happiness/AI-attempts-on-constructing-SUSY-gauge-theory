# Independent review: weighted collective metric and word rotations

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited metric commit: `08be478344d4c157b4ba9331f464ab6f66fe075e`\
Audited site-repair commit: `01006c5ee83848c53abb17d7079fec4ba2a63360`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_metric_dec19.md`

## Verdict

Conditionally acceptable for fixed low ranks, fixed derivative order, fixed separated thresholds, and the open positive gauge-support collar. The explicit site repairs correctly make the angular strip, rank dependence, and constants visible. The weighted Cauchy--Schwarz replacement extends the site estimates from finitely many locally controlled links to arbitrary links whose collective velocity has bounded $d(U)$-norm. The torus Jacobian, injectivity, coverage, and endpoint-density integration are internally consistent under these hypotheses.

The result is not uniform in growing rank, derivative order, word length, or collapsing spectral/collar margins. It also does not give a statement on the gauge-support boundary itself.

## Angular strip and site repairs

The repaired site proof completes the label space to a square site/link matrix, with zero site columns, so

$$
 K_{ie}=\frac{r_{ie}^2}{C_2D_e},\qquad (1-K)^{-1}=\sum_{n\ge0}K^n
$$

is well-defined once the column sums are at most $1/4$. The $N^{-10}$ floor contributes $O(VN^{-10})=O(N^{-6})$ per column for $V=N^4$, below the $N^{-5}$ Fourier-tail target.

The repaired strip argument is sufficient for (5): with $s<r e^{-\eta}<r e^\eta<g'$, the complexified spectral parameter stays a fixed distance from the real spectrum of the separated Hermitian $G$. Fourier coefficients therefore decay exponentially, and truncation at $C_3(1+\log N)$ gives

$$
 \sup_\zeta\|NB_iR_\zeta B_e\|_{\rm HS}
 \le C\sqrt{1+\log N}\,r_{ie}.
$$

This conclusion depends on the fixed positive strip width and on the separated relaxed thresholds. If either margin shrinks with $N$, the logarithmic factor and all subsequent constants must be recomputed.

## Weighted extension to arbitrary links

The metric is

$$
 d_e=1+N^2\|B_eJ\|_{\rm HS}^2+\beta
       +\sum_{f\ni e}s_f^{-4},
 \qquad \|z\|_d^2=\sum_e d_e|z_e|^2.
$$

Thus $\|z\|_d\le1$ implies both $\sum_eD_e|z_e|^2\le1$ and $|z_e|\le D_e^{-1/2}$. In a differentiated Wilson term, every moving-link insertion contributes $|z_e|$ and the endpoint estimates contribute $\sqrt{D_e}$. Cauchy--Schwarz over ordered tuples gives

$$
 \sum_{e_1,\ldots,e_l}\prod_{j=1}^l D_{e_j}|z_{e_j}|^2
 \le \left(\sum_eD_e|z_e|^2\right)^l\le1.
$$

Consequently the site estimates (7)--(9) extend with $M=1$ and no residual factor depending on the number of moved links. This is the essential weighted replacement for the earlier hypothesis $N^2\|B_eJ\|_{\rm HS}^2\le C_1A$ on each moved link. The constants still depend on the derivative order and fixed low rank.

The endpoint assignments are correct: the $B_iJ$ factor remains at the observed site/link, while the terminal projection factor is $v_e=V\|B_eP\|_{\rm HS}^2$. No $B_eP$ bound is silently imposed on an arbitrary moving link.

## Collar and higher logarithmic derivatives

For a face, $d_e|z_e|^2\le1$ gives $|z_e|\le s_f^2$ when the $s_f^{-4}$ term is present. Hence $a_f=\sum_{e\in\partial f}|z_e|\le4s_f^2$. Differentiating $s_f^{-4}$ then costs at most a fixed multiple of $s_f^{-4}$ at every fixed order. This proves $|d_e^{(k)}|\le C_kd_e$ on the positive-support interior.

The convolution lower bound $c s_f^3e^{-C/s_f}$ and the differentiated bump estimate $Q^{2k}e^{-Q}$ control the logarithmic gauge derivatives near the support boundary. For $k\ge2$,

$$
 \sum_f\left(\beta a_f^k+(a_f/s_f^2)^k\right)
 \le C_k\|z\|_d^2
$$

using $a_f/s_f^2\le4$, bounded face incidence, and the $\beta$ and $s_f^{-4}$ terms in $d_e$. The deliberate exclusion of a uniform first logarithmic derivative is necessary and correctly retained.

The hard-density estimate uses fixed rank $4q+2h$, the shifted inverse bounded by $CJ$, and two Hilbert--Schmidt factors for higher trace insertions. The single-insertion case is controlled by the endpoint sum and requires $k\ge2$, matching (2). No square of the physical gauge law is introduced.

## Short motions and fixed thresholds

For sufficiently small fixed $c_0$, the factor-two comparison

$$
 \frac12\le\frac{d_e(U(t))}{d_e(U)}\le2
$$

follows by continuation from the weighted derivative bound. The same weighted finite-difference estimate gives $\|(G(t)-G(0))R_\zeta(0)\|\le Cc_0$, preserving the two Riesz ranks on circles strictly between the original and relaxed thresholds. The imaginary-resolvent estimate controls $\operatorname{Tr}J^2$, while the Wilson gap preserves the index.

The total deficit change $O(c_0\sqrt V)$ is smaller than the allowed $O(V/\beta)$ for large $N$. Polar pairing of low frames plus sitewise mean-square control preserves the opposite-pair and two-plane tests after a fixed relaxation. These statements require fixed positive slack and fixed rank.

## Torus action and exact Jacobian

For an ordered word, the conjugated generators $Y_e=W_e^{-1}XW_e$ define commuting angular slot fields. In angular coordinates the variable-speed map is $x\mapsto x+t v(x)$, with

$$
 v_e=\frac{d_e^{-1}}{\sqrt{1+\omega}},
 \qquad \omega=\sum_e d_e^{-1},
 \qquad \|v\|_d^2=\frac{\omega}{1+\omega}\le1.
$$

Factoring out the fixed-angle Haar-preserving action and using the commuting slot fields gives the exact finite-dimensional Jacobian

$$
 \mathcal J_t=\det(1+tT),\qquad T_{ef}=E_fv_e.
$$

The weighted first-derivative estimate implies $\|STS^{-1}\|_{\rm HS}\le C$. Thus the determinant is positive for sufficiently small fixed $|t|$, and the log expansion has uniform higher-order bounds after choosing $Ct_0<1/2$. Prefix derivatives are included through the slot fields; no changing-prefix term is omitted.

## Injectivity and coverage

The short-motion comparison of metrics keeps all connecting angular segments in the relaxed event. If two inputs have the same image, they differ only along the same word torus; the weighted Lipschitz bound for $v$ gives an angular difference contraction for $C|t|<1$, hence equality. Periodic angular wrapping is excluded by taking $t_0$ smaller than the fixed local angular radius.

For coverage, at a target $U_*$ in the inner event the map

$$
 z\longmapsto -t,v(U(z))
$$

maps the weighted ball of radius $2|t|$ into itself and has Lipschitz constant $C|t|$. Banach's fixed-point theorem gives a preimage in the domain. This remains valid at accidental low zeros because the construction uses only the spectral window and the spatial cutoff, not an inverse low singular value.

## Endpoint density and scope

The ratio $R_t=\mathcal J_t(wp_{\rm hard})(F_t(U))/(wp_{\rm hard})(U)$ has an unrestricted linear coefficient $b(U)$ but uniformly bounded higher log derivatives. Polynomial factors in $b$ are absorbed by the two signs $\pm t_0$:

$$
 |R_t^{(k)}|\le C_k\bigl(R_{t_0}+R_{-t_0}\bigr),
 \qquad |t|\le t_0/2.
$$

Changing variables with the injective maps and their images in the relaxed event bounds both endpoint integrals by the relaxed hard-density integral. This establishes the common torus Jacobian/coverage estimate without imposing a pointwise first-derivative bound on the gauge weight.

The result remains conditional on the original Wilson locality, fixed collar lower bound, separated spectral thresholds, positive-support domain, and fixed $q,h$. It does not establish boundary regularity, growing-rank or growing-word uniformity, all-order derivative control with constants independent of order, or unrestricted event-complement control.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
