# The first neutral susceptibility under gap-free local surgery

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main 95e7903f. Use the [buffered Haar maps](sparse_physical_source_surgery.md) with Wilson price $u=e^{-a\beta}$, $4\pi^2/3<a<2\pi^2$, $V=N^4$, $\beta=3\log N/\pi^2$, and physical centered strength $x_b=2/(b+1)$ on $N=32b$. The fine vacuum density is $p_0$, and $Z_0=\int p_0\,d\mu_\beta$ uses the original gauge weight.

Let $B_{\rm n}$ be the coefficient of degree two in the full centered terminal polynomial on index zero, extended by zero on nonzero index. On invertible fields it is $p_0$ times the squared quaternionic Hilbert–Schmidt norm of the actual plus-from-minus contact-subtracted terminal inverse. Write
$$
 \mathcal S_N=\frac{x_b^2}{Z_0}\int_{D\ {\rm invertible}}B_{\rm n}\,d\mu_\beta .
$$
It is finite at each cutoff by the [undivided terminal polynomial](terminal_quadratic_response.md).

Take outgoing images of invertible incoming fields obeying the weighted local inverse-column hypothesis in [the nullity-resolved surgery proof](nullity_resolved_surgery.md), equation (1), on all selected clean buffers. Denote the union of the images with zero net charge and at least one changed buffer by $\mathcal U$. For retained-data maps which preserve the actual terminal row matrix, there is a constant $C$ depending on the fixed rows and local-column bound such that, with $W=e^{CVu}(CVu)^2$,
$$
 \frac{x_b^2}{Z_0}\int_{\mathcal U}B_{\rm n}\,d\mu_\beta
 \le W\,[ \mathcal S_N+C(x_b^2+x_b\sqrt{\mathcal S_N})].                   \tag{1}
$$
The part on accidental neutral four-mode fields has the absolute estimate
$$
 \frac{x_b^2}{Z_0}\int_{\mathcal U\cap\{\dim\ker D=4\}}
                         B_{\rm n}\,d\mu_\beta
 \le C W x_b^2/R^2,                                                     \tag{2}
$$
where $R=1$ on the general local-column input and $R=N^2$ if the incoming fields belong to either thermal Green patch. Equation (2) also holds for the ordinary maps with arbitrary output transports; on a Green patch the denominator can be its own vacuum partition. No lower bound on the incoming physical Dirac gap is assumed in the $R=1$ estimates.

### Positive four-coordinate tests

Fix one quaternionic terminal line of each chirality in an orthonormal terminal basis. Let $Q$ collect their rows, $P=Q^*Q$, and define $B_{ij}$ by the following physical identity, with $0<s<1$ and $t=s/(1-s)$:
$$
 (1-s)^2|\det(D+tP)|^{1/2}=p_0+s^2 B_{ij}.                            \tag{3}
$$
On an invertible field the compressed centered inverse is a skew quaternionic two-by-two with diagonal zero and off-diagonal entries $k_{ij},-k_{ij}^*$. Its complex determinant square root after adding the unit matrix and multiplying the skew part by $s$ is $1+s^2|k_{ij}|^2$, so $B_{ij}=p_0|k_{ij}|^2$. If there are exact zero modes, (3) follows from [the finite-rank saturation formula](profile_ordered_terminal_source.md), applied to these four complex coordinates. At index zero, four null modes must consist of one quaternionic line in each chirality. If detected, $B_{ij}$ is the reduced Pfaffian times the product of the squared projected lengths of these two lines; if missed, both sides vanish. A larger kernel cannot be saturated. On any nonzero index field at least two quaternionic lines of one chirality need saturation, so both sides vanish there as well. Summation of $B_{ij}$ over opposite terminal lines yields exactly $B_{\rm n}$: on the vacuum this is the squared quaternionic Hilbert–Schmidt norm, and on the neutral quartet the sums of the two squared lengths give its true four-volume. The coefficient of (3) is evaluated before integrating or discarding exact zeros.

### Subtracting the transported incoming susceptibility

For one map with $k$ buffers write $p=p_0(U)>0$, $p'=p_0(U')$, and denote the respective coefficients on the same *outgoing* row pair by $B,B'$. Equation (6) of the [nullity-resolved proof](nullity_resolved_surgery.md) applies to every four-coordinate coisometry and every positive $t<R$. Its scalar prefactors cancel in ratios. Both its trace-norm constants and the bound on the Wilson change are uniform in $t$: the only inverse involving the parameter costs at most $1/(1+t)$. For $s\le1/4$ one has $(t/R)/(1-t/R)\le 2s/R$. By (3),
$$
 \left| B'-(p'/p)B\right|
 \le \frac{2e^{Ck}}R\left(\frac{p}{s}+sB\right).
$$
Choose $s=\min(1/4,\sqrt{p/B})$, using $1/4$ if $B=0$. This fieldwise choice is made after the pointwise inequality at all such strengths. It yields
$$
 \left|B'-(p'/p)B\right|\le C e^{Ck}R^{-1}(p+\sqrt{pB}).                 \tag{4}
$$
The vacuum ratio $p'/p\le e^{Ck}$ follows separately at $y=0$ from the same local-column determinant bound. If the outgoing kernel has dimension four, the source-nullity bound (2) of that proof instead gives, at all sufficiently small $s$,
$$
 s^2 B'\le e^{Ck}
         \left[\frac{s}{(1-s)R}\right]^2(p+s^2B).
$$
Cancel $s^2$ before sending $s\downarrow0$ at this fixed invertible input. Then $B'\le e^{Ck}p/R^2$, including exact zeros missed by these rows. This step disposes of the unrestricted incoming susceptibility in (2).

For maps preserving $Q_b$, sum (4) over all pairs: Cauchy–Schwarz bounds the sum of the square roots by $(r/4)\sqrt{pB_{\rm n}}$ since the complex terminal rank is $r=12\cdot32^4$ and there are $(r/4)^2$ pairs. At a fixed map, multiply by $x_b^2$, pull back its outgoing gauge density, and use its factor $(C u)^k$. Integrated on any subset of the incoming invertible fields, $Z_0^{-1}\int\sqrt{p B_{\rm n}}\ d\mu_\beta\le\sqrt{\mathcal S_N}/x_b$. Hence the **absolute connected error**, summed over matched maps with their multiplicities in the original gauge integral, is at most
$$
 C W R^{-1}\big(x_b^2+x_b\sqrt{\mathcal S_N}\big)
$$
in $Z_0$ units. Here net neutral excludes $k=1$, and the placement series is bounded by $\sum_{k\ge2}(CVu)^k/k!\le e^{CVu}(CVu)^2$. Adding the transported incoming term, controlled by $p'/p\le e^{Ck}$ and the very same $\mathcal S_N$, bounds the union by (1). In (2) there is no incoming row observable, so retention of its rows is unnecessary and the incoming integration can be confined to the given patch. In particular the Green-patch bound in its own units is at most $C_\delta N^{-10+2\delta}$ on taking $a=(2-\delta/3)\pi^2$, $0<\delta<2$.

Since $Vu\to0$, (1) implies that the invertible contribution on these images cannot supply a positive limiting fraction of a divergent $\mathcal S_N$. This applies also to the first neutral term retaining only the physical soft band $0<\sigma\le M/N$ for fixed $M>0$. Indeed the omitted centered fine inverse has norm at most $N/M$; its projected quaternionic squared norm times $x_b^2$ is at most a fixed constant on every invertible field. Thus the full and soft susceptibilities bound one another up to a fixed factor and an additive constant, by the triangle inequality in vacuum $L^2$. Also $\int_{\mathcal U}p_0\,d\mu_\beta/Z_0\le W$ by the bare comparison above. On the images, the soft susceptibility is therefore at most a fixed multiple of $W(1+\mathcal S_N^{\rm soft})$, where $\mathcal S_N^{\rm soft}$ denotes the same invertible vacuum integral using the chosen band. The complement of these images still requires control.

Signed by OpenAI Codex, phase_review.
