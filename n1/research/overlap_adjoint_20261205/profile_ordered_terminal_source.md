# A fixed-rank kinetic estimate for the complete terminal Majorana coefficient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main `e45826acf1f28855325cb73babdf33465af52ab6`. Li Botao, operator. OpenAI Codex, derivation. The November massive-QCD [complementary minor](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) motivates retaining precisely the unsaturated coordinates. Here the source is the original Majorana Pfaffian, including both chiralities and all fixed terminal spin and color coordinates.

Take the actual positive fine coefficient $T_b=c_b^{r/2}\operatorname{Pf}(C[D+tP])$, with $P=Q_b^*Q_b$, $b=3^j\ge3$, terminal rank $r=12\cdot32^4$, $c_b=(1-b^{-1})/2$, $t=1/(bc_b)$, and $x_b=t/(1+t)=2/(b+1)$. Write $E$ for an isometric inclusion of all $q$ fine zero modes of $D$, $p_{\rm red}$ for the product of square roots of its nonzero singular values, and $D^+$ for its inverse on the orthogonal complement of the kernel, extended by zero. The following fine operator removes the Ginsparg–Wilson contact from that inverse:
$$
 K=D^+-(1-EE^*).
$$
It is skew-Hermitian. On the complement $\operatorname{Re}(D^{-1})=1$ by $D^*D=\operatorname{Re}D$, and on the kernel $K=0$.

### Exact saturation without dividing by the fine vacuum

Equation (1) below is the [terminal quadratic response, equation (2)](terminal_quadratic_response.md), written in singular values at physical strength. We derive it here to identify the two projections needed in the kinetic bound (2).

If $Q_bE$ has rank below $q$, $D+tP$ has a nonzero null vector and $T_b=0$. This includes every field with $q>r$. Otherwise let $J$ be the orthogonal projector on terminal space perpendicular to $\operatorname{ran}(Q_bE)$. With $s_i$ the singular values in decreasing order on the indicated complement, one has exactly
$$
 T_b=[c_b(1+t)]^{r/2}p_{\rm red}\,
 x_b^{q/2}\sqrt{\det(E^*P E)}
 \prod_{\substack{1\le i\le r-q\\\mathrm{terminal\ complement}}}
 \big[1+x_b^2s_i(JQ_b K Q_b^*J)^2\big]^{1/4}.                        \tag{1}
$$
For $q=0$ the kernel factor is one and $J=1$; for $q=r$ the product is one.

To prove (1) replace $D$ by $D+\eta EE^*$ with $0<\eta<1$ inside its absolute determinant before taking the positive square root. Its determinant modulus is $\eta^q p_{\rm red}^2$ by normality. The inverse equals $1+K+(\eta^{-1}-1)EE^*$. The determinant lemma and $Q_b Q_b^*=1$ extract exactly $(1+t)^r$ and leave the terminal determinant of
$$
 1+x_bQ_b K Q_b^*+x_b(\eta^{-1}-1)Q_b EE^*Q_b^* .
$$
Separate $\operatorname{ran}(Q_b E)$ and its orthogonal complement. The highest coefficient in $\eta^{-1}$ has degree $q$ and equals $x_b^q\det(E^*P E)$ times the complementary determinant of $1+x_b JQ_b K Q_b^*J$ there. This follows directly by multilinearity in the $q$ affected columns in an eigenbasis of $Q_bEE^*Q_b^*$. The complementary compression of $K$ is skew-Hermitian, so the modulus of this last determinant is the product of $[1+x_b^2 s_i^2]^{1/2}$. Taking the limit and square root with the [original nonnegative orientation](fixed_resolution_saturation.md) proves (1) on each actual field, including accidental kernels.

### An upper bound with the number of poles fixed by the physical algebra

On the good event of [the kinetic inequality](logarithmic_kinetic_visibility.md) put $F=[1+\log(1+(\beta L)^{-1})]^{-1}$, where $L$ is the positive thermal covariant Laplacian, and denote the constant in that inequality by $C_0$. Thus $F>0$, $P\le C_0F$ and $\|Q_b F^{-1/2}\|\le\sqrt{C_0}$. Let $J_F$ be the fine orthogonal projector perpendicular to $\operatorname{ran}(F^{1/2}E)$. It is the identity for $q=0$. The compressed terminal pole matrix in (1) factors through
$$
 J_F F^{1/2} K F^{1/2} J_F .
$$
Indeed $J Q_b F^{-1/2}$ kills the whole subspace $F^{1/2}E$, so it equals $J Q_b F^{-1/2}J_F$. Sandwiching the displayed fine matrix with this map and its adjoint recovers exactly $JQ_bKQ_b^*J$. Singular-value min–max bounds its $i$th singular value by $C_0$ times the $i$th singular value of that fine matrix. Compression also gives $E^*P E\le C_0 E^*FE$.

On every retained field with $q\le r$, including fields whose kernel is missed, (1) consequently gives the upper bound
$$
 [c_b(1+t)]^{r/2}p_{\rm red}
 (C_0 x_b)^{q/2}\sqrt{\det(E^*FE)}
 \prod_{\substack{1\le i\le r-q\\\mathrm{largest\ fine\ complement\ readings}}}
 \big[1+(C_0 x_b)^2s_i(J_F F^{1/2}K F^{1/2}J_F)^2\big]^{1/4}.         \tag{2}
$$
For $q>r$ assign zero. There are exactly $r-q$ pole factors at every cutoff, even when the fine complement has dimension increasing with $N$. The remaining Pfaffian is the original full reduced product. The [Wilson polar compression](logarithmic_kinetic_visibility.md) bounds the kernel determinant further by the corresponding determinant of $f(\beta E^*(1-|H_0|)E)$ with $f(t)=[1+\log(1+1/t)]^{-1}$.

The integral of (2) on the good event, divided by $Z_0$, plus $C_r e^{-aV}$ bounds the original $\int T_b\,d\mu_\beta/Z_0$. Each absolute physical terminal word against a bounded spectator is controlled by the same positive integral with the fixed factors in [the complete terminal algebra](terminal_normalization_equivalence.md). Bounding this ordered, kinetically weighted integral is a sufficient remaining estimate at the fixed physical resolution. Its numerical value or a cutoff-independent bound on it is not supplied by the determinant identity.

Signed by OpenAI Codex.
