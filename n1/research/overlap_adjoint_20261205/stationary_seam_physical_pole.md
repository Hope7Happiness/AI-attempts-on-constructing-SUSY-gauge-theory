# The physical quadratic pole of the two-pulse thermal seam

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Input main __fc8617e36b4fded50171ca4344f3a05209478a91__. Use the original smooth [stationary thermal quartet](stationary_thermal_quartet.md) on the unit torus. The spatial connections $A_1=f(x_4)T_3$, $A_2=g(x_4)T_3$ have successive disjoint supports. The two positive integrals are $u=\int_0^1 f(t)\,dt$ and $v=\int_0^1 g(t)\,dt$. Change every temporal seam link from $i\sigma_1$ to $\exp[i(\pi+\delta)T_1]$, retaining the thermal spin sign. For the least singular value $\sigma_N(\delta)$ of the **original** half overlap at $N=32b$,
$$
 \left|\frac{2N\sigma_N(\delta)}{\delta^2}
       -\frac{1+\cosh u\,\cosh v}{2\sinh u\,\sinh v}\right|
 \le C\big(|\delta|+N^{-1}\big),
 \qquad 0<|\delta|\le\delta_*,\quad N\ge N_* .                         \tag{1}
$$
The constants depend on the fixed smooth pulses. The first four complex singular values coincide and the fifth stays above $c/N$ throughout this interval. At $\delta=0$ the four values vanish exactly. There is no lower cutoff on the nonzero displacement in (1).

### From the boundary matrix to the continuum operator norm

Use the lower Weyl block in the interval frame of the stationary construction. At zero spatial momentum it acts as a temporal derivative minus the two specified spin-color pulse matrices. Its unforced evolution from $0$ to $t$ is denoted by $U(t)$; $U(t)$ is the identity on Cartan color and preserves the two-dimensional charged color complement. Write $R_\delta$ for the color rotation in the boundary condition $\psi(1)+R_\delta\psi(0)=0$. For a forcing $F$ in temporal $L^2$, variation of constants gives
$$
 \psi(t)=U(t)\left[\psi(0)+\int_0^t U(s)^{-1}F(s)\,ds\right],\qquad
 [U(1)+R_\delta]\psi(0)=-U(1)\int_0^1 U(s)^{-1}F(s)\,ds .
$$
All propagators and their inverses on the unit interval are bounded for these fixed pulses. Put $c=\cosh u\cosh v$, $d=\sinh u\sinh v$ and $a=(1+c)/(2d)>0$. In the [exact charged-color elimination](stationary_thermal_quartet.md) the charged block of $U(1)+R_\delta$ is invertible with uniformly bounded inverse near zero. Its two off-diagonal Cartan/charged blocks are bounded by $C|\delta|$. Its Cartan Schur block is
$$
 (1-\cos\delta)1+\sin^2\delta\,(K+1-\cos\delta)^{-1}
 =\delta^2 i a\sigma_3+O(\delta^4),\qquad
 \tfrac12 1+K^{-1}=i a\sigma_3 .
$$
Thus the full boundary inverse equals $\delta^{-2}(i a\sigma_3)^{-1}$ on the Cartan block, extended by zero, up to an operator-norm remainder at most $C/|\delta|$. In the forced solution the Cartan part of $U(1)\int U^{-1}F$ is just the integral of the Cartan part of $F$. Let $I$ embed a two-spin vector as a time-constant Cartan column; on an interval of length one it is an isometry with adjoint equal to that Cartan average. The inverse of the Weyl differential operator on the zero spatial sector is consequently
$$
 -\delta^{-2} I(i a\sigma_3)^{-1} I^*+O(|\delta|^{-1})
 \quad\text{in }L^2\to L^2 .
$$
The integral from $0$ to $t$ is bounded there by Cauchy–Schwarz. The coupled charged terms with exactly one boundary mixing cost $C/|\delta|$. With the other Weyl block given by minus the adjoint, both least singular values agree. At nonzero spatial momentum the free operator with this unitary temporal seam has singular floor $|\boldsymbol p|\ge2\pi$ by the spatial-temporal Clifford anticommutation. The two disjoint bounded pulses lower it by at most one. Inverting the preceding norm therefore gives the least *continuum Dirac* singular value $a\delta^2+O(|\delta|^3)$. This identifies the coefficient in the physical norm; eliminating boundary data alone does not fix that norm.

### Uniform comparison even below the discretization scale

Smear the change of seam through a gauge frame $\exp[\pm i\delta\vartheta(t)T_1]$ on the interval, where $\vartheta$ is zero up to the end of both pulses, rises smoothly to one in their absence and is constant near the temporal ends. Choose the sign returning the endpoint transition to $i\sigma_1$. In this fixed bundle the continuum family is $\mathcal D(\delta)=\mathcal D(0)+\delta B$ with $B$ the bounded smooth temporal Clifford multiplication by $\pm i\vartheta'(t)\operatorname{ad}_{T_1}$. Its genuine lattice holonomies are site-gauge equivalent to those with all the displacement on the seam. The only changed elementary transports are temporal, with displacement phases $\pm\delta[\vartheta(t+1/N)-\vartheta(t)]T_1$; the transition itself is fixed. The spatial pulse transports are unchanged.

Let $A_N(\delta)=2ND_N(\delta)$. The $j$th derivatives of these elementary transports and their inverses have norm at most $C_j N^{-j}$, $1\le j\le3$. Inserting the differentiated Wilson stencil in the fixed gapped sign contour, including ordered products of insertions, gives $\|A_N^{(j)}\|\le C_j N^{1-j}$ on a fixed real interval. At zero let $P_N$ project onto the four exact normalized constant Cartan modes and $Q_N=1-P_N$. They reduce $A_N(0)$ and the hard compression on $Q_N$ has inverse norm bounded by a constant, by [smooth singular convergence](smooth_thermal_singular_values.md) and the positive continuum fifth gap. On a smaller interval $\|A_N(\delta)-A_N(0)\|\le C|\delta|$ preserves hard invertibility. The fixed-$P_N$ Schur matrix $S_N$, obtained by eliminating $Q_N$, has uniformly bounded third derivative by that inverse bound and the derivative estimates. The off-diagonal blocks of $A_N$ in this splitting are bounded by $C|\delta|$.

The same construction in the continuum uses the projection $P$ onto the constant Cartan kernel, $Q=1-P$, and a bounded complementary inverse on $L^2$, mapping to the first-order operator domain. Compressing the bounded perturbation $B$ gives $PBP=0$, by the color matrix element between Cartan vectors. On the lattice $P_N A_N'(0)P_N=0$ exactly by the [stationary sign derivative](stationary_thermal_quartet.md) on every real link direction. At the center both Schur matrices and their first derivatives thus vanish. Their quadratic coefficients are
$$
 \tfrac12 S_N''(0)
 =\tfrac12P_N A_N''(0)P_N
    -P_N A_N'(0)Q_N[Q_NA_N(0)Q_N]^{-1}Q_N A_N'(0)P_N,\qquad
 \tfrac12 S''(0)=-PBQ[Q\mathcal D(0)Q]^{-1}QBP .                    \tag{2}
$$
Hard inverses here and below act only on their indicated complements.

For completeness the two four-dimensional matrices in (2) differ by at most $C/N$ in the same sampled orthonormal Cartan frames. Let $J_N\phi$ be the lattice sample $N^{-2}\phi$ of a fixed smooth section. The original [consistency on smooth tests, (2)](smooth_thermal_singular_values.md) yields
$$
 A_N(0)J_N\phi=J_N\mathcal D(0)\phi+O_\phi(N^{-1}),\qquad
 A_N'(0)J_N\phi=J_N B\phi+O_\phi(N^{-1}) .
$$
For the second equality apply the first consistency statement to both $0$ and a fixed sufficiently small nonzero parameter, divide their difference by that parameter, and use $\|A_N''\|\le C/N$ and the affine dependence of the continuum operator. For a constant Cartan column $v_0$, let $\phi=[Q\mathcal D(0)Q]^{-1}Q Bv_0$ on $Q$. It is smooth by elliptic regularity of the smooth connection (equivalently solve the smooth inhomogeneous zero-spatial-momentum ordinary differential equation on the hard complement). Its projected sample $Q_NJ_N\phi$ differs from $J_N\phi$ by $O(N^{-1})$, by cell quadrature for the four orthogonality conditions. Since the hard projection reduces $A_N(0)$, applying that hard operator to $Q_NJ_N\phi$ gives $Q_N A_N'(0)J_Nv_0+O(N^{-1})$. Its uniformly bounded inverse shows that $Q_NJ_N\phi$ can replace the hard-inverse column in (2) with $O(N^{-1})$ error. Apply the derivative consistency also to this fixed $\phi$ and compress onto the sampled Cartan vectors, using their exact normalizations and smooth quadrature. The first term of (2) costs $C/N$. This proves the claimed matrix comparison.

Both block eliminations factor the full operator into two triangular factors around the direct sum of the Schur and hard operators. The triangular factors and their inverses have norms at most $1+C|\delta|$, because their off-diagonal blocks contain one cross coupling and the bounded hard inverse. In the continuum the right triangular correction maps the low space into the hard operator domain and preserves that domain; the comparison of $L^2$ singular norms holds with this same factor. The hard singular floor is fixed and the Schur norms are bounded by $C\delta^2$. By the two-sided singular-value comparison, the continuum least singular coefficient computed above is precisely $s_{\min}(S''(0)/2)=a$. Taylor expansion of $S_N$, its uniform third derivative and (2) then give
$$
 \big|s_{\min}(S_N(\delta))/\delta^2-a\big|
 \le C\big(|\delta|+N^{-1}\big).
$$
Restoring the lattice triangular factors proves (1). The four small slots stay isolated by singular-value perturbation. Their projection is the symmetric low spectral projection of $2N\,\mathrm{chir}\,D_N$, with one quaternionic line per chirality by continuity. On them $D_N(1-D_N)^{-1}$ is skew-adjoint and chirality reversing, hence has a single off-diagonal quaternion and its negative adjoint. All four small overlap singular values agree exactly.

### Detection and the Haar subgroup fiber

The fixed-gap Riesz projection onto these four slots differs from $P_N$ by at most $C|\delta|$ by the scaled Hermitian contour in the smeared frame. On the original seed the true terminal coisometry $Q_b$ is isometric on $P_N$. Every physical tree path uses at most $4b$ links. Telescoping its transports in the smeared family, followed by disjoint-cell Cauchy–Schwarz, gives $\|Q_b(\delta)-Q_b(0)\|\le C b|\delta|/N$. By gauge covariance the two true chiral physical readings in the original seam family therefore lie in $[1-C|\delta|,1]$. Its hard overlap inverse has norm at most $CN$. The [two-sided physical quartet determinant](neutral_quartet_terminal_visibility.md), equation (4), applies with the original strength $x_b=2/(b+1)$. After fixing a sufficiently small $\delta_*>0$, for $0<|\delta|\le\delta_*$ it gives
$$
 c_1|\delta|^{-4}\le T_b(\delta)/p_0(\delta)\le C_1|\delta|^{-4},\qquad
 c_2\frac{\delta^4}{N^2}\le \frac{p_0(\delta)}{p_h(\delta)}
 \le C_2\frac{\delta^4}{N^2},\qquad
 \frac{c_3}{N^2}\le\frac{T_b(\delta)}{p_h(\delta)}\le\frac{C_3}{N^2}.   \tag{3}
$$
Here $p_h$ is the positive product of square roots of the complementary singular values and $p_0=p_h\sigma_N^2$. The bounds are uniform in $N$. The last two extend by continuity to zero; the physical top at the exact zero is strictly positive.

To specify the one-dimensional gauge law, choose one crossing link as pivot $U_*$ and replace the other crossing links by their products $U_e U_*^{-1}$. Haar disintegration first integrates these relatives and the independent pivot, then resolves $U_*$ into its right subgroup coordinate in $\{\exp(i tT_1)\}$ and its coset. Fix all relatives to identity, the pivot coset to that of $i\sigma_1$, and all noncrossing links to the two-pulse values. The remaining local Haar coordinate is $d\delta/(4\pi)$ in the fundamental group. All Wilson and collar factors are constant in $\delta$ on this fiber for sufficiently large $N$: each mixed face crossing the seam has identity spatial links at both ends and the same seam transport on both temporal edges; the other faces are unchanged. Their product is positive. Let $d\nu$ denote this gauge-weighted subgroup measure and restrict to $|\delta|<\delta_*$. At each fixed sufficiently large $N$, $p_h$ is continuous and strictly positive on the closed interval. Hence for every $p\ge0$
$$
 \int_{0<|\delta|<\delta_*}
      p_0(\delta)\left[\frac{T_b(\delta)}{p_0(\delta)}\right]^p d\nu
 <\infty\quad\Longleftrightarrow\quad p<\frac54 .
$$
Indeed the integrand with respect to $d\delta$ is bounded above and below by positive cutoff-dependent constants times $|\delta|^{4-4p}$. The endpoint $p=5/4$ diverges logarithmically; equivalently the source-weighted moment of $(T_b/p_0)^p$ has endpoint $p=1/4$. Dividing by the strictly positive finite vacuum mass of this interval preserves the endpoints. The fiber fixes all relative seam links and every noncrossing link, and its base values have zero measure in full product Haar. The conditional moment threshold does not give a moment threshold for the unrestricted four-dimensional gauge integral.

Signed by OpenAI Codex, independent calculation, source review.
