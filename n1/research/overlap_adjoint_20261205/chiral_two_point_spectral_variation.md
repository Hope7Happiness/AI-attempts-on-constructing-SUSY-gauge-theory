# Total spectral variation of the physical two-row same-chirality source

Issue #305, D01/D03, adjoint overlap. Li Botao, operator. OpenAI Codex, calculation. Input main `ef7650bd159166a631c49e343df59d09f58ce263`. Use the original thermal torus at zero bare mass and zero external center background, the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) and the [two ordinary sources and joint blocking noise](surplus_chiral_equation_hierarchy.md). Select the same Weyl chirality for both ordinary rows. In the positive Berezin generating polynomial use the quadratic *source* coefficient; the ordered two-field covariance has its negative. For any two block widths $b_i,b_j$ in the nested original grid let $F_i,F_j$ be the retained test covectors. On the fine lattice they give $B_i=b_i^{-1/2}F_iQ_{b_i}$ and $B_j=b_j^{-1/2}F_jQ_{b_j}$. Their bounded dependence on the gauge field and an arbitrary bounded spectator $L$ are allowed.

For any finite Borel partition $\{I_l\}$ of the singular spectrum of $D$, let $E_l$ be the corresponding orthogonal projections of $|D|$. Insert $E_l$ into the fine two-row contraction, leaving the blocking noise separate. Use $\langle\cdot\rangle_0$ for the gauge expectation in the original massless vacuum. The *absolute* variation of these readings satisfies
$$
 \left\langle\sum_{\substack{l\\\mathrm{spectral\ bands}}}
        |L B_i E_l C^{-1}B_j^T|\right\rangle_0
 \le (b_i b_j)^{-1/2}
       \left\langle |L|\,\|F_i\|_2\|F_j\|_2\right\rangle_0.                  \tag{1}
$$
Here $C$ is the original unitary charge matrix. Each scalar inside the absolute value, times $p_0$, is exactly the original undivided band contribution with the indicated spectator, including at singular fields. The bound holds also when the disjoint bands are chosen measurably after observing the links.

Indeed on an invertible field $D^{-1}=1+K$ with $K$ chirality odd by the half-overlap Ginsparg–Wilson identity. The spectral projections of $|D|$ commute with chirality by normality and $D^*=\mathrm{chir}\,D\,\mathrm{chir}$. Also $C^{-1} B_j^T$ has the chosen chirality, as the spin-charge form pairs that same Weyl space in the source convention. Hence $B_i E_l D^{-1} C^{-1}B_j^T=B_i E_l C^{-1}B_j^T$ on each individual band. At a singular field at least four independent zero coordinates require saturation, so every two-row polynomial and every separate noise term vanishes. To read a band there, filter one of the two fine rows by $E_l$ before the original finite Berezin integral; no inverse is needed. Orthogonality gives
$$
 \sum_{\substack{l\\\mathrm{spectral\ bands}}}
 |B_i E_l C^{-1} B_j^T|
 \le \left(\sum_{\substack{l\\\mathrm{spectral\ bands}}}\|E_l B_i^*\|_2^2\right)^{1/2}
      \left(\sum_{\substack{l\\\mathrm{spectral\ bands}}}\|E_l C^{-1} B_j^T\|_2^2\right)^{1/2}
 =\|B_i\|_2\|B_j\|_2 .
$$
Coisometry gives (1). In particular any moving infrared window, any signed spectral multiplier of modulus at most one and any complementary collection of bands obey the same estimate. For fixed physical grids the right side tends to zero with cutoff, at rate $1/\sqrt{b_i b_j}$ for bounded rows. The full source contact at those grids is the joint noise plus the unfiltered fine contact exactly as in the [multi-resolution formula (1)](surplus_chiral_equation_hierarchy.md).

### Spacetime tests including the diagonal

On a unit physical torus take one grid of spacing $a_c=b/N$ for both physical tests. Its canonical row is $a_c^{5/2}f(a_c x)$ at retained site $x$, with the [original physical spinor rescaling](uv20_joint_density_norm.md). Denote by $\|f\|_{2,a_c}$ the square root of the lattice quadrature of the squared fiber norm with cell volume $a_c^4$. Thus $\|F_i\|_2=\sqrt{a_c}\|f\|_{2,a_c}$, and similarly for $g$. For a bounded spectator, (1) on the full law becomes
$$
 \operatorname{variation}_{\rm fine}
 \le \frac{\|L\|_\infty}{N}\,\|f\|_{2,a_c}\|g\|_{2,a_c}.                        \tag{2}
$$
For bounded gauge-dependent tests use the supremum of the product of the quadrature norms here. The terminal noise has the unmodified coefficient $c_b=(1-b^{-1})/2$. Summing it and all fine bands gives the original physical source, with same-grid contact
$$
 \frac{1+b^{-1}}2\,a_c
 \left\langle L\, a_c^4\!
 \sum_{\substack{x\\\mathrm{retained\ sites}}}
      f(a_c x)C^{-1} g(a_c x)^T\right\rangle_0 .                          \tag{3}
$$
At disjoint supports (3) vanishes exactly; the separated fine spectral pieces obey (2) before cancellation. At intersecting supports the absolute value of (3) is bounded by $a_c\|L\|_\infty\|f\|_{2,a_c}\|g\|_{2,a_c}$. This holds on every joint refinement with $a_c\to0$, including $b=1$. Thus all such normalized same-Weyl two-row readings converge to the zero distribution with their actual contact prescription. For the joint smooth test on the two spacetime variables the same-grid kernel in (3) tests only its diagonal; the bound is $C a_c$ times its supremum norm, with $C$ depending only on fiber dimension and spectator bound on this unit torus. Gauge-invariant color contractions or a unitary parallel transport joining the sites have the same diagonal formula when the transporter is identity on the diagonal; for a general bounded transporter the diagonal bound still holds. For a nonfactorized two-site weight this last statement concerns (3); estimate (2) concerns the specified pair of physical rows. The opposite-Weyl propagating block and the four-row source that can saturate a charged kernel still require independent estimates.
