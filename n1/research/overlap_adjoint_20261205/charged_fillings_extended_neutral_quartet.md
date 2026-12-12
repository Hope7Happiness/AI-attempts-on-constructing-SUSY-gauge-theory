# Charged fillings above an extended resonant neutral quartet in original vacuum units

Issue #305, C14. Li Botao, operator. OpenAI Codex, derivation. Input main `b1a6e58163ebea670727b1fb64003fb3466da195`. A smooth extended neutral quartet has raw single-link response as small as $1/N^4$. Here a field can have such a quartet, or four exact zero modes, and still serve as the exterior reference for a cutoff-uniform comparison of **all charged fillings of a fixed-size mask** to the true massless vacuum. The determinant estimate uses the protected charged modes on the numerator and the opening of the neutral quartet on the denominator. The full physical terminal map is retained.

### Reference fields and result

Use the original thermal adjoint half overlap $D$, positive single-Majorana density $p_0$, terminal top $T_b$, product Haar and plaquette weight $d\mu_\beta$ and vacuum integral $Z_0$. Set $V=N^4$, $b=N/32$, $\beta=4\log N/K_0$ and $h=\beta^{-1/2}$. Fix a maximum connected mask size $M_0<\infty$. Distances $d(x,y)$ are periodic fine-lattice graph distances. Require one supported neutral completion $U_0$ of the exterior with $E_R(U_0)\le\eta=(\log\log N)^{-1/2}$ in the [affected cells](local_index_change_probability.md). At $D_0=D(U_0)$ let $P$ be its four-dimensional isolated low singular projection, with one quaternionic line in each chirality, and $D_h^{-1}$ the hard inverse extended by zero on $P$. Require fixed constants $A,c_0,g>0$ such that
$$
 \|P D_0P\|\le c_0 h/(8V),\qquad
 2N\sigma_5(D_0)\ge g,\qquad
 \sup_x\|\mathbf1_xP\|_{2\to2}\le A/\sqrt V,\qquad
 \|D_h^{-1}(x,y)\|\le A(1+d(x,y))^{-3}.
$$
At one mask link assume $P(\partial_{e,X}D_0)P$ has least singular value at least $c_0/V$ on $P$, for a unit real raw link-angle direction $X$. All conditions respect site gauge transformations. Denote by $\mathcal U_N$ the union of the nonzero-index fillings of all these exteriors, over all located masks of at most $M_0$ edges. Then
$$
 \limsup_{N\to\infty}\frac{\log[Z_0^{-1}\int_{\mathcal U_N}T_b\,d\mu_\beta]}
                            {\log N}
 \le 4-\frac{36\pi^2}{5K_0}.                                          \tag{1}
$$
In particular the exponent is at most $-7/5$ at $\beta=3\log N/\pi^2$. Everything below is uniform at fixed $A,c_0,g,M_0$ and terminal rank. The absolute estimate extends to fixed terminal words against bounded gauge spectators by [the full-source inequality](terminal_normalization_equivalence.md).

### Opening the reference Wilson plane for the numerator comparison

Write $\Gamma$ for the chirality operator and $S_0=\operatorname{sign}H(U_0)$ for the Wilson sign, so $2D_0=1+\Gamma S_0$. On $P$ choose an isometry between its two chiral quaternionic lines. Rotate these two lines through angle $1/N$ using the real sine and cosine and that isometry, and take the identity on $1-P$. The resulting unitary $W$ preserves the antiunitary reality and has $W-1=P(W-1)P$ of norm at most $1/N$. For every filling $U$, keep this same fixed matrix and put
$$
 D^\sharp(U)=\tfrac12[1+\Gamma W(\operatorname{sign}H(U))W^\dagger] .
$$
It is normal, has the overlap circle relation, and $\Gamma D^\sharp\Gamma=(D^\sharp)^\dagger$. Its index is the original index because the trace of the Wilson sign is unchanged by conjugation. Explicitly the trace of $\Gamma(1-D^\sharp)$ is the difference of the chirality and Wilson-sign traces divided by two; the circle and chirality pairing reduce this trace to the chiral dimension difference of the exact kernel. The comparison need not define a new gauge weight.

On $P$, $S_0$ differs from $-\Gamma$ by at most $2\|D_0P\|$. If $S_0=-\Gamma$ there, the four singular values after rotation equal $\sin(1/N)$ by the two-plane rotation identity. The actual ones differ from this by at most $\|D_0P\|$. The hard block is identical to that of $D_0$. Writing $p_h$ for the physical hard product of square roots of singular values, we obtain
$$
 cN^{-2}p_h\le |\det D^\sharp(U_0)|^{1/2}\le C N^{-2}p_h,\qquad
 \|(D^\sharp(U_0))^{-1}(x,y)\|\le C(1+d(x,y))^{-3}.
$$
Indeed the inverse correction on $P$ has kernel norm at most $C N/V$, using the two pointwise projection bounds. Also $\|(D^\sharp(U_0))^{-1}\|\le CN$. Let $B=|D^\sharp(U_0)|^{-1/2}$. Then $\|B\|\le C\sqrt N$ and every site column of $B$ has bounded norm: its squared norm on a unit vector at a single site is bounded by the norm of the inverse on that vector, using normality and Cauchy–Schwarz. The inverse columns are bounded by square summability of the cubic kernel in four dimensions.

### Protected charged modes and undoing the rotation

Fix any admitted charged filling $U$ of this exterior, with Wilson sign $S$. Its modified kernel contains at least four complex zero modes since the original untwisted index is a nonzero multiple of four. Let $v$ be any unit vector in this kernel. If $L$ is the union of mask endpoints, the two [exponentially local Wilson resolvents](microscopic_defect_zero_modes.md) bound the site kernel of $D(U)-D_0$ by
$$
 C\sum_{\substack{z\in L\\\mathrm{endpoints}}}
           e^{-\mu d(x,z)}e^{-\mu d(z,y)}
$$
with fixed $\mu>0$. The modified difference is $\Gamma W\Gamma[D(U)-D_0]W^\dagger$. Its action on $v$ is bounded at each $x$ by $C\sum_{z\in L}e^{-\mu d(x,z)}+C/(NV)$: $W^\dagger v$ is unit norm, while the site kernels of $\Gamma(W-1)\Gamma$ have norm at most $C/(NV)$. Apply the cubic inverse at the reference to this residual. Convolution with an exponential preserves the cubic decay and each inverse row sums to at most $CN$. Thus
$$
 |v(x)|\le C\sum_{\substack{z\in L\\\mathrm{endpoints}}}
               (1+d(x,z))^{-3}+C/V,\qquad
 \|Q_b(U)v\|+\|Pv\|\le C/N .                                         \tag{2}
$$
Here the sum of site norms is at most $CN$. The physical tree has site weights $b^{-2}$ and disjoint blocks, while a unit vector of $P$ has site norm at most $A/\sqrt V$. Also the squared tail outside a radius $R$ about $L$ is at most $C(1+R)^{-2}+C/V$. These estimates hold for every unit combination in the modified kernel, also after applying $\Gamma$ since that kernel is chiral.

Let $v,w$ be two such unit vectors. The identity $SW^\dagger v=-W^\dagger\Gamma v$ gives
$$
 S v+\Gamma v=S(1-W^\dagger)v+(1-W^\dagger)\Gamma v.
$$
Both terms have norm $C/N^2$ by (2). Applying the same identity to $\Gamma w$ gives $\|PS\Gamma w\|\le\|Pw\|+C/N^2\le C/N$. In the first term of the displayed identity paired with $\Gamma w$, put $S\Gamma w$ on the left and use $1-W^\dagger=P(1-W^\dagger)P$; in the second use $P\Gamma w$ on the left. It follows that the original overlap and its physical source on these vectors satisfy
$$
 \begin{aligned}
 \|B D(U)v\|+\|B D(U)^\dagger v\|&\le C N^{-3/2},&
 |\langle w,D(U)v\rangle|&\le C N^{-3},\\
 t_b\|B Q_b(U)^\dagger Q_b(U)v\|&\le C N^{-3/2},&
 t_b|\langle Q_b(U)w,Q_b(U)v\rangle|&\le C N^{-3},
 \end{aligned}
$$
where $t_b=(bc_b)^{-1}\le C/N$ is the original terminal insertion. The two factors of protected-mode visibility are essential for the compressed entry.

Choose four orthonormal vectors from the modified kernel and let $F$ be the span of their images by $B^{-1}$. The map $B^{-1}$ on this four-space has both singular bounds uniform: its norm is bounded, and (2) puts at least half the norm of every unit vector in a fixed-size union of cores about $L$. The restriction of $B$ to those output sites has bounded norm by its bounded site rows. This gives $\|B^{-1}v\|\ge c\|v\|$ on the selected space. The congruence
$$
 M=B[D(U)+t_b Q_b(U)^\dagger Q_b(U)]B
$$
differs in trace norm by at most a fixed constant from the unitary $BD^\sharp(U_0)B$. For $D(U)-D_0$ use the exponential matrix-element estimate and bounded site rows and columns of $B$. For the reference rotation use its fixed rank and norm $C/N$; for the terminal term use its fixed rank and $t_b\|B\|^2\le C$.

Relative to $F$ and $F^\perp$, the $F,F$ block of $M$ now has norm $C N^{-3}$, and both off-diagonal blocks meeting $F$ have norm $C N^{-3/2}$. Congruence by multiplication by $N^{3/2}$ on $F$ and by one on $F^\perp$ produces a compression of the initial unitary on $F^\perp$, extended by zero on $F$, plus a bounded trace-norm perturbation. The determinant modulus is thus at most a fixed constant by the singular-value bound for a contraction plus a trace-class matrix. Undoing the congruence and taking the single-Majorana square root gives $|\det M|^{1/2}\le C N^{-6}$. Consequently every charged filling has the *original* complete physical source bound
$$
 T_b(U)\le C N^{-6}|\det D^\sharp(U_0)|^{1/2}
         \le C p_h N^{-8}.                                            \tag{3}
$$
The argument is the [four-direction determinant bound](microscopic_defect_source.md) applied after a finite-rank comparison and then returned to the actual outgoing operator. At no step is a positive mass added to the physical integral.

### Original neutral mass on the same exterior

Move just the specified opening link of $U_0$ by raw angle $h$ in its chosen direction. Take all mask links in balls of chord radius $c'h$ about this shifted filling. All touching plaquettes remain in the original positive collar at large $N$. For this paragraph put $E=D(U)-D_0$, $Q=1-P$. Uniformly in these fillings,
$$
 \|PEP-hP(\partial_{e,X}D_0)P\|\le C(c'h+h^2)/V,\qquad
 \|PEQ\|+\|D_h^{-1}QEP\|\le C h/\sqrt V .
$$
To verify the first inequality, the reference Wilson resolvents and their adjoints are exponentially local, hence take vectors in $P$ to fields bounded by $C/\sqrt V$ sitewise, also with $\Gamma$ inserted. Between two such vectors a single differentiated stencil or its second derivative on the mask costs $C/V$. In the second resolvent remainder each end stencil has norm at most $Ch/\sqrt V$ on an external vector and the intermediate resolvent is bounded. The first-order changes from the remaining balls cost $Cc'h/V$ since the mask size is fixed. For the second inequality, the inverse contour expression $D_h^{-1}\Gamma R_0(\Delta H)R_U P$ has a bounded left factor up to the mask endpoints by the cubic hard kernel convolved with the exponential Wilson resolvent. The endpoint restriction of $R_U P$ costs $C/\sqrt V$ by exponential locality also at the new Wilson field. The bound for $PEQ$ is obtained using the adjoint contour. Finally $\|D_h^{-1}QE Q\|_1\le Ch$ by the same finite marked-column estimates. This gives an invertible hard block with determinant square root at least $c p_h$ and a Schur correction through the hard block of norm at most $Ch^2/V$.

Choose $c'$ small and $N$ large. Using the $c_0h/(8V)$ initial low norm, the four singular values of the true low Schur matrix are at least $c_0h/(2V)$. The genuine vacuum on these neutral fillings thus obeys
$$
 p_0(U)\ge c\,p_h h^2/V^2 = c\,p_h/(\beta N^8).                       \tag{4}
$$
Dividing (3) by (4) costs at most $C\beta$ before the gauge and Haar factors. The neutral product ball has measure at least $(c h)^{3M_0}$ and its Wilson variation costs $C\sqrt{\beta M_0\eta}+CM_0$ in the logarithm. Every charged filling costs at least $\beta(9\pi^2/5-2\eta)$ in Wilson action relative to $U_0$. Integration over the original exterior and the $C_{M_0}N^4$ choices of located mask therefore proves (1) by [the conditional gauge comparison](charged_fillings_soft_neutral_reference.md). There is no division by the vacuum at the reference itself.

### Exteriors realized by the non-Abelian thermal resonance

Take the [exact constant one-quartet seed](constant_holonomy_quartet_shift.md). Its four plane-wave columns have site norm at most $C/\sqrt V$; its [one-link temporal derivative](tuned_quartet_sparse_link_response.md) has least singular value at least $c/V$ in raw units. The cubic bound for its reduced hard inverse follows from its Fourier symbol. On annuli of radius $u\ge K/N$ the singular value of the half overlap is at least $cu$, and its fixed-order symbol derivatives are bounded, by [the free corner and annular gap proof](quartet_response_entire_orbit_tube.md). Derivatives of its inverse of order $j$ after a smooth annular cutoff are at most $C_j u^{-1-j}$. Six integrations by parts and sampling the thermal grid bound the annular kernel by $C u^3(1+u d)^{-6}$ up to a fixed factor: the other images separated by multiples of $N$ sum geometrically in dyadic distance since $Nu\ge K$. Summing annuli gives $C(1+d)^{-3}$. The bounded number of sampled frequencies below $2K/N$ contributes at most $CN/V$ per site pair using the hard gap and the reduced inverse at the exact quartet. This proves the required full-space hard bound.

Use a fixed connected mask large enough to contain the [compact unit-charge insertion](local_charge_insertion.md) and a temporal link. Its reference energy is $o(\eta)$. The tuned links are within $C/N$ of identity on the fixed support and buffer. For large $N$ the same compact replacement produces strictly supported fields with index changed by four by the local Wilson trace and integrality argument. Choose uniform margins in the reference hypotheses. At each fixed sufficiently fine cutoff, strict inequalities, isolation and continuity give an open set of exteriors with qualifying neutral reference and an open set of charged fillings above them. This is a positive-Haar class. Its fraction of the full ensemble is unknown. Moreover at the exact exterior, every admitted filling of this fixed mask has $2N\sigma_4(D)\le C_{M_0}/N$ by the [sparse perturbation bound](tuned_quartet_sparse_link_response.md). No choice of a filling on that exterior can provide the fixed physical lower gap required of the old invertible references. Thus (3)–(4) establish a direct charged-to-vacuum comparison at an actual massless resonance. General exteriors remain to be estimated.

Signed by OpenAI Codex, coordinating investigator.
