# Wilson energy above a moving threshold and the retained Majorana rows

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Li Botao, operator. OpenAI Codex, calculation on the thermal regulator of main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Let $V=N^4$, $\beta=3\log N/\pi^2$, $N=32\cdot3^j$. For each fundamental face $f$, its Wilson deficit is $E_f=1-\operatorname{Tr}U_f/2$, and $E$ is the sum over faces. Write $E_{\rm hot}$ for the sum of the deficits with $\beta E_f>\log\beta$.

One set of fields suffices for the following bounds. Its complement has absolute integral at most $\exp(-V\beta^{-1/40})Z_0$ for the original massless vacuum density $p_0$, complete terminal density $T_b$, and [same-field compensated density](compensated_mass_sharp_constants.md) $G_3$ at fine mass $1/N$. The same conclusion holds for the [three-mass local curvature comparison](local_curvature_mass.md) at the intermediate width specified below. Here $Z_0$ is the unmodified massless partition. On this set,
$$
 E\le C V/\beta,\qquad E_{\rm hot}\le C V\beta^{-41/40}.                \tag{1}
$$

### Exponential moment in the original vacuum units

Set $t=1/8$. The [open-box Gaussian comparison](open_box_pressure.md) uses tree-fixed internal logarithms of norm at most $d=C_0L\beta^{-2/5}$ on the good part of each box, $L=\lfloor\beta^{1/32}\rfloor$. In this chart let $Y_f=\beta|(BX)_f|^2/2$ in terms of the linear curl. The Wilson comparison gives $|\beta E_f-Y_f|\le C\beta d^3$. Write $\epsilon=C\beta d^3$ and $u=\log\beta$. The positive tilt of the hot energy is bounded on the good part by the exponential of $t$ times the sum of $(Y_f+\epsilon)\mathbf1_{\{Y_f>u-\epsilon\}}$. Under the normalized curl Gaussian, $Y_f$ is half the squared length of three independent Gaussians of variance $v_f\le1$. The [joint face inequality (3)](plaquette_exceedances_source_integral.md) applies by monotone truncation to these positive, unbounded factors, with exponent two on each separate marginal. For sufficiently large $\beta$,
$$
 \mathbb E\!\left[e^{2t(Y_f+\epsilon)\mathbf1_{\{Y_f>u-\epsilon\}}}-1\right]
 \le e^{2t\epsilon-(1/2-2t)(u-\epsilon)}
          \mathbb E[e^{Y_f/2}]
 \le C\beta^{-1/4}.
$$
Indeed $\mathbb E[e^{Y_f/2}]=(1-v_f/2)^{-3/2}\le2^{3/2}$. The log of the box gain is at most $C|K|\beta^{-1/4}$ in a box with $|K|$ sites, plus the original Haar and Wilson comparison cost $C|K|(\beta d^3+d^2)$. A bad open box has a face of chord greater than $\beta^{-2/5}$, hence tilted integral at most $\exp[-(1-t)\beta^{1/5}/2]$ after removing the central scalar. Dividing by the Gaussian box integral costs at most $\exp[C L^4(1+\log\beta)]$. Every crossing-face Wilson factor times its tilt and normalized collar is at most one, so dropping it is valid even when it exceeds the threshold.

On $\beta E\le A V$, with $A$ fixed, the [clipped spectral pressure estimate (4)](massless_relative_pressure.md) bounds $p_0,T_b,p_{1/N}$ by the free thermal Pfaffian times $\exp(C_A V\beta^{-1/40})$. Also $G_3\le p_{1/N}$. For the local mass comparison use the least ternary width $\ell\ge\beta^{1/4}$ in the [curvature-row construction](curvature_chiral_pressure.md). Its compared density $\Gamma$ is the eliminated scalar $w=p_A/\det B$ times a compensated product of the active overlap. Every scalar factor in this product is at most one for the three masses under consideration by the sharp scalar inequality. Thus $\Gamma\le w$, and $w$ divided by the same free thermal Pfaffian is at most $\exp(C_A V\beta^{-1/6})$ on the shell. Each of these densities has a global upper bound by a fixed constant. Restore the common central scalar before comparing with the joined-box lower bound for $Z_0$ used in the plaquette-count proof.

For the exterior $\beta E>AV$, retain the Wilson coefficient $\beta/2$ after taking out $\exp[-(1/2-t)AV]$. All original collars remain. The shifted pure gauge integral at $\beta/2$ divided by the shifted $Z_0$ at $\beta$ is at most $\exp(CV)$ by [the action range, equation (2)](massless_source_action_range.md). This includes the relative cost of the two original integration measures after removing the common Wilson central scalar. Choosing $A$ large makes this part at most $e^{-2V}$ in vacuum units. It follows for each of the stated positive densities $F$ that
$$
 Z_0^{-1}\int F\,e^{t\beta E_{\rm hot}}\,d\mu_\beta
 \le \exp(C V\beta^{-1/40}).
$$
Exponential Markov with a sufficiently large fixed multiple of $V\beta^{-1/40}$ as threshold for $\beta E_{\rm hot}$ gives (1), after also discarding the indicated total-energy tail. The constants can be chosen in common. Every fixed terminal word dominated in absolute value by a constant times $T_b$ inherits the exclusion with that prefactor.

### Disjoint regions permitting a cheap change of index

Use the [signed cell charge and cell energy](cubical_index_action.md). A mask of $M$ links affects at most $8M$ four-cubes. Their deficit from faces with $\beta E_f\le\log\beta$ is at most $48M(\log\beta)/\beta$ because each cube counts one quarter of its 24 faces. Suppose the field has nonzero index $4q$ and a proposed admitted neutral filling on this mask has affected-cell energy at most $\eta$. The original affected-cell hot energy is at least
$$
 9\pi^2|q|/5-\eta-48M(\log\beta)/\beta .
$$
For any family of masks with pairwise disjoint affected cube sets, the sum of their original affected-cell hot energies is at most $E_{\rm hot}$, even where two cubes in different sets share a face. For masks each of size at most $M$ and a strictly positive displayed lower bound, their number is therefore at most
$$
 \frac{C V\beta^{-41/40}}
 {9\pi^2|q|/5-\eta-48M(\log\beta)/\beta} .
$$
This holds on (1) for field-dependent masks and replacements. A single possible replacement or its absence is compatible with this count.

### Size of the original residual integrals

In the [adaptive physical lift](adaptive_physical_block_lift.md), a failed parent of side $a$ has an inspected face with $E_f>2^{-27}a^{-4}$. At one fixed width a witness face is inspected by at most $4\cdot 9^4$ parents. The [smooth auxiliary rows](smooth_adaptive_physical_rows.md) satisfy the same implication for each nonzero parent multiplier with threshold $2^{-29}a^{-4}$. Each such parent has at most 81 children of twelve rows each. Take the intermediate top width $b$ to be the greatest power of three at most $\beta^{1/4}$ as in the [compensated determinant reduction](adaptive_compensated_reduction.md). It divides $N/32$ eventually. Here $b$ denotes the intermediate width, and the final physical width is $N/32$.

At widths $a\le\beta^{41/320}$ all such witnesses are hot, since $2^{-29}\beta a^{-4}\ge2^{-29}\beta^{39/80}>\log\beta$ eventually. Their count at each width is at most $C a^4 E_{\rm hot}$. Above this cutoff use the number $V/a^4$ of parent cells. Summing the two geometric series over ternary widths and adding the $12V/b^4$ original top rows gives
$$
 12V/b^4+\#\{\text{nonzero auxiliary rows}\}
 \le C(V/b^4+\beta^{41/80} E_{\rm hot}+V\beta^{-41/80})
 \le C' V\beta^{-41/80}.                                                \tag{2}
$$
Thus the compensated determinant and the [actual terminal Grassmann polynomial](adaptive_original_terminal_ratio.md) can both be restricted to this many rows, with the stated exponentially small additive error in $Z_0$ units on the omitted fields. The original fieldwise determinant identities and mass approximation error on retained fields are those of the cited constructions.

For the distinct smooth local curvature matrix $G$ at the above width $\ell$, [the Neumann count, equation (2)](local_curvature_source.md) gives a trace bound by a constant times $V/\ell^6+\sum_f E_f^{3/2}$, since the site potentials contain a fixed bounded-multiplicity set of adjoint squared chords, each at most $8 E_f$. Split the last sum at $\beta E_f=\log\beta$, using $E_f\le2$:
$$
 \operatorname{Tr}G^2
 \le C\left[V/\ell^6+\sqrt{(\log\beta)/\beta}\,E+\sqrt{2}\,E_{\rm hot}\right]
 \le C' V\beta^{-41/40}.                                                \tag{3}
$$
In particular the trace of the actual mass matrix $sH^2$ used for $\Gamma$ is at most $C' s V\beta^{-41/40}$ at each of its three strengths $s$, since $H^2=G^2(1+G^2)^{-1}\le G^2$. The residual gauge integral divided by $Z_0$ still needs a cutoff-independent upper bound.

Signed by OpenAI Codex.
