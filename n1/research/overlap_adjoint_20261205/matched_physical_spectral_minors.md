# Matched physical minors and chiral mass responses

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, input main `95e7903f2900b9fd404f2c638c55fe5337f049c9`. Li Botao, operator. OpenAI Codex, derivation. The [previous estimate](separated_soft_source_hierarchy.md) used two independently chosen subsets of positive chiral lines and then bounded their spatial volumes. The [magnetic test](magnetic_separated_neutral_obstruction.md) examines the cost at large Landau degeneracy. Here only identical subsets occur in the majorant, at every source degree. The total weight of their projected volumes is bounded by the terminal rank even when the fine multiplicity grows. The [November complementary minor](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) accounts for the unsaturated coordinates. The following calculation uses the actual single Majorana cofactor on the complement.

### The square volume of a sum of paired rank-one maps

For a square quaternionic matrix $B$ put $\operatorname{vol}(B)=|\det_{\mathbb C}B|^{1/2}$ in its complex representation. For rectangular columns $B$ of height at least their number, put $\operatorname{vol}(B)=\det_{\mathbb H}(B^*B)^{1/2}$, with the positive quaternionic determinant counting each real Gram eigenvalue once. The definitions agree on squares. Write $l_i,r_i$ for two families of quaternionic columns, indexed by the same fine lines, and $v_i\ge0$ for scalar strengths. For equal output dimensions $m$,
$$
 \operatorname{vol}\!\left(\sum_{i\;\mathrm{lines}}v_i l_i r_i^*\right)
 \le\sum_{\substack{I:\ |I|=m\\\mathrm{line\ subsets}}}
         \left(\prod_{i\in I}v_i\right)\operatorname{vol}(l_I)\operatorname{vol}(r_I).
                                                                            \tag{1}
$$
Here $l_I,r_I$ denote the columns selected in the same order. To add one nonzero pair $l,r$, choose independent orthonormal output and input bases with their last axes along these columns. In these bases write the upper-left $(m-1)$ square block of the previous sum $B$ as $B_\perp$. If this block is invertible, a quaternionic scalar Schur complement gives $\operatorname{vol}(B)=\operatorname{vol}(B_\perp)|s|$, where $s$ is its bottom-right Schur complement. The update $v l r^*$ adds $v\|l\|\|r\|$ to $s$. Consequently
$$
 \operatorname{vol}(B+v l r^*)\le\operatorname{vol}(B)
               +v\|l\|\|r\|\operatorname{vol}(B_\perp).
$$
Approximate the upper-left block by invertible matrices for the singular case. The same estimate for $m=1$ is the quaternion triangle inequality, with empty volume one. Apply induction on the number of pairs, simultaneously for every dimension. The first summand gives the subsets omitting the last line. The second uses the orthogonal projections of the previous columns along the two last axes. Appending $l$ multiplies the projected volume by $\|l\|$, by Gram elimination; appending $r$ does the same on the other side. These are exactly the subsets containing the last line. Rank-deficient and empty matrices obey the asserted initial conditions. This proves (1) without commuting quaternionic amplitudes.

For terminal rectangular contractions $L,R$ with columns $l_i,r_i$, set $K=L\operatorname{diag}(v_i)R^*$ and $c_I=\operatorname{vol}(L_I)\operatorname{vol}(R_I)$. Write $e_m$ for the elementary symmetric polynomial of degree $m$ in quaternionic eigenvalues. Expand $e_m(K^*K)$ in squared volumes of all square $m$-row, $m$-column submatrices as in [the Gram minor identity](separated_soft_source_hierarchy.md). Apply (1) on each square, then the Euclidean triangle inequality over the two sets of terminal coordinates. The norm of the array for a fixed $I$ is $c_I$ by the same Gram identity on $L_I$ and $R_I$. Cauchy–Schwarz gives
$$
 e_m(K^*K)
 \le \left[\sum_{|I|=m\;\mathrm{subsets}} c_I\prod_{i\in I}v_i\right]^2
 \le \left(\sum_{|I|=m\;\mathrm{subsets}} c_I\right)
      \sum_{|I|=m\;\mathrm{subsets}} c_I\prod_{i\in I}v_i^2 .           \tag{2}
$$
If $r_\pm$ are the two residual terminal quaternionic dimensions, the first weight sum is at most
$\sqrt{e_m(LL^*)e_m(RR^*)}\le\sqrt{\binom{r_+}{m}\binom{r_-}{m}}$.
There is no count of fine lines in this constant. The first bound in (2) retains interference through the triangle inequality applied to the complete matrix.

For $m=1$ the second bound admits the sharper coefficient one in front of $\sum_i c_{\{i\}}v_i^2$. In the real quaternionic Hilbert–Schmidt inner product, each off-diagonal term is bounded by $v_i v_j|l_i^*l_j|\,|r_i^*r_j|$. For each $i$, summing the two absolute inner products over $j$ as a product costs at most $\|l_i\|\|r_i\|$ by Cauchy–Schwarz and $LL^*,RR^*\le1$. Apply $2v_i v_j\le v_i^2+v_j^2$ to the symmetric array. Thus
$$
 \|K\|_{{\rm HS},\mathbb H}^2\le\sum_{i\;\mathrm{lines}}v_i^2\|l_i\|\|r_i\| . \tag{3}
$$

### The original neutral gauge integral and every nonempty kernel

Use the original map $Q_b$ at $N=32b$ and strength $x_b=2/(b+1)$. For each positive nonunit squared singular value $u_i$ of the half-overlap $D$, select a quaternionic minus line and its plus partner under the [actual polar transfer](terminal_paired_visibility.md). At a degeneracy any paired orthonormal frame works. One may take the average over Haar frames inside each degenerate block for an intrinsic majorant. At fixed finite dimension measurable frames can alternatively be chosen by Gram–Schmidt on the projected coordinate basis. On the kernel let $E_0$ denote its isometric inclusion, $d$ its complex dimension and $g_0=\det_{\mathbb H}(E_0^*Q_b^*Q_bE_0)$. Use $g_0=1$ at $d=0$. Drop undetected fields, on which the full physical density vanishes. Let $l_i,r_i$ be the chiral images under $Q_b$ projected perpendicular to the image of the kernel, and $v_i=\sqrt{(1-u_i)/u_i}$. The resulting $L,R$ are contractions. All positive frequencies can be used in (2)–(3).

On the invertible sector with vacuum density $p_0$, the entire quadratic physical coefficient at strength $x_b$ has the following upper bound in the original massless vacuum units:
$$
 \frac{x_b^2}{Z_0}\int_{\rm invertible}p_0\|K\|_{{\rm HS},\mathbb H}^2\,d\mu_\beta
 \le\frac{x_b^2}{Z_0}\int_{\rm invertible}
     \sum_{i\;\mathrm{quartets}}\|l_i\|\|r_i\|(1-u_i)
                    \prod_{j\ne i\;\mathrm{quartets}}u_j\,d\mu_\beta .     \tag{4}
$$
The trace convention equals half the complex Hilbert–Schmidt square of the plus-from-minus block. Here $Z_0$ is the massless vacuum partition and $d\mu_\beta$ is the original gauge measure. In particular all distinct-label interference in this physical channel is bounded by fully saturated *single* cofactor terms. The portion of the right-hand integral from lines with $\sqrt{u_i}\ge h/N$, for fixed $h>0$, is at most $r(64/h)^2$ on division by $Z_0$ and multiplication by $x_b^2$ as in (4), since $\sum_i\|l_i\|\|r_i\|\le r$, $r=12\cdot32^4$. This absolute bound holds on the unrestricted vacuum, including fields with other arbitrarily small poles. The remaining single-mode cofactors below this scale retain their actual visibility in both chiralities.

For all degrees the exact [terminal factorization](terminal_quadratic_response.md) multiplies $x_b^{d/2} g_0$ times the reduced Pfaffian $p_{\rm red}=\prod_{u_i>0}u_i$ by $\det_{\mathbb H}(1+x_b^2 K^*K)$ and the fixed contact factor $[(1+b^{-1})/2]^{r/2}$. By (2), each degree $m$ is bounded, up to its fixed terminal constant, by the sum of
$$
 x_b^{d/2+2m}g_0 c_I
       \prod_{i\in I\;\mathrm{quartets}}(1-u_i)
       \prod_{j\notin I,\ u_j>0\;\mathrm{quartets}} u_j ,
 \qquad |I|=m .                                                         \tag{5}
$$
This product counts each selected physical quartet once and every positive spectator once. Exact zero modes enter only through their actual projected kernel factor. For every field with $\sqrt{u_{\min}}\ge h/N$ and $d=0$, the sum of (5) divided by $p_0$ is bounded independently of the total multiplicity at each fixed degree. The same holds after integration over *any* measurable subset of those fields in units of its own original vacuum integral. In particular the bound remains uniform on the magnetic fields where the separated positive envelope grows. Equation (5) is a different majorant for the original source. It need not bound the larger separated envelope of the previous calculation.

### A positive finite-rank chiral response in the original measure

There is a frame-independent comparison on the full fine spectrum. On chirality $\chi\in\{+,-\}$ put $H_\chi=(D^*D)|_\chi$, $Q_\chi=Q_b|_\chi$, and $P_\chi=Q_\chi^*Q_\chi$. Use the positive quaternionic determinant
$$
 J_\chi(t)=\det_{\mathbb H}\!\left(H_\chi+
              t(1-H_\chi)^{1/2}P_\chi(1-H_\chi)^{1/2}\right),\qquad t\ge0.
$$
It is a polynomial of degree bounded by the terminal chiral rank with nonnegative coefficients, by the positive Gram expansion or regularization. On the invertible sector $J_\chi(0)=p_0$ for either sign. At a kernel let $k_\chi$ be its quaternionic dimension in chirality $\chi$, and $g_\chi$ its projected Gram determinant. The nonzero fine determinant in each chirality equals $p_{\rm red}$ because positive nonunit lines occur in matched chiral pairs and unit eigenvalues contribute one. On detected fields, resolving the null space first gives exactly
$$
 J_\chi(t)=p_{\rm red}\,t^{k_\chi}g_\chi\,
  \det_{\mathbb H}\!\left(1+t L_\chi\operatorname{diag}(v_i^2)L_\chi^*\right),
 \qquad (L_+,L_-)=(L,R).
$$
Indeed take the Schur complement of the lifted kernel block for $t>0$. The remaining quadratic perturbation is compressed off $Q_\chi\ker H_\chi$, and $(1-H_\chi)^{1/2}H_\chi^{-1/2}$ on the orthogonal positive complement has eigenvalues $v_i$. Continuity supplies the endpoint. If a kernel is missed, the corresponding determinant vanishes for every $t$.

The contraction $R^*R\le1$ gives $KK^*\le L\operatorname{diag}(v_i^2)L^*$, with the analogous inequality in the opposite chirality. Compare the eigenvalues in the two terminal determinants and take their geometric mean. Since $g_+g_-=g_0$, $k_++k_-=d/2$, the resulting bound, on every field, is
$$
 T_b\le [(1+b^{-1})/2]^{r/2}
                  \sqrt{g_0 J_+(x_b^2)J_-(x_b^2)}.                     \tag{6}
$$
The two determinants act on the same gauge field. On every invertible field with a physical gap $h/N$, $J_\chi(x_b^2)/p_0\le[1+(64/h)^2]^{r/2}$, independently of the bulk spectrum. On these same fields the homogeneous physical mass can have an exponentially growing determinant ratio. At $d=0$, $J_\chi'(0)$ is the sum of the single cofactors in (4) with $\|l_i\|^2$ or $\|r_i\|^2$ as visibility instead of their product. At a charged kernel (6) retains its prescribed strength and does not divide by the zero fine vacuum.

The integral of (5), or of (6), uniformly divided by the ordinary $Z_0$ would control the complete fixed-resolution physical source. These estimates remove the multiplicity excess of the independent-subset comparison on physical-gap fields. They do not bound the remaining gauge weight on general subphysical or charged poles.

Signed by OpenAI Codex.
