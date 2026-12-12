# The full terminal source at each outgoing nullity under local charge insertion

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Input main `f71ffad77f68964d7859793cf61fcd9eed133609`. Li Botao, operator. OpenAI Codex, derivation. The [coincident-site cofactor](local_quartet_contact_mass.md) treats the minimally saturated quartet. Here all terminal pole factors and contact terms enter together. The [earlier radical estimate](microscopic_defect_contact_factorization.md) for a fixed number of changes on incoming Green patches had constants depending on that number. The estimate below also covers incoming fields with arbitrarily small positive singular values subject to a local inverse bound. Its dependence on the number of templates can be summed at each signed index.

On the running thermal lattice let $D_0$ be the invertible original incoming half-overlap, $D'$ the outgoing half-overlap and $Q'$ the actual outgoing terminal coisometry. At $N=32b$, $b=3^j$, take the original strength $t=1/(bc_b)$ with $c_b=(1-b^{-1})/2$ and terminal rank $r=12\cdot32^4$. Write $T(D,Q)=c_b^{r/2}|\det(D+tQ^*Q)|^{1/2}$ for the complete positive terminal density. Write $d=\dim_{\mathbb C}\ker D'$ for the actual outgoing nullity, including accidental pairs.

Use $k$ of the [disjoint buffered templates](sparse_physical_source_surgery.md) with either sign and clean selected buffers, and suppose both fields are admitted. At each selected center $z$ require
$$
 \sum_{\substack{x\\\mathrm{fine\ sites}}}e^{-c d_N(x,z)}
                   \|D_0^{-1}P_x\|_{\rm HS}^2\le L,                       \tag{1}
$$
where $P_x$ is the projection onto the twelve complex coordinates at $x$, $d_N$ is the torus graph distance, $c>0$ is a fixed decay exponent available from the Wilson resolvents, and $L$ is fixed. The norms with subscript HS and $1$ below are the complex Hilbert–Schmidt and trace norms. Then, for $t\le1$,
$$
  \frac{T(D',Q')}{T(D_0,Q')}\le e^{C_L k}\,t^{d/2}.
                                                                            \tag{2}
$$
On each [incoming Green patch](microscopic_defect_zero_modes.md), the stronger bound is $e^{Ck}(t/N^2)^{d/2}$. Both hold simultaneously for every allowed choice of output transports and require no inverse on the outgoing kernel. When the [retained-template construction](fixed_block_data_charge_insertion.md) is used, the denominator of (2) is exactly the incoming physical top density on its own links.

### A determinant on the space of changed matrix entries

Factor $D'-D_0=UV^*$ as follows. The Wilson resolvent difference on the common admitted contour splits it into a sum over the $k$ changed regions, with each summand's matrix entries at sites $x,y$ bounded in absolute value by $C e^{-c d_N(x,z)}e^{-c d_N(y,z)}$. This is the [two-resolvent estimate](local_quartet_contact_mass.md), applied to each changed stencil term before summation. For each nonzero entry of each summand put its phase times the square root of its absolute value in the corresponding fine output coordinate of one column of $U$, and that square root in the fine input coordinate of the matching column of $V$. Summing the rank-one matrices gives the claimed factorization. Normality of $D_0$ gives the same norms of single site columns for $D_0^{-1}$ and $D_0^{-*}=(D_0^{-1})^*$. Summability of each exponential and (1) give
$$
 \|U\|_{\rm HS}+\|V\|_{\rm HS}
 +\|D_0^{-1}U\|_{\rm HS}+\|D_0^{-*}V\|_{\rm HS}\le C_L\sqrt k.          \tag{3}
$$

Set $S=1+t Q'D_0^{-1}Q'^*$. The overlap circle and coisometry give $\operatorname{Re}S=(1+t)1$, hence $\|S^{-1}\|\le1/(1+t)$. In particular the denominator in (2) is positive. The matrix determinant lemma, then the inverse formula for $D_0+tQ'^*Q'$, give
$$
 \frac{\det(D'+tQ'^*Q')}{\det(D_0+tQ'^*Q')}=h(t),\qquad
 h(y)=\det\!\left(1+V^*D_0^{-1}U
       -y\,V^*D_0^{-1}Q'^* S^{-1}Q'D_0^{-1}U\right).
$$
Only $y$ varies in this polynomial. In particular $S$ always uses the prescribed $t$. The null space of $1+V^*D_0^{-1}U$ is isomorphic to that of $D'$. From a null vector $v$ of the former take $D_0^{-1}Uv$. The inverse on $\ker D'$ is $-V^*$, as direct substitution shows. Choose a basis of the auxiliary space beginning with these $d$ vectors. The first $d$ columns of the unperturbed matrix vanish in it, hence $y^d$ divides $h(y)$. This argument includes all singular multiplicities even if the auxiliary matrix has Jordan blocks.

By (3), the trace norms of both perturbations of the identity inside $h(y)$, before multiplication by $y$, are bounded by $C_L k$. The first uses $\|V\|_{\rm HS}\|D_0^{-1}U\|_{\rm HS}$ and the second uses the two projected inverse factors with $S^{-1}$ between them. Thus $|h(y)|\le e^{C_Lk}$ on $|y|=1$ by $|\det(1+X)|\le e^{\|X\|_1}$. The maximum principle for $h(y)/y^d$ and the positive square root at $t$ give (2). If $d>r$ the degree of $h$ is at most $r$ and the whole outgoing density vanishes.

On the Green patches both the inverse kernel and its adjoint are bounded by $C(1+d_N(x,y))^{-3}$. An individual site column after projection by $Q'$ has norm at most $Cb^{-2}\sum_{j\;\mathrm{distance\ shells},\ 0\le j\le 2N}(1+j)^3(1+j)^{-3}\le C/N$. This also holds for the adjoint. Each column of $U,V$ is supported in one site, so the second trace norm improves to $Ck/N^2$. Apply the same maximum principle on $|y|=N^2$ to prove the strengthened bound. The Schur row sum of the incoming Green kernel gives $\|D_0^{-1}\|\le CN$, hence
$$
 \frac{T(D_0,Q')}{p_0}
 = c_b^{r/2}|\det S|^{1/2}\le C_r,\qquad
 p_0=|\det D_0|^{1/2}.
$$
This last step uses only the incoming patch and arbitrary output rows.

### Vacuum or terminal units after summing the signed images

Write $j_0=|\operatorname{index}(D')|/4$, $u=e^{-a\beta}$, $\beta=3\log N/\pi^2$. Fix $4\pi^2/3<a<2\pi^2$ in constructing the templates. Every sign costs at most $C u$ in gauge density, preserves Haar measure, and adds $+1$ or $-1$ to the signed charge. For an integral over the union of images with $j_0=j\ge1$, one therefore sums over $k\ge j$, with $d\ge4j$. The number of signed placement sets is bounded by $(C N^4)^k/k!$. For fixed nonnegative bounded $f$ of gauge and averaging data preserved by the chosen templates, (2) gives
$$
 \int_{\mathrm{retained\ images},\,j_0=j} f\,T_b\,d\mu_\beta
 \le
 e^{C_L N^4u}\frac{(C_L N^4u\,t^2)^j}{j!}
                   \int f\,T_b\,d\mu_\beta .                             \tag{4}
$$
Here $T_b$ is always the top density of the field at which it is evaluated. The right integral may be restricted to the union of all eligible incoming fields. Positivity bounds a union by the sum of its images with their multiplicities. Equation (4) follows from $\sum_{k\ge j}v^k/k!\le e^v v^j/j!$. It holds conditionally on the preserved data under the normalized top law by using all indicator spectators. In particular the parameter in the charge tail contains an extra $t^2$ per unit of absolute charge on the entire specified image class, regardless of whether the incoming inverse has a physical gap. The field restriction (1) remains necessary for this proof.

On either Green patch $\mathcal C$ with massless vacuum integral $Z_{\mathcal C}$, the same computation with $f=1$ gives
$$
 \frac1{Z_{\mathcal C}}
 \int_{\mathrm{images\ of}\ \mathcal C,\,j_0=j} T_b\,d\mu_\beta
 \le C_r e^{C N^4u}
       \frac{[C N^4u\,(t/N^2)^2]^j}{j!}.                        \tag{5}
$$
This bound holds for the ordinary templates too, since the incoming comparison to $p_0$ held for every $Q'$. It extends to an absolute ordered word with the fixed row constants of the [terminal algebra](terminal_normalization_equivalence.md). For $a=(2-\delta/3)\pi^2$, $0<\delta<2$, $N^4u=N^{-2+\delta}$ and $t\le96/N$ for $b\ge3$. The base of the $j$th power in (5) is at most $C N^{-8+\delta}$. If there are additional exact null directions the pointwise bound retains their full power. This includes arbitrarily small positive singular values after the exact modes. In (4) the denominator is the unrestricted physical top integral. In (5) it is a genuine incoming massless vacuum integral. Neither controls the complement of the insertion images in the unrestricted massless normalization.

### The neutral vacuum contribution with the same terminal contacts

Write $p'=|\det D'|^{1/2}$ and $p_0=|\det D_0|^{1/2}$. For $R=1$ under (1), or $R=N^2$ on the Green patches, the same argument gives, for $t<R$,
$$
 \left|\frac{T(D',Q')}{T(D_0,Q')}-\frac{p'}{p_0}\right|
       \le e^{C_L k}\,\frac{t/R}{1-t/R}.                                \tag{6}
$$
Indeed put $P'=Q'^*Q'$ and interpolate the inverses linearly,
$$
 G(y)=(1-y/t)D_0^{-1}+(y/t)(D_0+tP')^{-1}.
$$
Then $h(y)=\det(1+G(y)(D'-D_0))$ by the same rectangular determinant lemma. Both $G(y)C^{-1}$ and $C(D'-D_0)$ are skew for every complex $y$ by the [physical charge congruence](physical_source_pfaffian_bound.md), with $C$ the original charge matrix. The skew block matrix with these two diagonal blocks and off-diagonal blocks $1,-1$ has determinant $h(y)$ by a block-column exchange and elimination. Its Pfaffian is a polynomial whose modulus at zero is $p'/p_0$ and at $t$ is the physical source ratio in (6). On $|y|=R$ its modulus is at most $e^{C_L k}$ by (3) and the appropriate projected bounds. Cauchy's coefficient inequality and the reverse triangle inequality prove (6) with the full vacuum term subtracted. This argument was supplied by Codex phase_review.

For retained templates, apply (6) with the actual incoming terminal density on the right. Sum the absolute errors times incoming terminal density, outgoing gauge weight and any bounded nonnegative retained-data spectator over all nonempty net-zero placement sets. Net zero requires at least two marks, so the result in incoming spectator-weighted terminal units is at most $e^{C_L N^4u}(C_L N^4u)^2(t/R)/(1-t/R)$. This is a bound on the sum over matched maps, including multiplicities. On a Green patch one may use the same bound times $C_r$ in incoming patch vacuum units, also for arbitrary output transports with unit spectator. It controls the connected error from neutral changes for which the outgoing vacuum itself survives.

Signed by OpenAI Codex.
