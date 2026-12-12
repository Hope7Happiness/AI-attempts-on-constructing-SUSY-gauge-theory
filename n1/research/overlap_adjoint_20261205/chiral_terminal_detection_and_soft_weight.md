# Terminal detection forces chiral source weight on the positive soft spectrum

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, input main `894e293f95e0241d385de13b1524f3b07a64d286`. Li Botao, operator. On the complete stratum with four zero modes of the chosen chirality take the orthonormal kernel frame $E$, physical pair law of $X,Y$, and conditional minimum squared matching cost $M(U)$ from [the spectral sum and localization proof](chiral_pair_spectral_variance.md). The true terminal detector on this stratum is
$$
 g(U)=\sqrt{\det_{\mathbb C}(E^*Q_b^*Q_b E)},\qquad 0\le g(U)\le1.
$$
Here $Q_b$ is the [original transported cell average](charge_four_terminal_detection.md), $N=32b$. The first anomalous terminal source density is $x_b^2p_{\rm red}g$, $x_b=2/(b+1)$, with its original orientation and contact. We prove the following at *every contributing gauge field*:
$$
 \sqrt{g(U)}\le C M(U)\le
 C'\left(\sum_{\substack{f\\\mathrm{eight\ circle\ coordinates}}}
  \|\mathbf1_{(0,K/N]}(|D|)fE\|_{\rm HS}^2+K^{-2}\right),\qquad K>0. \tag{1}
$$
The eight real profiles are the sine and cosine of the four period-one coordinates used in the localization proof. The constants in (1) are independent of $N,U,K$ at the stated fixed terminal resolution. The spectral projection excludes all four exact zero modes.

### An exact lattice-scale lower bound on the pair cost

The checkerboard profile $h(x)=(-1)^{\sum_\mu Nx_\mu}$ is single valued since $N$ is even. For each unit zero mode $v$ the [Wilson polar identity](fixed_resolution_saturation.md) with the admitted Wilson modulus at least $1/\sqrt2$ gives
$$
 \sum_{\substack{\mu\\\mathrm{four\ lattice\ axes}}}\|(T_\mu-1)v\|^2
 \le 2-\sqrt2 .
$$
The unitary covariant hop $T_\mu$ includes the actual temporal seam. Since $T_\mu^*hT_\mu=-h$, subtract the two expectation values to get $|\langle v,hv\rangle|\le\|(T_\mu-1)v\|$ for each axis. Taking the least of the four bounds and then the supremum over the kernel gives $\|E^*hE\|^2\le(2-\sqrt2)/4$. The variance identity with $h^2=1$ now yields
$$
 \operatorname{Var}(h(X)+h(Y)\mid U)
 =2-\tfrac12\operatorname{Tr}_{\mathbb C}[(E^*hE)^2]
 \ge 1+1/\sqrt2 .
$$
In this expression the trace is of the squared matrix. For fixed candidate centers $z_1,z_2$ the variance is at most the mean squared difference from $h(z_1)+h(z_2)$. That difference vanishes when the unordered pairs coincide and its square is at most $16$ otherwise. Distinct unordered lattice pairs cost at least $N^{-2}$ in squared physical matching distance. Minimizing thus gives
$$
 M(U)\ge (1+1/\sqrt2)/(16N^2).                                      \tag{2}
$$
This concerns one microscopic parity profile and does not give a positive limiting physical spread.

### Bound for the actual transported rows

Choose sites attaining the finite minimum in $M(U)$ and denote their set by $Z$. Write $d(x,Z)$ for the flat torus distance to the nearer one. For every unit kernel vector $v$, the diagonal trace of the kernel projector bounds its site density. This trace is four times the one-site marginal of the physical pair. The matching cost dominates $d(X,Z)^2$ pointwise, so
$$
 \sum_{\substack{x\\\mathrm{sites}}}d(x,Z)^2|v(x)|^2\le4 M(U).
$$
Each actual cell average uses a coefficient of modulus $b^{-2}$ times a unitary spin-color transport on each site of that cell. The triangle inequality in the terminal Hilbert space gives $\|Q_bv\|\le b^{-2}\sum_x |v(x)|$. The at most two centers contribute at most $\sqrt2$ to the last sum. For the other sites use Cauchy–Schwarz with weight $d(x,Z)$. Uniformly in the centers,
$$
 \sum_{\substack{x\notin Z\\\mathrm{sites}}}d(x,Z)^{-2}\le C N^4 .
$$
Indeed bound the inverse squared nearest distance by the sum of the two inverse squared distances. Around a given center the integer maximum-norm radius $j\ge1$ contains at most $Cj^3$ sites and the physical Euclidean distance is at least $j/N$; sum up to $N/2$. Consequently
$$
 \|Q_bv\|\le b^{-2}\big(\sqrt2+C N^2\sqrt{M(U)}\big)
 \le C_{32}\sqrt{M(U)}.                                               \tag{3}
$$
The last inequality uses (2) and $b=N/32$. By the determinant formula $g(U)$ is the product of the four complex singular values of $Q_bE$, hence $\sqrt{g(U)}\le\|Q_bE\|^2$. Equations (3) and the fieldwise proof of [the spectral estimate (5)](chiral_pair_spectral_variance.md) give (1).

For any $0<\eta\le1$, choose a fixed $K\ge(2C')^{1/2}\eta^{-1/4}$, increasing $C'$ to the constant of the combined inequality if necessary. At every field with $g\ge\eta$ the sum of positive soft weights in (1) is at least $\sqrt{g}/(2C')$. Squaring gives an undivided comparison on *any measurable subset* $\mathcal A$ of this detected region:
$$
 \frac{x_b^2}{Z_0}\int_{\mathcal A}p_{\rm red}
 \left(\sum_{\substack{f\\\mathrm{eight\ circle\ coordinates}}}
  \|\mathbf1_{(0,K/N]}(|D|)fE\|_{\rm HS}^2\right)^2d\mu_\beta
 \ge \frac{1}{4(C')^2}\frac{x_b^2}{Z_0}
       \int_{\mathcal A}p_{\rm red}\,g\,d\mu_\beta.                    \tag{4}
$$
In particular $K=(2C')^{1/2}g(U)^{-1/4}$ suffices pointwise wherever the terminal source is positive. A fixed uniform bound for the right side in vacuum units, or a positive fraction of this source carried by a uniform detection threshold, still requires a gauge integral.

Signed by OpenAI Codex.
