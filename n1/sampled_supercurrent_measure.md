# Convergence of the Majorana weight and the separated current through accidental kernels

On the periodic physical four-torus of side $\ell$, let $A$ vary over a compact smooth family of connections on a fixed charge-zero $SU(2)$ bundle. Precisely, take a smooth family with parameters in a compact subset of its parameter domain, so all the spatial derivatives used in smooth sampling have uniform bounds. Sample its fundamental parallel transports at spacing $a=\ell/N$ and pull Craig's reconstructed connection $A_a$ back by the sampling isometry. Use a common physical proper-time subtraction at $\ell^2$. Write $\mathcal W_{\ell^2}(\not D_A)$ for the resulting positive adjoint Majorana weight. For real separated smooth profiles $f,h$, write $\mathcal T_{\ell^2}(A;f,h)$ for this weight times the bare normalized spin trace of the curvature force paired with its Clifford-contracted spectator, extended through zero modes by Witten's insertion prescription. Then, uniformly on the family, for all sufficiently large $N$,

$$
\begin{aligned}
&\left|\mathcal W_{\ell^2}(\not D_{A_a})-\mathcal W_{\ell^2}(\not D_A)\right|\\
&\quad+\left|\mathcal T_{\ell^2}(A_a;f,h)-\mathcal T_{\ell^2}(A;f,h)\right|
\le C_{\ell,f,h,\mathrm{family}}(a/\ell)^2[1+\log(\ell/a)] .
\end{aligned}
$$

The kernel dimension may jump anywhere in the parameter set. The same bound holds on each external spin matrix element before taking the trace. The theorem is a fixed-background estimate for the two integrands. Its constant depends on the family. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Heat normalization and smooth sampling](smooth_gluino_force.md) · [Source and color factors](temporal_supercurrent.md)

## 1. A fixed smooth lift near each member of the family

At a reference connection let $P$ be orthogonal projection in physical spin-color $L^2$ onto the full kernel of its Dirac operator, and $Q=1-P$. Elliptic regularity gives $P$ a smooth finite-rank kernel. It preserves chirality and the quaternionic charge structure. Choose fixed $\kappa>0$. Near this reference both $Q\not D_AQ$ on $Q$ and $M=\not D_A+\kappa P$ are invertible, since they are so at the center and the change of physical potential is a small bounded perturbation. The same holds for $A_a$, whose physical potential differs from $A$ by at most $Ca^2$ in supremum norm. One may use finitely many such neighborhoods with closures inside the gap margins. All constants below are taken on this finite cover. [First-order Dirac sampling, §1](smooth_gauge_force.md)

Let $G_Q$ be the complementary inverse extended by zero on $P$, $E=P-G_Q\not D_A P$ the lift, and $S=P\not D_A P-P\not D_A G_Q\not D_A P$ the finite Schur matrix on $P$. Write $T$ for its lower-left block in the ordered chiral splitting, so its upper-right block is $-T^\dagger$. The two chiral dimensions on $P$ are equal by index zero. In symplectic orthonormal bases on each chiral part, $\det_{\mathbb C}T$ is real and nonnegative. For invertible $T$, its unitary polar factor commutes with charge conjugation and has determinant one by quaternionic eigenvalue pairing. Continuity gives the claim for singular $T$. The exact relative heat identity gives, including at zeros,

$$
\mathcal W_{\ell^2}(\not D_A)
=\frac{\mathcal W_{\ell^2}(M)}{\sqrt{\det_{\mathbb C}(S+\kappa P)}}\det_{\mathbb C}T .
$$

Indeed the off-diagonal blocks of the full operator are unchanged by $\kappa P$. Along the scalar lift the finite-rank logarithmic derivative integrates to the square root of the modulus of the relative determinant of $S$ and $S+\kappa P$. Anti-Hermiticity and chirality pair the eigenvalues of $S$, making the shifted determinant strictly positive. The unshifted square root is $\det_{\mathbb C}T$. At an empty kernel use the empty determinant one and omit products on that subspace. [Heat variation and Schur identity](gluino_kernel_tails.md#5-pfaffian-haar-density-and-signed-integration)

For two spinor tests $u,v$ use the same prefactor as in the last display and multiply it by

$$
(\det_{\mathbb C} T)\,u^\dagger G_Qv+
 (E^\dagger u)^\dagger
 \begin{pmatrix}0&\operatorname{adj}T\\-(\operatorname{adj}T)^\dagger&0\end{pmatrix}
 E^\dagger v .
$$

Here $\operatorname{adj}$ is the classical matrix adjugate. On the invertible set this is the exact weight times $u^\dagger\not D_A^{-1}v$, since $\not D_A^{-1}=G_Q+ES^{-1}E^\dagger$. A singular quaternionic square matrix loses at least two complex ranks, so its determinant and all its codimension-one minors vanish. This gives zero, the two-source coefficient at a kernel of at least four complex modes. Thus the formula applies even on a family entirely inside a singular stratum. The formula already uses the same oriented two-source amplitude as the bordered site Pfaffian. [Bordered source, §1](supercurrent_link_variation.md)

## 2. Bound on the lifted determinant

Put $J=\mathrm i\not D_A$ and use the subscript $a$ for the sampled operator in the same bundle. The short and intermediate heat estimates for the unshifted pair give

$$
\int_0^{\ell^2}
\left|\operatorname{Tr}(e^{-tJ_a^2}-e^{-tJ^2})-[a_4(A_a)-a_4(A)]\right|\frac{\mathrm dt}{t}
\le C(a/\ell)^2[1+\log(\ell/a)] .
$$

Here $a_4$ is the constant heat coefficient. The leading volume coefficients are equal and the $t^{-1}$ coefficients vanish. The small-time parametrix and the intermediate-time bounded-perturbation estimates in the cited proof use only smooth sampling up to physical time $\ell^2$. Its gap hypothesis enters at longer times. [Short and intermediate heat bounds, §§1–3](smooth_gluino_force.md)

Write $R=M^\dagger M-J^2=\kappa(P\not D_A-\not D_A P)+\kappa^2P$. It has finite trace norm bounded by $C$ and $\|R_a-R\|_1\le Ca^2$ since $P$ is fixed and $\|J_a-J\|\le Ca^2$. For $0\le\theta\le1$, $K_\theta=J^2+\theta R$ is a convex combination of two nonnegative squared operators. Duhamel's formula and cyclicity give

$$
\operatorname{Tr}(e^{-tM^\dagger M}-e^{-tJ^2})
=-t\int_0^1\operatorname{Tr}(R e^{-tK_\theta})\,\mathrm d\theta .
$$

In particular the smoothing lift leaves the local heat coefficients unchanged. For the sampled pair use $J_a^2-J^2=J_a(J_a-J)+(J_a-J)J$ in the quadratic-form sense. Since $J^2\le K_\theta+C$, one has $\|J e^{-vK_\theta}\|\le C(1+v^{-1/2})$ uniformly, and the same bound holds at $a$. In the semigroup difference integral put $J_a$ on the left heat factor and $J$ on the right. The integrated operator norm is at most $Ca^2(t+\sqrt t)$. The bounded term $\theta(R_a-R)$ costs at most $Ca^2 t$. The integral formula follows first on the common smooth core by differentiating the heat product and then by the integrability of both endpoint bounds. For $0<t\le\ell^2$ the difference of the two displayed trace corrections is at most $C_\ell a^2t$. Its proper-time integral costs $C_\ell a^2$.

For $t\ge\ell^2$ the two lifted operators have smallest singular value bounded below by a common $d>0$. By min–max, corresponding singular values differ by at most $Ca^2$. Their counting functions through $r$ are bounded by $C(1+r)^4$ by comparison with one smooth elliptic reference under a bounded perturbation. The scalar mean value theorem for $e^{-t r^2}$ then bounds the sum of the absolute eigenvalue contributions by $C a^2 t e^{-d^2t/2}$. For example factor out $e^{-d^2t/2}$ and sum the remaining first-degree factor against a Gaussian at fixed time $\ell^2/2$ using that counting bound. The integral against $\mathrm dt/t$ converges. With the Majorana factor $-1/4$, these estimates prove

$$
\left|\log\mathcal W_{\ell^2}(M_a)-\log\mathcal W_{\ell^2}(M)\right|
\le C(a/\ell)^2[1+\log(\ell/a)] .
$$

The smooth lifted weights are bounded above and below by positive constants on the finite cover. The same order bounds their absolute difference.

## 3. Separated sources and conversion to the original regulator

For each external spin polarization $\eta$, $W\eta=\gamma(F_A)\eta$ denotes the physical curvature spinor. The Bianchi identity writes the separated force as the finite spin pairing with $u=-\gamma(\mathrm df)W\eta$ and $v=hW\eta$, allowing independent polarizations for matrix elements. The two test errors are bounded by $Ca^2$ in $H^{-1}$, the dual of the physical first-order Sobolev space $H^1$. Indeed the curvature difference is $\mathrm d_A(A_a-A)+(A_a-A)\wedge(A_a-A)$, and $\|A_a-A\|_\infty\le Ca^2$. Integrate the derivative once by parts and multiply by the fixed smooth test functions. All tests have uniformly bounded $H^{-1}$ norm. [Bianchi reduction, §4](separated_gluino_spectrum.md)

The complementary inverses are bounded $L^2\to H^1$ by ellipticity on the finite cover. Their resolvent identity and the finite off-diagonal formulas give $\|E_a-E\|_{P\to H^1}+\|S_a-S\|\le Ca^2$. For the regular pairing localize $M^{-1}$ by a smooth cutoff equal to one on $\operatorname{supp}\mathrm df$ and zero on $\operatorname{supp}h$. On the second test the localized inverse equals the product of $M^{-1}$, the bounded commutator with the cutoff, and $M^{-1}$. Both inverses have the bounds $H^{-1}\to L^2$ and $L^2\to H^1$, including their adjoints. The differences satisfy the same bounds multiplied by $Ca^2$ by the resolvent identity, and the commutator is the same at the two connections. Subtract $E(S+\kappa P)^{-1}E^\dagger$ from $M^{-1}$ to recover $G_Q$. Consequently the two regular source pairings differ by at most $Ca^2$. [Localized inverse identity, §6](gluino_kernel_tails.md)

All finite matrix polynomials in §1 are Lipschitz on the bounded set of Schur matrices used here. Their degrees and dimensions are fixed on each neighborhood. The positive shifted determinant denominator stays bounded away from zero. The preceding bounds on every factor prove the theorem, including at either operator's zero and across any displacement of the zero under sampling.

The original cell subtraction is recovered by one exact multiplier at every sampled field. In physical units let $a_0=12\ell^4/(4\pi)^2$ be the leading heat coefficient. Changing variables from cell to physical time places the subtraction at $a^2$, so both the weight and its *physical* two-source coefficient acquire the factor

$$
\exp\!\left[-\frac{a_0}{8}(a^{-4}-\ell^{-4})
       +\frac{a_4(A_a)}4\log(a^2/\ell^2)\right]
$$

relative to their values at physical subtraction time $\ell^2$. This also follows for the singular coefficients from the finite Schur formula, since the smoothing lift has the same $a_0,a_4$. Integration against any fixed finite positive measure on the stated compact parameter set preserves this error bound up to its total mass. The original Haar distributions vary with $N$. Extending this comparison to those distributions requires control of the rough fields carrying the absolute current. [Gauge integral with the absolute insertion](supercurrent_source_integrals.md#3-which-gauge-fields-carry-the-absolute-integral)
