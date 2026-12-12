# The finite-spacing shift of the transverse non-Abelian thermal quartet

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input main __711338ace6871c9688902a2d48390da301a02b10__. In the [constant non-Abelian thermal connection](nonabelian_constant_quartet_seed.md) keep the two spatial gauge potentials fixed and tune only the temporal holonomy coefficient. For every sufficiently fine lattice there is a unique nearby value giving an exact quartet. Its first displacement from the continuum value is positive and computable.

Write $e=1/N$ for the fine spacing, $a=\pi/16$ for the fixed spatial coefficient, $c=\sqrt2 a/\pi$, and $t_*=\pi(1+c^2)$ for the continuum temporal coefficient. In the original gauge potentials $A_1=-aT_1$, $A_2=-aT_2$, $A_3=0$, $A_4=tT_3$, take each link to be the true exponential transport, including the thermal sign across the time period. The critical coefficient satisfies
$$
 t_N=t_*+\frac{\pi^3c^2(1-c^2+c^4)}{6N^2}+O(N^{-4}).                \tag{1}
$$
Specifically the absolute remainder is bounded by a constant times $N^{-4}$ for all sufficiently large $N$. This is a finite-cutoff tuning of a gauge background at sea mass zero.

### Reduction of the actual Wilson polar matrix

In the fine Fourier sector of zero spatial momentum and time frequency $+\pi$, use the two spin-color states $|\uparrow,-1\rangle$, $|\downarrow,0\rangle$ in each chirality in the seed's spherical phases. This gives a four-complex-dimensional invariant subspace of the Wilson numerator $A=H_0$. In fact the exact directional shift is the exponential of the corresponding constant covariant momentum times $ie$. The spin-one color generators $J_i$ satisfy $J_i^3=J_i$. Thus the spatial off-diagonal Weyl term is proportional to $\sigma_1J_1+\sigma_2J_2$, and the scalar spatial Wilson term is proportional to $J_1^2+J_2^2=2-J_3^2$. The time terms are functions of $\pi+tJ_3$. All preserve the indicated total third-spin weight. The orthogonal complement is invariant as well, so the polar factor on this subspace is its ordinary four-by-four polar matrix.

The scalar Wilson term is real diagonal in these states. The lower Weyl block of the anti-Hermitian hopping part, in the two-state order above, is
$$
 \begin{pmatrix}
 i\sin[e(\pi-t)]&\sqrt2\sin(ea)\\
 \sqrt2\sin(ea)&i\sin(e\pi)
 \end{pmatrix}.                                                       \tag{2}
$$
The upper block is minus its adjoint. In the negative chiral rows use the basis transformation $\operatorname{diag}(i,1)$ and in the positive columns $\operatorname{diag}(1,i)$, applying the corresponding changes to all rows and columns. The two hopping blocks and the diagonal term are then real for real $t,e$. This reality persists under polar decomposition, the Cayley transform and restriction to one Weyl block.

With $U=A(A^\dagger A)^{-1/2}$ the actual half overlap is $(1+U)/2$. On this four-dimensional block $A(0,t)=-1$. Hence the inverse square root and $(1-U)^{-1}$ are real analytic near $(e,t)=(0,t_*)$ in these real parameters. The physical Cayley matrix $2(1+U)(1-U)^{-1}/e$ extends analytically through $e=0$. Reversing $e$ sends $A$ to its adjoint term by term and therefore $U$ to $U^\dagger$. The Cayley matrix before division by $e$ is skew Hermitian and changes sign under this reversal. The rescaled matrix is even and real analytic in $e$, also in $e^2$ near zero. Its lower Weyl block has a real determinant in the changed frames; the determinant's constant basis factor is immaterial for its zero.

The same frame gives an elementary real equation for the critical coefficient at finite $N$. Write $r_e=1-\cos(ea)$ and form the complex symmetric matrix
$$
 Z=\operatorname{diag}\big(r_e-\cos[e(\pi-t)],\,2r_e-\cos(e\pi)\big)
 +i\begin{pmatrix}
 \sin[e(\pi-t)]&\sqrt2\sin(ea)\\
 \sqrt2\sin(ea)&-\sin(e\pi)
 \end{pmatrix}.
$$
The real four-by-four Wilson numerator is the realification of $Z$: its two real diagonal blocks are $\operatorname{Re}Z$ and the lower and upper off-diagonal blocks are $\operatorname{Im}Z,-\operatorname{Im}Z$. Hence the overlap has a zero in this Fourier block exactly when the unitary polar factor of $Z$ has eigenvalue $-1$. With $s=(\operatorname{tr}Z^\dagger Z+2|\det Z|)^{1/2}$, the polar factor is $(Z+|\det Z|Z^{-*})/s$: on the two positive singular values the numerator replaces each by their sum. Its determinant is $\det Z/|\det Z|$. Consequently $\det(1+\operatorname{polar}Z)=0$ is the real equation
$$
 s+\operatorname{Re}\operatorname{tr}Z+
 \frac{\operatorname{Im}\det Z}{|\det Z|+\operatorname{Re}\det Z}
 \operatorname{Im}\operatorname{tr}Z=0.                              \tag{2a}
$$
Indeed $\operatorname{tr}(Z^{-*})=\overline{\operatorname{tr} Z}/\overline{\det Z}$ in dimension two. Multiplying the unitary determinant equation by the inverse square root of $\det Z/|\det Z|$ makes it real; division by the cosine of half that phase gives (2a). Its denominator is positive near $e=0$ since $Z=-1$ there.

### Displacement of the zero

In the original chiral frames expand $A=-1+eK+e^2L+e^3M+O(e^4)$. Here $K$ is the continuum Dirac matrix on this block; $K,M$ are skew Hermitian and the quadratic Wilson coefficient $L$ is Hermitian. Direct multiplication gives
$$
 A^\dagger A=1-e^2(2L+K^2)+e^3(LK-KL)+O(e^4).
$$
Taylor expansion of the inverse square root at the identity and multiplication in the indicated order yield
$$
 \begin{aligned}
 U &=-1+eK-\tfrac12e^2K^2+
 e^3[M+(KL+LK)/2+K^3/2]+O(e^4),\\
 \frac2e(1+U)(1-U)^{-1}
 &=K+e^2[M+(KL+LK)/2+K^3/4]+O(e^4).
 \end{aligned}                                                       \tag{3}
$$
The second remainder follows from evenness. At $t=t_*$ the right positive-chirality null column of $K$ has coordinates $v=(1,ic)^T$ and its left negative-chirality null column is $u=(1,-ic)^T$. In their matrix element all the terms containing $K$ in the quadratic correction vanish because $Kv=0$ and $u^\dagger K=0$, with the columns embedded in their respective chiralities. Expanding (2) gives the lower block of $M$,
$$
 -\frac16\begin{pmatrix}
 i(\pi-t)^3&\sqrt2 a^3\\
 \sqrt2 a^3&i\pi^3
 \end{pmatrix}.
$$
Consequently
$$
 u^\dagger(\partial_t K)_{-+}v=-i,\qquad
 u^\dagger M_{-+}v=\frac{i\pi^3}{6}c^2(1-c^2+c^4).
$$
At the simple rank-one continuum block the derivative of its determinant in any direction is a fixed nonzero scalar times the matrix element between these two null columns: the adjugate is a nonzero multiple of $vu^\dagger$. The real analytic implicit function theorem for the lower Weyl determinant gives a unique real $t$ near $t_*$ depending analytically on $e^2$. Dividing its two derivatives proves (1). The coefficient in (1) is positive since $1-c^2+c^4=(c^2-1/2)^2+3/4$.

For this fixed $a$ the next coefficient is rational in units of $\pi$. Put $z=\pi/N$ and substitute $t/\pi=129/128+A_2 z^2+A_4 z^4$ into (2a) multiplied by $|\det Z|+\operatorname{Re}\det Z$. The coefficient of $z^4$ is $5419/2097152-2A_2$. At its root the coefficient of $z^6$ is $-187898035/274877906944-2A_4$. These coefficients follow by expanding sine and cosine through degree six. For each positive square root in (2a), if its argument has coefficients $p_j$ and its root has coefficients $b_j$, use $b_0=\sqrt{p_0}$ and $2b_0b_j=p_j-\sum_{1\le i<j} b_i b_{j-i}$ over Taylor degrees. The linked exact replay implements this recursion on both square roots. Even analyticity and the uniqueness just proved give
$$
 \frac{t_N}{\pi}=\frac{129}{128}
 +\frac{5419}{4194304}\left(\frac{\pi}{N}\right)^2
 -\frac{187898035}{549755813888}\left(\frac{\pi}{N}\right)^4
 +O(N^{-6}).                                                         \tag{4}
$$

At $p_4=-\pi$ the original antiunitary supplies the partner. The [smooth physical singular-value convergence](smooth_thermal_singular_values.md) gives a fifth scaled singular value tending to $\pi/128$ at the continuum seed. Changing $t$ to $t_N$ moves the entire scaled overlap by at most $C|t_N-t_*|$ by the original Wilson gap and uniform norm bound for the temporal stencil derivative. Thus the four exhibited fine null vectors exhaust the kernel. The [four-direction transfer theorem](smooth_transverse_quartet_transfer.md) also gives nonsingular real gauge derivative and physical terminal detection at this sequence: in its smooth low frames the derivative in the four fixed directions differs from that at the untuned seed by $O(|t_N-t_*|)$ by its uniform mixed-derivative estimate, which applies when the constant temporal variation is included as an additional parameter. It follows that (3) and (4) of the [original-gauge small-ball calculation](quartet_gauge_variation.md) hold in full-dimensional charts about these actual links. The running-measure normalization of their union still requires a separate estimate.

[Exact coefficient replay](check_quartet_gauge_variation.py)

Signed by OpenAI Codex.
