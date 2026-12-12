# Convex tails of physical poles from matched Majorana cofactors

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, input `95e7903f2900b9fd404f2c638c55fe5337f049c9`. Li Botao, operator. OpenAI Codex, derivation. The [matched-minor estimate (2)](matched_physical_spectral_minors.md) has a binomial factor in degrees above one. Choosing the two terminal frames together gives coefficient one in every degree and a bound on the part above any physical threshold.

For the reduced terminal covariance $K=L\operatorname{diag}(v_i)R^*$ use the paired fine quaternionic lines and the two projected contractions $L,R$ of the linked proof. The poles have strengths $v_i=\sqrt{(1-u_i)/u_i}$, where $u_i>0$ is the squared nonunit fine singular value in the $i$th quartet. Let $\omega_i$ denote the singular values of $K$, counted over the quaternions and padded to the smaller terminal dimension. For a set $I$ of $m$ fine lines put $c_I=\operatorname{vol}(L_I)\operatorname{vol}(R_I)$, where each volume is the square root of the quaternionic Gram determinant. For any convex nondecreasing real function $f$ on $[0,\infty)$ with $f(0)=0$ and physical strength $x_b=2/(b+1)$,
$$
 \sum_{|A|=m\;\mathrm{terminal\ subsets}}
       f\!\left(\prod_{i\in A}x_b^2\omega_i^2\right)
 \le \sum_{|I|=m\;\mathrm{fine\ subsets}}
       c_I f\!\left(\prod_{i\in I}x_b^2v_i^2\right).                    \tag{1}
$$
In particular $f(z)=z$ gives the sharp unit coefficient in (2) of the matched-minor proof simultaneously at all degrees.

Use a quaternionic singular value decomposition of $K$. In the new output and input frames the only nonzero square minors of a given size use paired terminal coordinates. For each $m$-subset $A$ of these coordinates, apply the [rank-one volume inequality (1)](matched_physical_spectral_minors.md) to this square. Write $L_{A,I},R_{A,I}$ for the corresponding two submatrices and $w_{A,I}=\operatorname{vol}(L_{A,I})\operatorname{vol}(R_{A,I})$. Then
$$
 \prod_{i\in A}x_b\omega_i
 \le \sum_{|I|=m\;\mathrm{fine\ subsets}}w_{A,I}\prod_{i\in I}x_b v_i,
 \quad
 \sum_I w_{A,I}\le1,\qquad \sum_A w_{A,I}\le c_I .                    \tag{2}
$$
For the row sum, quaternionic Gram expansion gives $\sum_I\operatorname{vol}(L_{A,I})^2=\det_{\mathbb H}(L_A L_A^*)\le1$, since $L$ is a contraction. Apply the same estimate to $R$ and use Cauchy–Schwarz. In the column sum Cauchy–Schwarz and Gram expansion over all terminal coordinate subsets give $\operatorname{vol}(L_I)\operatorname{vol}(R_I)$. When the two terminal dimensions differ, the actually paired subsets form only a subcollection in the larger space and its terms are nonnegative. The function $z\mapsto f(z^2)$ is nondecreasing and convex for $z\ge0$. Apply Jensen to each row of (2), putting its unused probability at zero; then sum the columns. This proves (1). If $L=R$ is coordinate restriction onto the same fine lines and $K$ is diagonal, equality holds for every such $f$ and every degree. The two frames may depend on the field: the final envelope uses only Gram volumes of $L_I,R_I$, independent of either terminal frame.

### Unrestricted neutral tail in original gauge units

On invertible fields the vacuum density is $p_0=\prod_i u_i$, with unit quartets contributing one, and $Z_0=\int p_0\,d\mu_\beta$ is the genuine massless partition. Let $\mathbb E_{\rm vac}$ denote that probability expectation and $(z)_+=\max(z,0)$. For each $h\ge0$ take $f(z)=(z-h)_+$. Then
$$
 \mathbb E_{\rm vac}\!\sum_{|A|=m\;\mathrm{terminal\ subsets}}
         \left(\prod_{i\in A}x_b^2\omega_i^2-h\right)_+
 \le \frac1{Z_0}\int_{D\ \mathrm{invertible}}d\mu_\beta
       \sum_{|I|=m\;\mathrm{fine\ subsets}} c_I
       \left[x_b^{2m}\prod_{i\in I}(1-u_i)-h\prod_{i\in I}u_i\right]_+
                       \prod_{j\notin I}u_j .                            \tag{3}
$$
The positive part removes every fine subset whose product of scaled pole squares is below $h$, including when the field contains other arbitrarily small singular values. Every spectator retains its original single Majorana weight. There is no additive hard contribution in this bound. Each term is finite without dividing by its selected small singular values. Multiplication of (1) by the undivided factor $p_{\rm red}\,g_0 x_b^{d/2}$ gives its extension to detected kernels of complex dimension $d$, with every positive spectator counted once and the exact kernel projected volume $g_0$ from the matched-minor proof. Undetected kernels have zero physical source.

For $m=1$ and $h>0$, only individual modes with $u_i<x_b^2/(x_b^2+h)$ can contribute to (3). If $k$ terminal frequencies satisfy $x_b^2\omega_i^2\ge2h$, their contribution on the left is at least $kh$. Thus the same right side divided by $h$ bounds the vacuum expected count of these large physical frequencies. More generally, the part below any fixed threshold costs at most $\binom{n}{m}h$ in original vacuum units, with $n=r/4$ the fixed number of terminal quartets. The unrestricted integral of the remaining matched cofactors, and the integrated charged kernel residues, are still open.

Signed by OpenAI Codex.
