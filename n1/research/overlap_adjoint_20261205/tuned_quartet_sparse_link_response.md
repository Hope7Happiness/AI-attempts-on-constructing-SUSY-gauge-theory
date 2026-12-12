# Sharp one-link splitting and finite deformations of the tuned thermal quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Li Botao, operator. OpenAI Codex, calculation. Input main __711338ace6871c9688902a2d48390da301a02b10__. Let $U^\circ$ be the [constant tuned non-Abelian field](constant_holonomy_quartet_shift.md) on $V=N^4$ sites. Its massless overlap $D$ has a four-complex-dimensional kernel, with chiral quaternionic lines in the two thermal Fourier sectors at zero spatial momentum and temporal frequency $\pm\pi$. Write $P$ for its kernel projection and $Q=1-P$. The fifth singular value is bounded below by $g/N$ for some $g>0$ independent of $N$.

### The one-link derivative and its sharp exponent

Let $\partial_{e,X}D$ be the derivative upon multiplying one positive fine link $e$ on the left by $\exp(ixX)$, at $x=0$, where $X$ is a Hermitian fundamental generator. Use the seed metric $2\operatorname{tr}(X^2)=1$. The intrinsic quartet response at its exact zero is the norm of the negative-from-positive block of $P(2N\partial_{e,X}D)P$ by the [chiral derivative formula](quartet_gauge_variation.md). In the convention $\exp(ixX/N)$ of [the weighted response](weighted_local_quartet_response.md), denote the maximum over these generators by $a_e$. Then
$$
 a_e\le C/V\quad\text{for every link},\qquad
 Va_e\ge \frac{128}{129}-C/N^2\quad\text{for every temporal link}.       \tag{1}
$$
These estimates are gauge invariant when the directions are transported with their links.

For the proof take a fixed contour enclosing only the positive Wilson spectrum on the original admitted fields. Its resolvent norm and its length are bounded independently of the lattice by the uniform Wilson gap and upper bound. Write $R=(\zeta-H)^{-1}$ on that contour for the seed. The thermal shift basis diagonalizes every translation-invariant Wilson stencil in momentum; the antiperiodic seam enters the allowed frequencies. An arbitrary unit vector of $P$ is supported on two momenta. At each site the norm of that vector, or of $R$ or its adjoint applied to it, is at most $C/\sqrt V$. The bound also holds with chirality inserted, since chirality preserves the seed kernel and momenta. The derivative of the Wilson stencil for a single generator acts only between the two endpoints of that link, with operator norm at most $C$. In the contour derivative of the positive Wilson projector, put the two resolvents on the external kernel vectors. Each link matrix element of the overlap derivative then costs at most $C/V$. The half overlap is $(1-\mathrm{chir})/2+\mathrm{chir}\,\mathbf1_{(0,\infty)}(H)$, so there is no additional normalization in its projector variation. Multiplication by $2N$, then by $1/N$ for the scaled link convention, gives the upper estimate in (1).

For the lower estimate take $T_3=\sigma_3/2$ at each temporal link in the seed frame. Let $v_N,u_N$ be normalized positive and negative null columns at the single momentum $+\pi$. Translation of any marked temporal link to any other changes each external wave by the same phase and preserves the stencil and the charge-spin matrices. Their diagonal matrix element is consequently identical at all $V$ temporal links, including the seam. The actual temporal holonomy coefficient $t$ multiplies all these links with tangent $T_3/N$. Hence at the tuned $t=t_N$ and at each temporal link,
$$
 \langle u_N,2N\partial_{e,T_3}D\,v_N\rangle
 =\frac{N}{V}\langle u_N,2N\partial_tD\,v_N\rangle .                 \tag{2}
$$
The scaled Cayley and scaled overlap have the same compressed derivative at their common zero: the factors $(1-D)^{-1}$ give identity on both null vectors in their finite Fourier block. In [the analytic two-state block](constant_holonomy_quartet_shift.md) the scaled Cayley matrix and the tuned $t_N$ are real analytic in $N^{-2}$ near zero spacing. Its right and left null lines have analytic normalized representatives there by projection onto the simple null singular subspaces and normalization. Choose their phases to agree at zero spacing with $v=(1,ic)^T/\sqrt{1+c^2}$ and $u=(1,-ic)^T/\sqrt{1+c^2}$, where $c^2=1/128$. Then
$$
 \langle u_N,2N\partial_tD\,v_N\rangle=-\frac{i}{1+c^2}+O(N^{-2}).
$$
This proves (1) using the absolute value of this one complex entry. It follows in particular that $\sum_{e\ {\rm positive\ links}}a_e^6$ is bounded above and below by positive constants times $V^{-5}$ at the tuned field. An arbitrary site gauge change conjugates the kernel, the Wilson resolvents and the generator at the input link endpoint. It preserves both the upper bound and the lower-bound direction.

### A finite deformation with unrestricted support

Compare any admitted target to the seed in the same gauge, and write $d_e=\|U_e-U_e^\circ\|$ for the fundamental positive link chords. Set $\|d\|_1=\sum_{e\ {\rm links}}d_e$ and $\|d\|_2^2=\sum_{e\ {\rm links}}d_e^2$. The fourth singular value of its full overlap $D'$ satisfies
$$
 2N\sigma_4(D')\le C\,\frac{N}{\sqrt V}\,\|d\|_2
 \le \frac{C\sqrt{2\|d\|_1}}{N}.                                    \tag{3}
$$
For a proof write $\Delta H$ for the changed Hermitian Wilson kernel minus the seed kernel. Both forward and backward adjoint hops change by at most $C d_e$, since the adjoint action of two fundamental unitaries differs by at most twice their chord. Summing the fixed directional stencils and translating endpoint norms gives
$$
 \|\Delta H w\|_2\le C\|d\|_2\max_x\|w(x)\|,\qquad
 |\langle f,\Delta H w\rangle|\le C\|d\|_1\max_x\|f(x)\|\max_x\|w(x)\| .
$$
For $R'=(\zeta-H-\Delta H)^{-1}$ the identity $R'-R=R'\Delta H R$ and the uniform contour bound give $\|(D'-D)P\|\le C\|d\|_2/\sqrt V$. Min–max on all four seed kernel coordinates proves (3) using $d_e\le2$. No invertibility of the target Dirac matrix or chosen interpolation is required. A change of both fields by the same site frames leaves the chords invariant; one can use any gauge representative of the seed in (3). If the total fine-link travel on a fixed parameter interval is bounded independently of $N$, the final chord sum is at most that bound. Opening a prescribed positive scaled gap from this seed requires $\|d\|_1\ge cN^2$, in every choice of relative gauge. This is a necessary condition.

### Nonlinear sharp bound for small chord square sum

There is a fixed $\delta_*>0$ such that every admitted target with $\|d\|_2\le\delta_*$ satisfies the stronger bound
$$
 2N\sigma_4(D')\le C\,\frac{N}{V}\,\|d\|_1.                          \tag{4}
$$
Thus if the generators are inserted with physical size $1/N$ and the sum of their magnitudes or total travels is bounded by $B$, the right side is at most $CB/V$ on every such fixed interval for sufficiently large $N$.

To prove it let $D_h^{-1}$ be the inverse on $Q$, extended by zero on $P$. In the constant seed frame,
$$
 \|R D_h^{-1}\|_{2\to\infty}
 +\|R^\dagger\mathrm{chir}\,(D_h^{-1})^\dagger\|_{2\to\infty}\le C .  \tag{5}
$$
Here the output is the maximum of the Hilbert norms of the site spin-color vectors. For a translation-invariant operator the squared Hilbert–Schmidt norm of its rows at each site is its total squared Hilbert–Schmidt norm divided by $V$, by translation of the sites with the thermal seam phases. Both operators in (5) are translation invariant in this sense. The Wilson resolvent is uniformly bounded. To bound $\|D_h^{-1}\|_{\rm HS}^2/V$, compare the seed with the free thermal field: its links are within $C/N$ of the identity and the fixed Wilson contour gives operator distance at most $C_0/N$ between overlaps. The [free thermal count and second inverse sum](quadratic_pfaffian_comparison.md) bound the number of free singular values below $2C_0/N$ by a constant and the sum of all their inverse squares by $CV$. At the finitely many small hard indices use the seed gap $g/N$. Above the cutoff the ordered seed singular values are at least half their free counterparts. This proves (5).

Write $E=D'-D$. By $R'-R=R'\Delta H R$ and (5), $\|E D_h^{-1}\|\le C\|d\|_2$. The adjoint bound $\|D_h^{-1}E\|\le C\|d\|_2$ follows by chirality Hermiticity and commutation of $Q$ with chirality. Choose $\delta_*$ with $C\delta_*<1/2$. The target hard block $Q D'Q$ is invertible on $Q$ by either preconditioned Neumann series. Furthermore
$$
 \|P E P\|\le C\|d\|_1/V,\qquad
 \|(Q D'Q)^{-1} Q E P\|\le C\|d\|_1/\sqrt V,\qquad
 \|P E Q\|\le C\|d\|_2/\sqrt V .                                    \tag{6}
$$
For the first two, use the other resolvent identity $R'-R=R\Delta H R'$. The seed bound on $RP$, followed by $R'P=RP+R'\Delta H RP$, gives $\|R'P\|_{2\to\infty}\le C(1+\|d\|_2)/\sqrt V$. In the bilinear stencil bound use this on the right. On the left use the seed site bound on $R^\dagger\mathrm{chir}\,P$ for the first inequality and (5) for $\|D_h^{-1}E P\|$. Multiplication by $(1+D_h^{-1}Q E Q)^{-1}$ on $Q$ yields the middle inequality. The final bound in (6) is the adjoint of the residual estimate used in (3), with chirality.

For $v\in P$, subtract $(Q D'Q)^{-1}Q E P v$ from $v$. The corrected vector has norm at least $\|v\|$ and gives zero hard output. Its low output is the Schur complement applied to $v$. Equation (6) bounds it by $C(1+\|d\|_2)\|d\|_1\|v\|/V$. These trial vectors form a four-dimensional space. Singular-value min–max proves (4).

### Matching finite displacement on each temporal link

On a single temporal link use $\exp(ixT_3)U_e^\circ$. There are $x_0>0$ and positive constants independent of $N$ such that for all sufficiently large $N$ and $|x|\le x_0$,
$$
 c_1\,\frac{N|x|}{V}\le 2N\sigma_1(D')
 \le 2N\sigma_4(D')\le C_1\,\frac{N|x|}{V}.                        \tag{7}
$$
Choose $x_0$ small enough for (4) and the original strictly positive collars, which hold uniformly for these one-link perturbations. At the exact seed the differentiated overlap circle gives $P(\partial_{e,T_3}D+\partial_{e,T_3}D^\dagger)P=0$. Chirality Hermiticity then makes this compression chiral odd. Its two off-diagonal blocks are a quaternionic line map and minus its adjoint, so all four complex singular values equal the norm of that line map. By (2) they are bounded below by $c_2/V$ for the **unscaled** compressed Dirac derivative.

For this link change $\Delta H=x\,\partial_{e,T_3} H+O(x^2)$ with the remainder supported on exactly the same two endpoint spaces. The second resolvent expansion gives $R'-R=R\Delta H R+R\Delta H R'\Delta H R$. Between two seed kernel vectors the first term differs from the derivative times $x$ by at most $C x^2/V$, by their two site bounds. The last term has the same bound since $\|\Delta H RP\|+\|\Delta H R^\dagger\mathrm{chir}\,P\|\le C|x|/\sqrt V$ and $R'$ is bounded. Thus $P E P=x P(\partial_{e,T_3}D)P+O(x^2/V)$ in operator norm. The low Schur product through the hard inverse in (6) costs at most $C x^2/V$. Its resulting least singular value is at least $c_2|x|/V-Cx^2/V$. The hard inverse norm is at most $CN$ by the preconditioning already proved. In the block factorization of $D'$ into the Schur and hard diagonal blocks and two unit triangular factors, the lower and upper off-diagonal factors have norms at most $C|x|/\sqrt V$ by (6) and its chirality adjoint. Their inverses have the same bounds on the off-diagonal blocks. Shrinking $x_0$ proves the lower bound in (7); (4) gives its upper bound. At the scaled link displacement $x/N$ this yields the corresponding $|x|/V$ scale. All statements concern genuine deformations of the existing links about the tuned field. They place no lower estimate on its unrestricted vacuum probability.

Signed by OpenAI Codex, investigator __phase_review__.
