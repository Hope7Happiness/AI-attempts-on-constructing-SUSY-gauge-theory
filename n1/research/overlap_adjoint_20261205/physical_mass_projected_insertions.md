# Exact projected scalar insertions at one positive physical mass

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C08/C14. Input main __8408c0c69635077bbb1c821aaf0d7ac04d40799b__. On the original thermal sequence $N=32b$, $V=N^4$, $\beta=3\log N/\pi^2$, keep the terminal complex rank $r=12\cdot32^4$ fixed. At each field of the ordinary massive sea $D_s=D+s(1-D)$, $s=\mu/N$ with fixed $\mu>0$, compute the spectral projector $P=\mathbf1_{[0,K/N]}(|D|)$ for any fixed $K>0$. Write $k=\operatorname{rank}_{\mathbb C}P$. The complementary subspace contains no massless kernel. Normality, the chiral circle and charge reality imply that $P$ commutes with $D$, chirality and the quaternionic structure, with $P^TC=CP$ as in [the spectral projection construction](deflated_auxiliary_source.md). The sharp projector is measurable; no link derivative of it is used.

### Changing the hard covariance and the soft mass

Let $D_H^{-1}$ denote the inverse of $D$ on $1-P$, extended by zero on $P$. For the unchanged terminal coisometry $Q_b$ set
$$
 \begin{aligned}
 H_s^{-1}&=\prod_{\substack{i:\sigma_i>K/N\\\mathrm{fine\ singular\ slots}}}
 \left[\frac{\sigma_i^2}{\sigma_i^2+s^2(1-\sigma_i^2)}\right]^{1/4},\\
 B_s&=b^{-1}Q_b\big[D_H^{-1}-(1-P)D_s^{-1}\big]Q_b^*,\qquad
 0<H_s^{-1}\le1,\qquad \|B_s\|\le32\mu/K^2 .                    \tag{1}
 \end{aligned}
$$
Indeed the difference of the hard inverses on an eigenvalue $d$ of $D$ is $s(1-d)/(d[d+s(1-d)])$ and $|d+s(1-d)|^2=|d|^2+s^2(1-|d|^2)\ge|d|^2$. Also $|1-d|\le1$. Thus (1) is uniform in all admitted gauge fields, including ones with an exact soft kernel.

Use $\eta$ for the ordered Grassmann source and $C^{-1}$ in the source exponent for the terminal charge form. At fixed $U$ let $\mathbb E_{s,U}$ denote the normalized finite Grassmann contraction with the ordinary positive-mass vacuum Pfaffian $p_s(U)$, including the physical blocking noise. Let $\chi$ denote its original terminal field and $\lambda$ its fine field. Use the source ordering of [the unmodified mass interpolation](positive_mass_source_interpolation.md), in which a change $B_s$ in the covariance before charge transposition contributes $\exp(\eta^T B_s C^{-1}\eta/2)$. For the hybrid operator $D+zP(1-D)$, let $\mathcal Z_b(\eta;z,U)$ be its **undivided** terminal polynomial. Then at every field
$$
 \frac{\mathcal Z_b(\eta;z,U)}{p_s(U)}
 =H_s^{-1}e^{\eta^T B_s C^{-1}\eta/2}
   \sum_{\substack{0\le j\le k/2\\\mathrm{soft\ mass\ insertions}}}
 \frac{(z-s)^j}{j!}
 \mathbb E_{s,U}\!\left[e^{\eta^T\chi}
       \left(\tfrac12\lambda^T C P(1-D)\lambda\right)^j\right].      \tag{2}
$$
At positive $z$ near $s$, the fine integral in the sum has mass $z$ on $P$ and $s$ on $1-P$. Replacing its hard operator by $D$ changes its Pfaffian by the spectral product in (1), with the positive sign fixed by varying the hard mass continuously from $s$ to zero. Its terminal covariance changes by $B_sC^{-1}$, independent of $z$. The physical blocking contact $c_b=(1-b^{-1})/2$ is present on both sides. The scalar in (2) uses only the $k$ soft Grassmann variables, so its powers above $k/2$ vanish. Equality of the resulting polynomials gives (2) at every $z$, including zero on vacuum-null fields. This last specialization is the original physical massless source with all its contacts and saturated modes.

### One cutoff on insertion order and the integrated error

Fix $\kappa>0$. For a sufficiently large $C_\kappa$ retain fields with
$$
 k\le r+\left\lceil C_\kappa V\beta^{-1/40}/\log N\right\rceil .
                                                                         \tag{3}
$$
For each unit-row word $F_0$ extract its coefficient in (2) at zero on retained fields and return zero on the others. Write the resulting massive-sea observable as $Y_F$, and the corresponding vacuum observable as $Y_1$. Let $\mathbb E_s$ denote the original gauge law with density $p_s/Z_s$ against $d\mu_\beta$. For every gauge spectator $|f|\le1$, at sufficiently large $N$,
$$
 \left| \frac{\mathbb E_s[fY_F]}{\mathbb E_s[Y_1]}
               -\frac{\int fF_0\,d\mu_\beta}{Z_0}\right|
 \le e^{-\kappa V\beta^{-1/40}}.                                      \tag{4}
$$
In fact $K/N\le N^{-1/2}$ eventually. A violation of (3) implies violation of the rank condition at $N^{-1/2}$ in [the integrated rank estimate](integrated_subsupport_rank.md), blob __806e0787cebdb2927fbc77865cc7ce1962d8806b__. For any fixed $L>0$ choose $C_\kappa$ sufficiently large that the exceptional integral of the top, and of the vacuum, divided by $Z_0$, is at most $e^{-L V\beta^{-1/40}}$. The fixed-rank [terminal word bound](terminal_normalization_equivalence.md) gives the same estimate up to a fixed factor for $|F_0|$. On retained fields $p_sY_F=F_0$ by (2), and $Z_s\mathbb E_s[Y_1]/Z_0$ is the massless vacuum probability of the retained event. This last number is at least $1-e^{-L V\beta^{-1/40}}$. By [the capped-minor bound](ordinary_source_mass_and_crossing_tail.md) the full numerator in absolute massless vacuum units is at most $e^{C V\beta^{-1/40}}$. Choosing $L>\kappa+C+1$ proves (4), including the denominator perturbation.

The largest projected insertion order is $\lfloor(r+\lceil C_\kappa V\beta^{-1/40}/\log N\rceil)/2\rfloor$ and is exact on every retained field. On the identity-link field $k$ itself is bounded at fixed $K$ by the free four-dimensional physical count, so the number of insertions there is bounded independently of $N$. The [unsplit one-mass formula](physical_mass_insertion_reconstruction.md) has a larger displayed order and a stronger prescribed error. Its Cauchy estimate, retuned to the accuracy of (4), also yields order $O(V\beta^{-41/40})$. The projected formula exhausts the soft insertions at each field's own degree bound and removes all hard-sector Taylor terms.

### Absolute conditioning on a given field

Let $d_0=\min(K,\mu)>0$. The hybrid operator at $s$ has singular values $\ell_i$ equal to $\sigma_i$ on the hard subspace and to $\sqrt{\sigma_i^2+s^2(1-\sigma_i^2)}$ on the soft subspace. Thus $\ell_i\ge d_0/N$ and $\prod_i\ell_i^{1/2}=p_s H_s^{-1}$. At zero all singular values decrease slot by slot. The complementary-minor inequality with $2j$ fine rows drops $2j$ entries, costing at most $(N/d_0)^j$ relative to this last product. The physical rows supply $b^{-j}$ and the remaining noise contractions have norm at most $c_b$ per pair. Summing the choices of noise rows gives, for $0\le l\le r$ unit rows,
$$
 |F_0|/p_s\le H_s^{-1}
       (\sqrt{c_b}+\sqrt{32/d_0})^{l}.                                \tag{5}
$$
This bound applies after the sum in (2). To control its mass coefficients separately, on the complex circle $|z-s|=s$ the soft singular slots are at most $2\ell_i$ by $|z-s|\,|1-d|\le s\le\ell_i$ and the hard slots are unchanged. The product of the largest complementary slots is bounded by that of the corresponding enlarged list since both matrices are normal functions of $D$ at fixed $U$. Relative to the full hybrid product at $s$, this costs at most $2^{k/2}(N/d_0)^j$ for $2j$ missing fine rows. The same noise expansion and Cauchy's coefficient inequality bound the sum of the absolute values of the $k/2+1$ mass terms for that word (including its hard contact) by the right side of (5) multiplied by $(1+k/2)2^{k/2}$. The scalar-moment data must be combined in their given signs. The massive normalization cancels in (4), while the vacuum reading itself obeys $\mathbb E_s[Y_1]\le Z_0/Z_s$. The [actual physical-mass response](running_physical_mass_response.md) makes this upper bound exponentially small in $N^2$. A relative-accuracy bound for independently noisy scalar moments, or a cutoff-uniform upper bound on the massless top/vacuum ratio, still requires further estimates.

[Exact replay of 768 ordered source slots](check_physical_mass_projected_insertions.py)

Signed by OpenAI Codex, __phase_review__.
